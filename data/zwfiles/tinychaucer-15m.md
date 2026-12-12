# zwfiles/tinychaucer-15m

## Resumen

TinyChaucer-15M es un modelo de lenguaje de tipo base, desarrollado por el usuario zwfiles, especializado en inglés medio (middle english, código ISO `enm`). Se trata de un modelo diminuto de 12,6 millones de parámetros reales (aunque el nombre comercial indica 15M) construido con arquitectura Llama y entrenado desde cero en una única GPU NVIDIA L4 de Google Colab en 87 segundos. Su propósito es didáctico: ilustrar el ciclo completo de preentrenamiento de un LLM a una escala reproducible en minutos.

El modelo emplea una arquitectura Llama clásica con RoPE, RMSNorm, SwiGLU y atención con consultas agrupadas (6 cabezas de consulta y 2 de clave/valor), 6 capas, tamaño oculto de 384 y una ventana de contexto de 512 tokens. Incluye un tokenizador BPE a nivel de byte de 8.192 tokens entrenado sobre el propio corpus, lo que permite representar caracteres del inglés medio como `þ` y `ȝ` de forma nativa.

Es relevante como ejemplo educativo de preentrenamiento desde cero con un corpus especializado y un schedule Warmup-Stable-Decay, y como curiosidad técnica para generación de texto en inglés medio. No es un modelo de chat ni sigue instrucciones: es un modelo base que continúa texto a partir de un prefijo. Su licencia Apache 2.0 facilita su reutilización y experimentación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (RoPE, RMSNorm, SwiGLU, GQA con 6 cabezas de consulta y 2 de clave/valor), 6 capas, hidden size 384, embeddings de entrada/salida atados |
| Parámetros totales | 12.587.904 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | f16 y q8_0 (GGUF); safetensors en precisión original |
| Idiomas soportados | inglés medio (`enm`), con mezcla de inglés moderno por las ediciones empleadas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de estilo Llama con 6 capas, dimensión oculta de 384, RoPE para codificación posicional, RMSNorm para normalización, activación SwiGLU y atención con consultas agrupadas (6 cabezas de consulta y 2 de clave/valor). Los embeddings de entrada y salida están atados. El tokenizador es un BPE a nivel de byte de 8.192 tokens entrenado sobre el propio corpus, lo que permite tokenizar de forma eficiente grafías del inglés medio como *knyght*, *thurgh*, `þ` y `ȝ`.

El entrenamiento se realizó desde cero sobre 2,35 millones de tokens (unos 7,9 millones de caracteres tras limpieza) procedentes de 11 volúmenes de dominio público de Project Gutenberg, incluyendo *The Canterbury Tales*, *Morte d'Arthur*, *Sir Gawain and the Green Knight*, *The Forme of Cury*, *Piers Plowman*, obras de Chaucer y Gower. Se aplicó una limpieza que elimina cabeceras y licencias de Gutenberg, números de línea, marcadores de notas y variantes textuales de las ediciones de Skeat y Macaulay. Los bloques de 512 tokens se barajaron y se dividieron 95/5 en entrenamiento y validación.

El entrenamiento usó una única NVIDIA L4 con autocast bf16, optimizador AdamW (betas 0.9/0.95, weight decay 0.1, grad clip 1.0), 1.360 pasos (5 épocas de 272 lotes de 16×512 tokens, unos 8k tokens por paso) y un schedule Warmup-Stable-Decay: warmup lineal del 10% hasta 1e-3, fase estable del 75% y decaimiento lineal del 15% hasta el 5% del pico. La pérdida final fue de 3,55 en entrenamiento y 3,839 en validación (perplejidad 46,5). La fase de decaimiento por sí sola redujo la pérdida de validación de 4,04 a 3,84.

## Capacidades

- Generación de texto en inglés medio: continúa prefijos de líneas, discursos, pasajes narrativos o recetas medievales.
- Modelado de estilo: reproduce la forma y el registro de textos como *The Forme of Cury* o *The Canterbury Tales*.
- Tokenización nativa de caracteres y grafías del inglés medio (`þ`, `ȝ`, *knyght*, *thurgh*).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No es un modelo de chat: no sigue instrucciones ni mantiene diálogo.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada al inglés medio con contaminación de inglés moderno.
- No tiene conocimiento factual fiable: es un modelo base de continuación de texto.

## Casos de uso

