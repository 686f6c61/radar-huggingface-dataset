# netprojects/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es una compilación cuantizada en formato GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por NetProjects el 5 de diciembre de 2026. El modelo base es un transformer de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen (Alibaba), con 35 000 millones de parámetros nominales (A3B indica aproximadamente 3000 millones de parámetros activos por token) y capacidades multimodales de entrada imagen-texto. Esta versión GGUF está pensada para su uso con llama.cpp, lo que permite ejecutar el modelo en hardware de consumo y estaciones de trabajo sin GPU de datacenter.

La publicación destaca por su enfoque de cuantización dinámica por tensor: cada tensor recibe un tipo de cuantización distinto según su sensibilidad, siguiendo el esquema de Unsloth para este modelo pero aplicado sobre pesos BF16 e imatrix propios. El archivo recomendado, Q4_K_XL, ocupa 38,8 GB y presenta una divergencia KL (KLD) de 0,0236 frente a Q8_0, un 59 % inferior a la del Q4_K_M estándar (0,0581) con un tamaño ligeramente mayor. Esto lo hace relevante para quienes necesitan la máxima fidelidad posible en 4 bits sin renunciar a la multimodalidad.

El repositorio incluye además el proyector multimodal mmproj en BF16 (0,9 GB) compatible con todos los archivos, y el autor publica variantes MLX para Apple Silicon. La licencia es Apache 2.0, igual que el modelo original, y el pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal (image-text-to-text) |
| Parametros totales | 56 376 690 560 (según safetensors del modelo base); nominal 35B (A3B) |
| Parametros activos | Aproximadamente 3000 millones por token (según nomenclatura A3B) |
| Longitud de contexto | 32 768 tokens en el ejemplo de ejecución de la model card (no se especifica el máximo del modelo base) |
| Tipos de cuantizacion | Q4_K_XL (recomendado); el autor menciona builds MLX de 2.5, 3, 4, 5, 6 y 8 bits como variantes separadas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal mmproj en BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con aproximadamente 35 000 millones de parámetros nominales y unos 3000 millones activos por token, según la nomenclatura A3B. La cifra real de parámetros en safetensors asciende a 56 376 690 560, lo que sugiere que el recuento nominal excluye ciertos componentes o sigue una convención distinta a la del total almacenado. El pipeline image-text-to-text confirma que el modelo acepta entradas de imagen además de texto, con un proyector multimodal separado (mmproj) que se carga junto al modelo principal en llama.cpp.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card de esta compilación GGUF no documenta esos detalles y se limita al proceso de cuantización. La innovación técnica destacable de esta publicación es la cuantización dinámica por tensor: los pesos BF16 se convierten con el conversor de llama.cpp, se calcula una importance matrix propia sobre 300 × 512 tokens de calibración general y se aplica el layout dinámico de Unsloth leído de sus cabeceras, todo con llama.cpp estándar. Cada archivo se midió contra un build estándar del mismo tipo para verificar que se mantiene más cerca del original.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Descripción y comprensión de imágenes (pipeline image-text-to-text, con proyector mmproj BF16).
- Soporte de tool calling: la model card indica que cada archivo pasó una comprobación con llama-server que incluye una llamada a herramienta.
- Capacidades multimodales de entrada imagen-texto, no se documenta salida de imagen ni audio.
- Ejecución local mediante llama.cpp con soporte de plantillas Jinja (--jinja) para formateo de chat.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no documentado en la información disponible.

## Casos de uso

- Asistente conversacional local con contexto largo: con 32 768 tokens de ventana en la configuración de ejemplo, el modelo puede mantener conversaciones multi-turno con historial extenso o documentos largos adjuntos, ejecutándose en una estación de trabajo con una sola GPU de 48 GB o en configuraciones de 24 GB con cuantizaciones menores.
- Análisis de documentos con imágenes: el proyector mmproj permite procesar capturas de pantalla, diagramas o páginas escaneadas junto con texto, útil para extracción de información de facturas, informes o interfaces de usuario.
- Automatización de agentes con tool calling: la compatibilidad con plantillas Jinja y la verificación de llamadas a herramientas en llama-server permiten integrar el modelo en flujos de agente que invocan APIs, bases de datos o funciones locales.
- Desarrollo y depuración de código en local: el modelo puede asistir en generación y revisión de código dentro de un IDE o pipeline, sin enviar datos a servicios externos, gracias a la ejecución con llama.cpp.
- Prototipado de aplicaciones multimodales sin GPU de datacenter: el archivo Q4_K_XL de 38,8 GB más 0,9 GB de proyector cabe en GPUs de consumo de gama alta (por ejemplo, RTX 4090 de 24 GB no es suficiente para el archivo completo; se requiere una GPU de 48 GB o reparto entre varias), lo que permite validar productos de visión-lenguaje en hardware asequible.
- Investigación en cuantización: el repositorio publica métricas de KLD y coincidencia de token superior frente a Q8_0, lo que lo convierte en un caso de estudio útil para evaluar el impacto de la cuantización dinámica por tensor en modelos MoE multimodales.
- Despliegue en Apple Silicon: las variantes MLX LayerFit del mismo autor (2.5 a 8 bits) permiten ejecutar el modelo en Macs con memoria unificada, útil para equipos de desarrollo sin GPU dedicada.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Sí incluye métricas de fidelidad de cuantización:

| Metrica | Q4_K_XL | Q4_K_M estandar |
|---|---|---|
| Tamano | 38,8 GB | 36,0 GB |
| KLD (divergencia KL frente a Q8_0) | 0,0236 | 0,0581 |
| Misma token superior | 93,8% | No disponible |
| KLD vs estandar | 59% inferior | Referencia |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_XL ocupa 38,8 GB y el proyector mmproj 0,9 GB; se necesita al menos 40 GB de VRAM o memoria unificada para cargar el modelo completo con overhead de contexto. Con cuantizaciones menores (variantes MLX de 2.5 a 4 bits) el requisito baja, aunque no se detallan sus tamaños.
- GPU recomendadas: A100 80 GB, H100, RTX A6000 (48 GB), L40S (48 GB) o dos GPUs de 24 GB con reparto de capas (--ngl). Una RTX 4090 de 24 GB no puede alojar el Q4_K_XL completo en VRAM; requeriría offload parcial a RAM del sistema.
- Cabe en GPU de consumo: solo con cuantizaciones más agresivas o con offload parcial; el Q4_K_XL no cabe en una única GPU de consumo de 24 GB.
- Opciones de despliegue: llama.cpp (llama-server, probado con build b12974), Ollama y otros frontends compatibles con GGUF; para Apple Silicon, las variantes MLX LayerFit del mismo autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GGUF (netprojects) | 56,4B totales, ~3B activos | 32 768 en ejemplo | GGUF Q4_K_XL | Apache 2.0 | Cuantización dinámica por tensor, KLD 0,0236 |
| Qwen4-35B-A3B (original) | 56,4B totales, ~3B activos | No disponible | Safetensors BF16 | Apache 2.0 | Modelo base multimodal |
| unsloth/Qwen4-35B-A3B-GGUF | 56,4B totales, ~3B activos | No disponible | GGUF (layout dinámico) | Apache 2.0 | Referencia de layout usada por netprojects |
| Qwen4-35B-A3B-LayerFit-MLX (netprojects) | 56,4B totales, ~3B activos | No disponible | MLX 2.5-8 bits | Apache 2.0 | Variantes para Apple Silicon |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes más allá de las métricas de fidelidad de cuantización.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo base ni sobre su comportamiento en dominios sensibles; se recomienda evaluación propia antes de uso en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; la cuantización Q4_K_XL introduce además una divergencia KL de 0,0236 frente a Q8_0, con un 6,2 % de tokens superiores distintos, lo que puede afectar a tareas de alta precisión.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento multilingüe sin evaluación previa.
- El contexto máximo del modelo base no se especifica; el ejemplo usa 32 768 tokens, pero no se confirma que sea el límite superior.
- La licencia Apache 2.0 permite uso comercial, pero el autor declara no estar afiliado a Alibaba ni al equipo Qwen; conviene revisar la licencia del modelo base por si hubiera condiciones adicionales.
- El modelo requiere hardware con al menos 40 GB de VRAM o memoria unificada para el archivo recomendado; en GPUs de 24 GB es necesario offload parcial, lo que degrada la latencia.
- La model card solo verifica un archivo (Q4_K_XL) con comprobaciones básicas de texto, tool call e imagen; no hay validación exhaustiva de calidad en tareas complejas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de su robustez en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Layout de cuantización de referencia (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Variantes MLX LayerFit 2.5 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-2.5bit
- Variantes MLX LayerFit 3 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit
- Variantes MLX LayerFit 4 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Variantes MLX LayerFit 5 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit
- Variantes MLX LayerFit 6 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-6bit
- Variantes MLX LayerFit 8 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-8bit
- Sitio del autor: https://netprojects.com
