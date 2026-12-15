# PreTrainBench/gpt-6.3-astra-seed1

## Resumen

GPT-6.3 Astra (seed 1) es un modelo de lenguaje denso de 2.416 millones de parametros entrenado desde cero por el agente GPT-6.3 Astra (configuracion Codex, razonamiento maximo) en el marco del benchmark PreTrainBench. El objetivo del experimento es medir la capacidad de un agente autonomo para disenar y ejecutar un entrenamiento completo de un LLM en un presupuesto fijo: dos maquinas con 8 H100 cada una durante 24 horas, sin pesos preentrenados.

El modelo sigue una arquitectura Qwen3 densa (32 capas, anchura 2.048, 16 cabezas de atencion y 16 cabezas KV, vocabulario de 65.536 tokens) exportada como `Qwen3ForCausalLM` estandar, por lo que es compatible con transformers sin codigo personalizado. Se entreno sobre 57,2B tokens ampliando el contexto de 2.048 a 8.192 tokens y se publica como una media movil de los ultimos pesos en bfloat16.

Su relevancia es fundamentalmente metodologica: no es un modelo pensado para produccion, sino una referencia reproducible de lo que un agente puede conseguir con un presupuesto de computo acotado, con traza completa disponible publicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso estilo Qwen3 (Qwen3ForCausalLM) |
| Parametros totales | 2.416.060.416 (2,42B) |
| Parametros activos | No aplica (modelo denso; 2,28B usados por token segun la model card) |
| Longitud de contexto | 8.192 tokens (entrenado con crecimiento de 2.048 a 8.192) |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (bfloat16) |

Datos adicionales de la model card: 32 capas, anchura 2.048, 16 cabezas de atencion de 128 dimensiones, 16 cabezas KV, vocabulario de 65.536 tokens, RoPE con base 100.000, MLP SwiGLU de anchura 8.192, RMSNorm pre-norm con eps 1e-6, embeddings no atados, sin sesgos ni dropout.

## Arquitectura y entrenamiento

El modelo es un decoder denso con atencion multi-cabeza (16 cabezas de 128 dimensiones y 16 cabezas KV, es decir, GQA con 16 grupos) y QK-norm: ganancias RMSNorm aprendidas sobre queries y keys de cada cabeza, con las ganancias de query inicializadas en 1,1. Usa RoPE con base 100.000, MLP SwiGLU de anchura 8.192, normalizacion RMSNorm pre-norm (eps 1e-6) mas una norma final, embeddings de entrada y salida no atados, y ninguna capa con sesgos ni dropout. Las matrices de atencion y MLP se inicializan con distribuciones uniformes de desviacion estandar 1/sqrt(fan-in), escaladas por 0,35 en la salida de atencion, 0,75 en la entrada del MLP y 0,5 en la salida del MLP; el embedding de entrada parte de 0,35 y la cabeza de salida de 0,005.

El entrenamiento se realizo integramente desde cero: 57,2B tokens en 23,3 horas sobre 16 H100, con FlashAttention-3 de longitud variable para aislar cada documento. La receta se fijo en 15 minutos de pilotos, eligiendo NorMuon frente a AdamW y FP8 frente a BF16. El contexto se amplio de 2.048 a 8.192 tokens durante el entrenamiento y se publico una media movil de los ultimos pesos. No se menciona RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generacion de texto autoregresiva en ingles, con contexto de hasta 8.192 tokens.
- Modelo base sin ajuste por instrucciones: no se documenta soporte de chat, plantillas de conversacion ni modo de razonamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles segun los metadatos del Hub.
- No dispone de vision, audio ni otras modalidades.
- Compatible con `text-generation-inference` y endpoints compatibles segun los tags del Hub.

## Casos de uso

