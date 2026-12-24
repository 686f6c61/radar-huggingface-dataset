# silkcompute/NemoChonk-Nano-95B-A7B-Preview-Uncensored

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored es una ficha de modelo de tipo Mixture of Experts (MoE) publicada por silkcompute el 19 de diciembre de 2026 (creada el 18 de diciembre de 2026 en UTC) en Hugging Face. Se trata de una variante "abliterated" y sin censura del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, orientada a tareas de razonamiento, generacion de codigo, tool calling y entrada multimodal de texto e imagen.

El modelo declara 95.000 millones de parametros totales con 6.700 millones activos, una ventana de contexto de 1.048.576 tokens y niveles de esfuerzo de razonamiento `low`, `high` y `max`. Su relevancia actual radica en combinar un contexto de un millon de tokens con un coste de inferencia cercano al de un modelo de 7B activos, lo que lo hace atractivo para cargas de trabajo de agentes y pipelines de codigo a gran escala.

Un punto critico: la propia model card indica que "Weights and API access are not live yet" (los pesos y el acceso a la API aun no estan disponibles) y que se anadiran cuando esten listos. A fecha de esta ficha (24 de diciembre de 2026) el repositorio registra 0 descargas y 0 likes, por lo que debe considerarse un modelo en fase de preview no desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE); no se especifica la arquitectura interna detallada (transformer, hybrid, etc.) |
| Parametros totales | 95B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | no disponible (los pesos no estan publicados) |
| Modalidades de entrada | Texto e imagen (pipeline: image-text-to-text) |
| Niveles de esfuerzo de razonamiento | low, high, max |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Pipeline en Hugging Face | image-text-to-text |

## Arquitectura y entrenamiento

La informacion disponible confirma unicamente que el modelo sigue una arquitectura Mixture of Experts con 95.000 millones de parametros totales y 6.700 millones activos por token. Es decir, de los ~95B parametros solo se activa aproximadamente un 7% por cada token generado, lo que reduce el coste computacional respecto a un modelo denso equivalente. No se detalla en la informacion proporcionada el tipo de bloque de atencion (estandar, GQA, atencion lineal, decodificacion especulativa), la profundidad de la red ni el numero de expertos.

Respecto al entrenamiento, no se han publicado datos sobre volumen de tokens, composicion del dataset, uso de RLHF, DPO o tecnicas de alineacion. El modelo deriva de un checkpoint base de Mistral AI denominado NemoChonk-Nano-95B-A7B-Preview y ha sido objeto de un proceso de "abliteration", que elimina los mecanismos de rechazo (refusal) para producir una variante sin censura. No se disponen detalles sobre la metodologia exacta de abliteration aplicada, ni de entrenamiento adicional, ni de si se ha realizado una cuantizacion o fusion de expertos.

Un elemento tecnico destacable es la combinacion de contexto extenso (1.048.576 tokens) con modalidad image-text-to-text y niveles de esfuerzo de razonamiento configurables (`low`, `high`, `max`), lo que sugiere un diseño orientado a agentes multi-paso y a tareas de razonamiento con coste ajustable.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (`low`, `high`, `max`), que permiten ajustar el coste computacional y la profundidad de la cadena de razonamiento.
- Generacion de codigo: el modelo se etiqueta explicitamente con `coding`.
- Tool calling y function calling: etiqueta `tool-calling` declarada.
- Razonamiento de multiples pasos y soporte para agentes: etiqueta `reasoning`.
- Entrada multimodal: acepta imagenes junto con texto (pipeline image-text-to-text).
- Capacidad "uncensored" / "abliterated": el autor ha eliminado los filtros de rechazo del modelo base, lo que modifica el comportamiento en solicitudes que un modelo alineado rechazaria.
- Ventana de contexto de 1.048.576 tokens, adecuada para documentos extensos y conversaciones de muchos turnos.
- Soporte multilingue limitado: el modelo solo declara el ingles (`en`) en sus tags de idioma.
- Integracion con la API de Silk Compute (OpenAI y Anthropic clients) y con el CLI `npx silkcompute` para agentes de codigo, segun la model card, aunque los pesos y la API no estan disponibles en el momento de redactar esta ficha.

## Casos de uso

- **Agentes de codigo en un CLI**: mediante `npx silkcompute` o la API compatible con OpenAI/Anthropic, el modelo puede integrarse en flujos de agentes de codigo. Su etiqueta `coding` y el soporte de tool calling lo hacen adecuado para tareas multi-paso como editar repositorios, ejecutar pruebas o gestionar pull requests.
- **Analisis de repositorios completos**: con 1.048.576 tokens de contexto, cabe un repositorio de tamano medio-bajo, lo que permite resumen de codigo, generacion de documentacion o deteccion de vulnerabilidades sobre el codigo completo.
- **Procesamiento de documentos extensos con imagenes**: al aceptar entrada image-text-to-text, se pueden procesar informes PDF, facturas escaneadas o capturas de pantalla junto con su texto asociado, con contexto practicamente ilimitado para libros o expedientes largos.
- **Asistencia de investigacion multilingue con salida en ingles**: el modelo esta limitado al ingles, por lo que su uso natural es responder, resumir o razonar en ingles sobre documentos en cualquier idioma una vez transcritos o traducidos.
- **Razonamiento con presupuesto de computo controlado**: los niveles `low`, `high` y `max` permiten elegir entre respuestas rapidas y cadenas de razonamiento profundas, util en entornos de produccion con presupuesto de latencia variable.
- **Aplicaciones no filtradas**: la variante abliterated esta pensada para casos donde el modelo base rechaza solicitudes legitimas (por ejemplo, analisis de texto sensible, seguridad ofensiva con fines de investigacion o generacion de contenido creativo adulto). Su uso debe valorarse con las advertencias legales y eticas correspondientes.
- **Generacion de asistentes en local o servidor propio**: una vez publicados los pesos, el hecho de ser MoE con 6.7B activos permite desplegarlo en GPUs de gama alta sin tener que servir los 95B en cada token.
- **Evaluacion comparativa de abliteration**: para investigadores interesados en medir el efecto de la eliminacion de rechazos sobre benchmarks de seguridad y utilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de ninguna otra prueba estandar, ni comparativas con modelos similares. Tampoco se dispone de mediciones de latencia o throughput.

