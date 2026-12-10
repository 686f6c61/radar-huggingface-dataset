# Vivek-Reddy18/mdeberta-v3-base-tweets-ood-llama

## Resumen

mdeberta-v3-base-tweets-ood-llama es un clasificador de texto afinado a partir de microsoft/mdeberta-v3-base (278 millones de parametros) por Vivekananda Reddy Tippireddy (Vivek-Reddy18). Su tarea es la deteccion binaria de texto generado por IA en tweets cortos (unas 23 palabras por publicacion), con un enfoque explicito en la generalizacion fuera de dominio: el modelo se entrena con textos humanos y generaciones de las familias Qwen3 y Mistral-7B, y se evalua en zero-shot sobre generaciones de la familia Llama3, que nunca vio durante el entrenamiento.

El problema que aborda es la deteccion de autoría de LLM (LLM authorship attribution) cuando el generador es desconocido, un escenario realista en moderacion de contenido y verificacion academica donde los modelos generativos evolucionan mas rapido que los detectores. La innovacion metodologica es el protocolo leave-one-family-out: se reserva una familia completa de modelos para el test, de modo que la metrica refleja generalizacion a generadores no vistos y no simple memorizacion de estilos.

Es relevante ahora porque los detectores entrenados contra un unico generador se degradan rapidamente y porque los textos cortos de redes sociales son un caso especialmente dificil (poca senal estilistica). El modelo declara un Macro F1 binario de 0.5466 y una exactitud de 0.5621 sobre el conjunto OOD de Llama3, resultados modestos pero por encima de varias alternativas en el mismo estudio. Forma parte de una cartera de ocho checkpoints de atribucion y deteccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v2/mDeBERTa-v3-base, con disentangled attention) |
| Parametros totales | 278.125.063 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens (truncado en entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible (pesos safetensors en FP32; cuantizacion no documentada por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer DeBERTa-v2 en su variante multilingue mDeBERTa-v3-base, con 278 millones de parametros, reutilizado como cabecera de clasificacion de secuencias. Se afino sobre etiquetas finas de autor (human, Qwen3 en variantes 4B/8B/14B y Mistral-7B en v1/v2/v3) y en evaluacion las predicciones se colapsan a binario humano vs IA mapeando cualquier etiqueta de LLM a "ai".

El protocolo experimental es leave-one-family-out: el entrenamiento y la validacion usan 23.706 y 2.619 ejemplos respectivamente (humanos mas Qwen3 y Mistral-7B), mientras que el test reserva 2.478 tweets (650 humanos y 1.828 de Llama3 1B/3B/8B), una familia completamente ausente del entrenamiento. La configuracion de afinado usa el optimizador Adafactor con scale_parameter, relative_step y warmup_init activados, tamano de lote efectivo 64 (16 por lote con 4 pasos de acumulacion), longitud maxima de 512 tokens con truncado, hasta 10 epocas con parada temprana de paciencia 5 seleccionando el mejor checkpoint por Macro F1 de validacion, weight decay 0.01, precision FP32 con gradient checkpointing y semilla 42. No se documenta uso de RLHF ni DPO, al tratarse de un clasificador supervisado.

## Capacidades

- Clasificacion binaria de texto: distingue texto humano de texto generado por IA en publicaciones cortas de redes sociales.
- Generalizacion fuera de dominio: disenado y evaluado para detectar generadores no vistos (familia Llama3) tras entrenar solo con Qwen3 y Mistral.
- Atribucion fina de autor: el checkpoint conserva etiquetas finas de autor (human, Qwen3 4B/8B/14B, Mistral-7B v1/v2/v3) que pueden consultarse como etiqueta mas cercana.
- Salida de confianza por prediccion mediante la puntuacion softmax del pipeline de clasificacion.
- Integracion directa con transformers (pipeline text-classification) y compatibilidad con text-embeddings-inference y endpoints.
- Capacidad multilingue limitada al ingles; no se declaran capacidades de generacion, tool calling, agentes, vision ni audio, ya que es un modelo exclusivamente de clasificacion.

## Casos de uso

- Moderacion de contenido en plataformas sociales: filtrar tweets sospechosos de ser generados por IA antes de revision humana, usando la etiqueta fina como pista del generador probable y la confianza para priorizar la cola de revision.
- Verificacion academica preliminar: senalar entregas cortas potencialmente generadas por IA como primer filtro, siempre acompanado de revision humana y nunca como evidencia unica.
- Investigacion en deteccion de texto maquino: servir como linea base afinada frente a detectores estadisticos zero-shot en estudios de atribucion de autoria de LLM.
- Monitorizacion de bots y cuentas automatizadas: clasificar en lote el timeline de una cuenta para estimar la proporcion de contenido generado por IA y detectar patrones de amplificacion.
- Analisis de campanas de desinformacion: medir la mezcla humano/IA en conjuntos de tweets recogidos durante un evento y correlacionar con la propagacion.
- Evaluacion comparativa de detectores: usar el checkpoint como uno de los seis clasificadores afinados del estudio para reproducir la comparativa OOD entre arquitecturas (mBERT, RoBERTa-OpenAI, ELECTRA-large, GPT-2 Medium).
- Filtrado de datos para entrenamiento: descartar muestras de tweets probablemente generadas por IA al construir corpus de texto humano para otros modelos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, verified: false) sobre el benchmark custom "Tweets Cross-Family OOD (Unseen Llama3)", con n = 2.478 (650 humanos + 1.828 Llama3):

| Metrica | Valor |
|---|---|
| Macro F1 binario | 0.5466 |
| Exactitud | 0.5621 |
| F1 ponderado | 0.5865 |
| Precision ponderada | 0.7054 |
| Recall ponderado | 0.5621 |
| F1 clase IA / clase humano | 0.63 / 0.46 |

Comparativa interna del estudio (misma tarea OOD Llama3, Macro F1 binario):

| Modelo | Macro F1 |
|---|---|
| mdeberta-v3-base-tweets-ood-llama | 0.5466 |
| mBERT | 0.506 |
| RoBERTa-OpenAI | 0.450 |
| ELECTRA-large | 0.429 |
| GPT-2 Medium | 0.420 |

El autor indica que este checkpoint ocupa el puesto 2 de 6 arquitecturas afinadas en la familia no vista mas dificil (Llama3).

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,1 GB solo para pesos (278M x 4 bytes), mas activaciones y overhead; en la practica cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- En FP16/BF16: alrededor de 0,6 GB de pesos; cuantizacion a 8 bits o 4 bits reduciria aun mas el consumo, aunque el autor no documenta variantes cuantizadas.
- GPU recomendadas: cualquier GPU moderna sirve; RTX 3060/4060 o superiores para throughput alto, A100/H100 solo necesarias para lotes muy grandes o despliegues de alta concurrencia.
- Cabe en CPU para inferencia de baja latencia en lotes pequenos, dado el reducido tamano del modelo.
- Opciones de despliegue: transformers (pipeline), text-embeddings-inference (tag endpoints_compatible), servidores de inferencia compatibles con Hugging Face Endpoints; vLLM no es aplicable de forma nativa a clasificadores encoder, aunque puede servirse via TGI o un wrapper HTTP.
- Latencia y throughput: no disponibles en la informacion proporcionada; con 512 tokens maximos y 278M de parametros se espera un throughput alto en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Macro F1 OOD (Llama3) | Licencia |
|---|---|---|---|---|---|
| mdeberta-v3-base-tweets-ood-llama | 278M | 512 | Deteccion binaria IA en tweets | 0.5466 | MIT |
| mBERT (segun estudio) | ~178M | 512 | Deteccion binaria IA en tweets | 0.506 | Apache 2.0 |
| RoBERTa-OpenAI (segun estudio) | ~125M | 512 | Deteccion binaria IA en tweets | 0.450 | MIT |
| ELECTRA-large (segun estudio) | ~335M | 512 | Deteccion binaria IA en tweets | 0.429 | Apache 2.0 |

Los datos de parametros y licencias de los competidores corresponden a sus modelos base publicos; los valores de Macro F1 son los reportados por el autor del checkpoint en su estudio. No se dispone de comparacion con detectores comerciales ni con modelos de la misma cartera en esta ficha.

## Limitaciones y advertencias

- Rendimiento modesto: Macro F1 de 0.5466 y exactitud de 0.5621 estan solo ligeramente por encima del azar en un problema binario, con F1 de la clase humano de 0.46, lo que indica falsos positivos frecuentes sobre texto humano.
- Sesgo de dominio: entrenado exclusivamente con tweets en ingles de unas 20-30 palabras; el autor advierte que los textos cortos contienen poca senal estilistica y que la deteccion mejora en pasajes mas largos, por lo que el uso fuera de redes sociales no esta validado.
- Solo ingles: no se declara soporte multilingue, pese a partir de un modelo multilingue.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificacion erronea con alta confianza; la salida softmax no debe interpretarse como probabilidad calibrada.
- Restricciones eticas: el autor prohibe explicitamente usar detectores automaticos como evidencia unica en integridad academica, moderacion o decisiones disciplinarias.
- Licencia MIT permite uso comercial, pero el modelo base mDeBERTa-v3-base tiene su propia licencia (MIT) que conviene revisar; el checkpoint no incluye garantias de robustez en produccion.
- Sin verificacion independiente: las metricas del model-index estan marcadas como no verificadas y el repositorio tiene cero descargas y cero likes, por lo que no hay validacion de la comunidad.
- No documenta cuantizaciones ni latencias, lo que limita la planificacion de despliegues a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vivek-Reddy18/mdeberta-v3-base-tweets-ood-llama
- Perfil del autor: https://huggingface.co/Vivek-Reddy18
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
- Paper de DeBERTa-v3 (base arquitectonica): https://arxiv.org/abs/2111.09543
- Paper de DeBERTa (disentangled attention): https://arxiv.org/abs/2006.03654
