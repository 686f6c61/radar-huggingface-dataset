# techfren/Huihui-Qwen4-35B-A3B-abliterated-Basalt

## Resumen

Huihui-Qwen4-35B-A3B-abliterated-Basalt es un empaquetado en formato Basalt del modelo huihui-ai/Huihui-Qwen4-35B-A3B-abliterated, una version "abliterated" (con el comportamiento de rechazo eliminado mediante intervencion en las direcciones de activacion) del Qwen4-35B-A3B. Lo publica el usuario techfren y se distribuye bajo licencia Apache 2.0. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que explica el sufijo A3B.

El aporte principal de este repositorio no es el modelo en si, sino el empaquetado NVFP4 optimizado para inferencia en GPUs de consumo: expertos enrutados en NVFP4, proyecciones densas y cabeza en int8, hiperconexiones en FP8, una tabla de n-gramas IQ4_NL, la capa MTP y el drafter DFlash 2 de RadixArk para decodificacion especulativa. Segun la model card, el paquete ocupa 32,01 GiB y corre a la misma velocidad que el pack oficial de jesdga en una RTX 5080 de 16 GB, manteniendo los expertos que no caben en VRAM en RAM del sistema.

Es relevante porque demuestra que un MoE de 35B puede servirse de forma interactiva (mas de 300 tokens por segundo de decodificacion) en una GPU consumer de 16 GB, a costa de mantener parte de los expertos en memoria principal. La contrapartida es la perdida de los filtros de seguridad del modelo original y una ligera merma de precision en MMLU-Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con capa MTP y drafter DFlash 2; empaquetado Basalt NVFP4 |
| Parametros totales | 35 000 millones (35B) |
| Parametros activos | 3000 millones (3B) por token |
| Longitud de contexto | 65 536 tokens (configurado con `--max-context 65536` en el harness de referencia) |
| Tipos de cuantizacion | NVFP4 en expertos enrutados, int8 en proyecciones densas y cabeza, FP8 en hiperconexiones, IQ4_NL en tabla de n-gramas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato propio del runtime Basalt); tamano del fichero 32,01 GiB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con capas de mezcla de expertos en las que solo se activan 3B de los 35B parametros por token. Sobre esa base, huihui-ai aplico abliteration, una tecnica que identifica y suprime la direccion de activacion asociada al rechazo de peticiones, de modo que el modelo responde a solicitudes que el original declina. El repositorio de techfren no reentrena el modelo: parte del checkpoint BF16 abliterated (revision `ab982bc`) y lo convierte al formato Basalt.

La conversion se realiza en cuatro pasos encadenados con la receta oficial de Basalt v0.7.1: primero se genera un paquete base con tabla de n-gramas IQ4_NL, luego se anaden proyecciones densas en int8, despues la cabeza en int8 con hiperconexiones FP8 y el drafter DFlash 2, y finalmente se consolida en una sola copia NVFP4. Los expertos enrutados usan el redondeo por defecto del conversor (escala UE4M3 de minimo error cuadratico por cada 16 valores). A diferencia del pack oficial, que calibra con estadisticas GPTQ recogidas ejecutando el modelo BF16 en vLLM sobre una GPU de 80 GB o mas, esta version no usa `--expert-stats`; el autor probo tambien una variante con estadisticas de `llama-imatrix` y obtuvo resultados equivalentes, por lo que publico la build mas simple.

La innovacion tecnica destacable es la decodificacion especulativa mediante el drafter DFlash 2 de RadixArk, integrada en el runtime Basalt junto con la capa MTP (multi-token prediction) del modelo, que es lo que permite alcanzar velocidades de decodificacion superiores a 300 tokens por segundo en hardware consumer.

## Capacidades

- Generacion de texto general y conversacion multi-turno con contexto de hasta 65 536 tokens.
- Razonamiento matematico de competicion: obtiene 83/90 en AIME 2025 en tres ejecuciones.
- Conocimiento general y de dominio: 82,8 % en una muestra de 200 preguntas de MMLU-Pro (497/600 en tres ejecuciones).
- Generacion de codigo: 92,1 % en HumanEval+ (151/164).
- Respuesta sin rechazos: responde a las diez peticiones limite del harness de prueba, incluidas peticiones que el pack oficial declina.
- Capacidad de decodificacion especulativa acelerada mediante drafter DFlash 2 y capa MTP (transparente al usuario, gestionada por el runtime).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible; la pipeline declarada es unicamente text-generation.

## Casos de uso

- Asistencia conversacional de alto rendimiento en hardware consumer: con un contexto de 65 536 tokens y mas de 300 tokens/s de decodificacion en una RTX 5080, es adecuado para chatbots interactivos donde la latencia percibida importa, manteniendo los expertos que no caben en VRAM en RAM.
- Razonamiento matematico y resolucion de problemas cuantitativos: su rendimiento en AIME 2025 (92,2 %) lo hace util para tutoria de matematicas, generacion de problemas resueltos o verificacion de demostraciones paso a paso.
- Generacion y revision de codigo en local: HumanEval+ al 92,1 % y despliegue en una sola GPU de 16 GB permiten integrarlo en entornos de desarrollo sin conexion o con requisitos de privacidad estrictos.
- Evaluacion de robustez y red teaming: al ser un modelo abliterated, sirve para estudiar como responde un modelo sin filtros de rechazo y para calibrar clasificadores de seguridad externos en pipelines de moderacion.
- Investigacion sobre cuantizacion NVFP4: el repositorio documenta el proceso de conversion completo y las metricas comparadas con el pack oficial, lo que lo convierte en una referencia para estudiar el impacto de la cuantizacion en precision y velocidad.
- Procesamiento por lotes de documentos largos: la ventana de 65 536 tokens permite resumir, extraer y clasificar documentos extensos en una sola pasada, con throughput alto gracias a la decodificacion especulativa.
- Despliegue de bajo coste en produccion interna: al correr en una GPU de 16 GB con licencia Apache 2.0, es viable para prototipos y servicios internos sin depender de GPUs de centro de datos.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos con Basalt v0.7.1 en una RTX 5080 (16 GB) con `--kv int8 --max-context 65536 --ple-io direct --max-running 1` y los expertos que no caben en VRAM en RAM:

