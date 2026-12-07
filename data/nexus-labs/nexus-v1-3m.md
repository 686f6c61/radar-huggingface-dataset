# Nexus-Labs/Nexus-v1-3M

## Resumen

Nexus-v1-3M es un modelo de lenguaje base de 3.018.880 parametros (incluyendo embeddings) desarrollado por Nexus-Labs. Sigue la arquitectura Qwen2 (`Qwen2ForCausalLM`) con embeddings de entrada y salida atados, y fue entrenado desde cero sobre 1.120 millones de tokens en aproximadamente 77 minutos usando una unica GPU de portatil (NVIDIA RTX 5090 Laptop). No ha pasado por ningun proceso de ajuste por instrucciones: es un modelo puramente preentrenado.

El modelo es relevante como ejercicio de investigacion en modelos de escala extrema (small language models), demostrando que es posible entrenar un transformer funcional desde cero con recursos muy limitados. Su vocabulario reducido de 8.192 tokens mantiene aproximadamente dos tercios de los parametros en las capas del transformer. Su ventana de contexto de entrenamiento es de solo 512 tokens y esta disenado exclusivamente para ingles.

Con 3 millones de parametros, el modelo produce texto con apariencia fluida pero frecuentemente incorrecto. Sus resultados en benchmarks estan cerca del azar en tareas de razonamiento (ARC-Challenge 22,95; HellaSwag 27,08), lo que lo situa como una pieza de investigacion y no como una herramienta de produccion. Se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (`Qwen2ForCausalLM`), transformer decoder-only con embeddings de entrada/salida atados |
| Parametros totales | 3.018.880 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, probablemente float32/bfloat16) |
| Idiomas soportados | ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen2 con una anchura de 128 dimensiones y 8 capas. La atencion usa 4 cabezas de 32 dimensiones con 2 cabezas key-value (grouped-query attention) y RoPE con base 1.000.000. La MLP es SwiGLU con dimension 512 y el vocabulario es de 8.192 tokens. El tokenizador es un BPE a nivel de byte entrenado especificamente para este modelo sobre 160 MB de su mezcla de entrenamiento, con normalizacion NFC y el mismo pre-tokenizador que Qwen2.5 (cada digito es un token separado); produce aproximadamente 1,19 veces mas tokens que el de Qwen2.5 sobre el mismo texto.

El entrenamiento consistio en una pasada sobre 1.120 millones de tokens (1,41 millones de documentos en ingles) durante 34.272 pasos (64 secuencias de 512 tokens por paso). Se uso AdamW (beta 0,9/0,95, weight decay 0,1, eps 1e-8), clipping de gradiente 1,0, learning rate pico de 1,5e-3 con 500 pasos de warmup y decaimiento coseno hasta 1,5e-4. Los pesos se mantuvieron en float32 con autocast en bfloat16. La perdida de validacion final fue de 2,834 sobre 1.000 secuencias retenidas. La mezcla de datos se selecciono con dos clasificadores fastText de relevancia entrenados sobre los splits de entrenamiento de ARC, HellaSwag y PIQA, y se elimino cualquier documento con solapamiento de 10 palabras con los conjuntos de validacion o test. Las fuentes principales fueron FineWeb-Edu (28,4%), Cosmopedia v2 (28,2%), Nemotron-Pretraining-Specialized (18,5%), FineMath-4+ (11,4%), NuminaMath-CoT (8,1%) y DCLM-baseline/Ultra-FineWeb (5,4%).

## Capacidades

- Generacion de texto autoregresiva en ingles (modelo base, sin ajuste por instrucciones).
- Continuacion de texto y completado de secuencias cortas.
- Razonamiento aritmetico basico a nivel de educacion primaria (entrenado con problemas de ArithMark y NuminaMath-CoT).
- Respuesta a preguntas de ciencia de nivel escolar (ARC) y descripcion de actividades cotidianas (HellaSwag, PIQA).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento explicito ni etiquetas think.
- No tiene capacidades de vision, audio ni multimodalidad.
- Multilingue: no, solo ingles.

## Casos de uso

