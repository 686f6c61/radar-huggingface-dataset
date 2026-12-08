# sanggusti/gsm8k-id-s01b_language_medium-qwen35-2b-sft-r2

## Resumen

`sanggusti/gsm8k-id-s01b_language_medium-qwen35-2b-sft-r2` es un modelo de generacion de texto derivado de la familia Qwen 3.5 (variante de 2B parametros), afinado mediante aprendizaje supervisado (SFT) con la libreria TRL sobre el conjunto de datos GSM8K en su version en indonesio. Lo publica el usuario `sanggusti` en Hugging Face. El nombre del repositorio sugiere un experimento de ajuste fino orientado a razonamiento matematico en indonesio, con una condicion experimental etiquetada como "language_medium" y una segunda ronda de entrenamiento ("r2").

El modelo cuenta con 1.881.825.088 parametros reales segun los pesos en safetensors, lo que lo situa en la gama de 2B. La arquitectura declarada en los tags es `qwen3_5_text`, es decir, un transformer de la familia Qwen 3.5 orientado exclusivamente a texto. El repositorio ocupa 3,9 GB, coherente con pesos en precision bf16 o fp16.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un checkpoint de investigacion con cero descargas y cero likes en el momento de la consulta, cuya model card es la plantilla autogenerada por Hugging Face sin datos rellenados. No hay informacion publica sobre licencia, idiomas, datos de entrenamiento ni resultados de evaluacion. Debe tratarse, por tanto, como un artefacto experimental y no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (tag `qwen3_5_text`, familia Qwen 3.5) |
| Parametros totales | 1.881.825.088 (aprox. 1,88 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible (el nombre sugiere foco en indonesio, sin confirmacion oficial) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El tag `qwen3_5_text` indica que el modelo parte de un checkpoint de la familia Qwen 3.5 en su variante solo texto. No se dispone de detalles sobre el numero de capas, dimensiones ocultas, mecanismo de atencion (si usa atencion lineal, GQA o decodificacion especulativa) ni sobre la ventana de contexto nativa, ya que la model card no aporta ningun dato tecnico.

El ajuste fino se realizo con TRL mediante SFT (supervised fine-tuning), segun los tags `trl` y `sft`. El nombre del repositorio apunta a un entrenamiento sobre GSM8K traducido al indonesio, con una condicion de "language medium" y una segunda ronda ("r2"). No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO, hiperparametros ni precision de entrenamiento. La unica referencia externa en la model card es la cita generica a Lacoste et al. (2019) sobre emisiones de carbono, sin datos rellenados.

## Capacidades

- Generacion de texto conversacional (`pipeline: text-generation`, tag `conversational`).
- Razonamiento matematico basico, presumiblemente orientado a problemas de tipo GSM8K en indonesio, si bien no hay evaluacion que lo confirme.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`), lo que permite desplegarlo en Inference Endpoints de Hugging Face.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el nombre sugiere indonesio, pero no hay confirmacion.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre ajuste fino de modelos pequenos para matematicas: el checkpoint sirve como referencia reproducible para estudiar como afecta el SFT sobre GSM8K traducido al indonesio en un modelo de 2B.
- Experimentos de evaluacion comparativa en indonesio: util para medir la degradacion o mejora de capacidades aritmeticas tras un ajuste especifico de dominio, siempre con validacion propia.
- Base para ablaciones de "language medium": el nombre del repositorio sugiere una condicion experimental concreta que puede replicarse o contrastarse con otras variantes del mismo autor.
- Prototipado de tutoria matematica en indonesio: un modelo de 2B puede desplegarse en hardware modesto para demos internas de resolucion de problemas paso a paso, con supervision humana.
- Generacion de datos sinteticos de razonamiento: puede emplearse para producir cadenas de razonamiento en indonesio que luego se filtren y se usen en entrenamientos posteriores.
- Despliegue en entornos con recursos limitados: con 1,88 B parametros, cabe en GPUs de consumo y permite servir endpoints ligeros para pruebas de integracion con la API de transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,8 GB solo para pesos, mas overhead de activaciones y cache KV (estimacion orientativa de 5-7 GB en funcion de la longitud de contexto).
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB para pesos; en 4 bits, alrededor de 1 GB, aunque no se publican pesos cuantizados oficiales.
- GPU recomendadas: cualquier GPU con 8 GB o mas para fp16 (RTX 3060 Ti, RTX 4060, RTX 4070, L4, A10); A100/H100 no son necesarias por tamano, salvo para lotes grandes.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas; en 4 bits cabria en GPUs de 4-6 GB.
- Opciones de despliegue: transformers (libreria declarada), TGI y vLLM son compatibles con arquitecturas Qwen; llama.cpp/Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/gsm8k-id-s01b_language_medium-qwen35-2b-sft-r2 | 1,88 B | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen 3.5 2B (base) | ~2 B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Gemma 2 2B | ~2,6 B | 8K | Gemma Terms | Hugging Face |
| SmolLM2 1.7B | 1,7 B | 8K | Apache 2.0 | Hugging Face |

La comparativa con Qwen 3.5 2B base es la mas directa, ya que este checkpoint deriva de ella; sin embargo, no se dispone de datos publicos de la model card original en la informacion proporcionada. Gemma 2 2B y SmolLM2 1.7B se incluyen como referencias de la misma categoria de tamano, con licencias conocidas, a diferencia de este checkpoint.

## Limitaciones y advertencias

- Model card autogenerada y sin rellenar: no hay informacion sobre sesgos, datos de entrenamiento ni evaluacion.
- Licencia no declarada: no puede asumirse uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Riesgo elevado de alucinacion y de sobreajuste al dominio GSM8K en indonesio, dado el ajuste fino especifico.
- Idiomas soportados no confirmados: el uso fuera del indonesio o del ingles puede degradar gravemente la calidad.
- Longitud de contexto desconocida: no debe asumirse ninguna ventana concreta sin verificacion empirica.
- Cero descargas y cero likes: sin validacion comunitaria ni evidencia de calidad.
- El nombre incluye "r2", lo que sugiere un checkpoint intermedio de una serie experimental; puede no ser la version final del autor.
- No se publican pesos cuantizados ni scripts de conversion, lo que limita el despliegue en llama.cpp u Ollama sin trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01b_language_medium-qwen35-2b-sft-r2
- TRL (libreria de entrenamiento): https://github.com/huggingface/trl
- Referencia citada en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental citada: https://mlco2.github.io/impact
- No se han encontrado papers, blogs, repos ni demos adicionales en la busqueda web.
