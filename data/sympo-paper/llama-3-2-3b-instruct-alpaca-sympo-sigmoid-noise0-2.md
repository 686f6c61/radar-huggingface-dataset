# sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-noise0.2

## Resumen

Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-noise0.2 es un ajuste fino de meta-llama/Llama-3.2-3B-Instruct publicado por el grupo sympo-paper como material reproducible del articulo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo se inicializa desde un checkpoint SFT del mismo autor (Llama-3.2-3B-Instruct-Alpaca-SFT) y se entrena con una variante de optimizacion de preferencias llamada SymPO usando una funcion de perdida sigmoide, sobre datos de comparacion de Alpaca en los que el 20% de las etiquetas de preferencia fueron invertidas aleatoriamente.

El modelo resuelve un problema concreto de investigacion: entrenar con RLHF/DPO cuando las anotaciones de preferencia contienen ruido. En lugar de tratar de limpiar las etiquetas, SymPO emplea una perdida simetrica que es robusta al ruido de etiquetas, de modo que el modelo debe aprender la preferencia subyacente incluso cuando una quinta parte de los pares estan mal etiquetados. Es relevante porque demuestra, con un modelo de 3.2B parametros y datos abiertos, que la robustez al ruido de etiquetas es viable en pipelines reales de alineamiento.

Tecnicamente es un transformer decoder-only de la familia Llama 3.2, con 3.212.749.824 parametros totales, ventana de contexto de 128K tokens segun la arquitectura base de Llama 3.2, y pesos en safetensors. El repositorio ocupa 6.4 GB y se distribuye bajo la licencia Llama 3.2 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), con GQA y RoPE |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.2-3B-Instruct) |
| Tipos de cuantizacion | no disponible en la model card; compatible con cuantizacion estandar de Llama (GGUF, AWQ, GPTQ) por arquitectura |
| Idiomas soportados | no disponibles (la model card no los declara; la base Llama 3.2 cubre 8 idiomas oficiales) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (transformers) |
| Tamano del repositorio | 6.4 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Checkpoint de inicializacion | sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT |
| Metodo de entrenamiento | SymPO con perdida sigmoide, beta = 0.1 |
| Ruido de etiquetas | 20% de pares con chosen/rejected intercambiados (probabilidad 0.2, semilla 0) |
| Dataset | Alpaca comparison data de GPT-4-LLM (comparison_data_v2.json), 2.000 prompts reservados como test |
| Epocas / LR / batch | 1 / 5e-6 / 64 |
| Precision de entrenamiento | bfloat16 |
| Longitud maxima / prompt | 512 / 256 |
| Optimizador | AdamW, warmup 150 pasos |
| Reward clipping | recompensa implicita beta*log(pi/pi_ref) recortada a [-20, 20] |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2-3B-Instruct: un transformer decoder-only con atencion por grupos (GQA), embeddings rotatorios (RoPE) y normalizacion RMSNorm, con 3.21B parametros y contexto nativo de 128K tokens. No hay innovaciones arquitectonicas respecto a la base; la contribucion esta en el procedimiento de alineamiento.

El entrenamiento parte del checkpoint SFT sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT y aplica SymPO, una formulacion de optimizacion de preferencias derivada de DPO en la que la perdida deja de ser asimetrica respecto a la etiqueta. La perdida empleada es sigmoide, con beta = 0.1 y recorte de la recompensa implicita a [-20, 20]. Los datos provienen de comparison_data_v2.json del proyecto GPT-4-LLM: tres respuestas por instruccion Alpaca puntuadas por GPT-4, formando pares con la mejor y la peor respuesta (descartando empates). Sobre esos pares se invirtio aleatoriamente el 20% de las etiquetas (semilla 0), simulando anotadores ruidosos. Se entreno durante 1 epoca con learning rate 5e-6, 150 pasos de warmup, AdamW, batch de 64, longitud maxima 512 y prompt maximo 256, en bfloat16. El tokenizador conserva la plantilla de chat de Llama 3.

## Capacidades

- Generacion de texto conversacional en formato chat de Llama 3.
- Razonamiento de un solo turno y multi-turno dentro de la ventana de contexto de 128K tokens de la base.
- Generacion de codigo y resolucion de problemas matematicos basicos, heredados de Llama 3.2-3B-Instruct.
- Soporte de tool calling / function calling segun la plantilla de Llama 3.2-3B-Instruct (capacidad de la base, no verificada especificamente en este checkpoint).
- Capacidad multilingue heredada de Llama 3.2 (8 idiomas oficiales: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes), aunque la model card no lo declara explicitamente.
- Modo "thinking" no disponible: el modelo no incorpora etiquetas think ni razonamiento extendido.
- Capacidades de vision y audio no disponibles: es un modelo solo de texto.
- Robustez frente a ruido de etiquetas en preferencias, que es el objeto del entrenamiento.

## Casos de uso

