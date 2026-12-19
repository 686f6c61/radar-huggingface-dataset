# OrtariaCore/NemoChonk-Nano-95B-Q3K-GPTQ-GGUF

## Resumen

NemoChonk-Nano-95B-Q3K-GPTQ-GGUF es una cuantización GGUF de Mistral 5 Nano (NemoChonk-Nano-95B-A7B-Preview), un modelo de mezcla de expertos (MoE) de 95.000 millones de parámetros totales con aproximadamente 6.700 millones activos por token. Lo publica OrtariaCore, un proyecto que adapta modelos grandes para ejecutarse en una única GPU de 24 GB de VRAM junto con 32 GB de RAM del sistema.

El modelo resuelve un problema concreto de despliegue: servir un MoE de 95B en hardware de consumo. Para ello aplica cuantización mixta (tensores densos en Q8_0 y expertos enrutados en Q3_K, sin bajar de 3 bits) y una optimización GPTQ con Hessiano completo, búsqueda de escala y compensación asimétrica (GPTAQ), con una KLD exacta de 0,036 frente a la referencia BF16+MXFP4.

Es relevante ahora porque demuestra que un MoE de casi 100B puede caber en 24 GB de VRAM con una pérdida de calidad medida y verificable, aunque requiere un motor específico (`ds4`, fork NemoChonk-3090) y no es compatible con llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (28 capas MoE, 512 expertos enrutados por capa) |
| Parametros totales | 98.492.739.295 (~95B) |
| Parametros activos | ~6,7B (según model card) |
| Longitud de contexto | Hasta 256K (rendimiento reportado a 128K y 256K) |
| Tipos de cuantizacion | GGUF mixto: Q8_0 en tensores densos, Q3_K en expertos enrutados |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (categoría "other") |
| Formato de pesos | GGUF v3 (1.139 tensores, 41 entradas KV) |
| Tamano del archivo | 45,68 GB (42,54 GiB) |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Motor requerido | Fork NemoChonk-3090 (`ds4`), rama `jarvis/m5-mtp` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 28 capas de mezcla de expertos y 512 expertos enrutados por capa, lo que suma 14.336 expertos y 28.672 matrices (proyección UP de 4096×768 en espacio latente y DOWN de 768×4096). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

La innovación destacable está en el proceso de cuantización, no en el entrenamiento. Los expertos enrutados se optimizan contra activaciones reales usando 350.000 tokens de calibración procedentes de 923 prompts, con cobertura del 99,83% de los expertos (14.312 de 14.336). Para la proyección UP se calcula el Hessiano completo (768×768) con contracción fuera de diagonal de 0,10 y amortiguación de 0,01, seguido de GPTQ sobre superbloques de 256 columnas con pesos de Schur, reoptimización dinámica de subescalas Q3_K y dos pasadas de descenso por coordenadas. Para DOWN se usa el Hessiano sobre activaciones post-ReLU² cuantizadas, con contracción de 0,50. Además se aplica GPTAQ con alpha=0,65 para expertos con N≥2048 y compensación asimétrica del error introducido por UP. El proceso completo tardó 3.408 segundos (56,8 minutos) con un pico de RAM de 14 GB y es determinista (dos conversiones son idénticas byte a byte).

## Capacidades

- Generación de texto con contexto largo: rendimiento reportado de más de 100 tok/s hasta 128K y 89 tok/s a 256K.
- Prefill rápido: aproximadamente 2.800 tok/s según la model card.
- Razonamiento y generación de código: capacidades heredadas del modelo base Mistral 5 Nano (no se detallan evaluaciones específicas en la información disponible).
- Soporte multilingüe: no disponible (el campo de idiomas del Hub está vacío).
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.
- Visión o audio: no disponible en la información proporcionada.
- Tokenizador Tekken numérico: requiere una versión del motor con el commit `e909557` para no dividir incorrectamente números de varios dígitos.

## Casos de uso

- Inferencia local de un MoE de 95B en una RTX 3090: el caso de uso principal del proyecto. Con 24 GB de VRAM y 32 GB de RAM del sistema, el modelo se sirve con el motor `ds4` a más de 100 tok/s hasta 128K de contexto, lo que permite ejecutar un modelo de escala 95B en una estación de trabajo de consumo.
- Procesamiento de documentos largos: la ventana de hasta 256K tokens permite analizar contratos, informes o bases de código completas en una sola pasada, con un throughput de 89 tok/s a 256K y un prefill de ~2.800 tok/s que reduce el tiempo de lectura del prompt.
- Asistentes de código en local: el modelo puede integrarse en flujos de desarrollo que requieran privacidad de datos, ejecutándose íntegramente en hardware local sin enviar código a servicios externos.
- Evaluación de cuantizaciones: el repositorio incluye métricas de KLD exacta (0,03619 de media, top-1 del 93,95%) que lo convierten en un caso de referencia para investigar el impacto de la cuantización de expertos MoE en calidad.
- Investigación sobre MoE y cuantización: los scripts y protocolos de calibración (Hessiano completo, GPTAQ, descenso por coordenadas) son reproducibles y deterministas, útiles para estudiar técnicas de compresión de modelos dispersos.
- Servicio de generación de texto con endpoints compatibles: el tag `endpoints_compatible` indica que puede exponerse a través de infraestructura compatible con endpoints, siempre que el backend soporte el formato GGUF v3 con el esquema de cuantización mixta Q8_0/Q3_K.
- Prototipado de agentes con contexto largo: la combinación de ventana de 256K y velocidad de decodificación superior a 89 tok/s facilita iteraciones multi-paso sobre historiales extensos en entornos de desarrollo.

