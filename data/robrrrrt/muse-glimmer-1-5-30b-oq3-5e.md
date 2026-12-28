# robrrrrt/Muse-Glimmer-1.5-30B-oQ3.5e

## Resumen
Muse-Glimmer-1.5-30B-oQ3.5e es una cuantización mixta de precision del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario robrrrrt. El checkpoint se ha generado con oQ (oMLX v0.8.9) mediante el cuantizador afino oQe, usando pesos bfloat16 como origen y una calibración de 128 muestras de 512 tokens para la matriz de importancia, refinada con 240 muestras adicionales. El resultado es un checkpoint en formato safetensors compatible con MLX, con un promedio efectivo de 4,001 bits por peso y un tamaño de 13,9 GB en disco.

El modelo conserva únicamente las capacidades de texto del original (no incluye torre de visión ni de audio) y mantiene la ventana de contexto declarada por el modelo fuente de hasta 1024K tokens, con un consumo de caché KV de aproximadamente 1,6 GiB por cada 128K tokens en fp16. Su relevancia práctica radica en que permite ejecutar un modelo de ~27,9B parámetros lógicos en Macs Apple Silicon de 24 GB en adelante, con buen rendimiento en decodificación (en pruebas de carga y generación alcanzó unos 35 tokens/s en un M5 Max sin drafter y entre 82 y 116 tokens/s con el modelo borrador).

La ficha se centra en las características verificables de esta cuantización concreta: formato de almacenamiento, distribución por bits, requisitos de memoria en Apple Silicon y estado de integración con modelo borrador. No se han publicado resultados de benchmarks de calidad en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, detalles no publicados en la informacion proporcionada) |
| Parametros totales | 27,855B parametros logicos (pesos cuantizados); el nombre indica 30B, dato no verificado |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1024K tokens (limite del modelo fuente); 41K–1024K segun memoria disponible en Mac |
| Tipos de cuantizacion | mixta: 3-bit, 4-bit, 5-bit y 6-bit group 64 (afino), mas una fraccion minima en BF16; media 4,001 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (hereda la del modelo fuente) |
| Formato de pesos | safetensors, cuantizacion MLX (libreria mlx) |
| Tamano del repositorio | 14,0 GB (13,929 GB / 12,973 GiB) |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B (revision 4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa) |
| Pipeline | text-generation |
| Tags | mlx, oq, quantized, omlx, oqe, muse_glimmer, 3-bit, region:us |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-28 |

## Arquitectura y entrenamiento
La arquitectura del modelo base no se detalla en la informacion disponible; la model card solo documenta el proceso de cuantizacion. El checkpoint contiene 27.855B parametros logicos distribuidos en cuantizacion afino con group 64: 20.514B (73,645%) en 3-bit con 3,50 bits/peso efectivos, 2.098B (7,532%) en 4-bit con 4,50 bits, 3.897B (13,990%) en 5-bit con 5,50 bits, 1.345B (4,828%) en 6-bit con 6,50 bits y 0,001B (0,005%) en BF16 con 16 bits. El promedio ponderado es de 4,001 bits por peso para el checkpoint completo.

El proceso de cuantizacion se ejecuto en un Apple M5 Max (48 GB, macOS 27.2.1) con MLX 0.32.5 y oMLX 0.8.9 (build 4515) sin parches. Se usaron 128 muestras de 512 tokens para la matriz de importancia, transmitidas capa a capa desde el checkpoint bfloat16 original sin copia intermedia, y 240 muestras de 512 tokens para el refinamiento de oQe. No se incluye cabeza MTP porque el modelo fuente tampoco la tiene, y el checkpoint es solo de texto (sin torres de vision ni audio). El modelo borrador del editor original (meta-models/Muse-Glimmer-1.5-30B-assistant) no forma parte del repositorio y debe descargarse por separado; la version 0.8.9 y 0.8.10.dev1 de oMLX no pueden asociarlo a un checkpoint solo de texto sin el parche jundot/omlx#7172.