- Investigacion en alineamiento robusto: reproducir el experimento de SymPO con ruido del 20% en las etiquetas para comparar curvas de recompensa frente a DPO estandar; el checkpoint sirve como referencia publicada con hiperparametros y semilla fijos.
- Generacion de respuestas conversacionales en prototipos: integrar el modelo con transformers y la plantilla de chat de Llama 3 para asistentes de bajo coste en GPU consumer, aprovechando los 3.2B parametros y su contexto de 128K.
- Evaluacion de tecnicas de preferencia bajo ruido: usar el split de test de 2.000 prompts de Alpaca para medir si la perdida simetrica mantiene calidad cuando se degradan las anotaciones, comparando con checkpoints entrenados sin ruido.
- Fine-tuning posterior en dominios especificos: partir de este checkpoint (ya alineado con preferencias ruidosas) para SFT o DPO adicional en tareas de nicho, con menor riesgo de sobreajustar a etiquetas erroneas.
- Generacion de codigo asistida en entornos locales: desplegar con llama.cpp u Ollama en una RTX 4090 o similar para autocompletado y explicacion de codigo, con cuantizacion Q4/Q5 y contexto extendido.
- Clasificacion y puntuacion de pares de respuestas: reutilizar la recompensa implicita beta*log(pi/pi_ref) del entrenamiento para ordenar candidatos en pipelines de evaluacion automatica.
- Docencia y divulgacion: ejemplo reproducible de optimizacion de preferencias con perdida simetrica, con codigo abierto en nissymori/SymPO y datos publicos de GPT-4-LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de win-rate frente a DPO u otros metodos; solo describe la configuracion de entrenamiento y el dataset.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6.5-7 GB solo para pesos, mas overhead de KV cache; en la practica, 8-10 GB con contexto moderado.
- En cuantizacion de 8 bits: aproximadamente 3.5-4 GB de pesos; en 4 bits (Q4_K_M): aproximadamente 2-2.5 GB.
- GPU recomendadas: A100 40GB, H100 80GB o L40S para servir en bfloat16 con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia local en bfloat16 o cuantizado.
- Cabe en GPU consumer: si, en RTX 4090, 3090, 4080 (16 GB) y en tarjetas de 12 GB con cuantizacion de 8 bits o 4 bits; en 8 GB solo con cuantizacion de 4 bits y contexto reducido.
- Opciones de despliegue: transformers (snippet de la model card), text-generation-inference (el repo esta marcado como endpoints_compatible), vLLM, llama.cpp y Ollama mediante conversion a GGUF.
- Latencia y throughput estimados: no disponibles; la model card no publica mediciones. Por tamano, en una RTX 4090 con cuantizacion de 4 bits se espera un throughput de decenas de tokens por segundo, pero es una estimacion no verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo de alineamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-noise0.2 | 3.21B | 128K | SymPO (perdida sigmoide) con 20% ruido | Llama 3.2 Community | Hugging Face, repo publico |
| meta-llama/Llama-3.2-3B-Instruct | 3.21B | 128K | RLHF de Meta | Llama 3.2 Community | Hugging Face |
| sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT | 3.21B | 128K | SFT sobre Alpaca | Llama 3.2 Community | Hugging Face |
| Mistral-7B-Instruct | 7.24B | 32K | SFT + DPO | Apache 2.0 | Hugging Face |

Frente a la base Llama-3.2-3B-Instruct, este checkpoint cambia el procedimiento de alineamiento (RLHF de Meta frente a SymPO con ruido) y el dataset (preferencias de Alpaca frente a datos propietarios). Frente al checkpoint SFT del mismo autor, anade la etapa de optimizacion de preferencias robusta al ruido. Frente a Mistral-7B-Instruct, ofrece la mitad de parametros, contexto cuatro veces mayor y una licencia mas restrictiva (Llama 3.2 Community frente a Apache 2.0). No hay datos de rendimiento comparativo publicados en la informacion disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion: es un modelo de 3B parametros; la model card no reporta tasas de alucinacion ni evaluaciones de factualidad.
- Sesgos conocidos: hereda los sesgos de Llama 3.2-3B-Instruct y de los datos Alpaca/GPT-4-LLM; no se documentan analisis de sesgo en la model card.
- Ruido de etiquetas: el 20% de los pares de entrenamiento estan invertidos deliberadamente; el modelo esta disenado para ser robusto, pero su comportamiento en dominios fuera de Alpaca no esta validado.
- Contexto: la ventana de 128K es la de la arquitectura base, pero el entrenamiento se hizo con longitud maxima 512 y prompt maximo 256, por lo que el rendimiento en contextos largos no esta verificado.
- Idiomas: la model card no declara idiomas soportados; el soporte multilingue es el heredado de Llama 3.2 y no se ha evaluado especificamente.
- Licencia: Llama 3.2 Community License con Acceptable Use Policy; el uso comercial esta permitido con condiciones (atribucion, politica de uso aceptable) y no es una licencia permisiva tipo Apache 2.0.
- Uso en produccion: es un checkpoint de investigacion con 0 descargas y 1 like en el momento de la ficha; no hay evidencia de validacion en produccion ni de estabilidad en despliegues.
- Compatibilidad: el tokenizador conserva la plantilla de chat de Llama 3, por lo que prompts sin esa plantilla pueden degradar la calidad.

## Enlaces

- Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-noise0.2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Checkpoint SFT de inicializacion: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT
- Paper (TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Codigo: https://github.com/nissymori/SymPO
- Dataset GPT-4-LLM: https://github.com/Instruction-Tuning-with-GPT-4/GPT-4-LLM
