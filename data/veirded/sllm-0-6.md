# Veirded/SLLM-0.6

## Resumen

SLLM-0.6 (Small-LLM) es un modelo de lenguaje causal de tipo decoder-only desarrollado desde cero por Veirded, con un presupuesto de tan solo 1.000.832 parametros (~1,0 M) y pesos con weight tying. Se trata de un experimento de investigacion centrado en una pregunta concreta: cuanto grado de fluidez conversacional, correccion gramatical y conocimiento de temas cotidianos se puede concentrar en un millon de parametros. El checkpoint publicado es la base preentrenada mas un ajuste fino supervisado enmascarado sobre aproximadamente 238.716 ejemplos de conversacion casual de un solo turno.

El modelo no pretende competir con LLM de gran escala: su interes es divulgativo y de ingenieria, ya que demuestra que una arquitectura transformer compacta (4 capas, dimension 128, 4 cabezas, SwiGLU con dimension oculta 384) puede generar respuestas conversacionales basicas en ingles sobre hardware de consumo, incluyendo CPU y Apple Silicon. Su tokenizador BPE a nivel de byte con solo 1.152 tokens y su ventana de 128 tokens lo situan en la categoria de modelos ultra-ligeros para chat sin estado.

Es relevante ahora como referencia pedagogica y como banco de pruebas de tecnicas de entrenamiento eficiente (RoPE real, QK-Norm, SwiGLU, weight tying) aplicadas a escalas minimas, asi como por su licencia MIT, que permite reutilizacion libre. El autor ha publicado posteriormente una version nueva (SLLM-0.7-PHY), lo que indica una linea de trabajo activa sobre esta familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (autoregresivo) |
| Parametros totales | 1.000.832 (~1,0 M), weight-tied |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens por turno (single-turn, sin memoria de chat) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

Especificaciones adicionales de la model card:

| Parametro | Valor |
|---|---|
| Dimension de embedding (d_model) | 128 |
| Cabezas de atencion | 4 (dimension por cabeza = 32, con QK-Norm) |
| Capas | 4 |
| Dimension oculta SwiGLU | 384 |
| Tamano de vocabulario | 1.152 (Byte-Level BPE, SLLM-BPE) |
| Longitud maxima de turno | 128 tokens |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

SLLM-0.6 es un transformer causal decoder-only con cuatro capas y cuatro cabezas de atencion de dimension 32. Incorpora RoPE con embeddings rotatorios de valor real (sin el coste de tensores complejos), QK-Norm aplicada a queries y keys por cabeza antes de RoPE para estabilizar los logits de atencion, activaciones SwiGLU definidas como w2(silu(w1(x)) * w3(x)), RMSNorm y weight tying entre la embedding de entrada y la cabeza de salida (tok_emb.weight = lm_head.weight). La mascara de atencion causal y de padding es booleana explicita, disenada para evitar filtraciones de informacion entre posiciones.

El entrenamiento se realizo en dos fases sobre un dataset de 238.716 pares de conversacion casual de un solo turno, curados y deduplicados, con mas de 10 millones de tokens (ratio aproximado de 10:1 tokens por parametro). La fase 1 de preentrenamiento uso 12 epocas con 50.000 ejemplos aleatorios por epoca, batch de 16, AdamW con learning rate de 1,5e-3 a 1e-4, weight decay 0,05, dropout 0,15 y autocast en bfloat16 sobre MPS, alcanzando una mejor perdida de validacion de 2,1335. La fase 2 de SFT enmascarado por IA uso 4 epocas con 50.000 ejemplos por epoca, batch de 32, AdamW con learning rate de 2,0e-4 a 1e-5 y calculo de perdida solo sobre los tokens de la respuesta de la IA, con mejor perdida de validacion de 2,2938. No se documenta uso de RLHF ni de DPO.

## Capacidades

