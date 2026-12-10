# Vivek-Reddy18/mdeberta-v3-base-tweets-ood-mistral

## Resumen

mDeBERTa-v3-base-tweets-ood-mistral es un clasificador de texto afinado a partir de microsoft/mdeberta-v3-base (278 millones de parametros) por Vivekananda Reddy Tippireddy (Vivek-Reddy18). Su tarea es la deteccion binaria de texto generado por IA frente a texto humano en publicaciones cortas de redes sociales (tuits de aproximadamente 23 palabras), con un enfasis explicito en la generalizacion a generadores no vistos durante el entrenamiento.

El modelo forma parte de un estudio empirico mas amplio sobre atribucion de autoria de LLM y deteccion de texto maquina-generado, en el que se comparan arquitecturas transformer afinadas contra detectores estadisticos zero-shot sobre los benchmarks Tweets, Ghostbuster, MGTBench y Oliveira (portugues). El checkpoint se entrena con tuits humanos y generados por familias Qwen3 (4B/8B/14B) y Llama3 (1B/3B/8B), y se evalua estrictamente zero-shot sobre la familia Mistral-7B, retenida por completo del entrenamiento y la validacion.

La relevancia actual reside en el protocolo leave-one-family-out: en lugar de medir la deteccion sobre generadores conocidos, mide la capacidad de reconocer texto de un modelo que el clasificador nunca ha visto. Sobre ese conjunto de prueba alcanza un Macro F1 binario de 0,6969 y una exactitud de 0,7672, con un F1 de 0,84 en la clase IA y 0,55 en la clase humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3, variante multilingue mDeBERTa-v3-base) |
| Parametros totales | 278.125.063 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncacion habilitada en entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder DeBERTa-v3 en su variante multilingue base, con atencion desenredada (disentangled attention) y embeddings de posicion relativos, adaptado a clasificacion de secuencias mediante una cabeza de clasificacion sobre el token especial. Se parte de los pesos de microsoft/mdeberta-v3-base y se afina con etiquetas finas de autoria: humano, Qwen3 (4B/8B/14B) y Llama3 (1B/3B/8B). En evaluacion, cualquier etiqueta de LLM se mapea a la clase "ai" para obtener la decision binaria humano frente a IA.

La configuracion de entrenamiento usa el optimizador Adafactor con scale_parameter, relative_step y warmup_init activados, tamano de lote efectivo de 64 (lote de 16 con 4 pasos de acumulacion de gradiente), longitud maxima de 512 tokens, hasta 10 epocas con parada temprana de paciencia 5 seleccionando el mejor checkpoint por Macro F1 de validacion, weight decay de 0,01, precision FP32 con gradient checkpointing y semilla 42. El conjunto de entrenamiento contiene 23.116 ejemplos y el de validacion 2.562, ambos compuestos por texto humano y generaciones de Qwen3 y Llama3; el conjunto de prueba (2.590 ejemplos: 650 humanos y 1.940 de Mistral) se mantiene completamente fuera del proceso de ajuste. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Clasificacion binaria de texto: distingue texto humano de texto generado por IA en publicaciones cortas.
- Generalizacion a generadores no vistos: entrenado sin Mistral y evaluado zero-shot sobre Mistral-7B (v1/v2/v3).
- Atribucion de autoria a nivel de familia de LLM: las etiquetas finas permiten identificar la familia de origen (Qwen3 o Llama3) entre las vistas en entrenamiento.
- Clasificacion de secuencias cortas: optimizado para textos de aproximadamente 20 a 30 palabras, como tuits.
- Salida con puntuacion de confianza por clase mediante el pipeline de text-classification de transformers.
- Compatibilidad con text-embeddings-inference y endpoints compatibles segun los tags del repositorio.
- No soporta tool calling, function calling, razonamiento multi-paso, vision ni audio: es un clasificador, no un modelo generativo.
- Capacidad multilingue limitada al ingles en la practica, pese a partir de una base multilingue.

## Casos de uso

- Deteccion de contenido sintetico en redes sociales: el modelo clasifica tuits como humanos o generados por IA, lo que permite a plataformas y equipos de moderacion marcar cuentas que publican texto automatizado a gran escala.
- Investigacion sobre atribucion de autoria de LLM: sirve como linea base afinada para estudiar hasta que punto un detector entrenado en unas familias de modelos generaliza a otras no vistas, gracias a su protocolo leave-one-family-out documentado.
- Evaluacion comparativa de detectores: su Macro F1 de 0,6969 sobre Mistral no visto permite situar detectores estadisticos zero-shot y otros transformers afinados en una misma escala de referencia.
- Filtrado de datasets: puede usarse para separar texto humano de texto generado al construir corpus de entrenamiento o de evaluacion para modelos de lenguaje, con la cautela de revisar manualmente los casos de baja confianza.
- Analisis de campanas de desinformacion: en combinacion con metadatos de cuenta y patrones de publicacion, ayuda a identificar granjas de contenido que emplean LLM para generar mensajes masivos en ingles.
- Educacion y concienciacion: permite construir demos que muestran al publico las limitaciones y la fiabilidad real de los detectores de texto IA en textos cortos, con cifras concretas de F1 por clase.
- Monitorizacion de integridad en foros y comentarios: como senal auxiliar (nunca como evidencia unica) para priorizar revision humana de publicaciones sospechosas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index, sobre el conjunto de prueba Tweets Cross-Family OOD con Mistral no visto (n = 2.590: 650 humanos y 1.940 Mistral), con mapeo binario humano frente a IA:

| Metrica | Valor |
|---|---|
| Macro F1 (binario) | 0,6969 |
| Accuracy (binaria) | 0,7672 |
| Weighted F1 | 0,7696 |
| Weighted Precision | 0,7725 |
| Weighted Recall | 0,7672 |
| F1 clase IA | 0,84 |
| F1 clase humana | 0,55 |

Segun la model card, el checkpoint ocupa el segundo puesto entre las seis arquitecturas afinadas evaluadas en deteccion de Mistral-7B no visto, por delante de ELECTRA-large (0,684), RoBERTa-OpenAI (0,678), GPT-2 Medium (0,676) y mBERT (0,639) en Macro F1 binario. Estos resultados no estan verificados de forma independiente (verified: false).

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,1 GB solo para pesos (278 millones de parametros x 4 bytes), mas activaciones y overhead del runtime; en la practica cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- En FP16 o BF16 los pesos ocupan unos 0,56 GB; en cuantizacion de 8 bits, unos 0,28 GB, aunque el autor no documenta checkpoints cuantizados.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para lotes grandes en produccion, A100 o H100 aportan mayor throughput pero no son necesarias.
- Cabe en CPU para inferencia de baja concurrencia, con latencias mayores.
- Opciones de despliegue: pipeline de transformers, Text Embeddings Inference (segun los tags del repositorio), endpoints compatibles y servidores de inferencia estandar de Hugging Face; no se documentan integraciones especificas con vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada; con 512 tokens maximos y 278 millones de parametros se espera una latencia de decenas de milisegundos por muestra en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

Comparativa con las arquitecturas afinadas del mismo estudio sobre el mismo conjunto de prueba (Mistral no visto), segun los datos de la model card:

| Modelo | Parametros | Contexto | Macro F1 binario (Mistral OOD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mdeberta-v3-base-tweets-ood-mistral | 278 M | 512 tokens | 0,6969 | MIT | Hugging Face (Vivek-Reddy18) |
| ELECTRA-large (variante del estudio) | no disponible | no disponible | 0,684 | no disponible | no disponible |
| RoBERTa-OpenAI (variante del estudio) | no disponible | no disponible | 0,678 | no disponible | no disponible |
| GPT-2 Medium (variante del estudio) | no disponible | no disponible | 0,676 | no disponible | no disponible |
| mBERT (variante del estudio) | no disponible | no disponible | 0,639 | no disponible | no disponible |

Los datos de parametros, contexto y licencia de las alternativas no se detallan en la informacion proporcionada; solo se dispone de sus resultados de Macro F1 en el mismo benchmark.

## Limitaciones y advertencias

- Senal estilistica limitada en textos cortos: los tuits de 20 a 30 palabras ofrecen poco contexto, y el propio autor indica que la exactitud mejora de forma significativa en pasajes mas largos.
- Desequilibrio de clases en el rendimiento: el F1 de la clase humana (0,55) es muy inferior al de la clase IA (0,84), lo que implica una tasa relevante de falsos positivos sobre texto humano.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de clasificaciones erroneas con alta confianza; el modelo no esta calibrado para uso como evidencia.
- Generalizacion limitada: aunque se evalua sobre Mistral no visto, solo se ha validado frente a familias Qwen3, Llama3 y Mistral; el comportamiento frente a otros generadores (GPT, Claude, Gemini, modelos open source posteriores) es desconocido.
- Idioma: solo ingles; no se ha validado su comportamiento en castellano ni en otros idiomas pese a la base multilingue.
- Uso previsto exclusivamente de investigacion, benchmarking y educacion; el autor advierte explicitamente de que nunca debe usarse como evidencia unica en decisiones de integridad academica, moderacion o disciplinarias.
- Licencia MIT: permite uso comercial, pero sin garantias del autor y sin validacion independiente de los resultados declarados (verified: false).
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso comunitario ni de replicacion de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vivek-Reddy18/mdeberta-v3-base-tweets-ood-mistral
- Perfil del autor (suite de 8 checkpoints de atribucion y OOD): https://huggingface.co/Vivek-Reddy18
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
