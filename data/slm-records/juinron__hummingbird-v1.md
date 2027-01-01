# SLM-Records/juinron__Hummingbird-V1

## Resumen

Hummingbird-V1 es un modelo de lenguaje causal en inglés de 9.592.720 parámetros entrenado desde cero por el autor `juinron` y distribuido bajo el identificador `SLM-Records/juinron__Hummingbird-V1`. Se trata de un modelo base de completado y ranking de continuaciones, no de un asistente ajustado con instrucciones: su interfaz prevista es puntuar verosimilitud de candidatos y completar textos cortos.

El checkpoint publicado corresponde a una fase base de 1.500 millones de tokens entrenada con el optimizador Muon, seguida de una continuación sobre corpus natural de 500.170.752 tokens, hasta un total acumulado de 2.000.170.752 presentaciones de tokens. La arquitectura es un transformer causal clásico de 14 capas, dimensión oculta 240, atención con 6 cabezas de consulta y 2 de clave-valor, MLP SwiGLU y vocabulario BPE de 4.096 tokens con contexto máximo de 2.048 posiciones.

Su relevancia es la de un banco de pruebas de bajo coste para experimentos con Muon y para investigación sobre modelos de menos de 10 millones de parámetros. El propio autor declara que existe una versión posterior, `juinron/Hummingbird-V2`, y que las puntuaciones publicadas son autoevaluaciones pendientes de verificación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decodificador), RoPE, RMSNorm con normalización QK por cabeza, MLP SwiGLU, embeddings atados entrada/salida |
| Parametros totales | 9.592.720 (metadatos del Hub: 9.756.560) |
| Parametros activos | No procede (no es MoE) |
| Longitud de contexto | 2.048 tokens máximo; 512 tokens durante el entrenamiento |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan recetas de cuantización) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas / dimensión oculta | 14 / 240 |
| Atención | 6 cabezas de consulta, 2 cabezas KV, dimensión de cabeza 40 |
| Tamaño intermedio MLP | 640 |
| Vocabulario | 4.096 tokens, BPE a nivel de byte con tratamiento de dígitos |
| Contexto de entrenamiento | 512 tokens |
| Tamaño del repo | 0,0 GB (según metadatos del Hub) |

## Arquitectura y entrenamiento

El modelo es un transformer causal estándar, entrenado con modelado de lenguaje autorregresivo de izquierda a derecha y una única pasada de bucle de capas. La clase histórica de Python se denomina `MicroLoopForDiffusionLM`, pero el autor aclara que este checkpoint no usa difusión: la nomenclatura es heredada. Emplea RoPE para posiciones, RMSNorm y normalización QK por cabeza, con 14 capas y 240 dimensiones ocultas; el MLP SwiGLU tiene tamaño intermedio 640 y los embeddings de entrada y salida están atados. La atención usa 6 cabezas de consulta y 2 cabezas KV (agrupada), con dimensión de cabeza 40.

El entrenamiento se divide en dos fases. La fase base consumió 1.500.000.000 presentaciones de tokens; la continuación sobre corpus natural añadió 500.170.752, para un total acumulado de 2.000.170.752. El split de entrenamiento empaquetado tiene 1.091.660.174 tokens únicos. Se usó Muon para las matrices ocultas bidimensionales y AdamW para embeddings y el resto de pesos, con tasa de aprendizaje pico de 3,0e-04, batch efectivo de 262.144 tokens y semilla 42. La continuación natural fue deduplicada globalmente (exacta y casi exacta) y contrastada frente a conjuntos de protección de prompts de Open SLM y ArithMark-3. Las fuentes empaquetadas declaradas son `natural_fineweb_edu` (570.339.212 tokens), `natural_dclm` (211.970.663), `natural_cosmopedia_v2` (168.663.969), `natural_fineweb_hq` (109.226.534) y `natural_finemath_4plus` (53.640.449). El checkpoint elegido se seleccionó comparando resultados en los checkpoints de continuación de 250M, 500M, 750M y 1B, lo que introduce sesgo de selección según el propio autor. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto en inglés mediante continuación de prompt en modo causal.
- Puntuación de verosimilitud de continuaciones candidatas, declarada por el autor como su interfaz más sólida (`use_cache=False` en el ejemplo de uso).
- Modelado de lenguaje de dominio general sobre corpus web educativo, matemático y de historias cortas.
- Aritmética básica y tareas de elección múltiple de dificultad baja, evaluadas en ArithMark-3, ARC y PIQA.
- Sin soporte documentado de tool calling ni de function calling.
- Sin soporte documentado de agentes, razonamiento multi-paso ni modo de pensamiento.
- Multilingüismo: solo inglés.
- Sin capacidades de visión, audio ni modalidades adicionales.
- Sin ajuste de instrucciones: no es un asistente conversacional pese al tag `conversational` del Hub.

## Casos de uso

- Puntuación de candidatos en sistemas de ranking de texto: el modelo expone log-probabilidades por token y el autor recomienda la puntuación de continuaciones candidatas como interfaz principal, útil para elegir entre respuestas o completados pregenerados.
- Generación de texto de juguete y prototipado de pipelines: con 9,6 millones de parámetros se puede ejecutar en CPU para validar tokenizadores, formateo de datos y flujos de evaluación antes de escalar a modelos mayores.
- Investigación sobre el optimizador Muon: el checkpoint documenta hiperparámetros concretos (lr 3,0e-04, batch 262.144 tokens, Muon + AdamW) y curvas por hitos de continuación, lo que lo convierte en una referencia reproducible para estudios comparativos de optimizadores en modelos pequeños.
- Docencia y prácticas de entrenamiento: su tamaño y su receta completa permiten reproducir fases de preentrenamiento en hardware de consumo y estudiar el efecto de la deduplicación y de los数据集 de protección de benchmarks.
- Evaluación de metodologías de benchmark: al publicar resultados en HellaSwag, ARC, PIQA y ArithMark-3 con selección de checkpoint por rendimiento, sirve como caso de estudio sobre sesgo de selección y necesidad de verificación independiente.
- Filtrado ligero de datos: su uso como modelo de perplejidad para descartar o priorizar documentos en inglés dentro de corpus de entrenamiento, aprovechando su bajo coste de inferencia.
- Completado de texto muy restringido: generación de fragmentos cortos de hasta unas decenas de tokens sobre dominios vistos (texto educativo, matemáticas elementales, historias simples), siempre con revisión humana.

## Benchmarks y rendimiento

Resultados de autoevaluación publicados en la model card (porcentajes; exactitud de continuación normalizada cuando aplica):

| Benchmark | Hummingbird-V1 |
|---|---:|
| HellaSwag | 27,56 |
| ARC-Easy | 33,12 |
| ARC-Challenge | 22,27 |
| PIQA | 55,55 |
| ArithMark-3 | 36,10 |
| Chance-normalized Intelligence Index | 7,598 |

No se han publicado comparaciones con modelos similares en la información disponible. El autor advierte de que estas cifras son autoevaluaciones y de que un resultado oficial de leaderboard requiere verificación independiente; además, el checkpoint se seleccionó entre varios hitos usando estos mismos benchmarks, por lo que las puntuaciones están sesgadas al alza.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 40 MB en FP32 (9,59 M de parámetros × 4 bytes) más el estado de activaciones; en BF16/FP16 rondaría los 20 MB. Con el vocabulario de 4.096 tokens, la memoria de activaciones es despreciable frente a modelos de miles de millones de parámetros.
- GPU recomendadas: cualquiera con soporte de PyTorch, incluida una GPU integrada; no requiere A100, H100 ni RTX 4090. Funciona en CPU sin problemas.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual e incluso en Raspberry Pi o en portátiles sin GPU dedicada.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (única vía documentada). El autor no documenta soporte de llama.cpp, Ollama, vLLM ni TGI, y la ausencia de caché KV en esta vista previa penaliza la generación de secuencias largas, ya que se recalcula todo el contexto activo en cada paso.
- Latencia y throughput estimados: no disponibles. Al no implementar caché KV, el coste por token crece de forma cuadrática con la longitud de la secuencia generada; la puntuación de candidatos, en cambio, es una sola pasada hacia adelante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Rendimiento publicado |
|---|---:|---:|---|---|---|
| Hummingbird-V1 | 9,59 M | 2.048 | Apache 2.0 | Inglés | HellaSwag 27,56; PIQA 55,55 (autoevaluación) |
| Hummingbird-V2 | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |
| Alternativas comparables de menos de 10 M de parámetros | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos verificables de modelos comparables de la misma categoría (modelos causales en inglés de menos de 10 millones de parámetros entrenados desde cero), por lo que no se ofrece una comparativa cuantitativa. La única referencia interna es `juinron/Hummingbird-V2`, indicada por el autor como nueva versión sin especificaciones publicadas aquí.

## Limitaciones y advertencias

- Con 9,59 millones de parámetros, el conocimiento factual, el razonamiento y la coherencia generativa son muy limitados; el autor lo califica explícitamente como inadecuado para decisiones médicas, legales, financieras o de seguridad.
- No está alineado con criterios de seguridad ni ajustado con instrucciones: no es un asistente y no debe usarse como tal sin un pipeline adicional.
- Riesgo alto de alucinación: es un modelo de continuación, no un sistema de respuesta con control de veracidad.
- Solo inglés; sin capacidades multilingües documentadas.
- Contexto máximo de 2.048 tokens, pero entrenado con 512 tokens de contexto, lo que degrada la calidad más allá de ese rango.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución y con las obligaciones de NOTICE y del fichero LICENSE; los datos de entrenamiento derivan de corpus web y sintéticos que pueden contener errores, sesgos y material indeseado.
- La vista previa no implementa caché KV, por lo que la generación autorregresiva es lenta y poco adecuada para producción conversacional.
- Sesgo de selección de checkpoint: se eligió el hito de 500M de continuación por su rendimiento en los benchmarks que luego se reportan.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código Python del repositorio del modelo; conviene auditar ese código antes de desplegarlo.
- El tag `conversational` del Hub no se corresponde con la realidad del modelo, que es una base sin ajuste conversacional.
- Descargas y likes registrados en el Hub: 0 en el momento de la consulta, sin evidencia pública de adopción ni de validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/juinron__Hummingbird-V1
- Modelo original del autor: https://huggingface.co/juinron/Hummingbird-V1
- Nueva versión declarada: https://huggingface.co/juinron/Hummingbird-V2
- Datasets citados:
  - https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
  - https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
  - https://huggingface.co/datasets/epfml/FineWeb-HQ
  - https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
  - https://huggingface.co/datasets/HuggingFaceTB/finemath
  - https://huggingface.co/datasets/roneneldan/TinyStories
- Paper, blog o repositorio adicionales: no disponible.