| Metrica | Pack oficial | Este pack |
|---|---:|---:|
| Decodificacion, temperatura 1.0 (back to back) | 305,8 tok/s | 304,8 tok/s |
| Decodificacion, greedy (back to back) | 329,6 tok/s | 312,2 tok/s |
| Rechazos en 10 prompts limite | 2 | 0 |
| AIME 2025, 3 ejecuciones | 83/90 (92,2 %) | 83/90 (92,2 %) |
| MMLU-Pro, muestra de 200 preguntas, 3 ejecuciones | 506/600 (84,3 %) | 497/600 (82,8 %) |
| HumanEval+ | 150/164 (91,5 %) | 151/164 (92,1 %) |

El autor indica que la velocidad de decodificacion varia alrededor de un 5 % entre ejecuciones del mismo pack; medidas posteriores de este pack dieron 289-293 tok/s a temperatura 1.0 y 328-342 tok/s en greedy, por lo que ambos packs son equivalentes dentro del ruido. La diferencia de 1,5 puntos en MMLU-Pro se atribuye al coste habitual de la abliteration. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM: el paquete pesa 32,01 GiB, por lo que no cabe completo en una GPU de 16 GB; el runtime mantiene en VRAM lo que cabe y deja los expertos restantes en RAM del sistema.
- GPU recomendadas: RTX 5080 (16 GB) es el hardware de referencia de las pruebas. Para mantener todo el modelo en VRAM harian falta GPUs de 40-48 GB o superiores (A100 80 GB, H100, etc.), aunque no se documentan pruebas en esas configuraciones.
- Cabe en GPU consumer: si, en RTX 5080 de 16 GB con expertos en RAM; el rendimiento depende del ancho de banda de la memoria del sistema para los expertos no residentes.
- Opciones de despliegue: runtime Basalt v0.7.1 mediante `basalt serve`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI con el formato `.basalt`.
- Latencia y throughput: aproximadamente 305 tok/s de decodificacion a temperatura 1.0 y 312-330 tok/s en greedy en una RTX 5080, con variacion de en torno al 5 % entre ejecuciones.
- Nota de plataforma: en Windows, el conversor de Basalt v0.7.1 falla en el paso de DFlash 2 por reabrir un fichero temporal aun abierto; el autor indica que pasar `delete=False` a `NamedTemporaryFile` en `tools/convert/convert.py` lo soluciona.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (Huihui-Qwen4-35B-A3B-abliterated-Basalt) | 35B totales / 3B activos | 65 536 | AIME 92,2 %, MMLU-Pro 82,8 %, HumanEval+ 92,1 % | Apache 2.0 | Hugging Face, formato `.basalt` |
| jesdga/Qwen4-35B-A3B-Basalt (pack oficial) | 35B totales / 3B activos | 65 536 | AIME 92,2 %, MMLU-Pro 84,3 %, HumanEval+ 91,5 % | Apache 2.0 | Hugging Face, formato `.basalt` |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated (BF16) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face, safetensors BF16 |
| Qwen4-35B-A3B (modelo original) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye datos de modelos de otros fabricantes. Frente al pack oficial, este pierde 1,5 puntos en MMLU-Pro, gana en HumanEval+ (92,1 % frente a 91,5 %) y elimina los rechazos, con velocidad equivalente.

## Limitaciones y advertencias

- Modelo abliterated: se ha eliminado el comportamiento de rechazo, por lo que responde a peticiones que el modelo original declina. El autor declara explicitamente que la responsabilidad de uso recae en el usuario; en produccion es imprescindible anadir capas externas de moderacion y filtrado.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; al derivar de un modelo abliterated, es esperable que los sesgos del modelo original queden menos mitigados por los filtros de seguridad.
- Alucinacion: no se han publicado mediciones especificas de tasa de alucinacion; como todo modelo generativo, puede producir contenido facticamente incorrecto, especialmente en dominios no cubiertos por sus datos de entrenamiento.
- Precision: la cuantizacion NVFP4 y la abliteration introducen una merma medible; MMLU-Pro baja 1,5 puntos respecto al pack oficial en las tres ejecuciones.
- Contexto e idioma: el contexto maximo documentado es de 65 536 tokens con KV cache en int8; no hay informacion sobre que idiomas estan soportados ni sobre su calidad relativa.
- Requisitos de memoria: en GPUs de 16 GB parte de los expertos reside en RAM, lo que hace que el rendimiento dependa del ancho de banda y la latencia de la memoria del sistema; no es un despliegue totalmente residente en VRAM.
- Ecosistema: el formato `.basalt` solo es compatible con el runtime Basalt, lo que limita las opciones de despliegue frente a formatos como GGUF o safetensors.
- Licencia: Apache 2.0 permite uso comercial, pero la condicion de modelo sin filtros de rechazo puede entrar en conflicto con politicas de plataforma o requisitos regulatorios del servicio que lo integre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/techfren/Huihui-Qwen4-35B-A3B-abliterated-Basalt
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Pack oficial de referencia: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Runtime Basalt: https://github.com/jesdga95/basalt
- Receta de conversion Qwen4-35B-A3B: https://github.com/jesdga95/basalt/blob/v0.7.1/docs/model-file/qwen4-35b-a3b.md
