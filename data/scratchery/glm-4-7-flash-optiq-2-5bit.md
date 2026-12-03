# scratchery/GLM-4.7-Flash-OptiQ-2.5bit

## Resumen

GLM-4.7-Flash-OptiQ-2.5bit es una cuantizacion de precision mixta del modelo zai-org/GLM-4.7-Flash, publicada por el usuario scratchery. No se trata de un modelo entrenado desde cero, sino de una conversion del checkpoint base en bf16 a un formato MLX con asignacion de bits por modulo guiada por calibracion, con un promedio de 3,10 bits por peso. El resultado ocupa 11,4 GB (11,6 GB de cuerpo mas 362 MB de cabeza MTP) frente a los aproximadamente 62 GB del original, lo que lo hace viable en equipos Apple Silicon de gama alta.

La relevancia de esta ficha esta en el compromiso calidad/tamano: segun las mediciones del autor, la cuantizacion OptiQ a ~3,10 bpw obtiene un 76,0% en GSM8K-50, frente al 78,0% de la variante OptiQ de 3 bits y muy por encima del 46,0% de una cuantizacion uniforme de 3 bits. Esto sugiere que la asignacion no uniforme de bits (2, 3, 4 y 8 por modulo, con router y normas en bf16) preserva capacidades de razonamiento que una cuantizacion uniforme agresiva destruye.

