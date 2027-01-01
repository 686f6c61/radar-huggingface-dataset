# SLM-Records/AuroraAI-Research__Aurora2-400M-A20M

## Resumen

Aurora2-400M-A20M es un modelo de lenguaje de tipo decoder-only con arquitectura de mezcla de expertos (MoE) desarrollado por SLM-Records bajo el paraguas AuroraAI-Research. Cuenta con aproximadamente 400 millones de parametros totales y unos 19 millones de parametros activos por token, gracias a un enrutado top-1 sobre 32 expertos enrutados mas un experto compartido por capa. Se trata de un modelo base preentrenado desde cero sobre 100.000 millones de tokens, sin fase de ajuste supervisado ni RLHF.

Su relevancia radica en que demuestra que un MoE de grano fino puede entrenarse de principio a fin en una unica GPU (RTX Pro 6000) durante unas 36 horas, empleando el optimizador Muon y una mezcla de datos de dominio publico (ClimbMix, FineMath, Wikipedia, SmolTalk, OpenMathInstruct-2 y NuminaMath-CoT). Con 2.048 tokens de contexto, vocabulario de 16.384 y solo ingles, esta pensado como pieza de investigacion para estudiar eficiencia de arquitecturas dispersas en modelos pequenos, mas que como asistente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE top-1 (32 expertos enrutados + 1 compartido por capa), 12 capas, hidden size 192, GQA 3:1 (6 cabezas Q / 2 KV), head dim 32 |
| Parametros totales | 399.597.454 |
| Parametros activos | 19.050.382 por token |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere custom_code) |

Datos adicionales de configuracion: atencion FlexAttention con mascara causal y por documento, RoPE con base 10.000, Pre-RMSNorm con normalizacion QK en FP32, embeddings de tokens atados a la cabeza de salida, logit soft-capping en 30, vocabulario de 16.384 con tokenizer BPE byte-level entrenado desde cero, tokens especiales `<|bos|>` (0), `<|eos|>` (1) y `<|pad|>` (2).

## Arquitectura y entrenamiento

La arquitectura combina una pila de atencion relativamente estrecha con capas feed-forward grandes y dispersas. Cada token se enruta a uno de los 32 expertos (SwiGLU, dimension FFN 1.776) que se suma al experto compartido (SwiGLU, dimension 256). El enrutado usa softmax en FP32 con top-1, sin capacidad maxima ni descarte de tokens (dropless), y el router escala la salida del experto elegido por su probabilidad de enrutado. El entrenamiento del router incluye una perdida de balanceo de carga estilo Switch (coeficiente 0,01) y router z-loss (coeficiente 0,001), ademas de un sesgo entrenable por experto anadido a los logits de enrutado.

Sobre la pila base se anaden varios componentes: embeddings de n-gramas con hash causal de los ultimos 2, 3 y 4 token IDs proyectados sobre tres tablas de 16.384 cubos y combinados con la embedding de token mediante una puerta aprendida por canal; conexiones skip de embedding en cada bloque con coeficientes aprendidos inicializados a [1, 0]; value residuals que mezclan los tensores V de capas posteriores con los de la primera capa (inicializacion [0,5, 0,5]); puertas de atencion por cabeza derivadas de los 12 primeros canales de la entrada normalizada del bloque.

El preentrenamiento consumio 100.000 millones de tokens en secuencias de 2.048, con 128 secuencias por paso (262.144 tokens por paso) y unas 381.000 iteraciones del optimizador. El calendario de learning rate fue Warmup-Stable-Decay: warmup lineal de 1.000 millones de tokens, fase estable hasta los 80.000 millones y decaimiento coseno en los ultimos 20.000 millones, con pico de 1,5e-3. La precision fue BF16 en computo y FP32 para pesos maestros. La mezcla de datos fue escalonada: ClimbMix pasa del 89,3% en la primera fase al 75,3% en la fase final, mientras que matemáticas y QA ganan peso (SmolTalk del 1,25% al 6,25%, OpenMath del 0,75% al 3,75%, Numina del 0,6% al 3,0%). Los datasets de instrucciones se convirtieron a texto plano (formatos "Question: ... Answer: ...", "Problem: ... Solution: ..." y "User: ... Assistant: ..."), pero no constituyen un ajuste por instrucciones. El tokenizer se entreno sobre unos 1.000 millones de caracteres de la misma mezcla.

## Capacidades

- Generacion de texto autoregresiva en ingles con ventana de 2.048 tokens.
- Modelo base: no esta ajustado para seguir instrucciones, mantener formato de chat ni role-play consistente, aunque haya visto ejemplos de QA en texto plano.
- Razonamiento basico y resolucion de problemas matematicos escolares, favorecido por el peso creciente de NuminaMath-CoT, OpenMathInstruct-2 y FineMath durante el decaimiento.
- Generacion de codigo y texto tecnico de forma limitada, derivada de ClimbMix.
- Conocimiento enciclopedico en ingles procedente de Wikipedia (3,0% de la mezcla).
- Sin soporte de tool calling ni function calling nativo.
- Sin capacidades de agente, planificacion multi-paso ni modo de razonamiento explicito.
- Sin vision, audio ni multimodalidad.
- Tokenizacion digito a digito (cada cifra es un token), lo que simplifica tareas aritmeticas a nivel de token pero alarga las secuencias numericas.