- Generacion de texto conversacional en ingles sobre temas cotidianos, con respuestas de un solo turno.
- Fluidez gramatical basica y coherencia local dentro de la ventana de 128 tokens.
- Chat sin estado: cada turno se procesa de forma independiente, sin memoria de conversacion.
- Tokenizacion byte-level BPE que permite representar cualquier secuencia de bytes, aunque con un vocabulario muy reducido de 1.152 tokens.
- Inferencia en CPU, CUDA y Apple Silicon Metal (mps), detectados automaticamente por el script generate.py.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, vision, audio, modo thinking ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Docencia y divulgacion de arquitecturas transformer: el modelo, con solo 4 capas y 1 M de parametros, permite recorrer el codigo completo de definicion, entrenamiento e inferencia en una sola sesion, ilustrando RoPE, QK-Norm, SwiGLU y weight tying de forma tangible.
- Prototipado rapido de pipelines de generacion de texto: sirve como sustituto ligero en pruebas de integracion de scripts de inferencia (tokenizacion, generacion autoregresiva, decodificacion) antes de escalar a modelos mayores.
- Experimentos de eficiencia y ablacion: su tamano minimo permite ejecutar barridos de hiperparametros y comparaciones de tecnicas de entrenamiento en hardware modesto, con ciclos de iteracion de minutos.
- Demos interactivas de chat en navegador o en dispositivos de bajos recursos: al caber holgadamente en CPU y en GPU de consumo, puede desplegarse como demo educativa de conversacion de un solo turno en ingles.
- Pruebas de robustez y evaluacion de tokenizadores: su vocabulario de 1.152 tokens y su tokenizador byte-level permiten estudiar el impacto del tamano de vocabulario en la calidad de generacion a escala minima.
- Base para ajuste fino academico: al tener licencia MIT y pesos safetensors, puede reentrenarse o afinarse en dominios muy acotados (por ejemplo, respuestas de FAQ) como ejercicio de investigacion sobre SFT enmascarado.
- Benchmark de referencia para tecnicas de cuantizacion extrema: su reducido tamano permite medir el efecto de cuantizaciones agresivas en la calidad de salida sin grandes costes de computo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta perdidas de validacion del entrenamiento: 2,1335 en la fase de preentrenamiento y 2,2938 en la fase de SFT enmascarado. No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones conversacionales estandarizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB para los pesos en precision completa (1.000.832 parametros en bfloat16 o float32), por lo que cabe en cualquier GPU, incluida una iGPU o incluso en CPU.
- GPU recomendadas: cualquier GPU moderna sirve; el autor documenta deteccion automatica de CUDA y de Apple Silicon Metal (mps), ademas de CPU.
- Cabe en GPU de consumo: si, en todas las GPU de consumo actuales e incluso en telefonos y placas embebidas, dado el tamano del modelo.
- Opciones de despliegue: el repositorio incluye un script generate.py basado en PyTorch y safetensors. No se documenta soporte oficial para vLLM, llama.cpp, Ollama o TGI; el formato safetensors y la arquitectura personalizada requeririan una implementacion propia para esos motores.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamano del modelo y la ventana de 128 tokens, la generacion es practicamente instantanea en CPU y GPU modernas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Veirded/SLLM-0.6 | 1,0 M | 128 tokens | Ingles | MIT | Hugging Face |
| Modelos de chat ultra-ligeros tipo TinyStories/TinyLlama-like de <10 M | no disponible | no disponible | Ingles | variable | no disponible |
| Modelos de referencia de 1 B+ (p. ej. TinyLlama, Qwen2.5-0.5B) | 500 M - 1,1 B | 2.048 - 32.768 tokens | Multiples | Apache 2.0 / MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo publicados para SLLM-0.6, por lo que la comparacion se limita a parametros, contexto y licencia. Frente a modelos de 0,5 B a 1 B de parametros, SLLM-0.6 es entre 500 y 1.000 veces mas pequeno y su contexto es dos ordenes de magnitud menor, lo que lo situa en una categoria distinta: no es un competidor funcional, sino una referencia de escala minima.

## Limitaciones y advertencias

- Capacidad muy limitada: con 1 M de parametros y 128 tokens de contexto, la calidad de las respuestas sera superficial y propensa a incoherencias fuera de temas cotidianos.
- Solo ingles: no se documenta soporte de castellano ni de otros idiomas.
- Chat sin estado: no mantiene memoria entre turnos, por lo que no es apto para conversaciones multi-turno reales.
- Riesgo alto de alucinacion: el modelo no tiene conocimiento factual fiable y puede generar afirmaciones incorrectas con apariencia de fluidez.
- Sesgos: al entrenarse sobre un dataset de conversacion casual no documentado en detalle, puede reproducir sesgos presentes en esos datos; el autor no publica analisis de sesgos.
- Restricciones de licencia: la licencia MIT permite uso comercial, pero la escasa calidad del modelo hace inviable su uso en produccion real.
- Advertencia de version: la model card indica una version nueva (VeirdedAI/SLLM-0.7-PHY), por lo que SLLM-0.6 debe considerarse un checkpoint historico.
- Sin soporte documentado para motores de inferencia estandar (vLLM, llama.cpp, Ollama), lo que limita su integracion en infraestructura existente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Veirded/SLLM-0.6
- Version nueva indicada en la model card: https://huggingface.co/VeirdedAI/SLLM-0.7-PHY
- Repositorio del autor en Hugging Face: https://huggingface.co/Veirded
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
