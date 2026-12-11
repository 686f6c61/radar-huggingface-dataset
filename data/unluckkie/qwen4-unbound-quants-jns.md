# Unluckkie/Qwen4-Unbound-Quants-JNS

## Resumen

Qwen4-35B-A3B-Unbound-Quants-JNS es un conjunto de cuantizaciones en formato `.jns` del modelo base nokeepai/Qwen4-35B-A3B-Unbound, una variante "uncensored" del Qwen4-35B-A3B de Alibaba. El autor de la conversión es Unluckkie, que adapta los pesos al motor de inferencia Janas (y su variante Brebus), ambos desarrollados por prabanta-dev. No se trata de un modelo nuevo, sino de una redistribución cuantizada a Q4_K_M con empaquetado de tensores nativo de Janas, cabezas MTP actualizadas y soporte de visión mediante un proyector multimodal separado.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.800 millones activos por token, 256 expertos con enrutamiento top-8 y una ventana de contexto nativa de 1 millón de tokens. La arquitectura híbrida combina atención dispersa (GDN más atención completa dispersa) y una tabla n-gram PLE, lo que según el autor mantiene contenido el coste de la caché KV en contextos extremos.

La relevancia de esta ficha es doble: por un lado documenta una de las primeras distribuciones prácticas de Qwen4 en formato Janas, un ecosistema de inferencia alternativo a llama.cpp; por otro, advierte de que el modelo base ha eliminado las capas de rechazo, lo que lo hace inadecuado para despliegues directos sin moderación propia. El repositorio tiene 86 descargas y ningún "like" en el momento de la consulta, lo que sugiere una adopción todavía muy temprana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (256 expertos, top-8), híbrida GDN + atención completa dispersa, con tabla n-gram PLE y cabezas MTP |
| Parametros totales | 35B (según model card); el campo safetensors del repo indica 446.571.248, dato inconsistente con la model card |
| Parametros activos | ~3,8B |
| Longitud de contexto | 1M tokens (nativo) |
| Tipos de cuantizacion | Q4_K_M en formato `.jns`; proyector de visión en BF16 (GGUF) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.jns` (Janas nativo), `mmproj-BF16.gguf` para visión; no compatible con GGUF estándar |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 256 expertos y enrutamiento top-8, del que se activan unos 3,8B parámetros por token. La model card describe una arquitectura híbrida que combina GDN (probablemente una variante de atención lineal o de estado recurrente) con atención completa dispersa, complementada por una tabla n-gram PLE. Esta combinación es la que, según el autor, permite ofrecer 1M de contexto con un crecimiento contenido de la caché KV, lo que hace viable el procesamiento de documentos largos en hardware local.

La conversión de Unluckkie aplica un perfil Q4_K_M con empaquetado de tensores nativo de Janas e incluye las cabezas MTP (Multi-Token Prediction) actualizadas de Qwen en el bloque `blk.40`, empaquetadas en un fichero separado de 498 MB para decodificación especulativa. El autor declara ganancias de entre el 15 % y el 22 % en velocidad de decodificación especulativa gracias a estas cabezas. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base; la model card de esta conversión no los detalla.

Cabe señalar que la variante "Unbound" de Nokeepai elimina las políticas de rechazo del Qwen4 original y no reincorpora ninguna capa de seguridad, lo que constituye una decisión de alineación deliberada que afecta directamente al comportamiento del modelo.

## Capacidades

- Generación de texto en inglés con ventana de contexto de hasta 1M tokens.
- Razonamiento multi-paso y procesamiento de documentos largos gracias a la atención dispersa.
- Capacidades de visión nativas mediante el proyector `mmproj-BF16.gguf`: interpretación de imágenes y documentos escaneados.
- Decodificación especulativa mediante cabezas MTP, con una mejora declarada del 15-22 % en velocidad.
- Generación de código y matemáticas: no confirmado explícitamente en la información disponible, aunque es esperable en un modelo Qwen4 de esta familia.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso autónomo: no disponible en la información proporcionada.
- Multilingüismo: limitado al inglés según el campo `language` de la model card.
- Modo "uncensored": el modelo sigue instrucciones dañinas que el Qwen4 estándar rechaza, sin capa de seguridad añadida.

## Casos de uso

- Procesamiento de documentación técnica extensa: con 1M de tokens de contexto y atención dispersa, el modelo puede ingerir manuales completos, bases de código o expedientes y responder preguntas sobre ellos sin fragmentación.
- Análisis de imágenes y documentos escaneados: el proyector de visión BF16 permite extraer información de capturas, diagramas o PDFs rasterizados en flujos de digitalización.
- Investigación sobre alineación y seguridad: al ser una variante sin capas de rechazo, resulta útil para estudiar comportamientos de modelos sin RLHF de seguridad, siempre en entornos controlados y con las salvaguardas adecuadas.
- Generación de código en pipelines internos: si se confirma el soporte de tool calling, podría integrarse en flujos de CI/CD para revisión automática o generación de tests; conviene validarlo antes de producción.
- Asistentes de análisis de datos con contexto largo: la ventana de 1M tokens permite mantener en memoria series de resultados, logs o trazas completas durante una sesión de análisis.
- Despliegue local en hardware de gama alta: al ser una cuantización Q4_K_M de un MoE con 3,8B activos, el coste por token es contenido y permite servir el modelo en estaciones de trabajo con GPU de 24-48 GB.
- Experimentación con motores de inferencia alternativos: sirve como banco de pruebas para Janas y Brebus frente a llama.cpp u otros runners, evaluando rendimiento de decodificación especulativa con MTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta la mejora relativa de velocidad de decodificación especulativa con MTP (+15-22 %) y no incluye cifras de MMLU, HumanEval, GSM8K ni comparativas cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: el fichero principal Q4_K_M ocupa 36 GB, por lo que se necesita al menos esa cantidad de memoria (GPU o GPU+RAM) para cargarlo; el proyector de visión añade 903 MB y el drafter MTP 498 MB.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para carga completa en VRAM. Una RTX 4090 (24 GB) no puede alojar el modelo completo en GPU y requeriría offloading a RAM del sistema.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB sin descarga parcial a memoria del sistema, lo que degradaría la latencia.
- Opciones de despliegue: exclusivamente Janas o Brebus (formato `.jns`). No es compatible con llama.cpp, Ollama, LM Studio, vLLM ni TGI según advierte el autor.
- Latencia y throughput: no disponibles de forma absoluta; solo se declara la mejora relativa del 15-22 % con decodificación especulativa MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound (este, Q4_K_M `.jns`) | 35B | ~3,8B | 1M | Apache-2.0 | `.jns` (Janas/Brebus) | Hugging Face, 86 descargas |
| Qwen4-35B-A3B (base oficial) | 35B | ~3,8B | 1M | Apache-2.0 | safetensors, GGUF (esperado) | Ecosistema estándar |
| nokeepai/Qwen4-35B-A3B-Unbound (base sin cuantizar) | 35B | ~3,8B | 1M | Apache-2.0 | safetensors | Hugging Face |

La comparativa con modelos de otros fabricantes (Llama, Mistral, DeepSeek) no está disponible en la información proporcionada. La diferencia clave frente al Qwen4 estándar es la eliminación de las capas de rechazo y el formato propietario `.jns`, que restringe el despliegue al ecosistema Janas/Brebus.

## Limitaciones y advertencias

- Ausencia total de capa de seguridad: el modelo sigue instrucciones dañinas que el Qwen4 estándar rechaza. No debe exponerse a usuarios finales sin moderación propia.
- Riesgo elevado de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks que permitan estimar la tasa de errores factuales.
- Idiomas: solo inglés declarado; el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Formato propietario: los ficheros `.jns` no cargan en llama.cpp, Ollama, LM Studio, vLLM ni TGI, lo que limita la portabilidad y el soporte de herramientas.
- Inconsistencia en los metadatos: el campo safetensors del repo indica 446.571.248 parámetros, muy alejado de los 35B declarados en la model card; conviene verificar la integridad de los pesos antes de usarlos en producción.
- Adopción muy baja: 86 descargas y ningún "like" reducen la validación comunitaria y el soporte disponible.
- Licencia Apache-2.0: permite uso comercial, pero la responsabilidad sobre el contenido generado y el cumplimiento normativo recaen íntegramente en el desplegador.
- Fecha de creación futura (2026-12-11): el repositorio parece publicado con antelación a la fecha actual, lo que puede indicar metadatos inconsistentes o un entorno de pruebas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Unluckkie/Qwen4-Unbound-Quants-JNS
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Motor Janas: https://github.com/prabanta-dev/janas
- Motor Brebus: https://github.com/prabanta-dev/brebus
