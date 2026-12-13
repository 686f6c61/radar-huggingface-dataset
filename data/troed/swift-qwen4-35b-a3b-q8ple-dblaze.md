# troed/Swift-Qwen4-35B-A3B-Q8PLE-DBlaze

## Resumen

Swift-Qwen4-35B-A3B-Q8PLE-DBlaze es un empaquetado cuantizado del modelo Swift-Qwen4-35B-A3B de UkisAI, distribuido por el usuario troed para el motor de inferencia Basalt sobre GPUs NVIDIA Blackwell. No se trata de un modelo nuevo: es un ensamblaje de secciones procedentes de tres paquetes distintos (el NVFP4 de UkisAI, su variante MXFP8 y el drafter DBlaze-FT de nxtlvltech), sin reentrenamiento ni recuantizacion de tensores. El resultado es un fichero unico de 41,56 GiB que combina expertos enrutados en NVFP4 calibrados, una tabla de embeddings por capa en Q8_0 y un cabezal de decodificacion especulativa DFlash 2.

La relevancia de esta ficha es acotada: se trata de un artefacto de despliegue especifico para un motor propietario (Basalt 0.7.3) y una arquitectura de GPU concreta (sm_120), no de un modelo publico con benchmarks o adopcion medible. Su interes tecnico reside en la sustitucion de la tabla de embeddings por una version Q8_0 (20,26 GiB frente a 10,73 GiB de IQ4_NL) y en el cambio de drafter, que afectan al rendimiento y a los requisitos de memoria pero no a la calidad de las respuestas, ya que el modelo objetivo verifica cada borrador.

El modelo base es un MoE de Qwen4 con 35B de parametros totales y 3B activos, con capacidades de vision y contexto largo. La informacion disponible sobre el modelo original es escasa: no se publican parametros exactos, composicion del dataset ni resultados de benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Qwen4) con decodificacion especulativa DFlash 2 y torre de vision |
| Parametros totales | 35B (segun denominacion del modelo base) |
| Parametros activos | 3B (segun denominacion del modelo base) |
| Longitud de contexto | 393.216 tokens (configuracion de servido documentada) |
| Tipos de cuantizacion | Expertos enrutados NVFP4 calibrado (GPTQ error feedback); proyecciones densas, cabeza de salida e hiperconexiones en int8/FP8; embeddings por capa en Q8_0; tabla n-gram Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt, 20 secciones internas) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con 35B de parametros totales y 3B activos por token. Incluye una torre de vision (`vision/mmproj`, `vision/text_vocab`, 918.929.440 bytes) y un drafter MTP propio (`mtp/*`, 270.530.623 bytes). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Este paquete concreto no entrena nada: realiza dos sustituciones sobre el paquete NVFP4 de UkisAI mediante el conversor de Basalt. La primera reemplaza la tabla de embeddings por capa (`per_layer_token_embd.weight`, forma `[128, 160003584]`) con las filas Q8_0 del paquete MXFP8 del mismo modelo, pasando de 11.520.258.048 a 21.760.487.424 bytes. La segunda sustituye la seccion `dflash2` por el drafter DBlaze-FT en BF16, redondeado con la misma regla que el drafter RadixArk original (81 tensores, mismas formas y tipos, 549.472.768 bytes). Las 18 secciones restantes son byte a byte identicas al paquete NVFP4, y los 20 digests de seccion se verificaron tras la construccion.