El modelo conserva la cabeza MTP (multi-token prediction) en un fichero sidecar, lo que permite decodificacion especulativa. La licencia declarada es MIT y el formato es exclusivamente MLX, por lo que su uso esta restringido al ecosistema de Apple (mlx-lm) y no es directamente desplegable en vLLM, llama.cpp ni TGI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (glm4_moe_lite) con cabeza MTP; pesos cuantizados en formato MLX affine |
| Parametros totales | 29.943.393.920 (~29,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta OptiQ a 2, 3, 4 y 8 bits por modulo, group size 64; promedio 3,10 bpw; router y normas en bf16; cabeza MTP con hojas a 8 bits y `eh_proj` a 4 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX affine (cuerpo + `mtp.safetensors` sidecar) |

## Arquitectura y entrenamiento

El checkpoint base es GLM-4.7-Flash, un transformer de tipo mezcla de expertos (MoE) con 47 capas en el cuerpo y una capa adicional de prediccion multi-token (`num_nextn_predict_layers: 1`, correspondiente a `model.layers.47`). Esta cuantizacion no aporta entrenamiento nuevo: se genera con `optiq convert` a partir del modelo bf16, con busqueda de rango bajo por defecto y asignacion de bits por modulo guiada por calibracion sobre el conjunto de candidatos {2, 3, 4, 8} con group size 64.

La innovacion tecnica principal es el reparto no uniforme de precision: `embed_q` y `unembed_out` quedan en 8 bits uniformes, `q_a_proj` en 8 bits con una capa atipica a 2 bits, `o_proj` mezcla 8 y 4 bits, y los bancos de expertos enrutados son mayoritariamente de 2 bits con dispersiones a 3, 4 y 8; los expertos compartidos y los embeddings se mantienen a 8 bits. El router MoE permanece en bf16 para no degradar la seleccion de expertos. La cabeza MTP se preserva en un sidecar separado, omitiendo su `embed_tokens` y `shared_head.head` por ser identicos byte a byte a los del cuerpo, y heredando las anchuras asignadas a la capa 46 del cuerpo. El mapa de bits por modulo esta documentado en el bloque `quantization` de `config.json` y los metadatos del asignador en `optiq/`. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens ni el proceso de alineacion (RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento multi-paso: el autor verifico con un prompt greedy de temperatura 0 ("escribe la secuencia de Fibonacci") que el checkpoint produce texto de razonamiento limpio y coherente, con un pico de memoria de 11,7 GB.
- Razonamiento matematico: obtiene 76,0% en GSM8K-50 (50 muestras, 3-shot, plantilla de chat, greedy, ajustes de bajo razonamiento), lo que indica conservacion parcial de capacidad aritmetica pese a la cuantizacion agresiva.
- Prediccion multi-token (MTP): la cabeza se conserva en el sidecar `mtp.safetensors`, habilitando decodificacion especulativa con el modelo como verificador.
- Mezcla de expertos: enrutamiento en bf16 con bancos de expertos en baja precision, lo que mantiene la diversidad de expertos a costa de precision en los pesos internos.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas no figura en la model card.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon de gama alta: con 11,4 GB de pesos y un pico medido de 11,7 GB, el modelo cabe en un Mac con 16 GB de memoria unificada o mas, permitiendo ejecutar un MoE de ~30 mil millones de parametros en un portatil sin GPU dedicada.
- Razonamiento matematico asistido en local: el 76,0% en GSM8K-50 lo hace util para resolver problemas aritmeticos de varios pasos en entornos sin conexion, donde no se puede enviar datos a una API externa.
- Prototipado de agentes con decodificacion especulativa: la cabeza MTP preservada permite implementar decodificacion especulativa en mlx-lm para acelerar la generacion en flujos de razonamiento largo, a costa de memoria adicional para el sidecar.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye el mapa de bits por modulo y los metadatos del asignador, lo que lo convierte en un banco de pruebas reproducible para estudiar el impacto de la precision mixta frente a la uniforme (46,0% frente a 76,0% en GSM8K-50).
- Generacion de texto offline en dispositivos con restricciones de privacidad: al ser un modelo local con licencia MIT, se puede integrar en aplicaciones de escritorio macOS que procesan texto sensible sin salir del equipo.
- Investigacion sobre degradacion por cuantizacion extrema: la comparacion con la variante de 2 bits no publicada (4,0% en GSM8K-50) y con la de 3 bits OptiQ (78,0%) ofrece un punto de referencia para estudiar el umbral en el que la cuantizacion colapsa el razonamiento.

## Benchmarks y rendimiento

Los unicos datos disponibles son los del smoketest GSM8K-50 del autor, ejecutado de forma identica en todos los checkpoints sobre un mismo equipo M5 Max (50 muestras, 3-shot, plantilla de chat, greedy, ajustes de bajo razonamiento):

| Checkpoint | bpw aprox. | Tamano | GSM8K-50 |
|---|---|---|---|
| zai-org/GLM-4.7-Flash (bf16 base) | 16 | ~62 GB | no ejecutado (no cabe) |
| mlx-community/GLM-4.7-Flash-4bit | ~4,5 | ~16 GB | 68,0% |
| scratchery/GLM-4.7-Flash-3bit (3 bits uniforme, eliminado) | ~3,4 | 12,4 GB | 46,0% |
| scratchery/GLM-4.7-Flash-OptiQ-3bit | 3,99 | 14,2 GB | 78,0% |
| **este repositorio** | **3,10** | **11,4 GB** | **76,0%** |
| scratchery GLM-4.7-Flash-OptiQ-2bit (no publicado) | ~2,5 | 9,0 GB | 4,0% |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 11,4 GB de pesos; el autor reporta un pico de 11,7 GB durante la generacion. Se recomienda al menos 16 GB de memoria unificada para dejar margen al contexto y a la cache KV.
- GPU recomendadas: el formato es MLX affine, por lo que el hardware objetivo son los chips Apple Silicon (serie M). El autor midio sobre un M5 Max. No hay soporte nativo para A100, H100 ni RTX 4090 sin reconversion del checkpoint.
- Cabe en GPU de consumo: si, en equipos Apple con 16 GB o mas de memoria unificada. No es directamente utilizable en GPUs NVIDIA de consumo por el formato de pesos.
- Opciones de despliegue: mlx-lm (libreria declarada en el repo) y el ecosistema mlx-optiq. No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el autor solo reporta el pico de memoria, no tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | bpw | Tamano | GSM8K-50 | Licencia | Formato |
|---|---|---|---|---|---|---|
| Este repositorio (OptiQ 2.5-bit) | ~29,9 mil M | 3,10 | 11,4 GB | 76,0% | MIT | MLX |
| scratchery/GLM-4.7-Flash-OptiQ-3bit | ~29,9 mil M | 3,99 | 14,2 GB | 78,0% | MIT | MLX |
| mlx-community/GLM-4.7-Flash-4bit | ~29,9 mil M | ~4,5 | ~16 GB | 68,0% | no disponible | MLX |
| scratchery/GLM-4.7-Flash-3bit (eliminado) | ~29,9 mil M | ~3,4 | 12,4 GB | 46,0% | no disponible | MLX |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de benchmarks de modelos de otros autores en la informacion proporcionada. Destaca que la variante OptiQ de 2,5 bits supera en GSM8K-50 a la cuantizacion uniforme de 4 bits (76,0% frente a 68,0%) con un 29% menos de tamano, y queda a 2 puntos de la OptiQ de 3 bits con un 20% menos de peso.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta evaluaciones de sesgo del modelo base ni de la cuantizacion.
- Riesgo de alucinacion: no evaluado en la informacion disponible; la cuantizacion agresiva de los bancos de expertos a 2 bits puede degradar la fidelidad factual de forma no medida.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no figuran en la model card; no se puede asumir el contexto nativo del modelo base sin verificarlo.
- Licencia: MIT, lo que permite uso comercial, pero conviene verificar la licencia del modelo base zai-org/GLM-4.7-Flash, ya que la cuantizacion hereda sus obligaciones.
- Restriccion de formato: los pesos son MLX affine, no compatibles con vLLM, llama.cpp, Ollama ni TGI; el despliegue en produccion queda limitado a infraestructura Apple.
- Calidad medida sobre muestra pequena: el 76,0% de GSM8K-50 se calcula sobre 50 muestras, con un margen de error amplio; no debe tratarse como una estimacion fiable del rendimiento en produccion.
- Umbral de colapso cercano: la variante de 2 bits no publicada cae al 4,0% en GSM8K-50, lo que indica que el margen de cuantizacion adicional por debajo de ~3 bpw es muy estrecho.
- Cabeza MTP incompleta por diseno: el sidecar omite `embed_tokens` y `shared_head.head` y los toma del cuerpo; cualquier herramienta que espere una cabeza autocontenida fallara.
- Repositorio con pocas descargas (182) y ningun "like": no hay validacion independiente de la calidad reportada por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/scratchery/GLM-4.7-Flash-OptiQ-2.5bit
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Variante OptiQ de 3 bits: https://huggingface.co/scratchery/GLM-4.7-Flash-OptiQ-3bit
- Cuantizacion de referencia de la comunidad: https://huggingface.co/mlx-community/GLM-4.7-Flash-4bit