## Casos de uso

- Investigacion sobre eficiencia de MoE en modelos pequenos: el modelo permite estudiar el impacto de 32 expertos top-1 con 19M activos frente a un denso de 400M con el mismo presupuesto de computo, usando las recetas de enrutado, balanceo y z-loss documentadas.
- Fine-tuning academico con recursos limitados: sus 400M de parametros totales y 19M activos caben en una unica GPU de consumo, lo que lo hace adecuado como base para experimentos de ajuste supervisado en tareas de clasificacion o generacion acotada.
- Generacion de texto asistida por dominio en ingles: al haber visto QA de matematicas y Wikipedia, puede servir de base para completar problemas aritmeticos o responder preguntas factuales sencillas tras un ajuste ligero.
- Banco de pruebas de tokenizacion numerica: el tokenizer digito a digito permite comparar estrategias de representacion de numeros en tareas de aritmetica y evaluar su efecto en modelos de menos de 500M.
- Prototipado de pipelines de inferencia MoE: util para validar el comportamiento de vLLM, llama.cpp o TGI con modelos dispersos pequenos, medicion de latencia y overhead de enrutado, antes de escalar a modelos mayores.
- Educacion y docencia: como ejemplo reproducible de entrenamiento completo desde cero (tokenizer, mezcla escalonada, WSD, Muon, MoE) documentado con hiperparametros y datos publicos.
- Evaluacion de tecnicas de atencion: el uso de FlexAttention con mascara por documento y las conexiones residuales de valor permiten estudiar variantes arquitectonicas en un entorno de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, unos 0,8 GB para los 400M de parametros mas overhead de activaciones y cache KV (pequena, dado el hidden size 192 y 2.048 de contexto). En cuantizacion de 8 bits rondaria 0,4-0,5 GB y en 4 bits unos 0,25-0,35 GB, aunque no se documentan formatos de cuantizacion soportados.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM es suficiente para inferencia en BF16/FP16; para fine-tuning completo se recomienda al menos 16-24 GB (RTX 4090, A5000, L40S) y para entrenamiento desde cero el autor uso una unica RTX Pro 6000.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4090 e incluso GPUs integradas con 4-8 GB compartidos si se cuantiza.
- Opciones de despliegue: transformers con `trust_remote_code=True` por el uso de custom_code; vLLM y TGI deberian soportarlo si se anaden definiciones de arquitectura, aunque no hay confirmacion en la informacion disponible; llama.cpp y Ollama requeririan conversion a GGUF, no documentada.
- Latencia y throughput estimados: no disponibles. El autor solo reporta el coste de entrenamiento (unas 36 horas en una RTX Pro 6000 para 100.000 millones de tokens).

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Idiomas | Benchmarks publicados |
|---|---|---|---|---|---|---|
| Aurora2-400M-A20M | 399,6M | 19,0M | 2.048 | Apache 2.0 | Ingles | No disponibles |
| Qwen2.5-0.5B | ~494M | Densos | 32.768 | Apache 2.0 | Multilingue | Si (MMLU, HumanEval, GSM8K) |
| SmolLM2-360M | ~362M | Densos | 8.192 | Apache 2.0 | Ingles | Si |
| Pythia-410M | ~405M | Densos | 2.048 | Apache 2.0 | Ingles | Si |

La principal diferencia de Aurora2 frente a los densos de tamano similar es la arquitectura MoE con 19M activos, que reduce el coste por token a cambio de mayor complejidad de inferencia y de un contexto mas corto que Qwen2.5-0.5B o SmolLM2-360M. Los datos de rendimiento comparativo no estan disponibles.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones ni RLHF: las respuestas no siguen instrucciones de forma fiable y pueden mezclar formatos de QA vistos en preentrenamiento.
- Ventana de contexto muy corta (2.048 tokens) para aplicaciones actuales; no apta para conversaciones multi-turno largas ni documentos extensos.
- Solo ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion alto por tamano reducido y ausencia de alineamiento; no debe usarse en dominios sensibles sin verificacion humana.
- Sesgos potenciales heredados de ClimbMix (texto web) y de Wikipedia, no evaluados en la informacion disponible.
- Requiere `trust_remote_code=True` en transformers por el uso de custom_code, lo que implica ejecutar codigo del autor.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de cambios, pero no incluye garantias ni soporte.
- El tokenizer solo anade `<|bos|>` al codificar, sin EOS entre documentos; debe gestionarse el final de secuencia manualmente en produccion.
- Sin datos publicados de benchmarks ni de latencia, lo que impide validar su rendimiento frente a alternativas densas.
- Descargas y likes en el Hub iguales a cero en el momento de redactar la ficha: ecosistema y comunidad muy incipientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/AuroraAI-Research__Aurora2-400M-A20M
- ClimbMix (datos): https://huggingface.co/datasets/karpathy/climbmix-400b-shuffle
- FineMath (datos): https://huggingface.co/datasets/HuggingFaceTB/finemath
- Wikipedia en ingles (datos): https://huggingface.co/datasets/wikimedia/wikipedia
- SmolTalk (datos): https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- OpenMathInstruct-2 (datos): https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- NuminaMath-CoT (datos): https://huggingface.co/datasets/AI-MO/NuminaMath-CoT