- Docencia sobre el ciclo de preentrenamiento de LLM: sirve como ejemplo reproducible en minutos de limpieza de corpus, tokenizador BPE, empaquetado de secuencias, arquitectura Llama y schedule WSD, adecuado para cursos y talleres.
- Generación de texto creativo en inglés medio: útil para escribir pasajes, diálogos o versos con sabor medieval a partir de un prefijo, gracias a su entrenamiento específico en fuentes como Chaucer o Gower.
- Recreación de recetas medievales: el modelo ha aprendido la estructura de *The Forme of Cury* y puede continuar recetas con vocabulario y sintaxis propios del recetario, útil para divulgación histórica o gastronomía experimental.
- Prototipado rápido de pipelines de NLP: al ser un modelo de 12,6M parámetros y 25 MB en f16, permite probar integraciones con transformers, llama.cpp u Ollama sin coste de infraestructura.
- Demostraciones de despliegue local: cabe en cualquier GPU de consumo e incluso en CPU, por lo que es idóneo para talleres sobre Ollama, GGUF o TGI a pequeña escala.
- Experimentación con tokenizadores especializados: su BPE de 8.192 tokens sobre corpus medieval sirve para estudiar el impacto de la tokenización en lenguas históricas y en grafías no estándar.
- Pruebas de evaluación de modelos base: útil como caso de referencia para medir perplejidad, pérdida de validación y comportamiento de decaimiento de LR en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento reportados son de entrenamiento y validación:

| Métrica | Valor |
|---|---|
| Pérdida de entrenamiento (media de últimos pasos) | 3,55 |
| Pérdida de validación | 3,839 |
| Perplejidad de validación | 46,5 |
| Pérdida de validación antes del decaimiento de LR | 4,04 |
| Pérdida de validación tras el decaimiento de LR | 3,84 |
| Tokens de entrenamiento | 2,35 millones |
| Tiempo de entrenamiento | 87 segundos en 1× NVIDIA L4 |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en f16 (25 MB de pesos más activaciones y caché KV para contexto de 512 tokens); en q8_0, unos 14 MB de pesos.
- GPU recomendadas: cualquier GPU moderna, incluida NVIDIA L4, RTX 4090, RTX 3060 o incluso GPUs integradas; también funciona en CPU.
- Cabe holgadamente en cualquier GPU de consumo y en sistemas embebidos.
- Opciones de despliegue: transformers (AutoModelForCausalLM), llama.cpp, Ollama (`ollama run zwfiles/tinychaucer` o `ollama run hf.co/zwfiles/tinychaucer-15m:F16`), text-generation-inference (TGI) y endpoints compatibles.
- Latencia y throughput: no se han publicado mediciones formales; por el tamaño del modelo, la generación es prácticamente instantánea en GPU y muy rápida en CPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia categórica, se trata de un modelo base de 12,6M de parámetros especializado en inglés medio, una categoría muy poco poblada; los modelos pequeños multilingües o de dominio general de tamaño similar no son directamente comparables en corpus ni en propósito. Datos comparativos: no disponible.

## Limitaciones y advertencias

- Es un modelo base, no un modelo de chat: no sigue instrucciones ni mantiene conversaciones.
- No tiene conocimiento factual fiable y puede producir texto plausible pero sin veracidad histórica o lingüística.
- Riesgo alto de alucinación en cualquier tarea que requiera precisión factual.
- La ventana de contexto es de solo 512 tokens, insuficiente para documentos largos o conversaciones multi-turno.
- El corpus mezcla inglés medio con inglés moderno (introducciones y glosas de las ediciones, Malory en ortografía moderna), por lo que la salida puede contaminarse con formas modernas.
- La validación procede de los mismos libros que el entrenamiento, por lo que la perplejidad reportada no mide generalización a textos externos.
- El corpus es pequeño (2,35M tokens) y la pérdida de validación seguía bajando al final del entrenamiento, lo que indica que el modelo está lejos de su techo de datos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no es adecuado para producción en tareas que requieran fiabilidad.
- No dispone de filtros de seguridad ni de alineación; puede generar contenido inapropiado si se le induce.
- El nombre "15M" no coincide con los parámetros reales (12,6M), lo que puede confundir en comparaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zwfiles/tinychaucer-15m
- Repositorio Ollama: `zwfiles/tinychaucer` (f16, 25 MB) y `zwfiles/tinychaucer:q8_0` (14 MB)
- Corpus de entrenamiento (Project Gutenberg):
  - The Canterbury Tales: https://www.gutenberg.org/ebooks/22120
  - Morte d'Arthur vol. 1: https://www.gutenberg.org/ebooks/1251
  - Morte d'Arthur vol. 2: https://www.gutenberg.org/ebooks/1252
  - Sir Gawain and the Green Knight: https://www.gutenberg.org/ebooks/14568
  - The Forme of Cury: https://www.gutenberg.org/ebooks/8102
  - Piers Plowman vol. 1: https://www.gutenberg.org/ebooks/43660
  - Piers Plowman vol. 2: https://www.gutenberg.org/ebooks/43661
  - Chaucer vol. 1 (Romaunt, minor poems): https://www.gutenberg.org/ebooks/43089
  - Chaucer vol. 2 (Boece, Troilus): https://www.gutenberg.org/ebooks/44833
  - Chaucer vol. 3 (Fame, Legend, Astrolabe): https://www.gutenberg.org/ebooks/45027
  - Gower, Confessio Amantis: https://www.gutenberg.org/ebooks/266