## Requisitos de hardware

No se dispone de datos oficiales de requisitos de hardware en la informacion proporcionada. Como orientacion general (a confirmar con los pesos), conviene tener en cuenta:

- **VRAM estimada**: con 95B parametros totales en formato BF16 se necesitarian aproximadamente 190 GB solo para los pesos, mas espacio para KV cache. En cuantizacion de 8 bits el peso rondaria los 95 GB; en 4 bits, alrededor de 50 GB. La ventana de 1.048.576 tokens hace que la KV cache sea determinante en memoria y dependera del numero de capas y de cabezas, datos no disponibles.
- **GPU recomendadas**: el modelo es demasiado grande para GPUs consumer de forma holgada. En BF16 serian necesarios varios H100 (80 GB) o A100 (80 GB) en configuracion tensor-parallel. Con cuantizacion agresiva a 4 bits podria caber en una RTX 4090 de 24 GB solo si se aplica sharding adicional en expertos (offload a CPU) o se reduce el contexto.
- **Cabe en consumer GPU**: con 4 bits y offloading parcial en una RTX 4090 o RTX 3090 (24 GB) es teoricamente posible reduciendo la ventana de contexto, pero no hay confirmacion del autor.
- **Opciones de despliegue**: la model card menciona la API de Silk Compute (`https://api.silkcompute.com`) con clientes compatibles con OpenAI y Anthropic, y el CLI `npx silkcompute`. Para despliegue propio, cuando los pesos esten disponibles, los formatos no estan confirmados; si se publicaran en GGUF o safetensors seria compatible con llama.cpp, vLLM o TGI, pero esto es una suposicion no verificada.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| silkcompute/NemoChonk-Nano-95B-A7B-Preview-Uncensored | 95B totales / 6.7B activos | 1.048.576 tokens | no disponible | pesos y API no publicados (preview) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 6.7B activos | 1.048.576 tokens | no disponible | es el modelo base al que se referencia |
| Otros MoE de ~100B con pocos parametros activos (p. ej. variantes Mistral 5) | no disponible en la informacion | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base declarado, ya que no se aportan datos de benchmarks ni de otros modelos similares en las fuentes consultadas.

## Limitaciones y advertencias

- **No disponible aun**: la model card confirma que "Weights and API access are not live yet". No es posible descargar ni invocar el modelo a fecha de esta ficha.
- **Sin licencia declarada**: la licencia no esta disponible; no se puede asumir uso comercial sin verificacion previa con el autor.
- **Solo ingles**: los tags declaran unicamente `en`, por lo que no hay soporte multilingue garantizado.
- **Riesgo de alucinacion**: como todo modelo de lenguaje de gran tamano, puede generar contenido incorrecto que parezca plausible; la ausencia de benchmarks impide cuantificar su fiabilidad.
- **Abliteration y contenido**: al tratarse de una version "uncensored" y "abliterated", es esperable que el modelo no rechace solicitudes que los modelos alineados si rechazarian. Esto conlleva riesgo de generar contenido danino, ilegal o fraudulento segun el contexto de uso. Se recomienda supervision humana, filtros externos y evaluacion especifica antes de produccion.
- **Sesgos**: no hay informacion sobre la composicion del dataset ni evaluaciones de sesgo. Las variantes abliterated suelen presentar mayor tendencia a reproducir contenido estereotipado o sesgado al reducirse los mecanismos de rechazo.
- **Contexto extenso**: aunque el contexto anunciado es de 1.048.576 tokens, no hay datos sobre la calidad de recuperacion en posiciones intermedias (efecto "lost in the middle") ni sobre el coste de KV cache.
- **Sin benchmarks**: no existe ninguna medicion publica de rendimiento, lo que dificulta comparar con alternativas.
- **Estado de desarrollo**: el modelo se etiqueta como "Preview", lo que implica cambios o retirada sin aviso.

## Enlaces

- Repo en Hugging Face: https://huggingface.co/silkcompute/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Modelos activos de Silk Compute: https://silkcompute.com/models
- Documentacion de inicio rapido: https://silkcompute.com/docs/quickstart
- Documentacion del CLI: https://silkcompute.com/docs/cli
- Perfil de Silk Compute en Hugging Face: https://huggingface.co/silkcompute
- Endpoint de API (no activo aun): https://api.silkcompute.com