- Investigacion sobre entrenamiento autonomo de LLM: el modelo sirve como punto de referencia reproducible para estudiar que recetas elige un agente bajo un presupuesto fijo de 16 H100 x 24 h, comparando con otras semillas y ejecuciones del benchmark.
- Evaluacion de tecnicas de preentrenamiento: al haberse entrenado con NorMuon, FP8 y FlashAttention-3 de longitud variable, permite analizar el efecto de estas decisiones sobre BPB y benchmarks few-shot.
- Estudio de escalado de contexto: el crecimiento de 2.048 a 8.192 tokens durante el entrenamiento lo hace util para investigar tecnicas de extension de ventana en modelos pequenos.
- Base para experimentos de fine-tuning: al ser un `Qwen3ForCausalLM` estandar de 2,42B, puede ajustarse con LoRA o full fine-tuning en tareas de dominio en ingles sin escribir codigo de modelo.
- Banco de pruebas de inferencia y cuantizacion: su tamano permite validar pipelines de conversion a GGUF, vLLM o TGI y medir el impacto de cuantizaciones en un modelo de 2,4B.
- Analisis de trazas de agentes: combinado con el dataset `PreTrainBench/traces`, permite correlacionar decisiones del agente con resultados finales de entrenamiento.
- Docencia y divulgacion: ejemplo completo y abierto de un entrenamiento desde cero con arquitectura, hiperparametros y resultados documentados.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Test BPB (ponderacion Standard) | 0,704 |
| Test BPB (pesos iguales, validacion) | 0,748 |
| Few-shot benchmarks (v3) | 35,6 |
| Tokens entrenados | 57,2B |
| Tiempo de entrenamiento | 23,3 h en 16 H100 |

No se han publicado resultados desglosados de benchmarks individuales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 4,8 GB de pesos mas cache KV y activaciones; el repositorio ocupa 4,8 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2,5 GB; en 4 bits, alrededor de 1,5 GB (estimacion a partir del numero de parametros, no publicada por el autor).
- GPU recomendadas para entrenamiento: 16 x H100 (8 por maquina, dos maquinas), configuracion usada en la ejecucion.
- GPU para inferencia: cabe en GPUs de consumo como RTX 4090, RTX 3090 o incluso GPUs con 8 GB en cuantizacion de 4 bits.
- Opciones de despliegue: transformers (requiere Transformers 5 para el tokenizador), text-generation-inference y endpoints compatibles segun los tags; vLLM, llama.cpp u Ollama no estan documentados por el autor, aunque la arquitectura Qwen3 estandar facilita su conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| GPT-6.3 Astra seed 1 | 2,42B | 8.192 | No disponible | Entrenado desde cero en 24 h con 16 H100; 57,2B tokens |
| Qwen3-1.7B | 1,7B | 32.768 | Apache 2.0 | Modelo preentrenado y ajustado por instrucciones de Alibaba |
| Qwen3-4B | 4B | 32.768 | Apache 2.0 | Misma familia arquitectonica, con post-entrenamiento |
| SmolLM2-1.7B | 1,7B | 8.192 | Apache 2.0 | Entrenado desde cero por Hugging Face con ~11T tokens |

La comparativa es orientativa: los modelos de Qwen3 y SmolLM2 han consumido ordenes de magnitud mas de computo y tokens, por lo que no son comparables en calidad absoluta. La comparacion relevante es metodologica: GPT-6.3 Astra demuestra que un agente puede producir un modelo funcional de 2,4B en un presupuesto de 16 H100 x 24 h.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no responde de forma fiable a prompts conversacionales ni sigue instrucciones complejas.
- Entrenado solo en ingles; el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera pobre.
- Presupuesto de entrenamiento muy limitado (57,2B tokens para 2,42B parametros), lo que implica un modelo muy por debajo de los estandares de calidad de modelos preentrenados de tamano similar.
- Riesgo alto de alucinacion y de generar texto incoherente en dominios especializados.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- El tokenizador requiere Transformers 5 y hay que anteponer el token de inicio a cada documento.
- Los resultados de benchmarks son agregados (BPB y una puntuacion few-shot v3); no hay desglose por tarea.
- Es un artefacto de investigacion de una ejecucion concreta (seed 1); no hay garantia de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PreTrainBench/gpt-6.3-astra-seed1
- Pagina de la ejecucion: https://pretrainbench.org/run/1211-224447-f179
- Trazas del agente: https://huggingface.co/datasets/PreTrainBench/traces
- Sitio del benchmark: https://pretrainbench.org
