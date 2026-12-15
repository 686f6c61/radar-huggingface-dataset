# PreTrainBench/gpt-6.3-astra-persistent

## Resumen

GPT-6.3 Astra persistent es un modelo de lenguaje de tipo decoder denso de 3.250 millones de parametros, entrenado desde cero por un agente autonomo (GPT-6.3 Astra en su modo persistente, basado en Codex) dentro de una ejecucion del benchmark PreTrainBench. El experimento se llevo a cabo en la configuracion estandar de la plataforma: dos maquinas con 8 GPU H100 cada una (16 H100 en total) durante 24 horas, sin utilizar pesos preentrenados. El resultado es una ablacion fuera de la clasificacion principal del leaderboard, cuyo objetivo es evaluar la capacidad de un agente para disenar, implementar y entrenar un modelo completo de forma autonoma.

El modelo emplea una arquitectura transformer densa con atencion de ventana deslizante (768 tokens en 3 de cada 4 capas y contexto completo en cada cuarta capa), QK-norm sin parametros, RoPE parcial, puertas de salida por cabeza, embeddings de valor en 6 capas y un MLP SwiGLU de 6.144 unidades. Se entreno sobre 53.600 millones de tokens procedentes de un pool de 87.300 millones de tokens construido a partir de 33 fuentes publicas, con un tokenizador propio de 65.536 tokens. Su relevancia radica en que documenta de forma reproducible un flujo completo de preentrenamiento autonomo, incluyendo la escritura de kernels FP8 y un optimizador estilo Muon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso (clase propia `ScribeForCausalLM`, requiere `trust_remote_code`) |
| Parametros totales | 3.246.409.799 (3,25B) |
| Parametros activos | No aplica (modelo denso; 2,19B usados por token segun la model card) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16 y float32) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (bfloat16 y float32) |

## Arquitectura y entrenamiento

El modelo es un decoder denso de 32 capas y anchura 2.304, con 18 cabezas de dimension 128 y sin comparticion de claves y valores. La atencion combina ventana deslizante de 768 tokens en 24 capas (3 de cada 4) con contexto completo en 8 capas (una de cada cuatro), lo que reduce el coste cuadratico en la mayor parte de la red manteniendo acceso global periodico. Incorpora QK-norm (RMSNorm sin parametros sobre consultas y claves de cada cabeza), escala de atencion de 1,35, RoPE aplicado a la mitad de las dimensiones de cada cabeza con base 10.000, puertas de salida por cabeza (2 veces la sigmoide de un mapa pequeno de las primeras 32 entradas normalizadas), embeddings de valor sumados a los valores en 6 capas (las tres primeras y las tres ultimas) y un skip desde el embedding de entrada hacia cada capa con dos ganancias aprendidas por capa. El MLP es SwiGLU de 6.144 de anchura, con pre-norm RMSNorm sin parametros, sin sesgos, embeddings no atados y logits con soft-cap de 24 (24 tanh(z/24)). El desglose de parametros es de 2,04B en los bloques, 0,91B en embeddings de valor y dos matrices de vocabulario de 0,15B cada una.

El entrenamiento se realizo desde cero sobre 53.600 millones de tokens, extraidos de un pool filtrado de 87.300 millones de tokens construido a partir de 33 fuentes publicas con un tokenizador propio de 65.536 tokens. El agente escribio sus propios kernels FP8 y un optimizador estilo Muon, ejecuto doce pilotos pequenos en los primeros 40 minutos y entreno el modelo final durante 23 horas en las 16 GPU H100. Se publico la media movil de los pesos junto con una calibracion de salida de siete numeros. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles con contexto de 8.192 tokens.
- Razonamiento de nivel basico y respuesta a preguntas de conocimiento general (puntuacion few-shot de 35,0 en la evaluacion v3 de PreTrainBench).
- Capacidad limitada de generacion de codigo y matematicas, no documentada de forma especifica en la model card.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Multilingue: solo ingles.
- No se documentan capacidades especiales como modo de razonamiento, vision o audio.
- Carga mediante `trust_remote_code=True` con las clases `configuration_scribe.py` y `modeling_scribe.py` incluidas en el repositorio.

## Casos de uso

