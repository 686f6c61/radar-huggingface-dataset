# wclin/DenSpark2

## Resumen

DenSpark2 es un modelo de lenguaje de tipo mezcla de expertos (MoE) publicado por el usuario wclin en Hugging Face, distribuido como un único archivo GGUF de cuantización Q4_K_M. Se trata de un fine-tuning del modelo base Qwen4-35B-A3B (en su versión cuantizada de Unsloth) al que se han fusionado cuatro adaptadores LoRA: reparación de chino tradicional, refuerzo de llamadas a herramientas para agentes de código, corrección de fugas de idioma y un adaptador de eficiencia de salida de Hugging Face. El resultado es un modelo conversacional orientado a agentes, con soporte de tool calling y capacidad multimodal nativa (texto y visión).

La relevancia de este modelo radica en que empaqueta en un solo archivo una pila de optimizaciones que normalmente exigirían cargar varios adaptadores en tiempo de inferencia, reduciendo el consumo de tokens de salida entre un 19 % y un 25 % y las llamadas a herramientas entre un 19 % y un 33 % respecto al modelo base, según los datos del autor. Además, restaura el comportamiento de razonamiento (etiquetas think) que la versión anterior, DenSpark, había perdido por completo.

El modelo declara una ventana de contexto de 1.048.576 tokens y una arquitectura `qwen4exp` con 41 bloques, 256 expertos (8 activos) más un experto compartido, atención híbrida y un cabezal de predicción multi-token (MTP). El repositorio ocupa 36,1 GB e incluye el archivo principal `DenSpark2.gguf` (≈32,8 GiB) y el codificador visual `mmproj-F16.gguf` (≈857,6 MiB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp`: 41 bloques, 256 expertos (8 activos) + experto compartido, atención híbrida (Gated-DeltaNet + atención completa cada 4 capas), indexador disperso (top_k=2048), Hyper-Connection, cabezal MTP de 1 capa |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | 35B (denominación A3B del modelo base; 8 expertos activos de 256) |
| Longitud de contexto | 1.048.576 tokens (declarada) |
| Tipos de cuantizacion | Q4_K (GGUF `file_type=15`), calibrada con imatrix de Unsloth (632 entradas / 93 fragmentos) |
| Idiomas soportados | No disponible en los metadatos; la model card menciona optimización específica para chino tradicional y prevención de fugas de idioma |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`DenSpark2.gguf`, 35.184.586.816 bytes ≈ 32,8 GiB); codificador visual `mmproj-F16.gguf` en F16 |

## Arquitectura y entrenamiento

DenSpark2 parte de `unsloth/Qwen4-35B-A3B-GGUF` en cuantización UD-Q4_K_M, un modelo MoE de la familia Qwen4 con arquitectura `qwen4exp`. Esta combina bloques de atención lineal tipo Gated-DeltaNet con atención completa cada cuatro capas, un indexador disperso con top_k=2048, conexiones Hyper-Connection y un cabezal de predicción multi-token (MTP) de una capa que puede emplearse para decodificación especulativa. El archivo contiene 912 tensores y un chat template Jinja embebido (≈11,6 KB) que `llama.cpp --jinja` aplica automáticamente.

Sobre esa base se fusionaron cuatro LoRA, todos con licencia Apache-2.0: LPFchan Multilingual-Fix v3.2 (reparación de chino tradicional, solo modifica `output.weight`), Pi-Agent v4 (refuerzo de tool calling para agentes de código, sobre atención, Gated-DeltaNet y MLP de expertos compartidos), Baguvics langleak-fix v1.0 (130 tensores, corrección de fugas de idioma) y el adaptador de Hugging Face Harness (40 capas de atención, optimización de longitud de salida). Este último se entrenó con GRPO multi-esfuerzo en tres niveles (low/high/xhigh) con una variante Dr. GRPO, límites de longitud de 8k/16k/32k tokens según el nivel y una función de penalización por número de llamadas a herramientas. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre la composición del dataset utilizado.

## Capacidades

- Generación de texto conversacional multi-turno con contexto declarado de hasta 1.048.576 tokens.
- Razonamiento explícito con etiquetas think: la model card indica una tasa de retención del 100 % frente al 0 % de DenSpark, verificado con un conjunto de 10 casos.
- Llamadas a herramientas (tool calling / function calling) reforzadas mediante Pi-Agent v4, con optimización de eficiencia que reduce las llamadas entre un 19 % y un 33 % según el autor.
- Uso como agente de programación e integración en IDE, con soporte de razonamiento multi-paso.
- Capacidad multimodal nativa (texto e imagen) a través del codificador visual `mmproj-F16.gguf`, byte a byte idéntico al del repositorio DenSpark. El autor advierte que la capacidad visual no se validó en su batería de pruebas, que fue solo de texto.
- Calidad mejorada en chino tradicional: reducción de mezcla simplificado/tradicional y de fugas de inglés, con una puntuación del 65 % en la prueba de concisión en chino tradicional frente al ~10 % de DenSpark.
- Compatibilidad con endpoints y con el ecosistema llama.cpp mediante el chat template Jinja embebido; parámetros de muestreo sugeridos: temp=1.0, top_k=20, top_p=0.95.

## Casos de uso

- Agente de programación en IDE: el modelo puede gestionar bucles de edición de código con llamadas a herramientas y razonamiento intermedio, y la optimización de longitud reduce el coste de tokens en sesiones largas de asistencia dentro del editor.
- Atención al cliente en chino tradicional: el fine-tuning corrige la mezcla de simplificado y tradicional y las fugas de inglés, lo que lo hace adecuado para conversaciones multi-turno en mercados de Taiwán, Hong Kong o Macao.
- Automatización de pipelines de CI/CD con tool calling: el refuerzo de Pi-Agent permite integrar el modelo en flujos que invocan comandos, consultan APIs y resumen resultados con un número reducido de llamadas a herramientas.
- Análisis de documentos extensos: la ventana declarada de 1.048.576 tokens permite procesar contratos, informes o bases de código completas en una sola pasada sin troceado.
- Extracción de información de imágenes: con `mmproj-F16.gguf` cargado, el modelo puede describir capturas de pantalla, diagramas o documentos escaneados, aunque el autor recomienda una prueba de humo previa porque la modalidad visual no se validó.
- Asistente de razonamiento con presupuesto de tokens controlado: los tres niveles de esfuerzo (low/high/xhigh) del adaptador Harness permiten ajustar la longitud de la cadena de razonamiento entre 8k, 16k y 32k tokens según la latencia objetivo.
- Despliegue en entornos con recursos limitados: al ser un único archivo GGUF Q4_K_M de 32,8 GiB con 35B de parámetros activos, puede servirse en una sola GPU de 48 GB o en configuraciones multi-GPU consumer.

## Benchmarks y rendimiento

Los datos disponibles provienen de la batería propia del autor (10 casos, orientada a texto) y de las cifras que este atribuye al adaptador Harness de Hugging Face. No hay resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información proporcionada.

| Metrica | DenSpark | DenSpark2 | Notas |
|---|---|---|---|
| Tasa de razonamiento (etiquetas think) | 0 % | 100 % | Batería de 10 casos del autor |
| Tasa de éxito global | 90 % (9/10) | 90 % (9/10) | Igual |
| Puntuación media | ~48,5 % | 55,3 % | Batería del autor |
| Concisión en chino tradicional | ~10 % | 65 % | Batería del autor |
| Prueba de tool calling | 65 % | 65 % | Sin cambios respecto a DenSpark |
| Tokens de salida | Base | −19 % a −25 % | Cifra atribuida a benchmarks de HF |
| Llamadas a herramientas | Base | −19 % a −33 % | Cifra atribuida a benchmarks de HF |
| SWE-bench Pro | Base | +1,5 % avg@3 | Cifra atribuida a benchmarks de HF |
| Terminal-Bench 2.1 | Base | +1,5 % avg@3 | Cifra atribuida a benchmarks de HF |

## Requisitos de hardware

- VRAM para inferencia: el archivo principal pesa ≈32,8 GiB en Q4_K_M; con la caché KV para contexto largo hay que añadir memoria proporcional a la longitud de contexto utilizada. Para contexto corto, una GPU de 48 GB (A6000, L40S, RTX A6000) es suficiente; para contextos muy largos se recomienda 80 GB o reparto entre varias GPU.
- GPU recomendadas: A100 80 GB, H100 80 GB o L40S 48 GB para servicio en producción; en consumer, una RTX 4090 de 24 GB no puede alojar el archivo completo, por lo que requeriría descarga parcial a RAM o una cuantización más agresiva no incluida en el repositorio.
- El codificador visual `mmproj-F16.gguf` añade ≈857,6 MiB de VRAM cuando se carga.
- Opciones de despliegue: llama.cpp (con `--jinja` para aplicar el chat template embebido) y servidores compatibles con GGUF; la model card etiqueta el modelo como `endpoints_compatible`. No se mencionan configuraciones para vLLM, TGI u Ollama.
- Latencia y throughput: no disponible. Al ser un MoE con 35B activos, el coste por token depende del ancho de banda de memoria; no hay mediciones publicadas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenSpark2 | 56,4B totales / 35B activos | 1.048.576 | 55,3 % medio; 100 % retención de razonamiento; 65 % concisión zh-TW (batería del autor) | Apache-2.0 | GGUF en HF (135 descargas) |
| DenSpark | 56,4B totales / 35B activos | No disponible | 48,5 % medio; 0 % retención de razonamiento; ~10 % concisión zh-TW | Apache-2.0 | GGUF en HF |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 56,4B totales / 35B activos | 1.048.576 | Base de referencia sin los LoRA; sin cifras propias en la información disponible | Apache-2.0 | GGUF en HF |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La batería de evaluación del autor consta de solo 10 casos y es de orientación textual; las cifras de mejora no equivalen a una evaluación independiente.
- La capacidad multimodal no está verificada: el autor reconoce explícitamente que la entrada de imágenes no se incluyó en las pruebas automáticas y recomienda una prueba de humo antes de usarla en producción.
- El modelo está optimizado para chino tradicional; el comportamiento en castellano u otros idiomas no está documentado y los metadatos de idiomas figuran como no disponibles.
- Riesgo de alucinación: no hay datos específicos publicados; como cualquier modelo generativo, requiere validación en aplicaciones sensibles.
- Sesgos conocidos: no disponible.
- La cuantización Q4_K_M introduce pérdida de precisión frente al modelo en punto flotante; no se han publicado comparativas de degradación.
- Licencia Apache-2.0 en los cinco componentes (base y cuatro LoRA), por lo que el uso comercial está permitido con las obligaciones habituales de atribución y aviso de cambios.
- El modelo se publicó en diciembre de 2026 y cuenta con 135 descargas y 0 likes; el soporte de la comunidad es muy limitado.
- El contexto de 1.048.576 tokens es una declaración del autor; el rendimiento real en contextos muy largos no está medido en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wclin/DenSpark2
- Modelo predecesor DenSpark: https://huggingface.co/wclin/DenSpark
- Modelo base cuantizado: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- LoRA de reparación multilingüe: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- LoRA Pi-Agent: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- LoRA de corrección de fugas de idioma: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Adaptador Harness de Hugging Face: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted
