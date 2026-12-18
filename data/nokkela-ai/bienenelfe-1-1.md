# nokkela-ai/Bienenelfe-1.1

## Resumen

Bienenelfe 1.1 es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Aleph Alpha Research GmbH, con foco explícito en alemán e inglés. Es el sucesor de Bienenelfe 1 y se presenta como un modelo de razonamiento con modo de pensamiento explícito y soporte de tool calling, orientado a tareas de múltiples pasos, generación aumentada por recuperación (RAG), procesamiento de documentos largos y uso agéntico.

La arquitectura combina 2 capas densas con 48 capas MoE (384 expertos enrutados, 6 seleccionados por token y 1 experto compartido), con una proporción 4:1 entre atención de ventana deslizante y atención dispersa (sparse attention). Con 75.128.393.984 parámetros totales y 3.439.874.304 parámetros activos por token, el modelo mantiene el coste de cómputo por token bajo mientras conserva la capacidad de un modelo mucho mayor.

Su relevancia actual radica en la relación entre rendimiento y coste de servicio: según la model card, obtiene un 73,2 % en la puntuación agregada de benchmarks con 0,21 GPU-horas por cada 1.000 tareas de evaluación, frente al 66,6 % y 0,72 GPU-horas de Bienenelfe 1.0 (3,4 veces más coste). Se distribuye bajo licencia Apache 2.0, con contexto nativo de 262.144 tokens ampliable hasta 1.048.576.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts: 2 capas densas + 48 capas MoE (384 expertos enrutados, 6 por token, 1 experto compartido); atención 4:1 ventana deslizante / atención dispersa |
| Parametros totales | 75.128.393.984 (75B) |
| Parametros activos | 3.439.874.304 (3,44B) por token |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.048.576 tokens (se recomienda ≤262.144 en tareas complejas) |
| Tipos de cuantizacion | Pesos FP8 en el repositorio principal; cuantizaciones GGUF publicadas en repositorio aparte; la evaluación de coste se realizó con pesos de 8 bits |
| Idiomas soportados | Alemán (de) y inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repositorio: 77,5 GB; huella en memoria: ~77,6 GB) |

Otros datos de la model card: desarrollador Aleph Alpha Research GmbH, proveedor Aleph Alpha GmbH, fecha de publicación 23 de noviembre de 2026, corte de conocimiento 18 de junio de 2026 (inglés y alemán), biblioteca declarada vllm.

## Arquitectura y entrenamiento

El modelo es un transformer con 2 capas densas seguidas de 48 capas MoE. Cada token activa 6 de los 384 expertos enrutados más 1 experto compartido, lo que supone 3,44B parámetros activos sobre un total de 75B. La atención se reparte en proporción 4:1 entre ventana deslizante y atención dispersa, un diseño que la model card justifica para abaratar los contextos largos: la mayoría de capas atienden a texto cercano y un subconjunto menor usa atención dispersa. El entrenamiento emplea Muon como optimizador y Exact Quantile Balancing para el enrutado de expertos.

Bienenelfe 1.1 se obtiene por entrenamiento continuado desde un checkpoint de mid-training de Bienenelfe 1, que acumulaba 20T tokens de pre-entrenamiento y 3,42T de mid-training. Sobre esa base se añaden 805B tokens de mid-training disperso y 201B tokens de contexto largo, ambos con atención dispersa. El post-entrenamiento consta de SFT con datos bilingües filtrados (mezcla de conjuntos abiertos y datos sintéticos) y RL sobre un conjunto amplio de entornos que cubren razonamiento, uso agéntico y seguimiento de instrucciones. El cómputo declarado para las fases propias de la versión 1.1 es de 5,52×10²² FLOPs, excluyendo los 5,65×10²³ FLOPs heredados del entrenamiento de Bienenelfe 1 hasta el checkpoint base.

## Capacidades