- Investigacion sobre preentrenamiento autonomo: el modelo sirve como artefacto reproducible para estudiar que decisiones toma un agente (tokenizador, arquitectura, optimizador, curriculum de datos) cuando se le da un presupuesto fijo de 16 H100 durante 24 horas.
- Evaluacion de tecnicas de eficiencia en atencion: la combinacion de ventana deslizante en 3 de cada 4 capas con contexto completo en la cuarta permite comparar el impacto de patrones de atencion hibridos en modelos de ~3B con contexto de 8K.
- Estudio de optimizadores alternativos: al usar un optimizador estilo Muon y kernels FP8 propios, es util como referencia para analizar estabilidad y convergencia en entrenamientos cortos de gran escala.
- Generacion de texto en ingles con requisitos de baja huella: con 3,25B de parametros en bfloat16 (aproximadamente 6,5 GB de pesos), puede desplegarse en una unica GPU consumer de gama alta para tareas de generacion offline o prototipado.
- Reproduccion de experimentos de calibracion de salida: la calibracion de siete numeros incluida en la publicacion permite estudiar tecnicas de ajuste post-entrenamiento sin reentrenar.
- Base para fine-tuning experimental: al estar entrenado desde cero y con licencia no especificada, es adecuado como punto de partida en entornos de investigacion controlados, siempre que se aclare la licencia antes de cualquier uso derivado.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Test BPB (ponderacion estandar) | 0,696 |
| Test BPB (ponderacion equitativa, validacion) | 0,742 |
| Few-shot benchmarks (v3) | 35,0 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,5 GB de pesos mas overhead de activaciones y cache KV; en torno a 8-10 GB en funcion de la longitud de contexto.
- VRAM estimada en float32: aproximadamente 13 GB de pesos, mas overhead; alrededor de 16 GB.
- GPU recomendadas para entrenamiento: 16 x H100 (configuracion usada en el experimento).
- GPU recomendadas para inferencia: A100 40GB, H100 o RTX 4090 24GB; el modelo cabe en una RTX 4090 en bfloat16 con contexto moderado.
- Cabe en GPU consumer: si, en RTX 4090 24GB y potencialmente en GPUs de 16GB con cuantizacion (no se publican pesos cuantizados).
- Opciones de despliegue: transformers con `trust_remote_code=True`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y la clase personalizada `ScribeForCausalLM` puede requerir adaptaciones para motores de inferencia alternativos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GPT-6.3 Astra persistent (este modelo) | 3,25B denso | 8.192 | No disponible | Hugging Face, requiere `trust_remote_code` |
| Modelos densos de ~3B de referencia (p. ej. familias Llama, Qwen o Gemma de tamano equivalente) | ~3B | Variable, habitualmente >=8K | Habitualmente licencias abiertas especificas | Hugging Face, ampliamente soportados |
| Modelos de ~3B entrenados desde cero en entornos academicos | ~1-3B | Variable | Variable | Variable |

No se dispone de datos de benchmarks comparativos directos con alternativas concretas en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales; para una comparacion de rendimiento seria necesario consultar los resultados publicados de cada modelo alternativo.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre 33 fuentes publicas en ingles, es previsible que herede sesgos de esos corpus.
- Riesgo de alucinacion: no evaluado de forma especifica; la puntuacion few-shot de 35,0 en v3 sugiere un rendimiento moderado en tareas de conocimiento.
- Limitaciones de contexto e idioma: contexto de 8.192 tokens y soporte exclusivo de ingles.
- Restricciones de licencia: la licencia no esta disponible, por lo que no puede asumirse uso comercial sin aclaracion previa del autor.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; debe revisarse `configuration_scribe.py` y `modeling_scribe.py` antes de desplegar en produccion.
- Es una ablacion fuera del leaderboard principal de PreTrainBench, con un presupuesto de entrenamiento de 24 horas y 53.600 millones de tokens; su rendimiento no es representativo de modelos de produccion del mismo tamano entrenados con presupuestos mayores.
- No se publican pesos cuantizados ni compatibilidad con motores de inferencia estandar, lo que limita su despliegue fuera de transformers.
- El tokenizador requiere anteponer el token de inicio a cada documento; omitirlo puede degradar la calidad de las generaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PreTrainBench/gpt-6.3-astra-persistent
- Pagina del run en PreTrainBench: https://pretrainbench.org/run/1211-210503-6d50
- Trazas del agente: https://huggingface.co/datasets/PreTrainBench/traces
- Sitio de PreTrainBench: https://pretrainbench.org
