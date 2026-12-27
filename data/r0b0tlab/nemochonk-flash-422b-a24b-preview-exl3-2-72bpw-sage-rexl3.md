# r0b0tlab/NemoChonk-Flash-422B-A24B-Preview-EXL3-2.72bpw-SAGE-REXL3

## Resumen

NemoChonk-Flash-422B-A24B-Preview-EXL3-2.72bpw-SAGE-REXL3 es una cuantizacion en formato EXL3 del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview de Mistral, publicada por el usuario r0b0tlab. Se trata de un modelo MoE (mixture of experts) de 422.000 millones de parametros totales con 24.000 millones activos por token, del que solo se han cuantizado los pesos lineales, dejando sin cuantizar embeddings, normas, routers, el indexador de atencion dispersa y el vision tower. La cuantizacion se ha realizado con el cuantizador REXL3 y el metodo SAGE (mixed-precision propio del autor, no publicado), con una media de 2,72 bits por peso sobre 38.298 capas lineales.

El pack ocupa 154,5 GB en disco y esta disenado para servirse con REXL3 sobre dos sistemas NVIDIA DGX Spark (GB10) unidos por RoCE, con una copia del pack en cada uno y usando el bloque de multi-token-prediction como drafter. La relevancia principal es que permite ejecutar un modelo de 422B de parametros en hardware de gama relativamente contenida mediante cuantizacion agresiva y decodificacion especulativa integrada.

