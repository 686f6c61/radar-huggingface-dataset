# Nexus-Labs/Nexus-v1-50M

## Resumen

Nexus-v1-50M es un modelo de lenguaje base de 47,6 millones de parametros (47.602.944 incluyendo embeddings) desarrollado por Nexus-Labs. Utiliza la arquitectura Qwen2 (`Qwen2ForCausalLM`) con embeddings de entrada y salida compartidos, y ha sido preentrenado desde cero (inicializacion aleatoria, semilla 42) sobre 1.040 millones de tokens en ingles en aproximadamente 6,5 horas sobre una unica GPU de portatil NVIDIA RTX 5090. No ha recibido ajuste por instrucciones.

El modelo esta disenado como un experimento de modelo pequeno orientado explicitamente a las cuatro categorias del Open SLM Leaderboard: ciencia de primaria (ARC), descripcion de actividades cotidianas (HellaSwag), texto fisico de caracter practico (PIQA) y problemas aritmeticos de primaria con solucion (ArithMark). Su relevancia radica en que documenta de forma transparente el proceso completo de entrenamiento, la seleccion de datos mediante clasificadores fastText y los resultados zero-shot, lo que lo convierte en una referencia util para investigar el comportamiento de modelos muy pequenos y el sobreajuste a benchmarks.

Con 13 capas, anchura 512, atencion GQA (8 cabezas de consulta y 2 de clave-valor) y un contexto de entrenamiento de solo 1.024 tokens, se trata de un modelo de laboratorio mas que de produccion: escribe texto con apariencia fluida pero frecuentemente incorrecto, y esta limitado al ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (`Qwen2ForCausalLM`), transformer decoder-only con embeddings de entrada/salida compartidos |
| Parametros totales | 47.602.944 (8.388.608 corresponden a la tabla de embeddings) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 (pesos); los datos de entrenamiento quedan bajo las licencias de sus fuentes |
| Formato de pesos | safetensors (libreria transformers) |
| Anchura / capas | 512 / 13 |
| Atencion | 8 cabezas de 64 dimensiones, 2 cabezas clave-valor (GQA), RoPE base 1.000.000 |
| MLP | SwiGLU, dimension 1.536 |
| Vocabulario | 16.384 tokens (BPE byte-level) |
| Pasos de entrenamiento | 7.912 (una epoca, 128 secuencias de 1.024 tokens por paso) |
| Perdida de validacion final | 2,191 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only estilo Qwen2 con normalizacion RMSNorm, activacion SwiGLU de dimension 1.536, atencion con grouped-query attention (8 cabezas de consulta, 2 de clave-valor) y RoPE con base 1.000.000. Los embeddings de entrada y salida estan atados, lo que reduce el recuento de parametros efectivo. El tokenizador es un BPE byte-level de 16.384 tokens entrenado especificamente para este modelo sobre 160 MB de texto (mitad del pool de fuentes del mix de entrenamiento, mitad de FineWeb-Edu), con normalizacion NFC, separacion de cada digito en un token propio y `<|endoftext|>` (id 0) para fin de documento y padding. En texto held-out promedia 4,19 bytes por token y genera aproximadamente 1,09 veces mas tokens que el tokenizador de Qwen2.5.

El entrenamiento consistio en una unica pasada sobre 1.040 millones de tokens (1,41 millones de documentos en ingles), con AdamW (beta 0,9/0,95, weight decay 0,1, eps 1e-8), recorte de gradiente 1,0, learning rate pico 1e-3 con 791 pasos de warmup y decaimiento coseno hasta 1e-4, pesos en float32 con autocast bfloat16. La composicion del dataset fue: FineWeb-Edu (sample-10BT) 28,4%, Cosmopedia v2 28,2%, NVIDIA Nemotron-Pretraining-Specialized 18,5%, FineMath-4+ 11,4%, NuminaMath-CoT 8,1%, y DCLM-baseline y Ultra-FineWeb 5,4%. La seleccion de documentos se hizo con dos clasificadores de relevancia fastText entrenados sobre los splits de entrenamiento de ARC-Easy/Challenge, HellaSwag y PIQA; para ArithMark (sin split de entrenamiento) se usaron problemas de GSM8K y Orca-Math de NuminaMath-CoT como sustituto. Se eliminaron documentos que compartieran cualquier secuencia de 10 palabras con los conjuntos de validacion o test de ARC, HellaSwag o PIQA, o con ArithMark-3. No hubo RLHF ni DPO: es un modelo puramente preentrenado.

## Capacidades

