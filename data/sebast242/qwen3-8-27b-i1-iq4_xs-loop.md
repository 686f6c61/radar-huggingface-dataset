# sebast242/Qwen3.8-27B-i1-IQ4_XS-LOOP

## Resumen

Qwen3.8-27B-i1-IQ4_XS-LOOP es una distribucion empaquetada del modelo Qwen3.8-27B de Alibaba Qwen, cuantizado a IQ4_XS y convertido al formato propietario NInfer para inferencia local en Windows. El artefacto lo publica el usuario sebast242 (ShaetherLm) y combina tres piezas: la cuantizacion GGUF hibrida producida por jrell, la conversion a `.ninfer` realizada por el propio autor y un adaptador Looped Qwen (original de Jason Titus, convertido por WaveCut) que anade passes de computo recurrentes sobre el modelo base.

El objetivo es claro: ofrecer un paquete listo para usar en equipos de consumo con GPU NVIDIA, con un kit de instalacion para Windows que descarga y verifica el motor NInfer, el modelo y el adaptador. El modelo base Qwen3.8-27B es un transformer denso de 27.000 millones de parametros publicado bajo licencia Apache 2.0; esta distribucion hereda esa licencia aunque el artefacto en si es una reempaquetado con formato y runtime no estandar.

La relevancia es practica: permite ejecutar un modelo de 27B con contexto de 80K tokens en una GPU de 16 GB de VRAM (RTX 5070 Ti) a mas de 30 tok/s, algo que con formatos convencionales requeriria hardware superior. La contrapartida es la dependencia de un ecosistema cerrado (NInfer, ShaetherLm) y de un unico perfil de hardware validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.8) con adaptador Looped Qwen (passes recurrentes) |
| Parametros totales | 27.000 millones (modelo base) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 81.920 tokens (perfil probado, 80K) |
| Tipos de cuantizacion | IQ4_XS (formato NInfer) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (propietario de NInfer); origen GGUF IQ4_XS |
| Tamano del repositorio | 13,6 GB |
| Tamano del archivo del modelo | ~13,4 GB |
| Presupuesto maximo de respuesta | 14.336 tokens (incluye razonamiento) |
| Passes del bucle | 3 (perfil probado) |
| Nivel de razonamiento | XHigh |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, un transformer denso de 27.000 millones de parametros. Sobre el se aplica el adaptador Looped Qwen v3.1.2, que introduce un mecanismo de passes recurrentes: el modelo ejecuta el mismo bloque de computo varias veces (3 en el perfil validado) antes de emitir tokens, lo que incrementa el coste computacional por token a cambio de profundidad efectiva adicional. Este enfoque recuerda a las tecnicas de "looped transformers" y permite obtener capacidad de razonamiento extra sin aumentar el numero de parametros.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre el proceso de alineacion (RLHF/DPO) en la informacion proporcionada. La cuantizacion IQ4_XS es una cuantizacion de 4 bits con escala super-block, que reduce el peso a aproximadamente 13,4 GB manteniendo una calidad razonable para uso local. La conversion a NInfer la realiza el autor a partir del GGUF de jrell, cuyo SHA-256 de origen esta documentado en la model card.

## Capacidades

- Generacion de texto autoregresiva con modo de razonamiento explicito (nivel XHigh configurable).
- Razonamiento multi-paso mediante passes recurrentes del adaptador Looped Qwen.
- Generacion de codigo y matematicas (capacidades heredadas del modelo base Qwen3.8-27B).
- Soporte de contexto largo: hasta 81.920 tokens en el perfil probado.
- Presupuesto de respuesta de hasta 14.336 tokens, incluyendo el razonamiento interno.
- Servidor compatible con API OpenAI (`http://127.0.0.1:8092/v1`), lo que permite integracion con clientes existentes.
- Tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades multimodales (vision/audio): no disponibles en esta distribucion (pipeline text-generation).
- Idiomas soportados: no disponible.

## Casos de uso

- Asistencia de codigo en local: el modelo puede generar y revisar codigo en un equipo Windows con GPU de 16 GB, sin enviar datos a la nube, gracias al formato IQ4_XS y al runtime NInfer.
- Analisis de documentos largos: con 80K tokens de contexto se pueden procesar contratos, informes o bases de codigo extensas en una sola pasada, manteniendo el razonamiento XHigh para tareas de sintesis.
- Razonamiento con multiples pasos: el adaptador Looped Qwen con 3 passes resulta adecuado para problemas de matematicas o logica donde se necesita profundidad de computo adicional.
- Prototipado de agentes locales: la API compatible con OpenAI permite conectar el modelo a frameworks de agentes existentes sin modificar el codigo cliente.
- Sustitucion de API en entornos con restricciones de privacidad: al ejecutarse completamente en local, es apto para sectores regulados que no pueden enviar datos a servicios externos.
- Educacion e investigacion: permite experimentar con tecnicas de looped transformers y cuantizacion de 4 bits en hardware de consumo, comparando el efecto de los passes en la calidad de salida.
- Desarrollo de asistentes de escritorio: ShaetherLm ofrece una interfaz de escritorio que integra el servidor, lo que facilita desplegar un asistente conversacional en Windows sin infraestructura adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento son de inferencia:

| Metrica | Valor observado |
|---|---|
| GPU de prueba | NVIDIA RTX 5070 Ti, 16 GB VRAM |
| Contexto | 80K (81.920 tokens) |
| Passes | 3 |
| Razonamiento | XHigh |
| Velocidad media de generacion | 30+ tok/s (31,7 tok/s en la ejecucion mostrada) |
| Prompt procesado | 37.461 tokens |
| Tokens generados | 2.755 |
| Time to first token | 1 min 3,6 s |
| Tiempo total de la peticion | 2 min 30,8 s |

## Requisitos de hardware

- VRAM estimada: 16 GB es el perfil validado con contexto de 80K y 14K de respuesta. El archivo del modelo ocupa ~13,4 GB, por lo que se necesita margen adicional para el contexto KV y el adaptador.
- GPU recomendadas: NVIDIA RTX 5070 Ti (16 GB) es la unica probada oficialmente. Se requiere CUDA 13.4 segun el binario de NInfer indicado.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas con el perfil de 80K. Con contextos menores el margen de VRAM aumenta.
- Opciones de despliegue: NInfer para Windows (runtime propietario), servidor `ninfer-serve.exe` con API compatible OpenAI, y la interfaz ShaetherLm. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con este formato `.ninfer`.
- Latencia y throughput: 31,7 tok/s de decodificacion, TTFT de 1 min 3,6 s con un prompt de 37.461 tokens en RTX 5070 Ti.
- Advertencia de VRAM: el perfil de 80K deja poco margen; hay que detener otros motores locales antes de arrancarlo en una tarjeta de 16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-i1-IQ4_XS-LOOP | 27B (denso) + adaptador Looped | 81.920 tokens (perfil probado) | `.ninfer` (NInfer) | Apache 2.0 | Windows, kit de instalacion |
| Qwen3.8-27B (base) | 27B (denso) | no disponible en la informacion | safetensors / GGUF | Apache 2.0 | Hugging Face, amplio ecosistema |
| Qwen3.8-27B-GGUF de Unsloth | 27B (denso) | no disponible en la informacion | GGUF (BF16 y cuantizaciones) | Apache 2.0 | llama.cpp, Ollama y otros runtimes |
| Qwen3.8-27B-i1-IQ4_XS-GGUF de jrell | 27B (denso) | no disponible en la informacion | GGUF IQ4_XS | Apache 2.0 (segun metadatos del GGUF) | llama.cpp y derivados |

La diferencia clave frente a las alternativas es el runtime: esta version solo funciona con NInfer y el adaptador Looped, mientras que las otras se ejecutan en el ecosistema GGUF estandar. El adaptador anade passes recurrentes que las versiones base no tienen.

## Limitaciones y advertencias

- Dependencia de un runtime propietario (NInfer) y de una interfaz concreta (ShaetherLm); no es portable a llama.cpp, vLLM u Ollama.
- Un unico perfil de hardware validado (RTX 5070 Ti, 16 GB); el rendimiento en otras GPU no esta documentado.
- El TTFT es alto con prompts largos (1 min 3,6 s para 37.461 tokens), lo que penaliza cargas interactivas con contexto extenso.
- El perfil de 80K consume casi toda la VRAM en tarjetas de 16 GB, impidiendo ejecutar otros motores en paralelo.
- La cuantizacion IQ4_XS introduce perdida de calidad respecto al BF16 original; no se han publicado evaluaciones que cuantifiquen esa degradacion.
- No hay informacion sobre sesgos, tasas de alucinacion ni idiomas soportados en esta distribucion.
- La licencia del modelo base es Apache 2.0, pero la cadena de artefactos (GGUF de jrell, adaptador de Jason Titus, conversion de WaveCut) conviene verificarla antes de un uso comercial en produccion; la model card del GGUF de origen deja el campo de licencia vacio aunque sus metadatos indican Apache 2.0.
- El adaptador Looped Qwen se publica bajo MIT, licencia compatible con uso comercial, pero el conjunto empaquetado no tiene una licencia unica declarada mas alla de la del modelo base.
- Proyecto con muy poca traccion (35 descargas, 2 likes) y mantenido por un unico autor; riesgo de falta de soporte a medio plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sebast242/Qwen3.8-27B-i1-IQ4_XS-LOOP
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- GGUF IQ4_XS de jrell (artefacto de origen): https://huggingface.co/jrell/Qwen3.8-27B-i1-IQ4_XS-GGUF-Smaller/blob/bcb1edfb517aa9ae2443bf22961862a3b7a4a5a6/Qwen3.8-27B-i1-IQ4_XS-GGUF-Smaller.gguf
- Adaptador Looped Qwen original: https://huggingface.co/sliderforthewin/Looped-Qwen3.8-27B
- Documentacion del adaptador en NInfer: https://github.com/iamwavecut/ninfer-all/blob/a7de00e2e42ee7bb1fb044f612679182cbb625d2/docs/looped-qwen.md
- Repositorio ShaetherLm: https://github.com/sebast242-creator/ShaetherLm
- Kit de Windows v1.1: https://github.com/sebast242-creator/ShaetherLm/releases/download/v1.3/ShaetherLm_Qwen_Loop_Kit_v1.1.zip
- Checksum SHA-256 del kit: https://github.com/sebast242-creator/ShaetherLm/releases/download/v1.3/ShaetherLm_Qwen_Loop_Kit_v1.1.zip.sha256
- NInfer 2026-11-30.3: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-11-30.3