Del modelo base no se dispone de informacion sobre dados de entrenamiento, uso de RLHF/DPO ni innovaciones tecnicas adicionales, ya que la model card no las documenta.

## Capacidades
- Generacion de texto y conversacion: el checkpoint esta etiquetado como text-generation y conversational.
- Razonamiento y separacion de pensamiento y respuesta: en la prueba de carga con el servidor oMLX, una peticion de codigo devolvio la funcion correcta con el razonamiento separado de la respuesta final (etiquetas think gestionadas por el servidor).
- Generacion de codigo: prueba con prompt corto de programacion devolvio funcion correcta.
- Tool calling y function calling: la ida y vuelta de una llamada a herramienta (llamada, resultado y respuesta final) funciono en la prueba registrada.
- Flujos de agente multi-paso: la model card confirma que un ciclo completo de tool call y respuesta se resuelve en una sola generacion.
- Ventana de contexto muy larga: hasta 1024K tokens segun el modelo fuente, con 1,6 GiB de KV cache por cada 128K tokens en fp16.
- Decodificacion especulativa: compatible con el drafter del editor original, pero requiere oMLX con el parche jundot/omlx#7172 (no incluido en releases estables).
- Capacidades multilingues: no disponible; la model card no declara idiomas.
- Vision y audio: no disponibles; el checkpoint es solo de texto.

## Casos de uso
- Asistente de codigo en local en Apple Silicon: el checkpoint cabe en 13,05 GB cargados y genera a unos 35 tokens/s sin drafter en un M5 Max de 48 GB, lo que permite usarlo en editors y terminales off-line con privacidad total de los prompts.
- Atencion al cliente automatizada: el modelo soporta conversaciones multi-turno con contexto de hasta 1024K tokens en equipos de 48 GB o mas, lo que permite mantener historiales extensos de conversaciones concurrentes (la cifra de 1024K es total entre peticiones; dos peticiones de 128K consumen lo mismo que una de 256K).
- Agentes con llamadas a herramientas: la ida y vuelta de tool call esta verificada en oMLX; es adecuado para orquestadores que encadenen busquedas, APIs o manipulacion de ficheros en un Mac de desarrollo.
- Procesamiento de documentos largos: con contexto de 41K en Macs de 24 GB y 620K en Macs de 36 GB, se puede resumir o extraer informacion de manuales tecnicos, actas o expedientes extensos sin trocear.
- Generacion de codigo en pipelines de CI/CD: el soporte de tool calling y la separacion de razonamiento permiten integrarlo como paso de revision o generacion en flujos automatizados que corrobraran la salida antes de aplicarla.
- Investigacion y evaluacion de tecnicas de cuantizacion mixta: este checkpoint es un ejemplo reproducible de oQe con calibracion de 128 y 240 muestras; sirve como referencia para medir la perdida de calidad frente al modelo base bfloat16.
- Prototipado de asistentes con decodificacion especulativa: con el drafter del editor original y el parche jundot/omlx#7172 se alcanzan entre 82 y 116 tokens/s con un 75% de tokens propuestos aceptados, lo que resulta util para demos interactivas de baja latencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La model card solo recoge pruebas de carga y generacion:

| Prueba | Resultado |
|---|---|
| Tiempo de carga | 13,05 GB cargados en oMLX 0.8.9, M5 Max 48 GB |
| Decodificacion greedy sin drafter | ~36 tokens/s (peticion de codigo de 1200 tokens) |
| Decodificacion greedy con drafter | 82–85 tokens/s |
| Decodificacion muestreada sin drafter | ~35 tokens/s |
| Decodificacion muestreada con drafter | 96–116 tokens/s |
| Tokens propuestos aceptados | ~75% |
| Carga con drafter | 16,3 GB |
| Muestreo por defecto | 1.0 / 0.95 / top-k 64 |

Estos datos proceden de ejecuciones unicas con el servidor oMLX; el propio autor advierte que la dispersion es ruido. No hay comparativas de calidad frente al modelo base.

