# Solstice-AI/DeepSeek-V4.1-Flash-UNCENSORED-Protium-GGUF

## Resumen

DeepSeek-V4.1-Flash-UNCENSORED-Protium-GGUF es una distribucion cuantizada en formato GGUF del modelo DeepSeek-V4.1-Flash, un transformer decoder de tipo Mixture-of-Experts (MoE) desarrollado originalmente por DeepSeek AI. La version publicada por Solstice-AI incorpora una abliteracion permanente a nivel de pesos realizada por DealignAI, que elimina los vectores de direccion de rechazo en los bloques del transformer, y anade la arquitectura cognitiva Protium-1.0 integrada en la plantilla de chat.

El modelo cuenta con 748.494.684.784 parametros totales (552B segun la model card, discrepancia atribuible a la contabilidad de expertos enrutados), 384 expertos enrutados mas un experto compartido, y una ventana de contexto de 1.048.576 tokens mediante YaRN con factor RoPE 16. Incluye soporte multimodal de vision a traves del proyector `mmproj-BF16` basado en DeepSeek-ViT.

Es relevante ahora porque ofrece capacidad de razonamiento frontier con contexto de un millon de tokens en un formato ejecutable con llama.cpp, Ollama, vLLM y SGLang, sin restricciones de rechazo conversacional, lo que lo orienta a investigacion de seguridad, analisis adversarial y escritura creativa sin filtros. El repo pesa 935 GB y los pesos se distribuyen en shards GGUF de Q4_K_M y Q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder MoE (DeepSeek-V4.1-Flash), 384 expertos enrutados + 1 experto compartido, atencion dispersa CSA2, Hyper-Connections de 4 canales, tablas de memoria n-gram Engram |
| Parametros totales | 748.494.684.784 (según safetensors); 552B según model card |
| Parametros activos | 8B a 16B por token (top-6 expertos enrutados + experto compartido) |
| Longitud de contexto | 1.048.576 tokens (1M) mediante YaRN, factor RoPE 16 |
| Tipos de cuantizacion | Q4_K_M, Q8_0, FP8 (modelo base), BF16 (proyector de vision) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | MIT (segun campo de licencia de Hugging Face); la model card indica "other" con license_name mit y badge "DeepSeek License" |
| Formato de pesos | GGUF (sharded), safetensors en el modelo base FP8 |

## Arquitectura y entrenamiento

El modelo es un decoder causal de tipo Mixture-of-Experts con 552B parametros totales y 384 expertos enrutados, de los cuales se activan los top-6 por token junto con un experto compartido, resultando en 8B a 16B parametros activos por token. Incorpora atencion dispersa CSA2, Hyper-Connections de 4 canales y tablas de memoria de lookup n-gram Engram. La ventana de contexto nativa se extiende a 1.048.576 tokens mediante YaRN con factor 16. La decodificacion especulativa DSpark forma parte de las capacidades preservadas tras la abliteracion.

Sobre el entrenamiento original de DeepSeek-V4.1-Flash no se proporcionan en la informacion disponible datos de numero de tokens, composicion del dataset ni detalles de RLHF o DPO. La publicacion de Solstice-AI aplica una abliteracion permanente a nivel de pesos (eliminacion quirurgica de vectores de direccion de rechazo en los bloques del transformer) realizada por DealignAI, y anade la arquitectura cognitiva Protium-1.0 integrada en `chat_template.jinja`, con el motor Proteus Dynamic Adaptive Engine `[L10]`, anclaje de objetivo forward-only y modos multiagente `[swarm]` (exploracion de hipotesis en 20 perspectivas) y `[council]` (paneles adversariales de red-team).

## Capacidades

- Generacion de texto y razonamiento dinamico con modo cognitivo Protium-1.0 y cero cuotas de razonamiento forzadas.
- Razonamiento matematico y codigo agentico, segun la model card preservados al 100% tras la abliteracion.
- Capacidad multimodal de vision mediante el proyector `DeepSeek-V4.1-Flash-mmproj-BF16.gguf` (0,91 GB): procesamiento de imagenes de alta resolucion, auditoria de diagramas tecnicos, OCR y flujos de agente GUI.
- Soporte de tool calling y function calling (mencionado de forma implicita en las capacidades agenticas).
- Razonamiento multi-paso y sistemas de agentes autonomos.
- Decodificacion especulativa DSpark para acelerar la inferencia.
- Multilingue limitado a ingles y chino.
- Ausencia de rechazos conversacionales (0% de rechazo segun la model card en suites de estres de benchmark), sin avisos moralizantes ni hedging.
- Modos multiagente `[swarm]` y `[council]` para exploracion de hipotesis y paneles adversariales.