Incluye vision tower sin cuantizar y soporte de contexto declarado de hasta 262.144 tokens con texto e imagenes, o hasta 1.048.576 tokens solo con texto. La evaluacion del autor reporta un KL de 0,097 ± 0,027 frente al modelo original y una concordancia top-1 del 92,0% en 19 filas de validacion de hasta 1024 tokens (18.207 posiciones evaluadas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con mezcladores recurrentes y de atencion dispersa, mas bloque de multi-token-prediction |
| Parametros totales | 422B (77.225.753.387 segun metadatos del Hub) |
| Parametros activos | 24B (A24B, 36 capas MoE x 512 expertos enrutados) |
| Longitud de contexto | 262.144 tokens (texto e imagenes) o 1.048.576 tokens (solo texto) segun configuracion de REXL3 |
| Tipos de cuantizacion | EXL3 trellis con SAGE mixed-precision, media de 2,72 bpw; anchos desde 2 in/2 out hasta 8 bits según capa |
| Idiomas soportados | no disponible (calibracion con texto en ingles, chino y multilingue) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | EXL3 (safetensors empaquetado para el loader de REXL3), shards de 154,5 GB |

Detalle de anchos de cuantizacion (bits por capa lineal):

| Capas | Bits |
|---|---|
| Expertos enrutados, 10 de 36 capas MoE x 512 expertos | 2 in, 2 out |
| Expertos enrutados, 5 de 36 capas MoE x 512 expertos | 3 in, 2 out |
| Expertos enrutados, 21 de 36 capas MoE x 512 expertos | 3 in, 3 out |
| Expertos enrutados del bloque de multi-token-prediction | 2 in, 2 out |
| Proyecciones latentes de expertos | 8 |
| Bloque MTP: atencion, experto compartido, proyeccion de entrada | 5 |
| Cabezal de salida | 5 |
| Mezcladores recurrentes y de atencion dispersa, capas densas feed-forward, expertos compartidos | 5 |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos de 422B de parametros totales y 24B activos, con 36 capas MoE y 512 expertos enrutados por capa. Incorpora ademas mezcladores recurrentes (recurrent mixers) y de atencion dispersa (sparse-attention mixers), capas densas feed-forward, expertos compartidos y un bloque de multi-token-prediction que actua como drafter para decodificacion especulativa en el runtime REXL3. Incluye un vision tower para entrada de imagenes y un indexador de atencion dispersa propio.

La cuantizacion se genero con el cuantizador REXL3 y el metodo SAGE (mixed-precision propio del autor, no publicado) sobre aproximadamente 1 millon de tokens de calibracion (415 filas de hasta 32.768 tokens) de texto enciclopedico en ingles, chino y multilingue, libros, codigo, matematicas, texto estructurado y JSON, y conversaciones de chat y tool-use en el formato de chat del propio modelo. Las filas de evaluacion (held-out) no comparten documento con las de calibracion. No se ha realizado fine-tuning sobre los pesos: el pack aproxima los pesos originales y no introduce entrenamiento nuevo. Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto en contexto largo: ventana configurable de 262.144 tokens con texto e imagenes, o 1.048.576 tokens solo con texto, segun la configuracion de REXL3.
- Razonamiento, codigo, matematicas y texto estructurado: la calibracion cubre codigo, matematicas, JSON y texto estructurado.
- Entrada multimodal de imagenes: el vision tower se conserva sin cuantizar.
- Tool calling y conversaciones de chat: la calibracion incluye conversaciones de tool-use en el formato de chat del modelo.
- Decodificacion especulativa nativa: el bloque de multi-token-prediction se usa como drafter en REXL3.
- Capacidades de agente y razonamiento multi-paso: encuadradas en el soporte de tool-use del modelo base; el detalle especifico no esta disponible en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia en contexto masivo de solo texto: con hasta 1.048.576 tokens de contexto se pueden analizar repositorios completos, libros o expedientes extensos en una sola pasada, una vez desplegado en dos GB10 con REXL3.
- Analisis de documentos tecnicos con imagenes: el vision tower sin cuantizar y la ventana de 262.144 tokens permiten procesar diagramas, capturas e informes en el mismo prompt.
- Agentes de codigo con tool calling: la calibracion en conversaciones de tool-use y el soporte de contexto largo facilitan bucles de razonamiento multi-paso sobre bases de codigo grandes.
- Extraccion y transformacion de datos estructurados: la calibracion en JSON y texto estructurado favorece tareas de generacion de salidas estructuradas a partir de documentos largos.
- Chat especializado en ingles, chino y contenido multilingue: la composicion de calibracion incluye texto enciclopedico multilingue, lo que resulta adecuado para consultas documentales en estos idiomas.
- Pruebas de investigacion sobre cuantizacion extrema: el pack sirve como caso de estudio de cuantizacion mixed-precision a 2,72 bpw y de decodificacion especulativa con MTP en hardware limitado.
- Evaluacion comparativa frente al modelo de referencia: los datos KL y de concordancia top-1 permiten medir el impacto de la cuantizacion sobre la salida del modelo original.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de divergencia frente al modelo sin cuantizar, medidas con el forward de referencia del modelo fuente sobre 19 filas de validacion de hasta 1024 tokens (18.207 posiciones):

| Comparacion | KL(source \|\| pack) | Concordancia top-1 |
|---|---|---|
| Este pack frente al modelo fuente | 0,097 ± 0,027 | 92,0% |
| Fuente frente a si misma con redondeo distinto en una suma intermedia (sin cuantizacion) | 0,039 ± 0,017 | 95,8% |

Cambio de log-loss medio por token: +0,028 ± 0,008 nats. El autor advierte que las filas son pocas y cortas, y que el contexto largo no queda cubierto por estas cifras. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 154,5 GB en disco para los shards del pack; el diseno de referencia divide una copia del pack entre dos NVIDIA DGX Spark (GB10) unidos por RoCE. No se indica el consumo de VRAM por sistema en la informacion disponible.
- GPU recomendadas: dos NVIDIA DGX Spark (GB10) con enlace RoCE es la configuracion oficial declarada. No se documentan otras configuraciones.
- Encaje en GPU de consumo: no disponible; el modelo no esta pensado para una sola GPU de consumo.
- Opciones de despliegue: runtime REXL3 con el identificador nemochonk-flash-422b-a24b-tp2-sage-rexl3-2.72, con el bloque MTP como drafter. El pack esta empaquetado para el loader de REXL3 (formato EXL3, libreria rexl3). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Descarga: hf download r0b0tlab/NemoChonk-Flash-422B-A24B-Preview-EXL3-2.72bpw-SAGE-REXL3 --revision 2b8d64b10c12ebd4ee12f74a7cd5973d947bc365 --local-dir ~/models/nemochonk-flash, con REXL3 comprobando cada fichero contra una revision del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Estado | Licencia |
|---|---|---|---|---|
| Este pack (r0b0tlab NemoChonk-Flash-422B-A24B-Preview-EXL3-2.72bpw-SAGE-REXL3) | 422B / 24B | 262.144 (texto+imagen) o 1.048.576 (texto) | Cuantizado a 2,72 bpw, KL 0,097 frente al fuente | mistral-5-ecosystem-open-weight-license |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B / 24B | no disponible | Modelo base sin cuantizar | mistral-5-ecosystem-open-weight-license |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

La unica comparacion disponible es con el modelo base del que deriva este pack; no se han encontrado alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Divergencia por cuantizacion: KL de 0,097 ± 0,027 frente a la fuente y 92,0% de concordancia top-1 en las filas evaluadas; la evaluacion cubre solo 19 filas de hasta 1024 tokens y 18.207 posiciones, y el autor advierte que el contexto largo no esta cubierto.
- Sesgos del modelo base: la model card del modelo fuente aplica a este derivado; los sesgos concretos no estan detallados en la informacion proporcionada.
- Riesgo de alucinacion: propio de un modelo de generacion de texto; el pack no anade correcciones ni fine-tuning.
- Idiomas: la lista de idiomas soportados no esta disponible en los metadatos, aunque la calibracion incluye ingles, chino y texto multilingue.
- Licencia: mistral-5-ecosystem-open-weight-license exige una licencia comercial separada para negocios de Model-as-a-Service y para organizaciones por encima de su umbral de ingresos; hay que consultar LICENSE.md antes de uso comercial.
- Confianza en el runtime: el pack solo esta disenado para servirse con REXL3, que valida cada fichero contra una revision concreta del repositorio, incluida la model card, lo que limita el uso fuera de ese entorno.
- Metodo SAGE: es un metodo de cuantizacion mixed-precision no publicado por el autor, por lo que su reproducibilidad y comportamiento fuera de la configuracion evaluada no se pueden verificar.
- Hardware: no cabe en GPU de consumo; requiere dos DGX Spark (GB10) con enlace RoCE en la configuracion oficial.
- Faltan datos publicados de benchmarks estandar, latencias, throughput y consumo de memoria por sistema.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/r0b0tlab/NemoChonk-Flash-422B-A24B-Preview-EXL3-2.72bpw-SAGE-REXL3
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Runtime REXL3: https://github.com/REXL3/REXL3
- ExLlamaV3 (formato EXL3, turboderp, MIT): https://github.com/turboderp-org/exllamav3
- Licencia: fichero LICENSE.md del repositorio
