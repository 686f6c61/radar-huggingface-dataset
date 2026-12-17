# sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-noise0.4

## Resumen

Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-noise0.4 es un ajuste fino del modelo Llama-3.2-3B-Instruct de Meta, desarrollado por el grupo sympo-paper (Soichiro Nishimori, Yu-Jie Zhang, Thanawat Lodkaew y Masashi Sugiyama) en el marco de un articulo publicado en TMLR 2026 titulado "On Symmetric Losses for Policy Optimization with Noisy Preferences". El modelo se entrena sobre los datos de comparacion Alpaca de GPT-4-LLM con un 40% de las etiquetas de preferencia invertidas aleatoriamente, y aplica el metodo SymPO con una funcion de perdida symmetric ramp.

El objetivo del modelo no es tanto ofrecer un asistente conversacional de proposito general como servir de artefacto reproducible para estudiar la robustez de los algoritmos de optimizacion de preferencias (DPO y variantes) frente al ruido en las etiquetas. Se inicializa desde un checkpoint SFT del mismo autor y se entrena durante 1 epoca con una tasa de aprendizaje de 5e-6, precision bfloat16 y una longitud maxima de 512 tokens.

Con 3.212.749.824 parametros y un repositorio de 6,4 GB en formato safetensors, es un modelo de 3B denso con arquitectura transformer decoder-only de la familia Llama 3.2, heredando la ventana de contexto y el tokenizador del modelo base. Su relevancia actual reside en que proporciona una referencia empirica publica sobre el comportamiento de perdidas simetricas en RLHF/DPO bajo ruido de etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Llama 3.2, que admite hasta 128K tokens; el entrenamiento se realizo con max length 512) |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se listan cuantizaciones GGUF/AWQ/GPTQ en el repositorio) |
| Idiomas soportados | No disponible (heredados del modelo base Llama 3.2) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso de 3,2B parametros con atencion causal estandar y tokenizador Llama 3. Se inicializa desde el checkpoint sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT, es decir, un ajuste fino supervisado previo sobre las instrucciones Alpaca, y sobre el se aplica un ajuste con el metodo SymPO usando la perdida symmetric ramp. La configuracion de entrenamiento reportada es: beta = 0,1, clipping del reward implicito beta*log(pi/pi_ref) a [-20, 20], 1 epoca, learning rate 5e-6, 150 pasos de warmup, optimizador AdamW, tamano de batch 64, max length 512, max prompt length 256, precision bfloat16 y semilla 0.

Los datos de preferencia provienen de comparison_data_v2.json de GPT-4-LLM: para cada instruccion Alpaca se recogen respuestas de tres modelos puntuadas por GPT-4, y se forma el par preferido/rechazado tomando la respuesta mejor y peor puntuada (descartando empates). Se reservan 2.000 prompts como split de test. La innovacion central es la introduccion de ruido controlado: en el 40% de los pares de entrenamiento se intercambian aleatoriamente "chosen" y "rejected" con probabilidad 0,4 (semilla 0), de modo que el modelo debe aprender a optimizar la politica a pesar de etiquetas de preferencia corruptas. La perdida symmetric ramp es una perdida simetrica disenada para ser insensible al ruido de etiquetas en el contexto de optimizacion de politicas, y el articulo evalua su comportamiento frente a DPO estandar en este regimen ruidoso.

## Capacidades

- Generacion de texto conversacional en formato chat, usando la plantilla de chat de Llama 3 que el tokenizador conserva.
- Razonamiento y respuesta a instrucciones genericas heredadas del ajuste SFT sobre Alpaca.
- Generacion de codigo y matematicas basicas en la medida en que el modelo base Llama 3.2-3B-Instruct las soporta; no se reportan evaluaciones especificas.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada (el modelo base Llama 3.2 lo soporta, pero no se documenta en esta ficha).
- Capacidades de agente y razonamiento multi-paso: no documentadas en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada; dependen del modelo base.
- Capacidad especial: es un artefacto de investigacion para estudiar optimizacion de preferencias con ruido de etiquetas; no incorpora modos de pensamiento, vision ni audio.

## Casos de uso

