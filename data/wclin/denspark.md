# wclin/DenSpark

## Resumen

DenSpark es un fine-tune multimodal de Qwen4-35B-A3B distribuido como un único archivo GGUF cuantizado en Q4_K_M. Lo publica el usuario wclin y combina tres LoRA sobre la base Unsloth UD-Q4_K_M: LPFchan Multilingual-Fix v3.2 (reparación de chino tradicional), Pi-Agent v4 (refuerzo de tool calling para agentes de código) y Baguvics langleak-fix v1.0 (corrección de fugas de idioma). El resultado es un modelo de 56.376.690.560 parámetros totales con arquitectura MoE (`qwen4exp`), 256 expertos con 8 activos más un experto compartido, y una ventana declarada de 1.048.576 tokens.

El modelo resuelve un problema muy concreto: obtener un GGUF "todo en uno" que mantenga las capacidades multimodales (texto + visión) del Qwen4 original mientras corrige tres debilidades habituales en el chino tradicional (mezcla simplificado/tradicional, fugas de idioma y fiabilidad en tool calling). Es relevante porque permite desplegar un MoE de ~35B activos en hardware consumer con llama.cpp y `--jinja`, sin necesidad de ensamblar LoRA por separado.

El autor advierte explícitamente de que la parte de razonamiento (etiquetas think) está parcialmente desactivada en esta versión, por lo que las tareas de razonamiento largo pueden ser incompletas; DenSpark2 está en pruebas para corregirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp`: 41 bloques, MoE con 256 expertos (8 activos) + experto compartido; atención híbrida (Gated-DeltaNet + atención completa cada 4 capas), sparse indexer (top_k=2048), Hyper-Connection, MTP draft head de 1 capa |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | No disponible de forma explícita; el nombre del modelo base indica ~3B activos (Qwen4-35B-A3B) |
| Longitud de contexto | 1.048.576 tokens (declarada) |
| Tipos de cuantizacion | Q4_K_M (GGUF `file_type=15`), imatrix de Unsloth (632 entradas / 93 chunks) |
| Idiomas soportados | No disponibles en los metadatos; la model card menciona chino tradicional, chino simplificado e inglés |
| Licencia | Apache-2.0 (los cuatro componentes: base y tres LoRA) |
| Formato de pesos | GGUF (archivo único de 35.184.586.816 bytes, ≈32,8 GiB, 912 tensores) + `mmproj-F16.gguf` (858 MiB) para visión |

## Arquitectura y entrenamiento

DenSpark no se entrena desde cero: es un "bake" de tres LoRA aplicados sobre `unsloth/Qwen4-35B-A3B-GGUF` en cuantización UD-Q4_K_M (dos shards fusionados). La LoRA A (LPFchan Multilingual-Fix v3.2, rank 37) modifica únicamente `output.weight` para corregir la mezcla de chino simplificado en respuestas en tradicional. La LoRA B (Pi-Agent v4) afecta a atención, Gated-DeltaNet y MLP del experto compartido, y refuerza el tool calling orientado a agentes de código. La LoRA C (Baguvics langleak-fix v1.0) toca 130 tensores para reducir fugas de idioma, especialmente en chino tradicional.

La arquitectura subyacente `qwen4exp` es un transformer MoE híbrido: combina capas Gated-DeltaNet (atención lineal) con capas de atención completa cada 4 bloques, usa un sparse indexer con top_k=2048 y añade Hyper-Connection y una cabeza MTP de 1 capa para decodificación especulativa. El chat template Jinja (~11,6 KB) va embebido y se aplica automáticamente con `llama.cpp --jinja`. El autor aporta la configuración de muestreo recomendada: temp=1.0, top_k=20, top_p=0.95.

## Capacidades

- Generación de texto y razonamiento en modo thinking (etiquetas think), aunque el autor advierte de que esta versión tiene el thinking parcialmente desactivado y puede producir estructuras de razonamiento incompletas.
- Capacidad multimodal nativa: entrada de texto, imágenes y vídeo; requiere el archivo `mmproj-F16.gguf` adjunto al repositorio.
- Tool calling y function calling reforzados mediante la LoRA Pi-Agent v4, orientados a agentes de terminal y de código.
- Soporte de agentes y razonamiento multi-paso (tags `agentic`, `terminal-bench`).
- Multilingüismo con foco en chino tradicional, chino simplificado e inglés; el fix de langleak reduce fugas entre idiomas.
- Optimización de eficiencia de tokens ("efficient-thinking", "token-efficient") para reducir el coste de razonamiento.

## Casos de uso

- Atención al cliente en chino tradicional: el modelo puede gestionar conversaciones multi-turno con ventana de 1.048.576 tokens y respuestas en tradicional coherente gracias a la LoRA LPFchan, lo que evita el defecto típico de mezclar simplificado en producción.
- Agentes de terminal y automatización de DevOps: el refuerzo Pi-Agent v4 y el soporte de tool calling permiten encadenar comandos, leer salidas y decidir siguientes pasos en pipelines multi-paso.
- Asistentes de código en IDE: integrable vía llama.cpp o vLLM con `--jinja` para aplicar el chat template embebido y ejecutar function calling sobre herramientas de edición y compilación.
- Análisis de documentos con imágenes: al ser multimodal con `mmproj-F16.gguf`, puede extraer información de capturas, diagramas o documentos escaneados junto con texto de contexto largo.
- Traducción y normalización simplificado → tradicional: el bake corrige la conversión y la fuga de idioma, útil en localización editorial o generación de documentación en tradicional.
- Procesamiento de repositorios largos: la ventana de 1M tokens permite resumir o auditar codebases completos en una sola pasada, con la salvedad de que el thinking está parcialmente desactivado.
- Despliegue local en estación de trabajo: en un M4 Pro de 48 GB el autor reporta 43–51 tokens/s en pruebas de humo con la versión de doble LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente pruebas internas: 4 sondas × 8/8 aciertos en la tercera ronda de validación (con etiquetas think presentes), revisión manual de corrección en tradicional e inglés, y una prueba de humo con 43–51 t/s en M4 Pro de 48 GB. El autor declara explícitamente como no realizados: la medición sistemática de mezcla simplificado/tradicional en la versión de tres LoRA, las pruebas específicas de tool calling y cualquier validación por terceros.

## Requisitos de hardware

- VRAM/RAM para inferencia: el GGUF Q4_K_M ocupa ≈32,8 GiB; sumar 858 MiB del `mmproj-F16.gguf` si se usa visión.
- GPU recomendadas: no disponibles en la información proporcionada. En CPU/Apple Silicon el autor ha probado con M4 Pro de 48 GB a 43–51 t/s.
- ¿Cabe en GPU consumer? Con 32,8 GiB de pesos, solo cabe en tarjetas con ≥40 GB (A100 40/80 GB, H100, RTX 6000 Ada, RTX 5090 32 GB queda justa y probablemente no permite cargar el mmproj). En GPUs de 24 GB no cabe sin offload a RAM.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server` con `--jinja` y `--mmproj`), vLLM y Ollama (detectan automáticamente el mmproj en el mismo directorio).
- Latencia y throughput: 43–51 t/s reportados en M4 Pro 48 GB; no hay datos para GPU.
- Nota del autor: en entornos oMLX/Splash existe un límite de memoria de 507 que puede impedir cargar el modelo si hay otro modelo de 33 GB residente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DenSpark (este) | 56,4B totales / ~3B activos (MoE) | 1.048.576 | Apache-2.0 | GGUF Q4_K_M + mmproj | Bake de 3 LoRA sobre Qwen4-35B-A3B; multimodal; thinking parcialmente desactivado |
| Qwen/Qwen4-35B-A3B (base) | ~35B (MoE, 3B activos) | No disponible | Apache-2.0 | safetensors (y GGUF Unsloth) | Modelo original; sin los fixes de chino tradicional ni refuerzo de tool calling |
| unsloth/Qwen4-35B-A3B-GGUF | ~35B (MoE) | No disponible | Apache-2.0 | GGUF UD-Q4_K_M | Cuantización base usada por DenSpark; sin LoRA aplicadas |

