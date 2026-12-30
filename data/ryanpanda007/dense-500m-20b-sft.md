# ryanpanda007/dense-500m-20b-sft

## Resumen
dense-500m-20b-sft es un modelo de chat de 506,5 millones de parametros, denso y de arquitectura decoder-only estilo LLaMA, desarrollado por el usuario ryanpanda007 y publicado en Hugging Face. Se ha entrenado desde inicializacion aleatoria sobre 20.000 millones de tokens de pretraining (11.540 millones unicos) y posteriormente se ha sometido a un ajuste supervisado de parametros completos para chat y tool calling. Carga con `transformers` estandar (`LlamaForCausalLM`) sin necesidad de `trust_remote_code`.

El modelo es relevante como caso de estudio de un entrenamiento completo "from scratch" a escala pequena con presupuesto de datos modesto: demuestra que un modelo de 500M puede producir texto fluido, mantener el formato de plantilla de chat y generar llamadas a herramientas con JSON sintacticamente valido, pero carece de fiabilidad factica y de razonamiento multi-paso. Su puntuacion en GSM8K (1-4%) y en MMLU (31,6%) refleja las limitaciones esperables de esta escala.

La ventana de contexto declarada es de 4096 tokens (`max_position_embeddings`), con un tokenizer BPE propio de 49.152 entradas. La licencia es "other", sin terminos comerciales detallados en la informacion disponible, y el unico idioma soportado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo LLaMA (`LlamaForCausalLM`), denso |
| Parametros totales | 506.524.672 (506,5M), embeddings atados (`tie_word_embeddings: true`) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (`max_position_embeddings`); el pretraining incluyo una fase con 8192 |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | safetensors (`model.safetensors`, bfloat16) |

Detalles adicionales de arquitectura: `hidden_size` 1024, 30 capas, 16 cabezas de atencion y 4 cabezas KV (GQA, `head_dim` 64), `intermediate_size` 4096 con SwiGLU, `vocab_size` 49.152 (tokenizer BPE byte-level v2 propio con 11 tokens especiales), `rope_theta` 100.000, `rms_norm_eps` 1e-6. El `lm_head` comparte pesos con la embedding de entrada y no se almacena por separado.

## Arquitectura y entrenamiento
El modelo es un decoder Transformer denso convencional con normalizacion RMSNorm, atencion con grouped-query attention y MLP SwiGLU. No emplea mezcla de expertos ni innovaciones de atencion lineal o decodificacion especulativa segun la informacion disponible. La inicializacion fue aleatoria y el entrenamiento uso precision bf16 con pesos maestros en fp32, AdamW (beta 0,9/0,95, weight decay 0,1, grad clip 1,0) y un scheduler coseno, en data-parallel con 2 GPU.

El pretraining consumio 282.283 pasos y 19.999B tokens en cuatro fases: principal (contexto 2048, 150.586 pasos, 9,87B tokens, LR pico 6e-4), cola con datos de calidad (contexto 2048, +25.515 pasos, 1,67B tokens, LR 6e-5), contexto largo (contexto 8192, +7.629 pasos, 2,00B tokens, LR 6e-6) y extension (contexto 2048, +98.553 pasos, 6,46B tokens, LR 6e-5). La mezcla principal fue FineWeb-Edu 39%, DCLM 30%, Cosmopedia-v2 8%, codigo Python 8%, FineMath-3plus 7% y Wikipedia 8%. Los datos se deduplicaron y se descontaminaron frente a los benchmarks de evaluacion. La perdida descendio de 11,0 a aproximadamente 2,0.

El ajuste supervisado de chat, que produce este checkpoint, duro 35.950 pasos (3 epocas, 65.536 tokens/paso, LR 1e-10 a 1e-6, contexto 4096) y calculo la perdida unicamente sobre el contenido del asistente, las llamadas a herramientas del asistente y el token de fin de secuencia. El flujo de datos (854M tokens) combino smol-smoltalk (480k), OpenHermes-2.5 (1,0M), hermes-function-calling-v1 (11,6k), APIGen-MT-5k (512), reasoning-gsm8k (7,5k), reasoning-math (7,5k) y reasoning-orca-math (200k).

## Capacidades
- Generacion de texto fluido en ingles con respuestas cortas y bien formateadas.
- Comprension de la plantilla de chat y de la sintaxis de llamadas a herramientas: JSON valido en aproximadamente el 95% de los casos, aunque exactamente correcto (nombre mas argumentos) en torno al 45%.
- Razonamiento basico y respuestas de opcion multiple por encima del azar en tareas de conocimiento (PIQA 67,3%, ARC-Easy 39,3%, MMLU 31,6%).
- Capacidad aritmetica y de razonamiento multi-paso muy limitada (GSM8K 1-4%).
- Sin capacidades de vision, audio ni modalidades adicionales segun la informacion disponible.
- Sin modo "thinking" explicito; la model card advierte de que el modelo puede continuar una pregunta no matematica como si fuera un problema de matematicas.
- Adecuado para experimentos de formato, no para tareas facticas.

## Casos de uso
- Prototipado de agentes que verifican sus propias respuestas: el modelo emite llamadas a herramientas con JSON valido en aproximadamente el 95% de los casos, lo que permite integrarlo en un bucle de ejecucion con comprobacion externa de argumentos.
- Experimentos de plantilla de chat y evaluacion de formatos: sirve para probar plantillas de chat y esquemas de tool calling en un modelo local diminuto antes de escalar a modelos mayores.
- Chat local de bajo consumo: con 506M parametros puede ejecutarse en CPU o en GPU de gama baja para pruebas de interfaz conversacional en desarrollo.
- Generacion de texto corto y plantillas: puede producir respuestas breves y coherentes para tareas de relleno de texto o generacion de ejemplos sinteticos en fase de pruebas.
- Investigacion sobre entrenamiento desde cero: el checkpoint y la receta de 20B tokens permiten reproducir, comparar o continuar entrenamientos a escala pequena con `transformers`.
- Base para ajuste posterior en dominios acotados: al ser un modelo pequeno con formato de chat ya aprendido, puede servir como punto de partida para SFT en tareas especificas donde no se requiera conocimiento factual amplio.
- Pruebas de pipelines de despliegue: permite validar infraestructura (servidores de inferencia, cuantizacion, plantillas) con un modelo de peso reducido antes de desplegar alternativas mayores.

## Benchmarks y rendimiento
Los resultados publicados se han obtenido con decodificacion greedy. Las tareas de cloze puntuan la verosimilitud de cada continuacion candidata; GSM8K compara el ultimo numero generado con la respuesta correcta; la evaluacion de herramientas comprueba el nombre exacto y los argumentos.

| Tarea | Precision | n | Nivel aleatorio |
|---|---|---|---|
| ARC-Easy | 39,3% (118/300) | 300 | 25% |
| ARC-Challenge | 26,0% (78/300) | 300 | 25% |
| HellaSwag | 36,7% (109/300) | 300 | 25% |
| PIQA | 67,3% (202/300) | 300 | 50% |
| OpenBookQA | 31,7% (95/300) | 300 | 25% |
| MMLU | 31,6% (36/114) | 114 | 25% |
| LAMBADA (prediccion de ultima palabra) | 30,7% (92/300) | 300 | ~0% |

| Ajuste GSM8K | Precision |
|---|---|
| Prompt plano 4-shot, n=200 | 1,0% (2/200) |
| Prompt plano 4-shot, n=500 | 1,4% (7/500) |
| Prompt en formato chat, greedy, n=200 | 4,0% (8/200) |
| Prompt en formato chat, greedy, n=500 | no disponible (dato truncado en la informacion proporcionada) |

No se proporcionan comparaciones con modelos similares en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bfloat16: aproximadamente 1 GB para los pesos (506,5M parametros x 2 bytes), mas la memoria de activaciones y KV cache; holgadamente por debajo de 2 GB en la practica.
- En cuantizacion (no especificada en la model card) el modelo cabria en menos de 1 GB, aunque no se ofrecen cifras oficiales.
- Cabe en cualquier GPU de consumo, incluidas RTX 3060, RTX 4060 o RTX 4090, y probablemente incluso en CPU con memoria suficiente para pruebas de baja latencia.
- GPU de datacenter (A100, H100) innecesarias por tamano; pueden usarse para lotes grandes y despliegue de alta concurrencia.
- Opciones de despliegue compatibles: `transformers` estandar (sin `trust_remote_code`), y en principio servidores compatibles con arquitectura LLaMA (vLLM, TGI, llama.cpp, Ollama) siempre que soporten el tokenizer personalizado; no se han publicado instrucciones o verificaciones especificas en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
La informacion proporcionada no incluye datos de modelos comparables de la misma escala o categoria.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dense-500m-20b-sft | 506,5M (denso) | 4096 | MMLU 31,6%; GSM8K 1-4%; PIQA 67,3% | other | Hugging Face |
| Alternativas similares | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Fiabilidad factica muy baja: la propia model card advierte de que el modelo "no es fiable" en conocimientos; las respuestas pueden ser fluidas pero incorrectas.
- Razonamiento multi-paso y aritmetica limitados: GSM8K entre el 1% y el 4% segun el ajuste del prompt.
- Alucinacion frecuente en preguntas facticas: el modelo "conoce" por familiaridad estadistica, no por recuperacion fiable.
- Colas en bucle: en algunos prompts repite frases como "The answer is" de forma indefinida.
- Llamadas a herramientas: JSON valido en aproximadamente el 95% de los casos, pero exactamente correcto solo en alrededor del 45%; no debe confiarse su ejecucion sin validacion externa.
- Tokenizer de 49.152 entradas con cobertura byte incompleta: algunos caracteres (tabulador, `\r`, ciertas letras latinas acentuadas) se mapean a `<unk>`, lo que puede degradar el texto que los contenga.
- Solo ingles: no hay soporte multilingue declarado.
- Licencia "other": no se detallan los terminos de uso comercial en la informacion disponible; conviene revisar el fichero de licencia del repositorio antes de un uso en produccion.
- Riesgo de confundir tareas: la model card menciona que el SFT puede llevar al modelo a continuar una pregunta no matematica como si fuera un problema de matematicas.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible, pero al entrenarse sobre datos web en ingles es esperable el sesgo inherente de esas fuentes.

## Enlaces
- Hugging Face: https://huggingface.co/ryanpanda007/dense-500m-20b-sft
- Paper, blog, repositorio y demos: no disponible en la informacion proporcionada.