- Investigacion sobre entrenamiento de modelos desde cero: sirve como referencia reproducible para estudiar el efecto de la escala, la composicion del dataset y las decisiones de tokenizacion en modelos de muy bajo parametraje, dado que toda la configuracion de entrenamiento esta documentada.
- Experimentos educativos sobre tokenizadores: su tokenizador BPE de 8.192 tokens permite analizar como afecta un vocabulario reducido al numero de tokens generados (1,19x respecto a Qwen2.5) y al reparto de parametros entre embeddings y capas.
- Pruebas de pipelines de evaluacion: su tamano minimo permite ejecutar el harness lm-eval completo en segundos, lo que lo hace util para validar configuraciones de evaluacion zero-shot antes de escalar a modelos mayores.
- Generacion de texto de relleno en tests de infraestructura: al caber en cualquier GPU consumer y cargarse en transformers sin requisitos especiales, sirve para probar endpoints de text-generation-inference y sistemas de despliegue.
- Estudio de sesgos y alucinacion a pequena escala: permite analizar como un modelo de 3M parametros genera texto plausible pero incorrecto, util en docencia sobre limitaciones de los LLM.
- Baseline en comparativas de modelos pequenos: proporciona una referencia cuantitativa (Indice de Inteligencia Open SLM de 9,06) para medir el salto de rendimiento al escalar parametros o datos.

## Benchmarks y rendimiento

Resultados zero-shot publicados por el autor (lm-eval harness 0.4.13, float32, batch 16):

| Benchmark | Puntuacion | Metrica |
|---|---|---|
| ARC-Easy | 37,71 | acc_norm |
| ARC-Challenge | 22,95 | acc_norm |
| HellaSwag | 27,08 | acc_norm |
| PIQA | 58,65 | acc_norm |
| ArithMark-3 | 33,30 | precision de verosimilitud normalizada por longitud |
| ArithMark-2 | 27,88 | precision de verosimilitud bruta |

El autor indica que el Indice de Inteligencia del Open SLM Leaderboard resulta 9,06 sin contar ArithMark-4 (conjunto reservado no ejecutado). No se proporcionan comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (3M parametros); en la practica cabe en cualquier GPU con mas de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, RTX 5090) o incluso CPU; el modelo se entreno en una RTX 5090 Laptop.
- Cabe en GPU consumer: si, en todas las GPU dedicadas actuales e incluso en iGPU con memoria compartida.
- Opciones de despliegue: transformers (libreria nativa), text-generation-inference (endpoints compatibles segun tags), llama.cpp/Ollama solo si se convierte a GGUF (no se distribuye en ese formato).
- Latencia y throughput: no disponibles; por el tamano, la generacion es practicamente instantanea en cualquier hardware moderno.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo comparte arquitectura con la familia Qwen2, pero con un parametraje tres ordenes de magnitud inferior al de los modelos Qwen2 publicados (desde 0,5B en adelante). No se han encontrado en la busqueda web modelos de 3M parametros con benchmarks publicados comparables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nexus-v1-3M | 3,02M | 512 | Apache-2.0 | Hugging Face |
| Qwen2 (familia) | desde 0,5B | hasta 32K (segun variante) | Apache-2.0 (mayoria) | Hugging Face |
| Alternativas de 3M | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue ordenes ni mantiene formato conversacional; genera continuaciones de texto.
- Alto riesgo de alucinacion: con 3M parametros produce texto fluido pero frecuentemente incorrecto; el propio autor lo advierte.
- Rendimiento cercano al azar en razonamiento: ARC-Challenge 22,95 y HellaSwag 27,08 estan en el nivel de la aleatoriedad o ligeramente por encima.
- Contexto muy limitado: solo 512 tokens de ventana, insuficiente para la mayoria de tareas practicas.
- Solo ingles: no soporta castellano ni otros idiomas.
- Sesgos: no documentados explicitamente, pero heredados de las fuentes de entrenamiento (FineWeb-Edu, Cosmopedia, Nemotron, etc.).
- Licencia: los pesos son Apache-2.0, pero los datos de entrenamiento tienen licencias mixtas (ODC-By, Apache-2.0, CC-BY-4.0, CC-BY-SA-4.0, GFDL y terminos de DeepSeek o Phi-4 para algunos subconjuntos sinteticos de Nemotron), lo que puede afectar a la redistribucion comercial del modelo entrenado.
- No apto para produccion: el propio autor lo presenta como ejercicio de investigacion, no como herramienta operativa.
- Creado en diciembre de 2026 segun los metadatos; sin descargas registradas en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nexus-Labs/Nexus-v1-3M
- Resultados de evaluacion en el repositorio: `eval_results.json` (referenciado en la model card)
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
