# Solstice-AI/DeepSeek-V4.1-Flash-UNCENSORED-Protium-GGUF

## Resumen

DeepSeek-V4.1-Flash-UNCENSORED-Protium-GGUF es una distribucion cuantizada en formato GGUF del modelo DeepSeek-V4.1-Flash, un transformer causal de tipo Mixture of Experts (MoE) desarrollado originalmente por DeepSeek AI. Solstice-AI publica esta version con tres modificaciones principales: una abliteracion a nivel de pesos que elimina los vectores de rechazo del modelo base, la integracion de vision multimodal mediante un proyector DeepSeek-ViT, y una capa de plantilla de chat llamada Protium-1.0 que implementa modos de razonamiento dinamico y convergencia multiagente.

El modelo conserva la arquitectura de frontera del original: 552.000 millones de parametros totales distribuidos en 384 expertos enrutados (top-6 activos) mas un experto compartido, con conexiones hiper-residuales de 4 canales, atencion dispersa CSA2 y tablas de memoria n-grama Engram. La ventana de contexto alcanza 1.048.576 tokens mediante factor YaRN 16, lo que permite procesar codebases completos o archivos documentales extensos en una sola pasada.

La relevancia de esta ficha radica en que combina un modelo de escala frontier con un empaquetado practico para llama.cpp, Ollama, vLLM y SGLang, e incluye capacidades de vision y modos de razonamiento configurables desde la plantilla Jinja. No obstante, el tamano de los shards (entre 396 GB y 473 GB) lo situa fuera del alcance de hardware de consumo, y la naturaleza "uncensored" implica riesgos de seguridad que deben evaluarse antes de cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE (384 expertos enrutados, top-6 activos + 1 experto compartido), atencion dispersa CSA2, Hyper-Connections de 4 canales, Engram n-gram memory |
| Parametros totales | 748.494.684.784 (748,5 B) segun safetensors del repo; la model card declara 552 B en el backbone MoE |
| Parametros activos | 8 B a 16 B por token (top-6 expertos + compartido) |
| Longitud de contexto | 1.048.576 tokens (1M) via YaRN RoPE factor 16 |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (GGUF); el modelo base FP8 esta disponible en el repo de origen |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT declarada en la model card (`license: mit`), aunque la metadata de Hugging Face indica `license: other` con `license_name: mit` y el badge del README menciona "DeepSeek License" |
| Formato de pesos | GGUF sharded (3 shards Q4_K_M, 4 shards Q8_0) + `mmproj-BF16.gguf` para vision + `chat_template.jinja` |

## Arquitectura y entrenamiento

El modelo base es un decoder transformer con arquitectura Mixture of Experts de 552.000 millones de parametros, con 384 expertos enrutados de los que se activan los 6 mejores por token, mas un experto compartido siempre activo. Incorpora conexiones hiper-residuales de 4 canales, atencion dispersa CSA2 y tablas de busqueda de memoria n-grama Engram. La ventana de 1M tokens se logra con YaRN RoPE factor 16. La model card menciona decodificacion especulativa DSpark como capacidad preservada tras la abliteracion. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La modificacion principal de Solstice-AI es la abliteracion a nivel de pesos: se eliminan quirurgicamente los vectores de direccion de rechazo en los bloques del transformer, lo que segun el autor produce 0% de rechazos en suites de estres sin degradar MMLU, razonamiento matematico, codigo agentico ni decodificacion especulativa. Sobre esta base se anade Protium-1.0, una arquitectura cognitiva implementada en `chat_template.jinja` que incluye el motor Proteus Dynamic Adaptive Engine `[L10]` (por defecto), anclaje de objetivo forward-only, y modos multiagente `[swarm]` (exploracion de hipotesis en 20 perspectivas) y `[council]` (paneles de red-team adversarial). La integracion de vision se realiza mediante el proyector `DeepSeek-V4.1-Flash-mmproj-BF16.gguf` de 0,91 GB.

## Capacidades

- Generacion de texto y razonamiento de nivel frontier, con modos de razonamiento dinamico configurables desde la plantilla de chat.
- Codificacion agentica y razonamiento matematico, preservados tras la abliteracion segun el autor.
- Vision multimodal: procesamiento de imagenes de alta resolucion, auditoria de diagramas tecnicos, OCR y flujos de agentes GUI mediante el proyector mmproj.
- Decodificacion especulativa DSpark, que acelera la generacion manteniendo la calidad.
- Contexto de 1M tokens para codebases completos, archivos documentales y sesiones multiagente prolongadas.
- Modos de convergencia multiagente: `[swarm]` para exploracion de hipotesis en 20 perspectivas y `[council]` para paneles adversariales de red-team.
- Soporte multilingue limitado a ingles y chino.
- Compatibilidad con llama.cpp, Ollama, vLLM y SGLang, con endpoints compatibles.
- Ausencia de rechazos por alineacion (0% de refusal en suites de estres segun el autor).

## Casos de uso

