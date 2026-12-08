# Veirded/SLLM-0.6

## Resumen

SLLM-0.6 es un modelo de lenguaje causal autoregresivo de tipo decoder-only desarrollado desde cero por el autor independiente Veirded. Con tan solo 1.000.832 parametros (aproximadamente 1,0 M) y pesos atados, se situa en un orden de magnitud muy por debajo de los modelos de lenguaje convencionales, y su proposito declarado es explorar cuanta fluidez conversacional, correccion gramatical y conocimiento de temas cotidianos se pueden concentrar en un presupuesto de un millon de parametros.

El modelo esta pensado para conversacion casual de un solo turno y sin estado: no mantiene memoria de chat y limita cada turno a 128 tokens. Se distribuye bajo licencia MIT, unicamente en ingles, con pesos en formato safetensors y un tokenizador BPE a nivel de byte propio (SLLM-BPE) con un vocabulario de 1.152 tokens.

Su relevancia es fundamentalmente didactica y experimental: sirve como referencia minima para estudiar arquitecturas transformer modernas (RoPE, QK-Norm, SwiGLU, RMSNorm) en un regimen de parametros extremadamente reducido, y para desplegar generacion de texto en hardware muy modesto, incluido CPU o Apple Silicon. El autor mantiene una version posterior, SLLM-0.8-Small, como sucesora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (autoregresivo) |
| Parametros totales | 1.000.832 (~1,0 M), pesos atados |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens por turno (sin estado, un solo turno) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

Especificaciones adicionales de la model card: dimension de embedding (d_model) de 128, 4 cabezas de atencion con dimension de cabeza 32 y QK-Norm, 4 capas, dimension oculta SwiGLU de 384, vocabulario de 1.152 tokens (BPE a nivel de byte) y tokenizador SLLM-BPE.

## Arquitectura y entrenamiento

La arquitectura es un transformer causal decoder-only con cuatro capas y dimension de modelo de 128. Incorpora RoPE con embeddings rotatorios de valor real sin sobrecarga de tensores complejos, QK-Norm (RMSNorm aplicado a consultas y claves por cabeza antes de RoPE) para estabilizar los logits de atencion, activaciones SwiGLU de la forma w2(silu(w1(x)) * w3(x)), RMSNorm y atado de pesos entre la embedding de entrada y la cabeza de salida (tok_emb.weight = lm_head.weight). La mascara de atencion causal y de padding se implementa de forma explicita como mascara booleana para evitar fugas de informacion.

El entrenamiento se realizo en dos etapas sobre 238.716 pares de conversacion casual de un solo turno, curados y deduplicados, con mas de 10 millones de tokens (ratio aproximado de 10:1 tokens por parametro). La etapa 1 (pre-entrenamiento) consistio en 12 epocas con 50.000 ejemplos aleatorios por epoca, batch de 16, AdamW con tasa de aprendizaje de 1,5e-3 a 1e-4, weight decay de 0,05, dropout de 0,15 y autocast en bfloat16 sobre MPS, alcanzando una mejor perdida de validacion de 2,1335. La etapa 2 (SFT con mascara de IA) consistio en 4 epocas con 50.000 ejemplos por epoca, batch de 32, AdamW con tasa de 2,0e-4 a 1e-5 y calculo de perdida solo sobre los tokens de la respuesta del asistente, con una mejor perdida de validacion de 2,2938.

## Capacidades

- Generacion de texto conversacional en ingles para respuestas de un solo turno sobre temas cotidianos.
- Fluidez y gramatica basica dentro del presupuesto de 128 tokens por turno.
- Generacion causal autoregresiva estandar; no se documentan capacidades de razonamiento, codigo ni matematicas.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidad multilingue limitada al ingles; no se declaran otros idiomas.
- No dispone de modo de razonamiento (thinking mode), vision ni audio.
- No mantiene memoria de conversacion: es un modelo sin estado entre turnos.

## Casos de uso

- Experimentacion educativa con arquitecturas transformer: sirve para estudiar de forma tangible RoPE, QK-Norm, SwiGLU y atado de pesos en un modelo que cabe en pocos kilobytes y se entrena o inspecciona rapidamente.
- Prototipado de pipelines de generacion de texto: permite validar integraciones de inferencia (tokenizacion, generacion autoregresiva, decodificacion) en entornos de desarrollo antes de escalar a modelos mayores.
- Pruebas de despliegue en hardware minimo: al tener 1 M de parametros, puede ejecutarse en CPU o en Apple Silicon (Metal) sin GPU dedicada, util para entornos embebidos o de bajo consumo.
- Generacion de respuestas casuales de un turno en ingles: adecuado para demostraciones de chatbot sin estado donde no se requiere contexto conversacional persistente.
- Benchmarking de infraestructura: sirve como carga de trabajo minima para medir latencia y throughput de frameworks de inferencia en escenarios controlados.
- Docencia y talleres: permite ilustrar el ciclo completo de pre-entrenamiento y SFT con mascara de perdida sobre tokens del asistente en un caso reproducible y de coste minimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta perdidas de validacion del entrenamiento: 2,1335 en la etapa de pre-entrenamiento y 2,2938 en la etapa de SFT con mascara de IA. No se proporcionan resultados de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB para los pesos en precision original (1.000.832 parametros en bfloat16 suponen aproximadamente 2 MB, mas el estado del tokenizador y buffers de activacion); en la practica cabe en cualquier dispositivo.
- GPU recomendadas: no requiere GPU dedicada; el script generate.py detecta automaticamente Apple Silicon Metal (mps), NVIDIA CUDA (cuda) o CPU.
- Cabe en cualquier GPU de consumo, incluidas las mas modestas, y tambien en CPU y en Apple Silicon.
- Opciones de despliegue documentadas: script generate.py propio con PyTorch y safetensors. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ni se distribuyen pesos en GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia muy baja, pero no se aportan cifras medidas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (modelos conversacionales de aproximadamente 1 M de parametros) ni datos de rendimiento que permitan una comparacion cuantitativa. Como referencia interna, el propio autor publica una version posterior, SLLM-0.8-Small, pero no se dispone de sus especificaciones ni de sus resultados.

## Limitaciones y advertencias

- Capacidad muy limitada por el presupuesto de 1 M de parametros: no es adecuado para tareas de razonamiento, codigo, matematicas o conocimiento factual extenso.
- Ventana de contexto de solo 128 tokens y diseno sin estado: no mantiene memoria entre turnos ni soporta conversaciones multi-turno.
- Entrenado exclusivamente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado y previsiblemente sera deficiente.
- Riesgo elevado de alucinacion y de respuestas incoherentes fuera del dominio de conversacion casual con el que fue entrenado.
- Sesgos conocidos: no se documentan evaluaciones de sesgo; al derivarse de un corpus de chat curado por el autor, puede heredar sesgos presentes en dichos datos.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo se ofrece sin garantias; conviene verificar el cumplimiento de la atribucion.
- No se documentan cuantizaciones oficiales ni soporte en frameworks de inferencia de produccion, lo que limita su integracion en despliegues estandarizados.
- La perdida de validacion reportada (en torno a 2,1-2,3) es alta en terminos absolutos y sugiere una calidad de generacion limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Veirded/SLLM-0.6
- Version posterior mencionada en la model card: Veirded/SLLM-0.8-Small (referenciada como new_version; no se dispone de URL directa en la informacion proporcionada)