- Generación de texto conversacional en alemán e inglés, con modo de razonamiento explícito (etiquetas think) activable.
- Razonamiento multi-paso y descomposición de problemas complejos.
- Programación y generación de código.
- Tool calling y function calling, con soporte para flujos agénticos de varios pasos.
- Extracción estructurada de información a partir de texto.
- Generación aumentada por recuperación (RAG) sobre documentos largos.
- Procesamiento de documentos extensos: contexto nativo de 262.144 tokens, ampliable a 1.048.576.
- Conocimiento implícito con corte a 18 de junio de 2026; puede acceder a información más reciente mediante herramientas.
- Capacidades multilingües limitadas a los dos idiomas declarados (alemán e inglés).
- No se declaran capacidades de visión ni de audio en la información disponible.

## Casos de uso

- Asistente empresarial en alemán: el modelo está entrenado y evaluado específicamente en alemán e inglés, por lo que es adecuado para atención interna, resúmenes de documentación corporativa y respuesta a consultas en alemán con calidad nativa, no traducida.
- RAG sobre corpus documentales extensos: con 262.144 tokens de contexto nativo puede ingerir contratos, expedientes o manuales técnicos completos y responder preguntas sobre ellos sin trocear en exceso, reduciendo pérdida de contexto entre fragmentos.
- Agentes con tool calling: el soporte de function calling y el entrenamiento con RL en entornos agénticos permiten integrarlo en flujos que consultan APIs, bases de datos o sistemas internos y encadenan varias llamadas antes de responder.
- Generación y revisión de código en pipelines de CI/CD: puede actuar como revisor de pull requests o generador de pruebas, con la ventaja de que el coste por token es bajo al activar solo 3,44B parámetros, lo que abarata el procesamiento masivo de repositorios.
- Extracción estructurada de datos: conversión de documentos no estructurados (facturas, informes, correos) a JSON o esquemas definidos, aprovechando el modo de razonamiento para casos con reglas de negocio condicionales.
- Atención al cliente multi-turno: la ventana de contexto permite mantener historiales largos de conversación y documentación de producto simultáneamente, con la opción de invocar herramientas de consulta de pedidos o estado de cuenta.
- Análisis de documentación legal o técnica en contexto largo: el modelo admite hasta 1.048.576 tokens, aunque la propia model card recomienda no superar 262.144 en tareas complejas; para resúmenes o búsqueda sobre volúmenes muy grandes puede usarse el rango extendido asumiendo cierta pérdida de calidad.
- Despliegue soberano en la UE: Aleph Alpha es firmante del código de prácticas GPAI de la UE y el modelo se publica bajo Apache 2.0, lo que facilita su adopción en organizaciones europeas con requisitos de licencia permisiva.

## Benchmarks y rendimiento

La model card no publica una tabla desglosada por benchmark (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato agregado es la puntuación global de la evaluación propia del autor:

| Metrica | Bienenelfe 1.1 | Bienenelfe 1.0 | Qwen3.8 Flash Next | GLM-5.3 Flash | Qwen3.8 27B |
|---|---|---|---|---|---|
| Puntuación agregada | 73,2 % | 66,6 % | en la frontera de Pareto (valor no publicado) | fuera de eje (>1,3 GPU-h) | fuera de eje (>1,3 GPU-h) |
| GPU-horas por 1.000 tareas | 0,21 | 0,72 | en la frontera de Pareto | 2,49 | 1,97 |

La evaluación pondera inglés y alemán al 50 % cada uno. El coste se modeló con el throughput de prefill y decode medido con vLLM 0.33 en un nodo de 8×B200 con pesos de 8 bits (GPT-OSS 120B con sus propios pesos MXFP4), a ocho longitudes de contexto (1k, 2k, 4k, 16k, 32k, 64k, 128k y 256k tokens; GPT-OSS 120B hasta 128k), interpolando entre ellas, y probando múltiples layouts de paralelismo (TP1, TP2, TP4, TP8, DP4+EP4, DP8+EP8, DP4×TP2+EP8, DP2×TP4+EP8 y TP8+EP8), quedándose con el más rápido por modelo.

No se han publicado resultados de benchmarks individuales en la información disponible.

## Requisitos de hardware

- Huella de memoria del modelo: ~77,6 GB (tamaño del repositorio: 77,5 GB).
- Mínimo declarado por el autor: 2× H100 SXM5, 2× H200, 1× B200 o 1× B300.
- Recomendado: 4× H100 SXM5, 2× H200, 2× B200 o 1× B300.
- No cabe en GPU de consumo (RTX 4090, 24 GB) con los pesos completos en FP8; las cuantizaciones GGUF del repositorio aparte pueden reducir el requisito, pero no se publican cifras de VRAM para ellas en la información disponible.
- Opciones de despliegue: vLLM (biblioteca declarada y usada en la evaluación de coste, versión 0.33), GGUF para llama.cpp/Ollama mediante el repositorio de cuantizaciones.
- Throughput y latencia: no se publican valores absolutos de tokens/s en la información disponible; solo la métrica derivada de 0,21 GPU-horas por 1.000 tareas en un nodo 8×B200 con pesos de 8 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento agregado | Coste (GPU-h / 1.000 tareas) | Licencia |
|---|---|---|---|---|---|
| Bienenelfe 1.1 | 75B totales / 3,44B activos | 262.144 nativo, hasta 1.048.576 | 73,2 % | 0,21 | Apache 2.0 |
| Bienenelfe 1.0 | no disponible en la información | no disponible | 66,6 % | 0,72 | no disponible |
| Qwen3.8 Flash Next | no disponible | no disponible | en la frontera de Pareto con Bienenelfe 1.1 | no publicado | no disponible |
| GLM-5.3 Flash | no disponible | no disponible | fuera del eje de coste | 2,49 | no disponible |
| Qwen3.8 27B | 27B (por el nombre) | no disponible | fuera del eje de coste | 1,97 | no disponible |

La comparativa se limita a los datos de la gráfica de coste-rendimiento de la model card. No se dispone de especificaciones detalladas de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: solo alemán e inglés. No se declara soporte para español ni otros idiomas, por lo que su uso en castellano no está respaldado por la documentación del modelo.
- Contexto: aunque admite hasta 1.048.576 tokens, el propio autor recomienda no superar 262.144 en tareas complejas, ya que la calidad puede degradarse más allá de la longitud nativa.
- Conocimiento: corte el 18 de junio de 2026; la información posterior solo es accesible mediante herramientas.
- Memoria: el modelo completo debe residir en memoria aunque solo se activen 3,44B parámetros por token, lo que exige ~77,6 GB y descarta GPU de consumo para los pesos FP8 completos.
- Alucinación: no se publican tasas de alucinación ni evaluaciones de fiabilidad factual en la información disponible; como en cualquier modelo generativo, requiere verificación en dominios sensibles.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada; el autor remite a un documento separado de uso responsable (RESPONSIBLE_USE.md).
- Licencia: Apache 2.0 permite uso comercial sin restricciones adicionales, pero el autor publica además guías de uso responsable que conviene revisar antes de integrar el modelo en producción.
- Despliegue: la biblioteca declarada es vLLM; no se documentan recetas oficiales para TensorRT-LLM, TGI u otros servidores en la información disponible.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación es muy reciente, por lo que el ecosistema de herramientas y reportes de terceros es limitado.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/nokkela-ai/Bienenelfe-1.1
- Hugging Face (cuantizaciones GGUF): https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1-GGUF
- Blog post de Bienenelfe 1.1: https://aleph-alpha.com/en/blog/bienenelfe-1-1/
- Tech report de Bienenelfe 1: https://arxiv.org/pdf/2610.31945
- Documento de uso responsable: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1/blob/main/RESPONSIBLE_USE.md
- Código de prácticas GPAI de la UE: https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai
- Referencias arXiv adicionales declaradas en los tags: arxiv:2610.31945, arxiv:2512.11614, arxiv:2601.17858
