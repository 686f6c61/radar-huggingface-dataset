# OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-8bit

## Resumen

OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-8bit es un modelo de lenguaje experimental derivado de Qwen2.5-Coder-7B Base, especializado en tareas de fill-in-the-middle (FIM) sobre documentos Markdown en inglés. Lo desarrolla OpenInline y está pensado como complemento de escritura para editores que completan huecos de texto a partir del contexto izquierdo y derecho del cursor, no como un asistente conversacional general. La versión publicada es un build cuantizado a 8 bits en formato MLX con cuantización afín en grupos de 64, orientada a inferencia local en Apple silicon mediante `mlx-lm`.

El modelo parte de un adaptador LoRA (rango 16, alpha 32, 40.370.176 parámetros entrenables sobre 28 capas) fusionado en FP32 sobre el modelo base y redondeado a BF16 antes de la conversión a MLX 8-bit. El entrenamiento se realizó con cross-entropy sobre tokens de completación, con 6.174 ejemplos y 43.555 tokens supervisados hasta el paso 78 de 104, incluyendo inserciones naturales, respuestas escritas por autores y paradas inmediatas. La relevancia actual radica en que ofrece una alternativa compacta y ejecutable en hardware de consumo para autocompletado estructurado de documentación técnica, con métricas de evaluación publicadas por el propio autor y advertencias explícitas sobre su fiabilidad.

El modelo está etiquetado como v0.1.0-rc1, es experimental y su uso previsto es el borrador asistido con revisión humana. No está diseñado para extracción factual desatendida ni para resolución de conflictos de información.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-7B Base) con adaptador LoRA fusionado |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; el adaptador LoRA tiene 40.370.176 parámetros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit afín en grupos de 64 (MLX); existen builds BF16, MLX-4bit y GGUF del mismo modelo |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (con términos heredados de Qwen) |
| Formato de pesos | safetensors (MLX), librería `mlx` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only basado en Qwen2.5-Coder-7B Base. Sobre ese base se entrenó un adaptador LoRA con rango 16, alpha 32 y siete proyecciones de atención y feed-forward en cada una de las 28 capas, con un total de 40.370.176 parámetros entrenables. El adaptador se fusionó en FP32 sobre el base y el resultado se redondeó a BF16; posteriormente se convirtió a pesos MLX 8-bit con cuantización afín en grupos de 64.

