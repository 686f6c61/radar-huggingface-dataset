# shebxyd/Kaze-4.7B-A530M-MIT-Repaired

## Resumen

Kaze-4.7B-A530M-MIT-Repaired es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por el usuario shebxyd, publicado en Hugging Face bajo licencia MIT. Se trata de un fine-tune del modelo base shebxyd/Kaze-4.7B-A530M-MIT que emplea la arquitectura Qwen2MoeForCausalLM, con un total de 4.725.196.288 parámetros y aproximadamente 530 millones activos por token gracias a un esquema de 31 expertos con enrutamiento top-2 mas un experto compartido distribuido en 23 capas.

El modelo esta orientado a entornos de borde (edge) y despliegue eficiente: al activar solo una fraccion de los parametros por token, ofrece un equilibrio entre capacidad y coste computacional. El entrenamiento se ha realizado en dos fases: una ronda inicial de destilacion de secuencias (SeqKD) y ajuste supervisado (SFT) a partir de Qwen/Qwen2.5-14B-Instruct sobre 16.857 ejemplos en espanol, ingles, codigo, matematicas y STEM; seguida de un preentrenamiento continuado (CPT) con 72,1 millones de tokens y una fase final de pulido SFT.

Su relevancia actual radica en ser un ejemplo de modelo MoE esparso de codigo abierto con licencia permisiva, disenado para tareas bilingues (espanol e ingles) y con repositorios de cuantizacion publicados (GGUF y LiteRT-LM) que facilitan su ejecucion en hardware limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2MoeForCausalLM (MoE esparso, 23 capas, 31 expertos top-2 mas experto compartido) |
| Parametros totales | 4.725.196.288 |
| Parametros activos | ~530M |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (20 cuantizaciones publicadas), LiteRT-LM (model.litertlm); calibracion imatrix incluida |
| Idiomas soportados | Espanol (es), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (principal y repo GGUF/LiteRT-LM derivados) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen2MoeForCausalLM, un transformer con capas de mezcla de expertos en las que cada token es enrutado a 2 de los 31 expertos disponibles mas un experto compartido siempre activo. Con 23 capas y 4.725 millones de parametros totales, activa aproximadamente 530 millones por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. El entrenamiento se realizo en precision completa BF16 con todos los parametros actualizados.

El proceso consta de tres fases: (1) una ronda de destilacion SeqKD y SFT usando Qwen/Qwen2.5-14B-Instruct via vLLM con temperatura 0,2 sobre 16.857 ejemplos limpios en espanol, ingles, codigo, matematicas y STEM; (2) una fase de preentrenamiento continuado (CPT) empaquetado con 72,1 millones de tokens (2.200 pasos, seq_len=1024) sobre fineweb-edu (30M), Wikipedia ES (25M), Evol-Instruct-Code-80k-v1 (15M) y MetaMathQA (15M); y (3) una fase de pulido SFT durante 2 epocas con lr=3.5e-5 y router_aux=0.001, con el mejor checkpoint en el paso 1.000. El autor reporta integridad del enrutador MoE: 0 tensores a cero, 69/69 sesgos QKV activos y 23/23 puertas de experto compartido activas.

## Capacidades

- Generacion de texto en espanol e ingles.
- Razonamiento, matematicas y codigo (entrenado sobre MetaMathQA y Evol-Instruct-Code-80k-v1).
- Contenido STEM (fineweb-edu y datos de la fase SFT).
- Destilacion de conocimiento desde un modelo instructor mas grande (Qwen2.5-14B-Instruct).
- Inferencia eficiente en entornos de borde gracias al esquema MoE esparso.
- No se documenta soporte de tool calling, function calling, agentes ni capacidades multimodales (vision o audio) en la informacion disponible.

## Casos de uso

- Asistente bilingue en espanol e ingles sobre hardware de borde: el modelo esta optimizado para edge con ~530M parametros activos por token, lo que permite ejecutar chat y generacion en GPUs de consumo o dispositivos con memoria limitada usando las cuantizaciones GGUF o LiteRT-LM publicadas.
- Generacion de codigo en entornos locales: el entrenamiento incluye Evol-Instruct-Code-80k-v1 y ejemplos de codigo en la fase SFT, por lo que puede asistir en autocompletado y explicacion de codigo en flujos de desarrollo sin conexion.
- Tutoria de matematicas: al haberse entrenado sobre MetaMathQA, resulta adecuado para resolver y explicar problemas matematicos de nivel educativo en espanol e ingles.
- Procesamiento de textos educativos y wiki: el CPT sobre fineweb-edu y Wikipedia ES le permite resumir, reformular y responder preguntas sobre contenido academico y enciclopedico.
- Prototipado de aplicaciones de investigacion: la licencia MIT y los pesos abiertos en safetensors facilitan su uso como base para experimentacion academica y fine-tunes derivados.
- Despliegue en dispositivos sin GPU dedicada mediante LiteRT-LM: el repositorio LiteRT-LM (model.litertlm) permite integrar el modelo en pipelines de inferencia en dispositivos Android o entornos de bajo consumo.
- Evaluacion y comparacion de arquitecturas MoE: sus metricas de perdida y entropia documentadas por fases lo convierten en una referencia practica para estudiar el efecto del CPT y el SeqKD en modelos MoE pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si documenta metricas de perdida y perplejidad internas durante el entrenamiento:

| Version | val_distilled Loss (PPL) | Entropia val_distilled | val_final Loss (PPL) | Entropia val_final |
|---|---:|---:|---:|---:|
| Base (kaze_retrained_bf16) | 2.2247 (9.25) | 2.7235 nats | 2.9294 (18.72) | 3.2264 nats |
| Ronda 1 (kaze_lowloss_bf16) | 1.6447 (5.18) | 1.9528 nats | 2.9903 (19.89) | 2.8648 nats |
| CPT step 2,200 | 1.7302 (5.64) | 2.1346 nats | 2.5256 (12.50) | 2.6727 nats |
| Fase 2 (kaze_stage2_bf16) | 1.4813 (4.40) | 1.8324 nats | 2.5584 (12.91) | 2.5836 nats |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra oficial. Como referencia, con 4.725M parametros totales, en BF16 los pesos ocupan aproximadamente 9,5 GB; en cuantizaciones GGUF de 4 bits (Q4) el requisito ronda los 2,5-3 GB teoricos, aunque el autor no publica cifras de VRAM concretas.
- GPU recomendadas: no disponibles en la informacion publicada. El modelo esta etiquetado como "edge", por lo que esta pensado para GPUs modestas y aceleradores de bajo consumo.
- GPU de consumo: no se confirma que quepa en GPUs concretas (RTX 4090, etc.) en la documentacion; el tamano del repo completo (28,4 GB) incluye multiples formatos, no solo pesos BF16.
- Opciones de despliegue: llama.cpp y Ollama a traves del repositorio GGUF (20 cuantizaciones e imatrix), LiteRT-LM para dispositivos de bajo consumo. No se documentan recetas para vLLM, TGI ni otros servidores en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada, por lo que la comparativa se limita a parametros y licencia.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kaze-4.7B-A530M-MIT-Repaired | 4,7B | ~530M | No disponible | MIT | Hugging Face (safetensors, GGUF, LiteRT-LM) |
| Modelo base shebxyd/Kaze-4.7B-A530M-MIT | ~4,7B | ~530M | No disponible | No disponible | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sin benchmarks estandar publicados: no hay datos verificables de MMLU, HumanEval o GSM8K que permitan medir rendimiento real frente a otros modelos.
- Sesgos conocidos: no documentados por el autor; el entrenamiento sobre fineweb-edu, Wikipedia y datasets sinteticos puede heredar sesgos de esas fuentes.
- Riesgo de alucinacion: no evaluado en la informacion disponible; modelos de este tamano suelen presentar alucinaciones en tareas factuales sin contexto adicional.
- Limitaciones de contexto: la longitud de contexto no aparece documentada (el entrenamiento usos seq_len=1024 durante el CPT).
- Idiomas: solo se declara soporte de espanol e ingles, sin evidencia de cobertura multilingue.
- Licencia MIT permisiva, por lo que no hay restricciones documentadas para uso comercial; no obstante, el modelo es un fine-tune que depende de datos y del instructor Qwen2.5-14B-Instruct, cuyas condiciones conviene revisar.
- Repositorio con solo 30 descargas y de creacion muy reciente (diciembre de 2026): ecosistema de soporte y validacion comunitaria practicamente nulo.
- Advertencia de integridad: el autor afirma que la arquitectura MoE esta intacta (0 tensores a cero, sesgos QKV y puertas de experto compartido activos), pero no hay verificacion independiente publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shebxyd/Kaze-4.7B-A530M-MIT-Repaired
- Modelo base: https://huggingface.co/shebxyd/Kaze-4.7B-A530M-MIT
- Repositorio GGUF (20 cuantizaciones + imatrix): https://huggingface.co/shebxyd/Kaze-4.7B-A530M-MIT-Repaired-GGUF
- Repositorio LiteRT-LM: https://huggingface.co/shebxyd/Kaze-4.7B-A530M-MIT-Repaired-LiteRT-LM