## Casos de uso

- Investigacion de seguridad y analisis de penetracion de sistemas: el modelo, sin rechazos, permite analizar vectores de ataque, revisar configuraciones inseguras y razonar sobre escenarios adversariales sin bloqueos conversacionales.
- Verificacion de logica adversarial: el modo `[council]` permite construir paneles de red-team que contrastan hipotesis y detectan fallos de razonamiento en pipelines de decision.
- Auditoria de arquitectura de software a gran escala: con 1M tokens de contexto puede cargar un codebase completo o un archivo documental entero y razonar sobre dependencias, patrones y deuda tecnica.
- Agentes autonomos de larga duracion: la ventana de 1M tokens permite mantener dias de interacciones multiagente en memoria, con tool calling para actuar sobre APIs y sistemas externos.
- Escritura creativa sin restricciones: generacion de narrativa y contenido sin filtros de moralizacion, util para investigacion de alineacion y estudios de sesgo.
- Automatizacion de agentes GUI y OCR: el proyector de vision permite interpretar capturas de pantalla, diagramas tecnicos y documentos escaneados, integrándose en flujos de automatizacion de interfaz.
- Analisis de documentacion tecnica multimodal: combinacion de vision y contexto largo para procesar manuales con diagramas, tablas y texto extenso en una sola pasada.
- Despliegue en produccion con llama.cpp, Ollama, vLLM o SGLang: los shards GGUF Q4_K_M (~396,83 GB) permiten servir el modelo en clusters multi-GPU con presupuesto de memoria de ~450 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card afirma preservar el 100% de MMLU, razonamiento matematico, codigo agentico y decodificacion especulativa DSpark tras la abliteracion, y un 0% de rechazo en suites de estres, pero no aporta cifras concretas.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q4_K_M requiere ~450 GB o mas de memoria combinada; Q8_0 requiere ~540 GB o mas. El proyector de vision BF16 (0,91 GB) se suma al host.
- GPU recomendadas: 8x A100 80GB o 8x H100 80GB para Q4_K_M; 4x H200 141GB; sistemas duales Grace Hopper o GB200.
- No cabe en GPU de consumo: el tamano minimo de shard Q4_K_M es de 156,11 GB, por encima de la VRAM de cualquier GPU consumer actual (RTX 4090 24GB, etc.).
- Opciones de despliegue: llama.cpp, Ollama, vLLM, SGLang (soporte de sharding GGUF en llama.cpp).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks ni especificaciones de modelos alternativos comparables de la misma categoria (MoE frontier con contexto de 1M y vision).

## Limitaciones y advertencias

- La abliteracion elimina los rechazos de forma permanente: el modelo puede generar contenido danino, ilegal o eticamente problemático sin advertencia. No es apto para aplicaciones de cara al publico sin filtros externos.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la model card no aporta tasas de error.
- Idiomas limitados a ingles y chino; no hay soporte declarado de castellano.
- Discrepancia entre la licencia declarada en Hugging Face (MIT) y la model card (license: other con badge "DeepSeek License"): verificar los terminos reales antes de uso comercial.
- El modelo base es una modificacion no oficial de DeepSeek-V4.1-Flash; los pesos abliterados pueden degradar capacidades de seguridad y alineacion de forma no medida.
- El tamano de 935 GB y los requisitos de ~450-540 GB de memoria limitan el despliegue a infraestructura de cluster; no es viable en entornos de un solo nodo convencional.
- La arquitectura Protium-1.0 y los modos `[swarm]`/`[council]` se implementan en la plantilla Jinja, no en los pesos: su comportamiento depende del cliente que respete la plantilla.
- No se documentan sesgos especificos ni evaluaciones de robustez en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Solstice-AI/DeepSeek-V4.1-Flash-UNCENSORED-Protium-GGUF
- Modelo base FP8: https://huggingface.co/Solstice-AI/DeepSeek-V4.1-Flash-UNCENSORED-FP8
- Notas de reproduccion: https://huggingface.co/Solstice-AI/DeepSeek-V4.1-Flash-UNCENSORED-Protium-GGUF/tree/main/reproduce
- DeepSeek AI (organizacion base): https://huggingface.co/deepseek-ai
- DealignAI (abliteracion): https://huggingface.co/dealignai
- Solstice-AI (organizacion): https://huggingface.co/Solstice-AI