## Requisitos de hardware
- VRAM o memoria unificada estimada: 13,05 GB cargados en oMLX (fichero de 13,9 GB); 16,3 GB si se anade el drafter cuantizado a 4-bit. La KV cache suma unos 1,6 GiB por cada 128K tokens en fp16.
- GPUs recomendadas: Apple Silicon (M1/M2/M3/M4/M5) dado el formato MLX; en hardware NVIDIA no se documenta soporte de este checkpoint.
- Cabe en GPU consumer: si, en Macs de 24 GB en adelante. Tabla de contexto maximo segun memoria con el guard de memoria balanceado de oMLX:
  - 24 GB: 41K tokens al limite de 2/3; 186K al limite de 75% (el limite del sistema es 2/3 o 75% de la RAM en Macs de 24–36 GB).
  - 36 GB: 620K al limite de 2/3; 838K al limite de 75%.
  - 48, 64, 96 y 128 GB: 1024K tokens (limite completo del modelo).
- Opciones de despliegue: oMLX (libreria mlx) y servidor oMLX; no hay publicaciones que confirmen formato GGUF, vLLM, TGI, Ollama o llama.cpp para este checkpoint concreto.
- Latencia y throughput estimados: ~35 tokens/s sin drafter en M5 Max (48 GB); 82–116 tokens/s con drafter (oMLX main 2aa6f365 con jundot/omlx#7172). El modelo borrador del editor original es una descarga adicional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-oQ3.5e (este) | 27,855B logicos (4,001 bits/peso) | 1024K (limite del modelo) | Mixta 3/4/5/6-bit MLX | Apache 2.0 | 0 descargas, 0 likes |
| meta-models/Muse-Glimmer-1.5-30B (base bf16) | no especificado en la informacion (nombre 30B) | 1024K | bf16 | Apache 2.0 | Fuente de esta cuantizacion |
| meta-models/Muse-Glimmer-1.5-30B-assistant (drafter) | no disponible | no disponible | 4-bit al cargar | no especificada | Descarga separada; soporte en oMLX con parche |
| Otras cuantizaciones del mismo modelo | no disponible | no disponible | no disponible | no disponible | No documentadas |

No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Calidad: no hay benchmarks de calidad frente al modelo base; la cuantizacion a 4,001 bits/peso implica una perdida de precision no medida. No usar este checkpoint para tareas donde la exactitud numerica o la fidelidad al bf16 sean criticas sin evaluarlo antes.
- Solo texto: no incluye torre de vision ni de audio, aunque el modelo fuente pudiera tenerlas; no sirve para tareas multimodales.
- Drafter no incluido y no soportado en oMLX 0.8.9 ni 0.8.10.dev1 sin el parche jundot/omlx#7172, que no esta en ninguna release. Sin el drafter, el rendimiento cae a ~35 tokens/s.
- Limitaciones de contexto: aunque el modelo declara 1024K, en Macs de 24 GB el contexto real se queda en 41K–186K tokens; hay que ajustar iogpu.wired_limit_mb o el guard de memoria para ampliarlo.
- Reproducibilidad: las cifras de rendimiento son de ejecuciones unicas y el propio autor las califica de ruido; no hay repeticiones estadisticas.
- Soporte a largo plazo: el repo tiene 0 descargas y 0 likes y el checkpoint esta cuantizado por un tercero (robrrrrt), no por el editor original. Conviene pinar la revision exacta antes de usarlo en produccion.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar tambien las condiciones del modelo base original.
- Riesgo de alucinacion y sesgos: no documentado; no hay evasion de responsabilidad adicional y las garantias son las estandar de Apache 2.0.

## Enlaces
- Hugging Face: https://huggingface.co/robrrrrt/Muse-Glimmer-1.5-30B-oQ3.5e
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo borrador: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Repositorio oQ/oMLX: https://github.com/jundot/omlx
- Pull request para soporte del drafter: https://github.com/jundot/omlx/pull/7172
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
