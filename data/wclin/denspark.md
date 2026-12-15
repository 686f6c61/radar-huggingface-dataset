# wclin/DenSpark

## Resumen

DenSpark es un GGUF monolítico publicado por el usuario wclin que fusiona ("bake") tres LoRA sobre la cuantización UD-Q4_K_M de Qwen4-35B-A3B de Unsloth. El objetivo es corregir tres problemas concretos del modelo base: la mezcla de chino simplificado y tradicional, la fiabilidad del tool calling en agentes de programación y las fugas de idioma en generación multilingüe. Todo ello en un único fichero de 35,2 GB que se carga directamente en llama.cpp con `--jinja`.

El modelo hereda la arquitectura Qwen4-35B-A3B: un transformer MoE con 41 bloques, 256 expertos por bloque (8 activos más un experto compartido), atención híbrida Gated-DeltaNet con atención completa cada 4 capas, un indexador disperso con top_k=2048, Hyper-Connection y una cabeza MTP de 1 capa para decodificación especulativa. La ventana de contexto declarada es de 1.048.576 tokens.

Es relevante porque demuestra un patrón de publicación habitual en la comunidad: componer varias LoRA especializadas sobre una cuantización ya optimizada (imatrix de Unsloth) sin reentrenar ni requerir GPU de gran memoria, ofreciendo un artefacto listo para producción con licencia Apache-2.0 en todos sus componentes. No obstante, el propio autor declara que la validación de la combinación triple es parcial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (`qwen4exp`): 41 bloques, 256 expertos + experto compartido, atención híbrida Gated-DeltaNet + atención completa cada 4 capas, indexador disperso top_k=2048, Hyper-Connection, cabeza MTP de 1 capa |
| Parametros totales | 56.376.690.560 (56,4 B según metadatos del Hub) |
| Parametros activos | No disponible (el nombre del base indica A3B, es decir, ~3 B activos; no confirmado en la información proporcionada) |
| Longitud de contexto | 1.048.576 tokens (declarada) |
| Tipos de cuantizacion | Q4_K (GGUF `file_type=15`), calibración imatrix de Unsloth (632 entradas / 93 chunks) |
| Idiomas soportados | No disponible (orientado a chino tradicional y multilingüe según las LoRA aplicadas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (912 tensores, fichero único de 35.184.586.816 bytes ≈ 32,8 GiB) |

## Arquitectura y entrenamiento

DenSpark no es un modelo entrenado desde cero, sino una fusión de pesos. La base es `unsloth/Qwen4-35B-A3B-GGUF` en cuantización UD-Q4_K_M (dos shards unidos en un único fichero). Sobre esa base se aplican tres LoRA:

- **LPFchan Multilingual-Fix v3.2**: modifica únicamente `output.weight` con rango 37, para corregir la mezcla simplificado/tradicional en la salida.
- **jamesarslan Pi-Agent v4**: refuerza el tool calling en agentes de programación; afecta a atención, Gated-DeltaNet y MLP del experto compartido.
- **Baguvics langleak-fix v1.0**: 130 tensores orientados a reducir fugas de idioma, especialmente en chino tradicional.

La arquitectura subyacente combina atención lineal (Gated-DeltaNet) con atención completa cada 4 capas, un mecanismo de indexación dispersa (top_k=2048) para manejar contextos largos con coste reducido y Hyper-Connection para el flujo residual. La cabeza MTP de 1 capa permite decodificación especulativa. No se dispone de datos sobre volumen o composición del dataset de entrenamiento original de Qwen4-35B-A3B, ni sobre si hubo RLHF o DPO; la información proporcionada solo describe las LoRA aplicadas.

## Capacidades

- Generación de texto conversacional en chino tradicional y multilingüe.
- Tool calling y function calling reforzado explícitamente mediante la LoRA Pi-Agent v4.
- Razonamiento con modo "thinking": el autor reporta que las respuestas incluyen etiquetas think en las pruebas realizadas.
- Uso en agentes de programación y flujos multi-paso, según el propósito declarado de la LoRA Pi-Agent.
- Contexto largo de hasta 1.048.576 tokens declarados, con indexador disperso y atención híbrida.
- Decodificación especulativa mediante cabeza MTP.
- Chat template Jinja embebido (~11,6 KB) aplicable automáticamente con `llama.cpp --jinja`.
- Valores de muestreo recomendados por el autor: temp=1.0, top_k=20, top_p=0.95.

## Casos de uso

- **Asistentes en chino tradicional**: el modelo está específicamente corregido para evitar la mezcla de simplificado y tradicional, lo que lo hace adecuado para aplicaciones en Taiwán, Hong Kong o comunidades que requieren chino tradicional consistente.
- **Agentes de programación con tool calling**: la LoRA Pi-Agent refuerza la emisión correcta de llamadas a herramientas en flujos de codificación, útil en pipelines que integran el modelo con editores o CLIs.
- **Procesamiento de documentos extensos**: con 1.048.576 tokens de contexto declarado, permite resumir, extraer información o responder preguntas sobre libros, expedientes o repositorios completos sin troceado.
- **Chat conversacional en local**: el formato GGUF Q4_K permite ejecutarlo en estaciones de trabajo con GPU de consumo o Apple Silicon; el autor reporta 43–51 tokens/s en un M4 Pro de 48 GB.
- **Despliegue con `llama-server`**: el chat template Jinja embebido y la compatibilidad con `--jinja` permiten exponer una API compatible con OpenAI mediante `llama-server` sin configuración adicional.
- **Sistemas multilingües con control de fuga de idioma**: la LoRA langleak-fix reduce respuestas en idioma incorrecto, útil en productos donde el idioma de salida debe ser estable.
- **Investigación sobre composición de LoRA**: sirve como ejemplo reproducible de fusión de tres adaptadores sobre una cuantización imatrix, útil para estudiar cómo interactúan LoRA especializadas al combinarse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta pruebas cualitativas: 4 sondas × 2 brazos (8/8 correctas) con etiquetas think presentes, revisión manual de corrección de chino tradicional y hechos en inglés, y una prueba de humo con velocidad de 43–51 tokens/s en un M4 Pro de 48 GB con la versión de doble LoRA.

## Requisitos de hardware

- **VRAM estimada**: el fichero pesa 32,8 GiB; para inferencia completa se necesita aproximadamente esa cifra más overhead de contexto KV. Con ventana de contexto moderada (por ejemplo 8.192 tokens) cabe en GPUs de 48 GB; con contextos muy largos (cientos de miles de tokens) la caché KV puede exceder la memoria disponible.
- **GPU recomendadas**: A100 80 GB, H100 80 GB o RTX 6000 Ada para contextos largos; RTX 4090 24 GB no permite cargar el modelo completo en Q4_K sin offload a CPU.
- **Consumer GPU**: no cabe completo en GPUs de 24 GB; sí en Apple Silicon con 48 GB o más (validado por el autor en M4 Pro 48 GB).
- **Opciones de despliegue**: `llama.cpp` (`llama-server`, `llama-cli`) con `--jinja`; otras herramientas compatibles con GGUF y arquitectura `qwen4exp` no están confirmadas en la información disponible.
- **Latencia y throughput**: 43–51 tokens/s reportados en M4 Pro 48 GB; no hay datos para GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DenSpark (este) | 56,4 B totales (MoE) | 1.048.576 | Apache-2.0 | GGUF Q4_K, triple LoRA fusionada, especializado en chino tradicional y tool calling |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 56,4 B totales (MoE) | 1.048.576 | Apache-2.0 | Misma arquitectura sin las correcciones de idioma ni tool calling reforzado |
| Otros modelos de la familia Qwen4 | No disponible | No disponible | No disponible | No se dispone de datos en la información proporcionada |

No se dispone de información sobre modelos alternativos comparables fuera de la propia familia Qwen4 en la información proporcionada.

## Limitaciones y advertencias

- **Validación incompleta**: el autor declara explícitamente que no se ha realizado una medición sistemática de la tasa de mezcla de chino simplificado y tradicional en la versión triple, ni pruebas específicas de tool calling, ni verificación por terceros de la combinación conjunta de las tres LoRA.
- **Interacción entre LoRA**: no está verificado que las tres LoRA no interfieran entre sí al combinarse; la fusión conjunta no ha sido validada externamente.
- **Riesgo de alucinación**: como todo LLM, puede generar contenido incorrecto; no hay datos de benchmarks que cuantifiquen su fiabilidad.
- **Idiomas**: la información sobre idiomas soportados es "no disponible"; aunque está orientado a chino tradicional y multilingüe, no se garantiza calidad en otros idiomas.
- **Contexto declarado vs. efectivo**: los 1.048.576 tokens son la longitud declarada; el rendimiento real en contextos muy largos no está medido en la información proporcionada.
- **Compatibilidad de herramientas**: la arquitectura `qwen4exp` con Hyper-Connection, indexador disperso y cabeza MTP puede no estar soportada por todas las herramientas GGUF; solo se confirma `llama.cpp`.
- **Licencia**: Apache-2.0 en los cuatro componentes, lo que permite uso comercial, pero conviene verificar las condiciones de cada LoRA original por si hubiera cláusulas adicionales no recogidas en la información.
- **Cuantización Q4_K**: pérdida de precisión inherente frente a pesos originales; no se han publicado comparativas de calidad frente a BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wclin/DenSpark
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- LoRA A (Multilingual-Fix): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- LoRA B (Pi-Agent): https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- LoRA C (langleak-fix): https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
