# Senatorakin/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de vision de la familia Qwen4, publicado por el usuario Senatorakin en Hugging Face. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, mas 20.000 millones adicionales en embeddings n-gram y 2.000 millones en un modulo MTP (multi-token prediction). El repositorio declara un total real de 56.823.261.843 parametros en los pesos safetensors, coherente con la suma de las tres componentes.

La propuesta tecnica central es la eficiencia en secuencias largas: combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention) para ofrecer una ventana de contexto nativa de 1.048.576 tokens con una huella de cache reducida. Incorpora ademas embeddings de bigramas y trigramas en la capa 2, lo que mejora la calidad sin incrementar el coste de computo ni la memoria del acelerador.

El modelo esta orientado a cargas de trabajo agenticas de horizonte largo, generacion de codigo (incluido frontend, modelado 3D y desarrollo de videojuegos) y tareas de vision-lenguaje, con un pipeline declarado de image-text-to-text. La licencia es Apache 2.0 y los pesos son compatibles con Transformers, vLLM, SGLang y TokenSpeed. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se declaran idiomas soportados en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido con atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention), MoE, mas codificador de vision |
| Parametros totales | 56.823.261.843 (35B LM + 20B embeddings n-gram + 2B MTP) |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | no disponible (la model card no detalla formatos cuantizados publicados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento

El modelo sigue un layout de 40 capas organizado en 10 bloques, cada uno compuesto por tres subcapas de Gated DeltaNet seguidas de una subcapa de Qwen Sparse Attention, todas ellas intercaladas con capas MoE. Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de dimension 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens.

La capa MoE contiene 256 expertos con dimension intermedia 512, de los que se activan 8 enrutados mas 1 compartido. La dimension oculta es 2048 y el vocabulario esta acolchado a 248.320 tokens. Los embeddings n-gram (10 millones de bigramas y trigramas inyectados en la capa 2) y el modulo MTP de una capa entrenado con multiples pasos son las dos innovaciones que la model card destaca para mejorar calidad y velocidad de decodificacion sin coste adicional de memoria. El modelo incluye un bloque de residual con puerta de 4 ramas y rango de cuello de botella 256. La model card indica que ha pasado por preentrenamiento y postentrenamiento, pero no detalla el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con niveles de esfuerzo de pensamiento que la model card describe como claramente separados.
- Comprension de imagenes y texto (pipeline image-text-to-text) mediante el codificador de vision integrado.
- Generacion de codigo, con enfasis declarado en frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de horizonte largo: la model card menciona mejoras sustanciales en tareas que exigen entrega sostenida de trabajo a lo largo del tiempo.
- Eficiencia de tokens: la model card afirma que las tareas requieren menos rondas de interaccion y que el razonamiento es mas conciso en todos los niveles de esfuerzo.
- Compatibilidad con motores de servicio de produccion (vLLM, SGLang, TokenSpeed) y con la API gestionada Qwen Cloud bajo el nombre `qwen4-35b-a3b`.
- Soporte de tool calling y function calling: no se detalla de forma explicita en la informacion disponible, aunque la orientacion agentica y la mencion de herramientas integradas en la API oficial lo sugieren.

## Casos de uso

- Analisis de repositorios completos: con 1.048.576 tokens de contexto nativo, el modelo puede ingerir un monorepo o una base de codigo extensa en una sola pasada y responder preguntas de arquitectura sin trocear el contexto.
- Desarrollo de frontend asistido: la model card destaca el rendimiento en codigo para entregables visuales, por lo que encaja en flujos de generacion de componentes UI y maquetacion a partir de capturas o especificaciones.
- Agentes de automatizacion de flujos de trabajo: su orientacion a tareas de horizonte largo y la reduccion de rondas de interaccion lo hacen adecuado para pipelines que encadenan decenas de pasos con herramientas externas.
- Procesamiento de documentos largos con imagen: al combinar vision y contexto de un millon de tokens, puede extraer informacion de informes escaneados, planos o capturas junto con su texto asociado.
- Asistencia en modelado 3D y videojuegos: la model card menciona explicitamente estos dominios, de modo que puede emplearse para generar scripts de herramientas DCC, describir escenas o producir logica de juego.
- Despliegue self-hosted con coste controlado: al activar solo 3B parametros por token, es viable servirlo en infraestructura propia con vLLM o SGLang para cargas interactivas donde el coste por token es critico.
- Evaluacion de imagenes en catalogos: el pipeline image-text-to-text permite generar descripciones, etiquetas y metadatos de productos a partir de fotografias en lotes.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados (`score.png`) con referencias a Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy, pero los valores numericos no estan disponibles en el texto proporcionado. No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 113,7 GB en safetensors, lo que corresponde aproximadamente a los 56.800 millones de parametros en precision de 16 bits. En FP16 se necesita un acelerador con al menos 120 GB de memoria para cargar los pesos completos.
- GPU recomendadas: para FP16, H100 de 80 GB en configuracion multi-GPU o H200/B200 de mayor capacidad. Para cuantizaciones de 8 bits o 4 bits, una sola A100 de 80 GB o una H100 resultan suficientes en teoria, aunque no se publican pesos cuantizados en el repositorio.
- GPU de consumo: no cabe en GPUs de consumo en FP16. Solo seria viable en RTX 4090 (24 GB) o similares mediante cuantizacion agresiva a 4 bits, que no esta confirmada como disponible.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, segun la model card. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card afirma mejoras de eficiencia por la atencion lineal y el cache reducido, pero no aporta cifras.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento de modelos alternativos de la misma categoria, y no se dispone de cifras de benchmarks de este modelo para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-12-04). No hay evidencia de validacion por parte de la comunidad.
- El autor del repositorio es Senatorakin, no el equipo oficial de Qwen; la model card parece reproducir material de la familia Qwen4. Conviene verificar la procedencia y la integridad de los pesos antes de usarlos en produccion.
- No se declaran idiomas soportados en los metadatos, por lo que el rendimiento multilingue es desconocido.
- No se detallan los datos de entrenamiento, el numero de tokens ni el proceso de alineacion, lo que dificulta evaluar sesgos y riesgos de alucinacion.
- El contexto de un millon de tokens es nativo segun la model card, pero no se aportan mediciones de degradacion a longitudes extremas.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de un repositorio no oficial se recomienda revisar los terminos del modelo original de Qwen4 antes de desplegarlo.
- El tamano de 113,7 GB en pesos completos exige infraestructura de gama alta; no se publican versiones cuantizadas en el repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Senatorakin/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud, modelo qwen4-35b-a3b: https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- SGLang: https://www.sglang.io/
- vLLM: https://vllm.ai/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
