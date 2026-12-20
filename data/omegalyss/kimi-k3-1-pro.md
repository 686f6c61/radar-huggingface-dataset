# omegalyss/Kimi-K3.1-Pro

## Resumen

Kimi K3.1 Pro es un modelo multimodal nativo de pesos abiertos orientado a tareas agénticas, publicado por Moonshot AI y redistribuido en el repositorio de Hugging Face `omegalyss/Kimi-K3.1-Pro`. Según la model card, se trata del modelo más capaz de la clase 3T de la compañía y el primero de la serie K3.1, obtenido mediante post-entrenamiento desde Kimi K3 con aprendizaje por refuerzo conjunto a gran escala en cientos de dominios.

La arquitectura es un transformer de mezcla de expertos (MoE) con 2,8 billones de parámetros totales y 104.000 millones activados por token, repartidos en 93 capas. Combina 69 capas de atención KDA con 24 capas de Gated DSA, e incorpora una ventana de contexto de un millón de tokens. El pipeline declarado es `image-text-to-text`, por lo que el modelo procesa imagen y texto de forma nativa.

Su relevancia radica en la combinación de escala, contexto de 1M tokens y capacidades agénticas (código, creación 3D, investigación financiera, precisión factual), con pesos descargables y una licencia propia denominada `kimi-k3.1-pro`. El repositorio ocupa 1561,4 GB y los pesos se distribuyen en formato safetensors con cuantización de 8 bits mediante `compressed-tensors`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atencion hibrida: 69 capas KDA + 24 capas Gated DSA |
| Parametros totales | 2,8T (2.800.000 millones) |
| Parametros activos | 104B por token |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | 8-bit (tag `8-bit`, `compressed-tensors`); no se detallan otros esquemas |
| Idiomas soportados | no disponible |
| Licencia | `kimi-k3.1-pro` (license: other, licencia propia) |
| Formato de pesos | safetensors (repositorio de 1561,4 GB) |

Datos adicionales de arquitectura proporcionados en la model card:

| Parametro | Valor |
|---|---|
| Numero de capas | 93 |
| Capas densas | 1 |
| Dimension oculta de atencion | 7168 |
| Cabezas de atencion | 96 |
| Dimension de cabeza del indice DSA | 128 |
| Cabezas del indice DSA | 32 |
| Top-K del indice DSA | 2048 |
| Dimension latente MoE | 3584 |
| Dimension oculta MoE por experto | 3072 |
| Numero de expertos | 896 |
| Expertos seleccionados por token | 16 |
| Expertos compartidos | 2 |
| Tamano de vocabulario | 160K |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de 93 capas con una unica capa densa. La composicion de atencion es hibrida: 69 capas emplean KDA y 24 capas emplean Gated DSA (atención dispersa con índice de top-K = 2048 sobre 32 cabezas de índice de dimensión 128). La capa MoE opera en un espacio latente de 3584 dimensiones, con 896 expertos de 3072 dimensiones ocultas cada uno, 16 expertos seleccionados por token y 2 expertos compartidos. El vocabulario es de 160K tokens.

Según la model card, el entrenamiento parte de Kimi K3 y aplica post-entrenamiento con aprendizaje por refuerzo conjunto a gran escala en cientos de dominios downstream. No se especifican en la información disponible el número de tokens de preentrenamiento, la composición del dataset ni si se emplearon técnicas concretas de RLHF o DPO más allá de la mención genérica al refuerzo conjunto. Tampoco se detallan innovaciones de decodificación especulativa ni mecanismos de atención lineal más allá de la propia composición KDA/DSA.

## Capacidades

