# Nexus-Labs/Nexus-v1-10M

## Resumen

Nexus-v1-10M es un modelo de lenguaje base de 9.971.968 parametros (incluyendo embeddings) desarrollado por Nexus-Labs, construido sobre la arquitectura Qwen2 (`Qwen2ForCausalLM`) y entrenado desde cero. Se trata de un modelo de investigacion orientado a explorar los limites de los modelos de lenguaje de muy pequeno tamano: fue preentrenado en una unica pasada sobre 1.120 millones de tokens en aproximadamente 58 minutos usando una sola GPU de portatil (NVIDIA RTX 5090 Laptop).

El modelo no esta ajustado por instrucciones (no instruction-tuned) y solo soporta ingles. Su proposito declarado es servir como referencia dentro de la categoria de "small language models" y del Open SLM Leaderboard, con un diseno de vocabulario reducido (8.192 tokens) que concentra aproximadamente cuatro quintas partes de los parametros en las capas del transformer. Emplea atencion con grouped-query attention (4 cabezas de consulta y 2 de clave-valor), MLP SwiGLU y embeddings de entrada/salida atados.

Es relevante ahora por su enfoque metodologico: seleccion de datos mediante clasificadores fastText alineados con las categorias de evaluacion del leaderboard, entrenamiento reproducible en hardware de consumo y publicacion de resultados zero-shot detallados. No obstante, sus puntuaciones en benchmarks como ARC-Challenge (23,98) y HellaSwag (27,79) estan en torno o por debajo del azar, lo que lo situa como una pieza de investigacion y no como un modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (`Qwen2ForCausalLM`), transformer decoder-only con embeddings de entrada/salida atados |
| Parametros totales | 9.971.968 (2.097.152 corresponden a la tabla de embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (pesos); datos de entrenamiento sujetos a las licencias de sus fuentes |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estilo Qwen2 con 10 capas, anchura de 256, 4 cabezas de atencion de dimension 64 y 2 cabezas de clave-valor (grouped-query attention), base RoPE de 1.000.000 y MLP SwiGLU de 768. El vocabulario es de 8.192 tokens mediante un tokenizador BPE byte-level entrenado sobre 160 MB de la mezcla de entrenamiento, con normalizacion NFC, separacion de cada digito como token individual y `<|endoftext|>` (id 0) para fin de documento y padding. Sobre el mismo texto genera aproximadamente 1,19 veces mas tokens que el tokenizador de Qwen2.5.

El entrenamiento consistio en una sola pasada sobre 1.120 millones de tokens (1,41 millones de documentos en ingles), repartidos en cuatro categorias al 25% cada una (ARC, HellaSwag, PIQA y aritmetica tipo ArithMark). Las fuentes fueron FineWeb-Edu (28,4%), Cosmopedia v2 (28,2%), NVIDIA Nemotron-Pretraining-Specialized (18,5%), FineMath-4+ (11,4%), NuminaMath-CoT (8,1%) y DCLM-baseline junto con Ultra-FineWeb (5,4%). La seleccion de documentos se hizo con dos clasificadores fastText de relevancia entrenados sobre los splits de entrenamiento de ARC-Easy/Challenge, HellaSwag y PIQA, con sustitucion por GSM8K y Orca-Math para ArithMark, y deduplicacion de secuencias de 10 palabras contra validacion y test. Se uso AdamW (beta 0,9/0,95, weight decay 0,1, eps 1e-8), clipping de gradiente 1,0, learning rate pico de 1,5e-3 con 500 pasos de warmup y decaimiento coseno hasta 1,5e-4, pesos en float32 con autocast bfloat16, semilla 42 y 34.272 pasos (64 secuencias de 512 tokens por paso). La perdida de validacion final fue 2,426 sobre 1.000 secuencias reservadas. No se documenta RLHF, DPO ni ninguna fase de ajuste posterior.

## Capacidades

- Generacion de texto autoregresiva en ingles, sin modo de instrucciones ni formato de chat.
- Razonamiento basico y respuesta a preguntas de conocimiento elemental (limitado por su tamano).
- Aritmetica de nivel escolar: el modelo fue entrenado con problemas aritmeticos con soluciones, aunque su precision es baja.
- Completado de texto y continuacion de documentos con coherencia local.
- Tokenizacion byte-level BPE compatible con el ecosistema transformers.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- Sin capacidades de vision, audio ni modo thinking.
- Monolinguee: solo ingles.

## Casos de uso

- Investigacion sobre modelos de muy pequeno tamano: sirve como punto de referencia reproducible para estudiar el efecto del tamano, el vocabulario y la seleccion de datos en modelos de menos de 10M de parametros.
- Experimentos de destilacion y curriculum learning: su arquitectura Qwen2 y su tokenizador permiten usarlo como alumno en pipelines de destilacion desde modelos mayores.
- Pruebas de infraestructura y tooling: al pesar apenas unos megabytes, es util para validar pipelines de transformers, text-generation-inference o despliegues de endpoints sin coste de GPU significativo.
- Educacion y demos: permite ilustrar en clase como funciona un transformer decoder-only completo, desde la tokenizacion hasta la generacion, en hardware de consumo.
- Generacion de texto de relleno y prototipado: util para maquetar interfaces o probar flujos de generacion antes de integrar un modelo mayor.
- Benchmarking de hardware y cuantizacion: su reducido tamano facilita medir latencia y throughput en CPU, GPU de consumo y entornos embebidos.
- Reproduccion de experimentos de seleccion de datos: el modelo documenta con detalle el filtrado por clasificadores fastText, lo que permite replicar o comparar metodologias.

## Benchmarks y rendimiento

Resultados zero-shot publicados por el autor (lm-eval harness 0.4.13, float32, batch 16):

| Benchmark | Puntuacion | Metrica |
|---|---|---|
| ARC-Easy | 41,41 | acc_norm |
| ARC-Challenge | 23,98 | acc_norm |
| HellaSwag | 27,79 | acc_norm |
| PIQA | 60,55 | acc_norm |
| ArithMark-3 | 35,90 | precision con log-verosimilitud normalizada por longitud |
| ArithMark-2 | 32,08 | precision con log-verosimilitud bruta |

El autor estima un valor aproximado de ArithMark-4 de ~30 (rango 26-35) y un Intelligence Index del Open SLM Leaderboard de ~10,8 (rango 9,5-12,1), calculado sin ArithMark-4 oficial. Sin ese conjunto, el indice sin el queda en 11,70. Estas cifras son estimaciones del autor, no puntuaciones oficiales. No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 100 MB en float32 (9,97M parametros x 4 bytes), aproximadamente 20 MB en bfloat16 y del orden de 5-10 MB en cuantizaciones de 4 bits.
- GPU recomendadas: cualquier GPU moderna; el propio autor entreno el modelo en una NVIDIA RTX 5090 Laptop. Tambien funciona en A100, H100, RTX 4090 y GPUs integradas.
- Cabe holgadamente en cualquier GPU de consumo, incluida la gama baja, y en CPU.
- Opciones de despliegue: transformers (referencia), text-generation-inference (el modelo declara compatibilidad con endpoints), y potencialmente llama.cpp u Ollama si se generan pesos GGUF, aunque no se documentan variantes.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento completo (1,12B tokens) en una RTX 5090 Laptop en 58 minutos sugiere una velocidad de entrenamiento alta, pero no se aportan metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Nexus-v1-10M | 9,97M | 512 | Apache-2.0 | Base, solo ingles, sin instruction tuning |
| Nexus-v1-3M | ~3M (no confirmado en detalle) | No disponible | Apache-2.0 | Mismo autor, mismo dataset y tokenizador, menor tamano |
| Modelos Qwen2 de referencia | Desde 0,5B | 32.768 | Apache-2.0 | Arquitectura identica pero escala muy superior |

No se dispone de datos de rendimiento comparables de otros modelos de menos de 10M de parametros en la informacion proporcionada. La comparacion con Qwen2 de mayor tamano es estructural, no de rendimiento.

## Limitaciones y advertencias

- Modelo base sin instruction tuning: no sigue instrucciones ni mantiene formato de chat de forma fiable.
- Calidad limitada: el propio autor advierte que genera texto fluido pero frecuentemente incorrecto.
- ARC-Challenge (23,98) esta por debajo del azar y HellaSwag (27,79) apenas lo supera, lo que indica razonamiento y sentido comun muy limitados.
- Solo ingles: no soporta castellano ni otros idiomas.
- Contexto de 512 tokens: inadecuado para conversaciones largas, documentos extensos o tareas de agente.
- Riesgo alto de alucinacion y de errores factuales por su reducido tamano y su corpus de entrenamiento.
- Sesgos: no se documentan evaluaciones de sesgo; el corpus (FineWeb-Edu, Cosmopedia, Nemotron) puede arrastrar sesgos de sus fuentes.
- Licencia Apache-2.0 para los pesos, pero los datos de entrenamiento tienen licencias heterogeneas (ODC-By, CC-BY-4.0, CC-BY-SA-4.0, GFDL y terminos de DeepSeek o Phi-4 para algunos subconjuntos sinteticos de Nemotron), lo que conviene revisar antes de un uso comercial.
- No apto para produccion en tareas que requieran precision, multilingueismo o contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/Nexus-Labs/Nexus-v1-10M
- Modelo hermano Nexus-v1-3M: https://huggingface.co/Nexus-Labs/Nexus-v1-3M
- Open SLM Leaderboard (referenciado por el autor): no disponible
- Paper, blog o repositorio adicional: no disponible
