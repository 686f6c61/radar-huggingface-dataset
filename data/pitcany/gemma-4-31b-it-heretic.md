# pitcany/gemma-4-31B-it-heretic

## Resumen

Gemma 4 31B it heretic es una versión "decensored" del modelo Gemma 4 31B instruction-tuned de Google DeepMind, publicada por el usuario pitcany en Hugging Face. El modelo base es un transformer denso multimodal de 30.700 millones de parámetros que acepta texto e imagen como entrada y genera texto, con una ventana de contexto de hasta 256.000 tokens y soporte para más de 140 idiomas. Esta variante se ha generado aplicando la herramienta Heretic v1.2.0 con el método Arbitrary-Rank Ablation (ARA) y preservación de la norma de fila, con el objetivo de reducir los rechazos del modelo original ante peticiones que considera sensibles.

La modificación se aplica sobre las capas 1 a 59 del modelo (60 capas en total), con un peso de preservación de comportamiento correcto de 0,8438 y un peso de corrección de comportamiento no deseado de 0,0002. Según la model card, el resultado reduce los rechazos de 99/100 en el modelo original a 15/100 en esta versión, con una divergencia KL de 0,0434 respecto al original. El repositorio ocupa 62,6 GB y los pesos están en formato safetensors.

La relevancia de esta ficha es doble: por un lado documenta una técnica de ablación de direcciones de rechazo (abliteration) aplicada a un modelo multimodal grande; por otro, advierte de que el resultado es un modelo derivado sin validación independiente, con cero descargas y cero likes en el momento de la consulta, y cuya licencia declarada (Apache 2.0) conviene contrastar con la licencia real del modelo base de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto e imagen), atención híbrida con atención local de ventana deslizante y atención global, Proportional RoPE en capas globales |
| Parametros totales | 31.273.086.512 (30,7B según la model card del modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el repo solo contiene safetensors) |
| Idiomas soportados | Más de 140 idiomas según el modelo base; lista concreta no disponible |
| Licencia | Apache 2.0 (declarada en el repo); el modelo base enlaza a la licencia Gemma 4 de Google |
| Formato de pesos | safetensors |
| Capas | 60 |
| Ventana de atencion local | 1024 tokens |
| Tamano de vocabulario | 262K |
| Parametros del codificador de vision | ~550M |
| Modalidades de entrada | Texto e imagen (sin audio en la variante 31B) |
| Tamano del repositorio | 62,6 GB |

## Arquitectura y entrenamiento

El modelo base Gemma 4 31B es un transformer denso de 60 capas con una atención híbrida que intercala capas de atención local de ventana deslizante (1024 tokens) con capas de atención global, garantizando que la última capa sea siempre global. Las capas globales usan claves y valores unificados y Proportional RoPE (p-RoPE) para reducir el coste de memoria en contextos largos. Incorpora un codificador de visión de aproximadamente 550 millones de parámetros y un vocabulario de 262.000 tokens. La variante 31B no incluye codificador de audio, a diferencia de las variantes E2B y E4B.

Sobre el entrenamiento del modelo base, la model card indica que Gemma 4 se distribuye en variantes preentrenadas e instruction-tuned, con modos de razonamiento configurables y soporte nativo del rol system. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. La modificación heretic no reentrena el modelo: aplica una ablación de rango arbitrario (ARA) sobre las activaciones de las capas 1 a 59 para eliminar direcciones asociadas al comportamiento de rechazo, con preservación de la norma de fila para limitar el daño colateral. Los hiperparámetros declarados son preserve_good_behavior_weight 0,8438, steer_bad_behavior_weight 0,0002, overcorrect_relative_weight 1,0760 y neighbor_count 15.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think) heredados del modelo base.
- Comprensión de imágenes con soporte de relación de aspecto y resolución variables, y generación de texto a partir de ellas.
- Generación de código y capacidades agénticas mejoradas respecto a generaciones anteriores de Gemma, según la model card del modelo base.
- Soporte nativo de function calling y de prompt de sistema (rol system).
- Procesamiento de contextos largos de hasta 256.000 tokens, útil para documentos extensos o conversaciones multi-turno prolongadas.
- Capacidades multilingües en más de 140 idiomas.
- Reducción drástica de rechazos: 15/100 en esta variante frente a 99/100 en el original, según la model card.
- No dispone de entrada de audio en esta variante de 31B.

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar cómo varía el comportamiento de un modelo multimodal grande al eliminar direcciones de rechazo, comparando respuestas con el modelo original y midiendo la divergencia KL (0,0434 declarada).
- Evaluación de técnicas de abliteration: sirve como caso práctico para reproducir el pipeline de Heretic v1.2.0 con ARA y preservación de norma de fila sobre un modelo de 30,7B, ajustando los pesos de preservación y corrección.
- Análisis de robustez de filtros de contenido: al reducir los rechazos a 15/100, permite probar clasificadores y guardarraíles externos en un escenario de menor cooperación del modelo con políticas internas.
- Procesamiento de documentos largos con imagen: sus 256K tokens de contexto y su codificador de visión permiten resumir informes escaneados, tablas o figuras junto con texto extenso en una sola pasada.
- Generación de código en entornos controlados: el soporte de function calling y el contexto largo facilitan tareas de refactorización sobre repositorios medianos, siempre con revisión humana y sin exponerlo a usuarios finales sin filtros.
- Experimentación multimodal en investigación académica: comparación de respuestas texto-imagen entre la variante heretic y el modelo base para medir el impacto de la ablación en tareas de descripción y razonamiento visual.
- Despliegue interno de asistentes sin censura para guiones creativos o simulación de diálogos: útil en entornos de escritura donde los rechazos del modelo original interrumpen el flujo, con políticas de uso claras y supervisión.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original (google/gemma-4-31B-it) |
|---|---|---|
| Divergencia KL | 0,0434 | 0 (por definición) |
| Rechazos | 15/100 | 99/100 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) para esta variante ni para el modelo base en la model card consultada.

## Requisitos de hardware

- VRAM estimada en precisión completa (BF16): aproximadamente 62 GB solo para los pesos, más overhead de activaciones y caché KV; requiere al menos 80 GB por GPU para inferencia cómoda.
- Cuantización a 8 bits: en torno a 31-35 GB de VRAM, viable en una A100 40 GB o H100 80 GB; en consumer solo en configuraciones multi-GPU o GPUs con 48 GB.
- Cuantización a 4 bits: aproximadamente 16-20 GB, lo que permite ejecución en una RTX 4090 (24 GB) o RTX 5090, con pérdida de calidad no evaluada en la información disponible.
- GPUs recomendadas: H100 80 GB o A100 80 GB para BF16; A100 40 GB o L40S para 8 bits; RTX 4090/5090 para 4 bits.
- Opciones de despliegue: transformers (formato nativo del repo), vLLM y TGI para servir en producción, llama.cpp y Ollama si se generan cuantizaciones GGUF (no incluidas en el repo).
- Latencia y throughput: no disponibles en la información proporcionada; el contexto de 256K y la atención híbrida implican un consumo de caché KV considerable en secuencias largas.
- El repositorio de 62,6 GB requiere espacio en disco equivalente antes de cargar el modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Notas |
|---|---|---|---|---|---|
| pitcany/gemma-4-31B-it-heretic | 30,7B denso | 256K | Texto, imagen | Apache 2.0 (declarada) | Variante abliterated, 15/100 rechazos, sin benchmarks publicados |
| google/gemma-4-31B-it | 30,7B denso | 256K | Texto, imagen | Licencia Gemma 4 | Modelo base oficial, 99/100 rechazos, sin benchmarks en la información disponible |
| google/gemma-4-26B-A4B | 25,2B totales, 3,8B activos | 256K | Texto, imagen | Licencia Gemma 4 | Variante MoE con 8 expertos activos de 128 más uno compartido; más eficiente en inferencia |
| google/gemma-4-E4B | 4,5B efectivos (8B con embeddings) | 128K | Texto, imagen, audio | Licencia Gemma 4 | Orientado a dispositivos, incluye audio; menor capacidad de razonamiento |

## Limitaciones y advertencias

- Modelo derivado sin validación independiente: cero descargas y cero likes en el momento de la consulta; no hay evidencia externa de su calidad.
- La reducción de rechazos (de 99/100 a 15/100) implica que el modelo puede generar contenido que el original bloqueaba; requiere guardarraíles externos en producción.
- La divergencia KL de 0,0434 indica un cambio medible en la distribución de salida; puede degradar capacidades en tareas no evaluadas.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible.
- La licencia declarada es Apache 2.0, pero el modelo base enlaza a la licencia Gemma 4 de Google; conviene verificar las condiciones reales antes de uso comercial.
- No se dispone de lista concreta de idiomas ni de evaluación multilingüe de esta variante.
- No hay cuantizaciones GGUF publicadas en el repo; el despliegue en consumer requiere generarlas.
- El contexto de 256K exige mucha memoria para caché KV; en GPUs de 24 GB solo es viable con cuantización agresiva y contextos reducidos.
- La model card no documenta sesgos específicos ni evaluación de seguridad de la variante heretic.
- El repositorio se creó y actualizó el 13 de diciembre de 2026, con una ventana de publicación de 13 minutos; no hay historial de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pitcany/gemma-4-31B-it-heretic
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
- Pull request del método ARA: https://github.com/p-e-w/heretic/pull/211
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de modelos Gemma de DeepMind: https://deepmind.google/models/gemma/