## Benchmarks y rendimiento

La model card reporta métricas de calidad de cuantización mediante KLD exacta sobre vocabulario completo (262.144 tokens), con 31 prompts de hasta 8K tokens y 4.960 posiciones evaluadas con teacher forcing:

| Modelo | KLD exacta media | Mediana | p90 | p99 | Máx | Top-1 | Top-1 en top-5 | Solapamiento top-5 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| D8-imx (versión anterior) | 0,05101 | 0,00424 | 0,14111 | 0,58495 | 4,01299 | 92,78% | 99,86% | 87,81% |
| Esta versión (opt) | 0,03619 | 0,00290 | 0,10291 | 0,41976 | 2,12772 | 93,95% | 99,86% | 89,51% |
| Cota superior A (52 GB) | 0,00239 | 0,00015 | 0,00617 | 0,03023 | 0,17690 | 98,87% | 100,00% | 96,77% |

La mejora frente a la versión anterior es del 29,1% en KLD media y de +1,17 puntos porcentuales en top-1. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: cabe en 24 GB de VRAM (RTX 3090) según el diseño del proyecto, que asume además 32 GB de RAM del sistema.
- GPU recomendadas: RTX 3090 (caso objetivo declarado). No se especifican otras GPU en la información disponible.
- Cabe en GPU de consumo: sí, en una RTX 3090 de 24 GB.
- Opciones de despliegue: exclusivamente el fork NemoChonk-3090 del motor `ds4` (rama `jarvis/m5-mtp`, HEAD `3f375ae` en el momento de la publicación, o posterior con el commit `e909557`). No es compatible con llama.cpp ni con Ollama.
- Latencia y throughput: más de 100 tok/s hasta 128K de contexto, 89 tok/s a 256K y ~2.800 tok/s de prefill, según la model card.
- Almacenamiento: el archivo GGUF ocupa 45,68 GB; el repositorio completo, 45,7 GB.
- RAM durante la conversión: pico de 14 GB (no es requisito de inferencia).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-Q3K-GPTQ-GGUF | ~95B (MoE, ~6,7B activos) | Hasta 256K | GGUF mixto Q8_0/Q3_K | mistral-5-ecosystem-open-weight-license | Hugging Face, requiere motor `ds4` |
| NemoChonk-Nano-95B (base BF16+MXFP4) | ~95B (MoE) | No disponible | GGUF BF16/MXFP4 | Licencia Mistral 5 | Hugging Face |
| Versión anterior D8-imx (mismo repo) | ~95B (MoE) | Hasta 256K | GGUF Q8_0/Q3_K | Licencia Mistral 5 | Hugging Face |
| Cota superior A (52 GB) | ~95B (MoE) | No disponible | GGUF | Licencia Mistral 5 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de modelos alternativos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Requiere un motor específico: no funciona con llama.cpp ni con Ollama; solo con el fork NemoChonk-3090 de `ds4`. Esto limita la portabilidad y el soporte de la comunidad.
- Versión del motor crítica: builds anteriores al commit `e909557` pueden dividir mal números de varios dígitos y fallar en la comprobación de contraseña a 256K.
- Cuantización con pérdida: la KLD media de 0,03619 frente a la referencia BF16+MXFP4 implica degradación medible respecto al modelo original, aunque es un 29% menor que en la versión anterior.
- Licencia "other" con nombre específico (mistral-5-ecosystem-open-weight-license): es necesario revisar el texto completo en el enlace del repositorio antes de cualquier uso comercial; no se detallan restricciones concretas en la información proporcionada.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingüe.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema pequeño, sin validación comunitaria extensa.
- El modelo base es una versión "Preview": puede haber cambios en versiones posteriores.

## Enlaces

- Hugging Face: https://huggingface.co/OrtariaCore/NemoChonk-Nano-95B-Q3K-GPTQ-GGUF
- Repositorio del motor y guías: https://github.com/OrtariaCore/NemoChonk-3090
- Licencia: https://github.com/OrtariaCore/NemoChonk-3090/blob/main/LICENSE-MISTRAL5.md
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