No se dispone de datos de benchmarks para comparar rendimiento numérico entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte de que el thinking está parcialmente desactivado en esta versión: el razonamiento largo puede quedar incompleto y no debe usarse para diseños de razonamiento extenso hasta DenSpark2.
- La combinación conjunta de las tres LoRA no ha sido validada por terceros; solo hay pruebas internas del autor.
- No se han medido sistemáticamente la tasa de mezcla simplificado/tradicional ni el rendimiento en tool calling tras el bake.
- Riesgo de alucinación no cuantificado; no hay benchmarks públicos.
- Licencia Apache-2.0 en los cuatro componentes, por lo que el uso comercial está permitido, pero el modelo base declara `gated: true` en el Hub, lo que puede requerir aceptar condiciones de acceso al repositorio original.
- El repositorio está marcado como `gated: true`, lo que puede limitar la descarga directa sin autenticación.
- La cuantización Q4_K_M introduce pérdida de precisión frente a los pesos originales; no hay comparativa publicada frente al base en FP16/BF16.
- El modelo ocupa 32,8 GiB, lo que restringe su despliegue a equipos con ≥48 GB de memoria unificada o GPUs de ≥40 GB.
- Idiomas soportados no declarados en los metadatos; el soporte multilingüe se infiere de la model card (chino tradicional, simplificado, inglés).
- El autor menciona un límite de memoria de 507 en oMLX/Splash que puede impedir la carga si coexisten otros modelos de 33 GB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wclin/DenSpark
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF base (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- LoRA LPFchan Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- LoRA Pi-Agent: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- LoRA Baguvics langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