- Investigacion de seguridad y analisis de penetracion de sistemas: el modelo, al no aplicar rechazos por alineacion, permite explorar escenarios adversariales y verificar logica de explotacion en entornos controlados de laboratorio, con la ventaja de su contexto de 1M tokens para cargar informes completos de auditoria.
- Red-team adversarial automatizado: el modo `[council]` de Protium-1.0 permite configurar paneles de perspectivas enfrentadas para generar y criticar hipotesis de ataque, adecuado para equipos de seguridad que necesitan cobertura amplia de vectores.
- Auditoria de arquitectura de diagramas tecnicos: gracias al proyector de vision, el modelo puede recibir imagenes de diagramas de red o de infraestructura y generar analisis detallados, util en revisiones de diseno y documentacion tecnica.
- Analisis de codebases completos: con 1M tokens de contexto, es posible cargar un repositorio entero y realizar revisiones de seguridad, refactorizaciones o busquedas de patrones sin truncar el codigo, algo inviable en modelos con ventanas de 32K o 128K.
- Escritura creativa sin restricciones: para proyectos editoriales que requieren explorar temas sensibles sin filtros moralizantes, el modelo ofrece generacion sin disclaimers ni hedging conversacional.
- Agentes autonomos de multiples pasos: la combinacion de tool calling, contexto largo y modos de razonamiento dinamico permite construir pipelines de agentes que mantienen estado durante sesiones prolongadas, por ejemplo en automatizacion de tareas de investigacion.
- OCR y extraccion de datos de documentos escaneados: el proyector de vision permite procesar imagenes de documentos y extraer texto estructurado, util en digitalizacion de archivos y pipelines de ingestion de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card afirma que la abliteracion preserva "100% de MMLU, razonamiento matematico, codificacion agentica y decodificacion especulativa DSpark", pero no proporciona cifras concretas de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion. Tampoco se ofrecen comparaciones cuantitativas con el modelo base sin abliterar.

## Requisitos de hardware

- VRAM/RAM estimada para Q4_K_M: aproximadamente 396,83 GB de pesos, con un presupuesto practico de 450 GB o mas.
- VRAM/RAM estimada para Q8_0: aproximadamente 473,07 GB de pesos, con un presupuesto practico de 540 GB o mas.
- Proyector de vision mmproj-BF16: 0,91 GB adicionales, incluidos en el host.
- GPU recomendadas: 8x A100 80GB o 8x H100 80GB para Q4_K_M; 4x H200 141GB o sistemas duales Grace Hopper / GB200.
- No cabe en GPU de consumo (RTX 4090, 3090, etc.) ni en configuraciones de una o dos GPU de 24 GB.
- Opciones de despliegue: llama.cpp (carga de shards nativa), Ollama, vLLM, SGLang; endpoints compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion especulativa DSpark deberia mejorar el throughput respecto a decodificacion autoregresiva estandar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-UNCENSORED-Protium (este) | 552 B MoE (748,5 B en safetensors) | 1M | MIT declarada (metadata: other) | GGUF sharded | Abliterado, vision, Protium-1.0 |
| DeepSeek-V4.1-Flash (base) | 552 B MoE | 1M | DeepSeek License | Safetensors, FP8 | Modelo original de DeepSeek AI, con alineacion estandar |
| DeepSeek-V4.1-Flash-UNCENSORED-FP8 | 552 B MoE | 1M | MIT declarada | FP8 safetensors | Version intermedia de Solstice-AI, sin cuantizacion GGUF ni plantilla Protium |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. La comparativa se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- La abliteracion elimina los rechazos por alineacion, lo que implica que el modelo puede generar contenido danino, ilegal o eticamente problematico sin advertencia. No es adecuado para aplicaciones de cara al publico sin capas adicionales de moderacion.
- Riesgo elevado de alucinacion, especialmente en contextos de 1M tokens donde la atencion puede diluirse; no se han publicado evaluaciones de fidelidad en ventanas largas.
- Sesgos conocidos: no se documentan en la model card; el entrenamiento original de DeepSeek puede arrastrar sesgos de los datos en ingles y chino.
- Limitacion linguistica: solo ingles y chino; el rendimiento en castellano no esta evaluado y probablemente sea inferior.
- Ambiguedad de licencia: la model card declara MIT, pero la metadata de Hugging Face indica `license: other` con `license_name: mit`, y el badge del README menciona "DeepSeek License". Antes de uso comercial conviene verificar los terminos reales con el autor.
- El tamano del repo (935 GB) y de los shards (396-473 GB) hace inviable el despliegue en infraestructura modesta; requiere clusters multi-GPU.
- La plantilla Protium-1.0 introduce modos de razonamiento que pueden incrementar el consumo de tokens y la latencia si no se configuran adecuadamente.
- No hay garantias de que la abliteracion preserve todas las capacidades del modelo base; la afirmacion del autor sobre preservacion del 100% de MMLU no esta respaldada con cifras publicas.
- El modelo esta marcado como "uncensored" y "dealigned"; su uso en produccion puede violar politicas de plataformas y acarrear responsabilidad legal segun la jurisdiccion.

## Enlaces

- Hugging Face: https://huggingface.co/Solstice-AI/DeepSeek-V4.1-Flash-UNCENSORED-Protium-GGUF
- Modelo base FP8: https://huggingface.co/Solstice-AI/DeepSeek-V4.1-Flash-UNCENSORED-FP8
- DeepSeek AI (organizacion original): https://huggingface.co/deepseek-ai
- DealignAI (abliteracion): https://huggingface.co/dealignai
- Solstice-AI (organizacion): https://huggingface.co/Solstice-AI