- Generacion de texto autoregresiva en ingles, sin ajuste por instrucciones ni formato de chat.
- Razonamiento basico de sentido comun y ciencia de nivel escolar (ARC-Easy 48,06 en acc_norm).
- Resolucion de problemas aritmeticos sencillos de primaria (ArithMark-2 43,24, ArithMark-3 37,50).
- Continuacion de texto descriptivo y how-to (HellaSwag 29,98, PIQA 66,49).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso estructurado.
- Capacidad multilingue nula: solo ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion sobre modelos pequenos: sirve como linea base reproducible para estudiar el efecto del tamano, la tokenizacion y la seleccion de datos en el rendimiento de modelos por debajo de 100M de parametros.
- Pruebas de infraestructura y pipelines de entrenamiento: su bajo coste (6,5 horas en una GPU de portatil) permite validar configuraciones de AdamW, schedules de learning rate y precision mixta antes de escalar.
- Generacion de texto de relleno en prototipos: util para maquetar interfaces o probar flujos de inferencia con `transformers` sin incurrir en costes de modelos grandes.
- Experimentos de destilacion y comparacion de tokenizadores: el tokenizador de 16.384 tokens permite medir el impacto de la tokenizacion en la eficiencia (bytes por token) frente a Qwen2.5.
- Evaluacion de metodologias de filtrado de datos: los clasificadores fastText y el filtrado de contaminacion documentados permiten replicar estudios sobre seleccion de datos orientada a benchmarks.
- Educacion y divulgacion: ejemplo didactico completo de entrenamiento desde cero, con hiperparametros, mix de datos y resultados publicados de forma transparente.

## Benchmarks y rendimiento

Resultados zero-shot publicados por el autor (lm-eval harness 0.4.13, float32, batch 16):

| Benchmark | Puntuacion | Metrica |
|---|---|---|
| ARC-Easy | 48,06 | acc_norm |
| ARC-Challenge | 26,62 | acc_norm |
| HellaSwag | 29,98 | acc_norm |
| PIQA | 66,49 | acc_norm |
| ArithMark-3 | 37,50 | precision de log-verosimilitud normalizada por longitud |
| ArithMark-2 | 43,24 | precision de log-verosimilitud bruta |

El autor estima un ArithMark-4 aproximado de ~32 (rango probable 27-36) y un Intelligence Index de ~16,8 (rango 15,5-18,0) incluyendo esa estimacion; sin ArithMark-4, el indice calculado es 18,69. Estas cifras son aproximadas y no oficiales. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en float32 (47,6M parametros x 4 bytes ≈ 190 MB de pesos, mas activaciones y cache KV), y unos 100 MB en float16/bfloat16.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el propio autor entreno en una RTX 5090 Laptop. Tambien funciona en CPU.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en dispositivos de gama baja.
- Opciones de despliegue: `transformers` (libreria nativa, con soporte de text-generation-inference y endpoints compatibles segun los tags). No se documentan variantes GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada; dado el tamano, se espera una latencia muy baja en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Nexus-v1-50M | 47,6M | 1.024 | Apache-2.0 | Preentrenado desde cero, solo ingles, sin ajuste por instrucciones |
| Nexus-v1-3M | ~3M (segun nombre) | no disponible | no disponible | Modelo hermano del mismo autor, mismo corpus de documentos |
| Qwen2.5 (variantes pequenas) | desde 0,5B | 32.768 (tipico) | Apache-2.0 | Tokenizador de referencia usado para comparar eficiencia; mucho mayor |

No se dispone de datos de rendimiento comparables de modelos de menos de 100M de parametros en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue ordenes ni mantiene formato de chat de forma fiable.
- Alto riesgo de alucinacion: el autor advierte que genera texto fluido pero frecuentemente incorrecto.
- Solo ingles; sin capacidad multilingue.
- Contexto muy limitado (1.024 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Entrenado con una sola pasada sobre ~1.000 millones de tokens, muy por debajo de lo habitual en modelos de produccion.
- Posible sobreajuste a las cuatro categorias del leaderboard por el diseno del mix de datos y los clasificadores de seleccion; los resultados pueden no generalizar a otras tareas.
- Sesgos: no se documentan evaluaciones de sesgo; al proceder de FineWeb-Edu, Cosmopedia y otras fuentes web, puede heredar sesgos de esos corpus.
- Licencia de pesos Apache-2.0, pero los datos de entrenamiento tienen licencias heterogeneas (ODC-By, Apache-2.0, CC-BY-4.0, CC-BY-SA-4.0, GFDL y terminos de DeepSeek o Phi-4 para subconjuntos sinteticos de Nemotron); conviene revisar la compatibilidad para uso comercial.
- No apto para produccion en tareas que requieran precision factual o razonamiento complejo.

## Enlaces

- Hugging Face: https://huggingface.co/Nexus-Labs/Nexus-v1-50M
- Modelo hermano Nexus-v1-3M: https://huggingface.co/Nexus-Labs/Nexus-v1-3M
