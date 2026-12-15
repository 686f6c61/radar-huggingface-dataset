# OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-BF16

## Resumen

OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-BF16 es un ajuste fino (fine-tuning) experimental del modelo Qwen2.5-Coder-7B Base, desarrollado por OpenInline para la tarea de fill-in-the-middle (FIM) en documentos Markdown en inglés. El modelo completa un hueco corto en un README, nota o informe utilizando el texto que aparece a ambos lados del cursor, lo que lo hace adecuado para editores de escritura asistida. Se publica en precisión BF16 con el adaptador LoRA ya fusionado en los pesos base.

El modelo resuelve un problema muy concreto: sugerir inserciones breves en documentos técnicos sin requerir formateo de chat. Para ello utiliza los marcadores FIM nativos de Qwen (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`) y decodificación greedy con un límite corto de generación. Es relevante ahora porque forma parte del ecosistema OpenInline (versión 0.10.0 del editor) y se distribuye junto a variantes LoRA, MLX-8bit, MLX-4bit y GGUF, facilitando su integración en distintos entornos.

El modelo tiene 7.615.616.512 parámetros, un tamaño de repositorio de 15,2 GB y licencia Apache 2.0. Está diseñado explícitamente para borradores con revisión humana, y el propio autor advierte de que es poco fiable para entrada de datos desatendida, extracción factual y resolución de conflictos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2, fine-tuning de Qwen2.5-Coder-7B Base) |
| Parámetros totales | 7.615.616.512 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 (este repo), MLX-8bit, MLX-4bit, GGUF (variantes publicadas aparte) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-Coder-7B |
| Librería | transformers |
| Pipeline | text-generation |
| Tamaño del repo | 15,2 GB |
| Adaptador LoRA | 40.370.176 parámetros entrenables, rank 16, alpha 32, 7 proyecciones por capa en 28 capas |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B Base, un transformer denso de 7,6 mil millones de parámetros. Sobre él se aplicó un adaptador LoRA con rank 16 y alpha 32 que afecta a siete proyecciones de atención y feed-forward en cada una de las 28 capas, con 40.370.176 parámetros entrenables. El adaptador se fusionó en FP32 sobre el modelo base y el resultado se redondeó a BF16, por lo que este repositorio contiene el modelo ya fusionado y no debe aplicarse el LoRA adicionalmente (el autor advierte que hacerlo aplicaría la actualización dos veces).

El entrenamiento (R5, semilla 702) utilizó entropía cruzada sobre tokens de completado. Hasta el paso 78 de 104, el optimizador vio 6.174 ejemplos con 43.555 tokens supervisados, incluidos 3.666 inserciones naturales, 2.166 respuestas escritas por autores humanos y 342 paradas inmediatas. La release usa el checkpoint de escritura (paso 78), seleccionado tras comparar checkpoints en ejemplos de escritura; el paso 104 lideraba el panel original de selección factual. Los datos provienen de los datasets OpenInline/OpenInline-FIM y OpenInline/Markdown-Decisions. El autor indica que reproducir este checkpoint requiere las revisiones locales R5 y su orden concreto.

## Capacidades

- Fill-in-the-middle (FIM) sobre Markdown en inglés: completa huecos cortos entre texto izquierdo y derecho usando los marcadores nativos de Qwen.
- Generación de inserciones breves orientadas a documentación técnica (README, notas, informes).
- Decodificación greedy con límite corto de tokens (el ejemplo usa 24 tokens).
- Capacidad de devolver una respuesta vacía cuando falta evidencia (aunque el autor señala que el modelo ofrece texto en la mayoría de casos no resueltos).
- Integración con editores FIM como OpenInline 0.10.0.
- No está diseñado para chat: el autor indica explícitamente que se omita el formateo de chat.
- Soporte multilingüe: limitado a inglés según los metadatos.

## Casos de uso

- Autocompletado en editores Markdown: el modelo completa rutas de ficheros, comandos o fragmentos cortos entre texto existente, usando los marcadores FIM y decodificación greedy, adecuado para editores que muestran sugerencias inline con revisión humana.
- Asistencia a la redacción de documentación técnica: sugiere inserciones breves en README y notas manteniendo coherencia con el contexto izquierdo y derecho, útil para equipos que escriben documentación en inglés.
- Borradores con revisión humana en pipelines de documentación: el modelo puede proponer fragmentos que un revisor valida antes de aceptar, gracias a su naturaleza de sugerencia corta y limitada.
- Integración en editores FIM como OpenInline: el modelo se ha entrenado específicamente para este editor y su flujo de sugerencias seriales, por lo que encaja sin adaptación en ese entorno.
- Generación de fragmentos de configuración o comandos en notas: el ejemplo de la model card muestra la inserción de una ruta (`var/snapshots/`), un patrón aplicable a rutas, flags y comandos en documentación.
- Experimentación e investigación sobre FIM en Markdown: al publicarse variantes LoRA, MLX-8bit, MLX-4bit y GGUF, sirve como base para estudiar ajustes FIM y comparar cuantizaciones.
- No recomendado para entrada de datos desatendida, extracción factual ni resolución de conflictos, según las advertencias del propio autor.

## Benchmarks y rendimiento

El autor publica una tabla de evaluación propia sobre 120 prompts públicos de desarrollo Markdown y diagnósticos separados. Las puntuaciones provienen de un único revisor de IA que puntuó sugerencias visibles únicas con los nombres de modelo ocultos; el autor indica que son exploratorias y que no hay datos de aceptación de usuarios.

| Build | Useful /120 | Exact /120 | Factual errors /120 | Natural gaps /60 | Stopping and repetition /42 |
|---|---:|---:|---:|---:|---:|
| Base (MLX Q8) | 91 | 61 | 15 | 31 | 33 |
| BF16 | 100 | 65 | 9 | 35 | 34 |

En una comprobación separada con 18 briefs ficticios (72 casos no resueltos y 216 respuestas soportadas), el modelo BF16 ofreció texto en 69/72 casos no resueltos y acertó 121/216 respuestas soportadas. El autor señala que las comparativas de formato incluyen efectos del runtime y que se seleccionó el paso 78 tras comparar checkpoints en ejemplos de escritura.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 15,2 GB de pesos, por lo que se necesita una GPU con al menos ~16 GB de VRAM para cargar el modelo en BF16.
- GPU recomendadas: A100, H100 o GPUs con 24 GB o más (RTX 3090, RTX 4090) para BF16 con margen para el contexto.
- Cabe en consumer GPU: sí, en RTX 3090/4090 (24 GB) en BF16; para GPUs con menos VRAM existen variantes MLX-8bit, MLX-4bit y GGUF.
- Opciones de despliegue: Transformers con PyTorch (BF16), llama.cpp (variante GGUF), MLX (variantes MLX-8bit y MLX-4bit en Apple Silicon); el tag text-generation-inference y endpoints_compatible sugiere compatibilidad con TGI y endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-BF16 | 7,6 B | No disponible | Apache 2.0 | Hugging Face (BF16, LoRA, MLX-8bit, MLX-4bit, GGUF) | Fine-tuning FIM para Markdown en inglés |
| Qwen/Qwen2.5-Coder-7B (Base) | 7,6 B | No disponible | Apache 2.0 (según licencia original Qwen) | Hugging Face | Modelo base generalista de código; no especializado en FIM Markdown |
| OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-LoRA | 7,6 B + adaptador | No disponible | Apache 2.0 | Hugging Face | Adaptador LoRA sin fusionar; aplicar solo sobre el 7B Base |

No se dispone de datos de benchmarks comparativos frente a otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte de que el modelo adivina con frecuencia cuando falta evidencia o esta es contradictoria; hay que revisar cada sugerencia y mantener desactivada la inserción automática.
- En la comprobación de casos no resueltos, ofreció texto en 69/72 casos donde la respuesta deseada era el silencio, lo que indica una tendencia a generar cuando debería callar.
- Puede cometer errores factuales (9/120 en la evaluación del autor) y generar inserciones que dupliquen el sufijo o entren en bucles sobre dígitos en generaciones largas.
- No es fiable para entrada de datos desatendida, extracción factual ni resolución de conflictos.
- Limitado al inglés según los metadatos; no hay datos de soporte multilingüe.
- Licencia Apache 2.0, pero los materiales upstream (Qwen) conservan sus propios términos; el modelo puede repetir texto y la salida generada puede requerir atribución u otra revisión.
- Es una versión experimental (v0.1.0-rc1) con puntuaciones exploratorias y sin datos de aceptación de usuarios.
- No usar el LoRA sobre este modelo fusionado: aplicar el adaptador sobre el 7B Base original, ya que fusionarlo de nuevo aplicaría la actualización dos veces.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-BF16
- Variante LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-LoRA
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-8bit
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-4bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- Dataset OpenInline FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
- Dataset Markdown Decisions: https://huggingface.co/datasets/OpenInline/Markdown-Decisions
- Repositorio del editor OpenInline: https://github.com/OpenInline/OpenInline
- Repositorio de entrenamiento: https://github.com/OpenInline/training
