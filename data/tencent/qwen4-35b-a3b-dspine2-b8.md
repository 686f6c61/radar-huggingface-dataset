# tencent/Qwen4-35B-A3B-DSpine2-b8

## Resumen

DSpine2 (identificador `tencent/Qwen4-35B-A3B-DSpine2-b8`) es un modelo borrador (*draft model*) de 0,6B parámetros entrenado por Tencent para decodificación especulativa sobre el modelo objetivo Qwen4-35B-A3B. No es un modelo generativo autonomo: su funcion es proponer bloques de tokens que el modelo objetivo verifica en paralelo, reduciendo la latencia de inferencia sin alterar la distribucion de salida del modelo grande. Cada bloque de 8 tokens empareja un token ancla con siete propuestas de borrador.

El modelo se entrena con secuencias de 128K tokens e incorpora tres innovaciones tecnicas: Complementary Linear-Sparse Memory (CLSM), que comparte la cache KV de atencion dispersa (QSA) del objetivo y anade informacion de sus estados Gated DeltaNet mediante una puerta aprendida; Spherical Dynamic Codebook Bridge (SDCB), que transfiere embeddings esperados entre capas usando una lista corta fija y clusters de vocabulario seleccionados dinamicamente; y un Causal Tail Corrector que re-puntua candidatos generados en paralelo, posicion a posicion, usando el ancla y las propuestas previas.

Su relevancia actual radica en que la decodificacion especulativa se ha convertido en una tecnica estandar para acelerar modelos MoE grandes en produccion, y DSpine2 reporta una media de 4,02 tokens aceptados por paso de verificacion (5,12 en contextos de 64K-128K), lo que se traduce en una reduccion significativa del numero de pasos de decodificacion necesarios. El modelo se distribuye bajo licencia Apache 2.0 y se integra con SGLang mediante un plugin especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion dispersa (QSA) y estados Gated DeltaNet; modelo borrador para decodificacion especulativa |
| Parametros totales | 608.683.518 (aproximadamente 0,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | no disponible (el modelo objetivo usa FP8; el borrador se distribuye en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DSpine2 es un modelo borrador de 0,6B parámetros disenado especificamente para decodificacion especulativa con Qwen4-35B-A3B. Su arquitectura combina atencion dispersa (QSA, compartida con el modelo objetivo) con estados Gated DeltaNet, lo que le permite reutilizar la cache KV del objetivo y mantener coherencia con su representacion interna. El mecanismo CLSM anade una puerta aprendida que inyecta informacion de los estados Gated DeltaNet en la atencion dispersa compartida. El SDCB transfiere embeddings esperados entre capas mediante una lista corta fija y clusters de vocabulario seleccionados dinamicamente. El Causal Tail Corrector re-puntua los candidatos generados en paralelo, posicion a posicion, usando el token ancla y las propuestas anteriores.

El entrenamiento se realizo sobre secuencias de 128K tokens. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo opera en bloques de 8 tokens: un token ancla y siete propuestas de borrador. Los resultados reportados con temperatura 0,6, top_p 0,95 y top_k 20 muestran una media de 4,02 tokens aceptados por paso de verificacion, con un maximo de 5,12 en contextos de 64K-128K.

## Capacidades

- Generacion de texto como modelo borrador: propone bloques de 8 tokens (1 ancla + 7 propuestas) que el modelo objetivo verifica en paralelo.
- Decodificacion especulativa: acelera la inferencia de Qwen4-35B-A3B reduciendo el numero de pasos de decodificacion necesarios.
- Soporte de contextos largos: entrenado con secuencias de 128K tokens y optimizado para contextos de 64K-128K, donde reporta el mayor ratio de aceptacion (5,12 tokens por paso).
- Compatibilidad con SGLang: se integra mediante el plugin `sglang-dspine` y el algoritmo `DSPINE2`.
- Capacidades por tarea (ratio de tokens aceptados): generacion de codigo 4,11; edicion de codigo 4,82; tool calling 4,73; matematicas 4,19; knowledge QA 3,56; long-doc QA 3,96; JSON y SQL 4,02; chat y redaccion 3,37.
- No es un modelo autonomo: no genera respuestas finales ni soporta tool calling por si mismo; su funcion es exclusivamente proponer tokens para verificacion.

## Casos de uso

- Aceleracion de inferencia en produccion para Qwen4-35B-A3B: desplegar DSpine2 junto al modelo objetivo en SGLang con `--speculative-algorithm DSPINE2` reduce la latencia de decodificacion al aceptar una media de 4,02 tokens por paso de verificacion, lo que disminuye el numero de pasos necesarios para generar la misma secuencia.
- Generacion de codigo en pipelines de CI/CD: con un ratio de aceptacion de 4,11 en generacion de codigo y 4,82 en edicion de codigo, el modelo borrador acelera tareas de autocompletado y refactorizacion donde el modelo objetivo debe generar secuencias largas de codigo.
- Edicion de codigo asistida: el ratio de 4,82 en edicion de codigo lo hace adecuado para herramientas de edicion interactiva donde el modelo objetivo aplica parches o modificaciones sobre ficheros existentes.
- Tool calling y agentes: con 4,73 tokens aceptados por paso en tool calling, acelera agentes que emiten llamadas a funciones y requieren multiples pasos de razonamiento con salidas estructuradas.
- Razonamiento matematico: el ratio de 4,19 en matematicas permite acelerar la generacion de cadenas de razonamiento paso a paso, donde las secuencias son largas y el coste de decodificacion es elevado.
- Consulta sobre documentos largos: con 3,96 tokens aceptados en long-doc QA y 5,12 en contextos de 64K-128K, es adecuado para tareas de preguntas y respuestas sobre documentos extensos donde el modelo objetivo procesa contextos muy largos.
- Generacion de JSON y SQL: el ratio de 4,02 en JSON y SQL lo hace util para tareas de extraccion estructurada y generacion de consultas, donde la salida tiene formato rigido y predecible.
- Despliegue multi-GPU: soporta `--tp-size` de 2, 4, 8 o 16 para escalar la inferencia junto al modelo objetivo en configuraciones de mayor capacidad.

## Benchmarks y rendimiento

Resultados de tokens aceptados por paso de verificacion (temperatura 0,6, top_p 0,95, top_k 20, bloque de 8 tokens):

| Tarea | Tokens aceptados por paso |
|---|---|
| Generacion de codigo | 4,11 |
| Edicion de codigo | 4,82 |
| Tool calling | 4,73 |
| Matematicas | 4,19 |
| Knowledge QA | 3,56 |
| Long-doc QA | 3,96 |
| JSON y SQL | 4,02 |
| Chat y redaccion | 3,37 |
| Media global | 4,02 |

Resultados por longitud de contexto:

| Rango de contexto | Tokens aceptados por paso |
|---|---|
| 0-4K | 3,76 |
| 4K-16K | 3,88 |
| 16K-32K | 4,15 |
| 32K-64K | 4,47 |
| 64K-128K | 5,12 |
| Media global | 4,02 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que DSpine2 es un modelo borrador y no un modelo generativo evaluado con esas metricas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 608.683.518 parametros y un repo de 1,2 GB en safetensors; en FP16 requeriria aproximadamente 1,2 GB de VRAM para los pesos, mas la cache KV compartida con el modelo objetivo.
- GPU recomendadas: el modelo objetivo Qwen4-35B-A3B en FP8 requiere una GPU con soporte FP8 (por ejemplo, H100 o A100 con FP8); el borrador se ejecuta junto al objetivo en la misma GPU o en configuracion tensor-parallel.
- Cabe en GPU consumer: no disponible; el requisito de FP8 y el despliegue conjunto con un modelo de 35B hacen que no sea viable en GPU consumer.
- Opciones de despliegue: SGLang 1.0.0 con el plugin `sglang-dspine` (instalado desde el repositorio de Tencent/DSpine), algoritmo `DSPINE2`, `--speculative-num-draft-tokens 8`, `--mamba-radix-cache-strategy extra_buffer`, `--mem-fraction-static 0.85`, `--context-length 131072`.
- Latencia y throughput estimados: no disponible; el beneficio se mide en tokens aceptados por paso de verificacion (4,02 de media, 5,12 en 64K-128K), no en latencia absoluta.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos borrador comparables en la informacion proporcionada. DSpine2 esta disenado especificamente para Qwen4-35B-A3B y no se han encontrado alternativas documentadas en la busqueda web.

| Modelo | Parametros | Contexto | Tokens aceptados/paso | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DSpine2 | 0,6B | 128K | 4,02 (media), 5,12 (64K-128K) | Apache 2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo autonomo: no puede generar respuestas finales ni ejecutar tareas por si mismo; requiere Qwen4-35B-A3B como modelo objetivo y SGLang con el plugin `sglang-dspine`.
- Dependencia de hardware: requiere una GPU CUDA con soporte FP8 y Python 3.11 o superior.
- Dependencia de version: el plugin instala SGLang 1.0.0; otras versiones pueden no ser compatibles.
- Sesgos conocidos: no disponible; al ser un modelo borrador, los sesgos del sistema dependen del modelo objetivo Qwen4-35B-A3B.
- Riesgo de alucinacion: el modelo borrador no genera contenido final; el riesgo de alucinacion recae en el modelo objetivo, aunque un borrador mal calibrado puede reducir el ratio de aceptacion y degradar el rendimiento.
- Limitaciones de contexto o idioma: no se dispone de informacion sobre idiomas soportados; el contexto maximo es de 131.072 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo objetivo Qwen4-35B-A3B tiene su propia licencia que debe verificarse por separado.
- Caveat para produccion: el rendimiento depende del ratio de aceptacion, que varia por tarea (de 3,37 en chat a 4,82 en edicion de codigo); en tareas de chat y redaccion el beneficio es menor.
- El modelo tiene 0 descargas y 2 likes en Hugging Face en el momento de la consulta, lo que indica un uso muy limitado y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/Qwen4-35B-A3B-DSpine2-b8
- Repositorio de codigo: https://github.com/Tencent/DSpine
- Plugin SGLang: https://github.com/Tencent/DSpine/pull/28
- Licencia: https://huggingface.co/tencent/Qwen4-35B-A3B-DSpine2-b8/blob/main/LICENSE.txt
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Metricas de decodificacion especulativa en SGLang: https://github.com/sgl-project/sglang/blob/v1.0.0/python/sglang/srt/speculative/spec_decoding_metrics.py#L36-L54