- Reproduccion de experimentos academicos sobre RLHF/DPO con ruido: el modelo permite reproducir los resultados del articulo TMLR 2026 ejecutando el codigo de nissymori/SymPO con este checkpoint como referencia, comparando su comportamiento frente a un DPO estandar entrenado con el mismo ruido del 40%.
- Estudio de robustez de perdidas simetricas: investigadores pueden evaluar la symmetric ramp frente a otras perdidas (DPO, IPO, cDPO) en el mismo split de test de 2.000 prompts, midiendo como degrada el rendimiento al aumentar la tasa de etiquetas invertidas.
- Analisis de calibracion y preferencias bajo ruido: el modelo sirve para inspeccionar como un ajuste con etiquetas corruptas afecta a la distribucion de respuestas y a la probabilidad relativa entre respuestas elegidas y rechazadas.
- Generacion de texto en tareas Alpaca acotadas: al estar ajustado sobre instrucciones Alpaca con max length 512, es adecuado para respuestas cortas a instrucciones genericas en entornos de evaluacion controlados.
- Punto de partida para fine-tuning posterior: al ser un checkpoint intermedio (SFT + SymPO ruidoso), puede usarse como inicializacion en estudios que comparen estrategias de limpieza de datos o de reentrenamiento con etiquetas corregidas.
- Docencia y formacion en RLHF: por su tamano de 3B y su licencia abierta dentro de la familia Llama, es util en cursos y talleres para ilustrar el efecto del ruido de etiquetas en la optimizacion de politicas sin requerir infraestructura de gran escala.
- Evaluacion comparativa de metodos de preferencia: sirve como linea base ruidosa en benchmarks propios donde se mida la degradacion de la calidad de respuesta frente a un modelo entrenado con etiquetas limpias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,4 GB solo de pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 8-10 GB de VRAM para contexto corto.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 3,5-4 GB de pesos; en 4 bits, aproximadamente 2-2,5 GB de pesos (no se publican cuantizaciones oficiales en el repositorio, por lo que habria que generarlas).
- GPU recomendadas: A100 40GB, H100 80GB o L40S para entrenamiento y evaluacion a gran escala; para inferencia, RTX 4090 (24 GB), RTX 3090 (24 GB) o RTX 4080 (16 GB) son suficientes en bfloat16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bfloat16 para contexto corto, y en tarjetas de 6-8 GB si se cuantiza a 4 u 8 bits.
- Opciones de despliegue: transformers (soporte nativo documentado), text-generation-inference (etiqueta endpoints_compatible y text-generation-inference en el Hub), vLLM y llama.cpp/Ollama tras convertir los pesos a GGUF (no se proporcionan conversiones oficiales).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-noise0.4 | 3,21B | No disponible (base Llama 3.2) | Ajuste con SymPO y 40% de ruido en etiquetas | Llama 3.2 Community | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | Hasta 128K tokens (modelo base) | Instruct generalista de Meta | Llama 3.2 Community | Hugging Face, ampliamente usado |
| sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT | 3,21B | No disponible | SFT sobre Alpaca, punto de partida del modelo | Llama 3.2 Community | Hugging Face |
| Un ajuste DPO estandar sobre los mismos datos con ruido del 40% | 3,21B | No disponible | DPO con etiquetas ruidosas (linea base del articulo) | No disponible | No disponible como checkpoint publico en la informacion proporcionada |

La comparativa directa mas relevante es frente al modelo base Llama-3.2-3B-Instruct y frente al checkpoint SFT del que parte: el modelo aqui descrito no busca superar al base en capacidades generales, sino demostrar la robustez de la perdida symmetric ramp en un regimen de ruido controlado.

## Limitaciones y advertencias

- El modelo se ha entrenado con un 40% de etiquetas de preferencia invertidas de forma deliberada; su calidad conversacional puede ser inferior a la del modelo base Llama-3.2-3B-Instruct en tareas generales.
- El entrenamiento se limita a 1 epoca con max length 512 y max prompt length 256, por lo que las respuestas largas o los prompts extensos no estan cubiertos de forma optima.
- El ajuste se realiza sobre datos Alpaca en ingles (GPT-4-LLM), por lo que el soporte multilingue no esta garantizado ni documentado.
- Riesgo de alucinacion inherente a los modelos de 3B, no mitigado de forma especifica en este ajuste.
- Sesgos heredados del modelo base Llama 3.2 y de los datos Alpaca/GPT-4-LLM, no evaluados en la informacion proporcionada.
- La licencia Llama 3.2 Community License impone restricciones de uso (incluida la Acceptable Use Policy) y requisitos de atribucion; es necesario revisar LICENSE.txt y USE_POLICY.md antes de un uso comercial.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, y no se han publicado benchmarks; debe tratarse como un artefacto de investigacion, no como un modelo listo para produccion.
- No se proporcionan cuantizaciones oficiales (GGUF, AWQ, GPTQ), por lo que el despliegue en entornos con recursos limitados requiere conversion manual.

## Enlaces

- Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-noise0.4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Checkpoint SFT de partida: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT
- Articulo (OpenReview, TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Codigo: https://github.com/nissymori/SymPO
- Datos GPT-4-LLM: https://github.com/Instruction-Tuning-with-GPT-4/GPT-4-LLM