La innovacion tecnica destacable es el uso de decodificacion especulativa con DFlash 2: el drafter propone tokens y el modelo objetivo los verifica, de modo que el drafter cambia la velocidad de llegada pero nunca el contenido generado. El drafter requiere las caracteristicas tap-1 (el estado oculto que lee la atencion de la capa siguiente, mezcla aprendida de los cuatro flujos residuales de Qwen4), que Basalt alimenta segun el commit `891bfb62`.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de vision: la torre de vision se sirve con `--vision dynamic`.
- Contexto largo: configurado hasta 393.216 tokens con KV cache en NVFP4.
- Decodificacion especulativa con drafter DFlash 2 (`--spec 4`), que acelera la generacion sin alterar la salida verificada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de inferencia en GPU Blackwell con memoria limitada: en una tarjeta de 16 GB los expertos enrutados permanecen en RAM del host segun el perfil incluido, lo que permite servir un MoE de 35B en hardware de gama consumer Blackwell.
- Analisis de documentos extensos con vision: la combinacion de contexto de 393.216 tokens y torre de vision permite procesar lotes de documentos con imagenes en una sola pasada, util para extraccion de datos de facturas o informes escaneados.
- Generacion asistida de codigo en local: el modelo base Qwen4 esta orientado a tareas de codigo; el empaquetado permite ejecutarlo en una estacion de trabajo Blackwell sin depender de APIs externas.
- Prototipado de agentes con contexto largo: la ventana de 393.216 tokens admite historiales de conversacion y trazas de herramientas extensas, adecuado para experimentar con agentes multi-paso antes de pasar a produccion.
- Servicio de chat multi-turno con dos peticiones concurrentes: la configuracion documentada (`--max-running 2`) esta pensada para cargas de baja concurrencia con latencia controlada mediante decodificacion especulativa.
- Evaluacion comparativa de drafters: al ser un ensamblaje reproducible con el conversor de Basalt, sirve para medir el impacto del drafter DBlaze-FT frente al RadixArk original manteniendo el resto de secciones identicas.
- Investigacion sobre cuantizacion hibrida: la mezcla de NVFP4, int8/FP8 y Q8_0 en un mismo fichero permite estudiar el efecto de cada formato en memoria y velocidad sin variar los pesos calibrados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: el fichero ocupa 41,56 GiB en disco; con `--ple-io direct` la tabla Q8_0 no consume RAM (las filas se leen del SSD), y con `--ple-io ram` el motor bloquea 20,26 GiB de RAM del host al arrancar.
- GPU: requiere una tarjeta NVIDIA Blackwell (sm_120). No funciona en arquitecturas anteriores.
- En una tarjeta de 16 GB los expertos enrutados se colocan en RAM del host mediante el perfil incluido en el paquete.
- Motor de inferencia: exclusivamente Basalt 0.7.3 (compilado con el conversor y ejecutado sobre `0d61bea73a-dirty`); no hay soporte para vLLM, llama.cpp, Ollama ni TGI, dado el formato `.basalt`.
- Latencia y throughput: no disponibles; no se publican mediciones.

Comando de servido documentado:

```sh
bin/basalt serve models/Swift-Qwen4-35B-A3B-NVFP4-Q8PLE-DBlaze.basalt \
    --kv nvfp4 --max-context 393216 --max-running 2 --spec 4 \
    --drafter dflash2 --vision dynamic --ple-io direct
```

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Motor |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Q8PLE-DBlaze (este) | 35B totales / 3B activos | 393.216 | `.basalt` | Apache 2.0 | Basalt 0.7.3, Blackwell |
| ukisai/Swift-Qwen4-35B-A3B-Basalt (NVFP4) | 35B totales / 3B activos | no disponible | `.basalt` | Apache 2.0 | Basalt, Blackwell |
| ukisai/Swift-Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | no disponible | no disponible | no disponible | no disponible |
| nxtlvltech/DBlaze-FT-Qwen4-35B-A3B (solo drafter) | no disponible | no disponible | no disponible | no disponible | no disponible |

La diferencia principal frente al paquete NVFP4 de UkisAI es el tamano (41,56 GiB frente a 32,02 GiB) y el drafter sustituido; el resto de secciones son identicas. No se dispone de datos de rendimiento para comparar la calidad entre variantes.

## Limitaciones y advertencias

- Dependencia total de Basalt 0.7.3 y de GPU Blackwell (sm_120): no es portable a otros motores ni a generaciones anteriores de NVIDIA.
- El paquete no ha sido reentrenado ni recuantizado; cualquier sesgo o limitacion del modelo base Qwen4-35B-A3B se hereda sin cambios.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el drafter no lo mitiga, solo acelera la generacion verificada.
- Idiomas soportados no documentados; no se puede garantizar calidad fuera de los idiomas del modelo base.
- El metadato interno `meta.name` sigue siendo `Swift-Qwen4-35B-A3B NVFP4` porque ambas sustituciones copian los metadatos del paquete base; solo el nombre del fichero identifica esta variante, lo que puede causar confusion en inventarios automatizados.
- El autor no verifico byte a byte la mezcla de caracteristicas tap-1 del drafter contra la opcion `--drafter-feat-tap 1` de B-Line, ni comparo la ruta `--ple-from` con la ruta upstream `--ple-q q8_0 --checkpoint` (que produce los mismos bytes por ser una regla determinista, pero no se ejecuto).
- Con `--ple-io ram` se bloquean 20,26 GiB de RAM del host; en equipos con menos memoria hay que usar `--ple-io direct`, que lee del SSD y es mas lento.
- La licencia Apache 2.0 permite uso comercial, pero el formato propietario y la dependencia de un motor concreto limitan la portabilidad en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/troed/Swift-Qwen4-35B-A3B-Q8PLE-DBlaze
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Paquete Basalt de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-Basalt
- Drafter DBlaze-FT: https://huggingface.co/nxtlvltech/DBlaze-FT-Qwen4-35B-A3B
- Motor Basalt: https://basalt.jgulfo.com/
- Referencia de configuracion de Basalt: https://github.com/jesdga95/basal
