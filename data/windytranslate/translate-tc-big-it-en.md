# WindyTranslate/translate-tc-big-it-en

## Resumen

`translate-tc-big-it-en` es un modelo de traduccion automatica neuronal (NMT) italiano-ingles publicado por WindyTranslate (Windstorm Labs) dentro de su catalogo abierto de modelos. Se trata de un fine-tune del modelo de referencia `Helsinki-NLP/opus-mt-tc-big-it-en`, a su vez basado en la arquitectura Marian de Helsinki-NLP, orientada a traduccion neuronal secuencia a secuencia. El modelo resuelve una unica direccion de traduccion: de italiano (`it`) a ingles (`en`).

El repositorio contiene unos 232 millones de parametros en formato safetensors, con un tamano total de 1,9 GB. La modificacion respecto al modelo original es un fine-tune completo sobre datos del corpus paralelo OPUS-100, en el que se han modificado 36 de las 254 matrices de pesos con una delta absoluta maxima de 5,988e-05, es decir, un ajuste muy conservador sobre los pesos originales.

El modelo es relevante como ejemplo de reempaquetado y ajuste ligero de modelos Marian de traduccion, con verificacion tensor a tensor frente al original y una evaluacion de cribado propia. El 25 de diciembre de 2026 se reparo la tabla de palabras compartida, que estaba danada y producia salidas inservibles; cualquier copia anterior debe descargarse de nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | 232.139.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio solo incluye safetensors; existen otras builds de este par con CTranslate2 INT8 pero no se incluyen aqui) |
| Idiomas soportados | Italiano (origen) e ingles (destino), traduccion unidireccional |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (carga via transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian de Helsinki-NLP: un transformer encoder-decoder de traduccion neuronal, con tokenizador SentencePiece (no confirmado en la informacion, pero habitual en la familia opus-mt). Deriva directamente de `Helsinki-NLP/opus-mt-tc-big-it-en` y conserva su estructura de pesos, modificando unicamente 36 de las 254 matrices del modelo original.

El entrenamiento realizado por Windstorm Labs consiste en un `deep-finetune` (fine-tune completo) sobre datos del corpus paralelo OPUS-100, con una delta absoluta maxima de pesos de 5,988e-05 respecto al original. La modificacion fue verificada tensor a tensor contra el modelo de origen el 25 de diciembre de 2026, coincidiendo con la reparacion de la tabla de palabras compartida. No se reporta uso de RLHF ni DPO; el entrenamiento parece limitarse a aprendizaje supervisado sobre corpus paralelos. No se han publicado detalles sobre numero de tokens de entrenamiento ni composicion del dataset.

## Capacidades

- Traduccion automatica unidireccional de italiano a ingles, en modo texto a texto.
- Generacion mediante pipeline `translation` de transformers, con carga directa via `AutoModelForSeq2SeqLM`.
- Compatible con endpoints de inferencia (`endpoints_compatible` en metadatos del Hub).
- Soporte de procesamiento por lotes (batch) con padding via tokenizador.
- No incluye tool calling, agentes, vision, audio ni modo de razonamiento.
- No se declaran capacidades multilingues adicionales fuera del par italiano-ingles.

## Casos de uso

- Traduccion de documentacion tecnica italiana a ingles: el modelo puede procesar lotes de parrafos mediante el tokenizador y traducirlos al ingles para documentacion de proyectos open source o manuales tecnicos.
- Localizacion de contenido web: integracion en un pipeline de preprocesado que detecte texto italiano y lo translate automaticamente en tiempo de publicacion, usando la carga directa via safetensors.
- Traduccion de titulares y resumenes: uso en flujos de agregacion de noticias donde el contenido italiano se necesita en ingles para analisis o indexacion.
- Procesamiento de resenas y comentarios de usuarios italianos: traduccion de feedback hacia ingles para analitica de sentimiento o clasificacion posterior.
- Subtitulacion y transcripcion: traduccion del texto transcrito de audio italiano a ingles en pipelines de accesibilidad.
- Datos de entrenamiento multilingues: generacion de pares it-en a partir de corpus italianos para ampliar datasets de entrenamiento de otros modelos.
- Evaluacion comparativa de MT: uso como referencia en estudios de fine-tuning ligero sobre modelos Marian, ya que se documenta la delta de pesos y la verificacion frente al original.

## Benchmarks y rendimiento

La model card reporta una evaluacion de cribado (screening score) medida el 25 de diciembre de 2026 sobre FLORES-200 dev:

| Benchmark | chrF++ | BLEU |
|---|---:|---:|
| FLORES-200 dev, 48 frases (it → en) | 60,01 | 31,33 |

La banda asignada es "Excellent" (chrF++ ≥ 60). El propio autor advierte que es una puntuacion de cribado sobre 48 frases, no un resultado de publicacion, y que la verificacion de pesos solo acredita la procedencia. No se publican comparativas frente a otros modelos.

## Requisitos de hardware

- VRAM estimada en FP32: aproximadamente 0,9 GB solo para pesos, mas overhead de activaciones; en FP16/BF16 el modelo se situa en torno a 0,5 GB de pesos.
- GPU recomendadas: cualquier GPU consumer con ≥2 GB de VRAM (GTX 1650, RTX 3050 o superiores) es suficiente en FP16; en FP32 bastan ~2 GB. Para lotes grandes y mayor throughput, A100/H100 o RTX 4090 son opciones sobredimensionadas pero validas.
- Cabe en GPU consumer: si, incluso en GPUs de gama de entrada y en CPU con llama.cpp/CTranslate2 (aunque estas builds no estan incluidas en el repo).
- Opciones de despliegue: transformers nativo, vLLM (soporte para encoder-decoder limitado), TGI, CTranslate2 (build INT8 mencionada pero no incluida), y endpoints de inferencia compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento publicado | Disponibilidad |
|---|---|---|---|---|---|---|
| WindyTranslate/translate-tc-big-it-en | 232,1 M | No disponible | it → en | CC-BY-4.0 | chrF++ 60,01 / BLEU 31,33 (FLORES-200 dev, 48 frases) | Hugging Face, safetensors |
| Helsinki-NLP/opus-mt-tc-big-it-en | No disponible (modelo base) | No disponible | it → en (y otros pares segun modelo) | CC-BY-4.0 | No disponible | Hugging Face |
| Otros modelos Marian opus-mt | ~74-232 M | No disponible | Por par | CC-BY-4.0 | No disponible | Hugging Face |

El modelo comparativo principal es su propio base model `Helsinki-NLP/opus-mt-tc-big-it-en`, del que deriva con una delta de pesos muy pequena. No se dispone de datos de rendimiento de terceros para comparar directamente.

## Limitaciones y advertencias

- Traduccion unidireccional unica: no permite traducir de ingles a italiano ni otros pares.
- Evaluacion muy pequena (48 frases) sin comparativa publicada; los propios autores la califican de cribado, no de resultado de publicacion.
- Riesgo de alucinacion y errores de traduccion propio de modelos NMT de este tamano, especialmente en dominios especializados (terminologia juridica, medica o tecnica).
- Sesgos conocidos: no documentados en la informacion disponible.
- Limitaciones de contexto: la longitud de contexto no se documenta; los modelos Marian suelen tener ventanas limitadas (habitualmente 512 tokens), pero este dato no se confirma.
- Restricciones de licencia: CC-BY-4.0 exige atribucion; el autor exige mantener la atribucion al modelo original de Helsinki-NLP. Uso comercial permitido con atribucion.
- Caveat critico de version: la tabla de palabras compartida estaba danada hasta el 25 de diciembre de 2026 y el modelo producia salidas inservibles. Las copias anteriores deben descargarse de nuevo.
- Las builds cuantizadas (CTranslate2 INT8) no estan incluidas en este repositorio; se recomiendan otras fuentes o generarlas aparte.
- La calidad no es monotona con el tamano del modelo ni con la cantidad de fine-tuning, segun advierte el autor.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/translate-tc-big-it-en
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-it-en
- Catalogo y puntuaciones: https://windytranslate.com/models/translate-tc-big-it-en
- Aplicacion web (Windy Traveler): https://windytraveler.com