- Generación de texto y razonamiento multimodal nativo (entrada de imagen y texto, pipeline `image-text-to-text`).
- Programación y tareas de código, con mejoras declaradas en coding respecto a Kimi K3.
- Creación 3D, investigación financiera y precisión factual, según los dominios citados en la model card.
- Capacidades agénticas: el modelo se presenta como "agentic model" entrenado con refuerzo en dominios downstream, lo que implica razonamiento multi-paso y uso de herramientas.
- Conversacional multi-turno (tag `conversational`).
- Ventana de contexto de 1M tokens, adecuada para documentos y repositorios extensos.
- Compatibilidad con endpoints (`endpoints_compatible`) y con la librería `transformers` mediante código personalizado (`custom_code`).
- Soporte multilingüe: no disponible (no se enumeran idiomas en la información proporcionada).
- Modo de razonamiento explícito o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: con 1M tokens de contexto, el modelo puede mantener conversaciones multi-turno largas con historial completo, documentación de producto y políticas internas en la misma ventana, reduciendo la necesidad de recuperación externa.
- Generación y revisión de código en producción: su enfoque agéntico y su entrenamiento en dominios de programación permiten integrarlo en pipelines de CI/CD para revisión de pull requests, generación de tests y corrección de errores sobre repositorios completos que caben en el contexto.
- Investigación financiera asistida: el modelo declara mejoras en research financiero y precisión factual, por lo que es adecuado para resumir informes anuales, comparar estados contables y extraer métricas de documentos extensos de cientos de páginas.
- Creación 3D y prototipado visual: al ser multimodal nativo (imagen-texto), puede analizar capturas o renders y generar descripciones, scripts o especificaciones para herramientas de modelado 3D.
- Agentes autónomos con uso de herramientas: su entrenamiento con refuerzo en dominios downstream y su naturaleza agéntica lo hacen apto para orquestar llamadas a APIs, navegación web y tareas multi-paso con planificación.
- Análisis de documentos técnicos y legales: la ventana de 1M tokens permite procesar manuales, contratos o normativas completas y responder preguntas con trazabilidad sobre el texto fuente.
- Asistencia multimodal en soporte técnico: a partir de capturas de pantalla o fotografías de errores, el modelo puede diagnosticar problemas y proponer soluciones paso a paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona mejoras cualitativas en coding, creación 3D, investigación financiera y precisión factual, pero no incluye tablas con métricas (MMLU, HumanEval, GSM8K u otras) ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta. El repositorio ocupa 1561,4 GB en safetensors con cuantización de 8 bits, lo que da una cota inferior del orden de 1,5 TB de almacenamiento y VRAM para cargar los pesos completos en 8 bits. Con 2,8T de parámetros totales, la inferencia en precisión completa queda fuera de cualquier hardware de consumo.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del repositorio, el despliegue requiere clústeres multi-GPU de gama数据中心 (A100/H100 o superiores) con agregación de memoria muy superior a 1 TB; no se confirma una configuración concreta.
- GPU de consumo: no cabe en ninguna GPU de consumo (RTX 4090, etc.) en 8 bits; el volumen de pesos lo impide.
- Opciones de despliegue: la model card indica compatibilidad con `transformers` (con `custom_code`) y `endpoints_compatible`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones verificadas de modelos comparables en la información proporcionada. La model card cita como referencia interna a Kimi K3 (modelo base del post-entrenamiento), pero no ofrece cifras comparativas. Por tanto, la comparativa cuantitativa se considera no disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kimi K3.1 Pro | 2,8T totales / 104B activos | 1M tokens | `kimi-k3.1-pro` (other) | Pesos en Hugging Face (repo `omegalyss/Kimi-K3.1-Pro`) |
| Kimi K3 | no disponible | no disponible | no disponible | no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al ser un modelo entrenado con datos web a gran escala, cabe esperar sesgos similares a los de otros modelos de su clase, pero no hay evidencia específica publicada.
- Riesgo de alucinación: la model card declara mejoras en precisión factual, pero no aporta métricas que cuantifiquen la tasa de alucinación; en producción conviene validar salidas factuales.
- Limitaciones de contexto o idioma: el contexto es de 1M tokens, pero no se especifican idiomas soportados ni calidad por idioma.
- Restricciones de licencia: la licencia es `kimi-k3.1-pro` (license: other), una licencia propia; no se detallan en la información disponible los términos de uso comercial, por lo que es imprescindible revisar el archivo LICENSE antes de un despliegue comercial.
- Caveats de producción: el repositorio ocupa 1561,4 GB y requiere hardware de clúster; el despliegue en entornos con VRAM limitada no es viable en 8 bits. El modelo usa `custom_code`, lo que implica confiar en código remoto al cargarlo con `transformers`.
- El repositorio aparece con 0 descargas y 0 likes y fue creado y actualizado el mismo día (2026-12-20); se trata de una redistribución por el usuario `omegalyss`, no del repositorio oficial de Moonshot AI, por lo que conviene verificar la integridad de los pesos frente al repositorio oficial.
- El recuento de parámetros del repositorio no está verificado según la propia información de Hugging Face; no deben inferirse tamaños de pesos ni VRAM a partir de él.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/omegalyss/Kimi-K3.1-Pro
- Repositorio oficial de Moonshot AI en Hugging Face: https://huggingface.co/moonshotai
- Licencia (referenciada en la model card): https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE
- Tech Blog: https://www.kimi.ai/blog/kimi-k3-1-pro
- API Quickstart: https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart
- Chat: https://www.kimi.ai
- Homepage: https://www.moonshot.ai
- X (Twitter): https://twitter.com/kimi_moonshot
- Discord: https://discord.gg/TYU2fdJykW
- ModelScope: https://modelscope.cn/organization/moonshotai