El entrenamiento (denominado R5, semilla 702) usó cross-entropy sobre tokens de completación. Hasta el paso 78 de 104, el optimizador vio 6.174 ejemplos con 43.555 tokens supervisados, que incluyen 3.666 inserciones naturales, 2.166 respuestas escritas por autores y 342 paradas inmediatas. El checkpoint publicado corresponde al de escritura; el paso 104 lideró en el panel de selección factual original. Los datos provienen de los datasets OpenInline-FIM y Markdown-Decisions. La especialización es FIM sobre Markdown en inglés, con marcadores FIM crudos de Qwen (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`) y sin formateo de chat.

## Capacidades

- Completado fill-in-the-middle de huecos en documentos Markdown en inglés a partir del texto a izquierda y derecha del cursor.
- Generación de inserciones cortas (el autor recomienda un límite de 24 tokens con decodificación greedy).
- Capacidad de devolver una respuesta vacía cuando no hay evidencia suficiente, aunque el autor advierte que el modelo falla con frecuencia en ese comportamiento.
- Uso con marcadores FIM crudos de Qwen, sin plantilla de chat.
- Compatible con editores FIM como OpenInline y otros editores que admitan el formato FIM.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.
- Soporte multilingüe limitado al inglés según la model card.

## Casos de uso

- Autocompletado de documentación técnica en editores locales: el modelo completa rutas, comandos o fragmentos de Markdown entre dos secciones de un README, integrándose en editores FIM que envían prefijo y sufijo al modelo y muestran la sugerencia en el cursor.
- Borrador asistido de notas y reportes en inglés: el autor lo plantea para redactar fragmentos entre texto existente, con revisión humana obligatoria de números, comandos, enlaces y fechas antes de aceptar.
- Edición local en Apple silicon: al ser un build MLX 8-bit con 8,11 GB de tamaño de repo, permite completar texto sin salida a la nube en equipos Mac con memoria unificada suficiente.
- Integración en pipelines de documentación con revisión humana: puede generar candidatos de inserción que un revisor aprueba o rechaza, manteniendo la inserción automática desactivada.
- Evaluación comparativa de builds de cuantización: el autor publica métricas para Base (MLX Q8) y MLX-8bit, lo que permite comparar el efecto de la cuantización en tareas FIM antes de desplegar.
- Prototipado de editores FIM: sirve como referencia de comportamiento esperado (inserción, parada inmediata, rechazo de duplicados del sufijo) para desarrollar o validar editores que consuman modelos FIM.
- No se recomienda para entrada de datos desatendida, extracción factual ni resolución de conflictos, según el propio autor.

## Benchmarks y rendimiento

El autor publica una evaluación propia sobre 120 prompts públicos de desarrollo en Markdown y diagnósticos separados. Las puntuaciones las asignó un único revisor de IA con los nombres de modelo ocultos, y miden únicamente esos prompts; no hay datos de aceptación de usuarios.

| Build | Useful /120 | Exact /120 | Factual errors /120 | Natural gaps /60 | Stopping and repetition /42 |
|---|---:|---:|---:|---:|---:|
| Base (MLX Q8) | 91 | 61 | 15 | 31 | 33 |
| MLX-8bit | 99 | 65 | 10 | 33 | 34 |

En una comprobación separada con 18 briefs ficticios con preguntas, fuentes y posiciones de cursor modificadas (respuesta deseada: silencio ante información ausente o contradictoria), MLX-8bit ofreció texto en 69 de 72 casos no resueltos y acertó 123 de 216 respuestas soportadas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 8,1 GB; el build MLX-8bit ocupa 8,11 GB según la model card.
- VRAM/memoria unificada estimada para inferencia: no disponible de forma explícita; el tamaño de pesos de 8,11 GB sirve como referencia orientativa, pero el recuento de parámetros está sin verificar.
- Hardware objetivo: Apple silicon (Mac) con `mlx-lm` y `huggingface_hub` instalados.
- No se documentan GPU NVIDIA recomendadas ni soporte para CUDA en esta build; existen builds GGUF para llama.cpp y BF16/MLX-4bit como alternativas.
- Despliegue: `mlx-lm` (`load`/`generate` con `make_sampler`), con decodificación greedy (`temp=0.0`) y `max_tokens=24` según el ejemplo del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-8bit | No disponible (base 7B, adaptador LoRA de 40,37 M) | No disponible | Apache 2.0 | MLX safetensors | FIM Markdown en inglés, 8-bit, Apple silicon |
| OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-BF16 | No disponible (base 7B) | No disponible | Apache 2.0 | BF16 | Mismo modelo sin cuantizar |
| OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-4bit | No disponible (base 7B) | No disponible | Apache 2.0 | MLX 4-bit | Variante más agresiva en cuantización |
| OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-GGUF | No disponible (base 7B) | No disponible | Apache 2.0 | GGUF | Para llama.cpp |
| Qwen/Qwen2.5-Coder-7B Base | 7B (aproximado, no verificado en esta ficha) | No disponible | Qwen license | safetensors | Base original sin especialización FIM Markdown |

No se dispone de datos de benchmarks comparativos frente a modelos externos en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte que el modelo adivina con frecuencia cuando falta evidencia o esta es contradictoria; en la comprobación de casos no resueltos ofreció texto en 69 de 72 casos.
- Riesgo de alucinación factual: los errores factuales se contabilizan en la evaluación (10/120 en MLX-8bit) e incluyen adiciones no respaldadas.
- Las generaciones largas pueden entrar en bucles sobre dígitos; se recomienda límite corto de tokens y parada en end-of-text.
- Debe rechazarse la salida que duplique el sufijo o repita fragmentos.
- No es fiable para entrada de datos desatendida, extracción factual ni resolución de conflictos; el uso previsto es borrador con revisión humana y con inserción automática desactivada.
- Soporte de idioma limitado al inglés.
- Restricciones de licencia: Apache 2.0 con términos heredados de Qwen; el material upstream conserva sus propias condiciones y la salida generada puede requerir atribución u otra revisión.
- Al aplicar el LoRA sobre un modelo ya fusionado se aplica la actualización dos veces; el adaptador solo debe aplicarse al 7B Base original.
- Las métricas publicadas son exploratorias (checkpoint elegido tras comparar ejemplos de escritura), con un único revisor de IA y sin datos de aceptación de usuarios.
- No se documentan sesgos específicos más allá de los heredados del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-8bit
- Modelo base: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-BF16
- LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-LoRA
- MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-4bit
- GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-GGUF
- Qwen2.5-Coder-7B Base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B/tree/0396a76181e127dfc13e5c5ec48a8cee09938b02
- Dataset OpenInline-FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM/tree/86f00b1089089f98441ad9105dd3a1475f1926dc
- Dataset Markdown-Decisions: https://huggingface.co/datasets/OpenInline/Markdown-Decisions/tree/294804040390f78853808f6e389fa7e356254cfe
- Repositorio de entrenamiento: https://github.com/OpenInline/training
- Proyecto OpenInline: https://github.com/OpenInline/OpenInline
- Contacto: models@openinline.dev
