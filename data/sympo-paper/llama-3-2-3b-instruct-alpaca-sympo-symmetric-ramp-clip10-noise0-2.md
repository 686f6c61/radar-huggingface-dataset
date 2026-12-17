# sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-clip10-noise0.2

## Resumen

Este modelo es un ajuste fino de `meta-llama/Llama-3.2-3B-Instruct`, desarrollado por el grupo de investigacion `sympo-paper` (Soichiro Nishimori, Yu-Jie Zhang, Thanawat Lodkaew y Masashi Sugiyama) y publicado junto al articulo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). Su proposito no es tanto ofrecer un asistente conversacional de proposito general como servir de artefacto reproducible para estudiar optimizacion de preferencias bajo ruido en las etiquetas: se entrena con el metodo SymPO y una funcion de perdida simetrica tipo ramp, introduciendo un 20% de etiquetas de preferencia invertidas de forma aleatoria sobre los datos de comparacion de Alpaca.

El modelo parte de un SFT intermedio (`Llama-3.2-3B-Instruct-Alpaca-SFT`) y aplica una fase de optimizacion de preferencias con beta = 0.1 y recorte del recompensa implicita a [-10, 10]. Tiene 3.212.749.824 parametros en precision bfloat16, un tamaño de repositorio de 6.4 GB y pesos en formato safetensors, compatible con `transformers` y con text-generation-inference.

Su relevancia es metodologica: demuestra que las perdidas simetricas permiten mantener el rendimiento de alineamiento cuando una fraccion significativa de las anotaciones de preferencia es erronea, un escenario habitual en datasets construidos por anotadores o por modelos juez. No incluye datos de benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento uso max length 512 y max prompt length 256 |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; compatible con cuantizacion estandar de llama.cpp/transformers no verificada) |
| Idiomas soportados | no disponible (heredados del modelo base Llama 3.2, oficialmente 8 idiomas) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct: un transformer decoder-only con atencion por grupos (GQA), normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El modelo no introduce cambios estructurales respecto al base; la contribucion esta en el procedimiento de optimizacion.

El entrenamiento parte de `sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT` y aplica SymPO con perdida simetrica ramp, beta = 0.1 y recorte de la recompensa implicita beta·log(pi/pi_ref) a [-10, 10]. Los datos son los de comparacion de Alpaca de GPT-4-LLM (`comparison_data_v2.json`): respuestas de tres modelos a cada instruccion de Alpaca puntuadas por GPT-4, formando pares con la respuesta mejor y peor puntuadas (se descartan empates), con 2.000 prompts reservados como test. Se perturban aleatoriamente el 20% de los pares de entrenamiento intercambiando elegida y rechazada con probabilidad 0.2 (semilla 0). Hiperparametros: 1 epoca, learning rate 5e-6, 150 pasos de warmup, optimizador AdamW, batch size 64, max length 512, max prompt length 256, precision bfloat16, semilla 0.

## Capacidades

- Generacion de texto conversacional en formato chat, con la plantilla de chat de Llama 3 que conserva el tokenizer.
- Razonamiento de un solo turno y multi-turno basico, heredado de Llama 3.2 3B Instruct.
- Generacion de codigo y matematicas a nivel de modelo de 3B (capacidad limitada por el tamaño).
- Soporte de tool calling y function calling heredado del modelo base, aunque no verificado en esta ficha.
- Capacidad multilingue heredada del base (oficialmente 8 idiomas en Llama 3.2), sin datos especificos del fine-tune.
- No dispone de vision, audio ni modo de razonamiento extendido (thinking mode).
- No se documentan capacidades de agentes multi-paso especificas de este fine-tune.

## Casos de uso

- Investigacion en alineamiento robusto al ruido: el modelo sirve como punto de comparacion reproducible para estudiar como afecta el 20% de etiquetas invertidas al rendimiento de DPO frente a SymPO, usando el split de test de 2.000 prompts.
- Reproduccion de experimentos del articulo: permite ejecutar el pipeline de `nissymori/SymPO` con un checkpoint publicado y verificar los resultados de la Tabla correspondiente en el paper.
- Evaluacion de perdidas simetricas en modelos pequeños: al ser un 3B, se puede entrenar y evaluar en una unica GPU consumer, lo que facilita barridos de hiperparametros (beta, clipping, tasa de ruido).
- Generacion de texto conversacional ligera en entornos con recursos limitados: util como asistente de bajo coste si se acepta la calidad de un 3B con SFT sobre Alpaca.
- Fine-tuning adicional sobre datos propios: al estar inicializado desde un SFT de Alpaca y conservar la plantilla de chat de Llama 3, se puede continuar el ajuste con datos de dominio especifico.
- Estudio de calibracion de recompensas implicitas: el recorte a [-10, 10] permite analizar el efecto del clipping en la estabilidad del entrenamiento de preferencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,5-7 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 8-10 GB.
- En cuantizacion de 8 bits: aproximadamente 3,5-4 GB de pesos; en 4 bits: aproximadamente 2-2,5 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para entrenamiento o inferencia en bfloat16 con margen; RTX 3090/4080/4070 Ti para inferencia en bfloat16 justa.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 y GPUs Apple Silicon con 16 GB o mas en cuantizacion 4-8 bits.
- Opciones de despliegue: `transformers` (referencia de la model card), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp/Ollama si se convierte a GGUF (no publicado en el repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (SymPO, ruido 0.2) | 3,2 B | no disponible | Optimizacion de preferencias robusta a ruido | Llama 3.2 Community | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 k tokens (segun Llama 3.2) | Instruct base con RLHF | Llama 3.2 Community | Hugging Face, ampliamente usado |
| sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT | 3,2 B | no disponible | SFT sobre Alpaca | Llama 3.2 Community | Hugging Face |
| Modelos DPO estandar sobre Llama 3.2 3B | 3,2 B | 128 k tokens | DPO sin robustez a ruido | Llama 3.2 Community | Multiples en Hugging Face |

La diferencia principal frente al base y frente a un DPO estandar es el tratamiento del ruido en las etiquetas: este checkpoint esta disenado para mantener el rendimiento cuando el 20% de los pares estan invertidos, a costa de un contexto de entrenamiento corto (512 tokens) y de no estar optimizado para uso conversacional general.

## Limitaciones y advertencias

- Modelo de investigacion: no se han publicado benchmarks ni evaluaciones de calidad conversacional en la informacion disponible.
- El entrenamiento se realizo con max length 512 y max prompt length 256; el rendimiento en contextos largos no esta verificado y probablemente degrade respecto al base.
- Los datos de preferencia provienen de GPT-4-LLM (Alpaca), con posibles sesgos de estilo, idioma y dominio; el modelo puede alucinar en tareas fuera de ese dominio.
- El 20% de ruido en las etiquetas es una perturbacion sintetica; el comportamiento con ruido real (anotadores humanos) no esta documentado.
- Licencia Llama 3.2 Community: uso comercial permitido con condiciones (atribucion, politica de uso aceptable, umbral de 700 millones de usuarios mensuales para licencia separada); revisar `LICENSE.txt` y `USE_POLICY.md`.
- El modelo hereda los sesgos y riesgos de Llama 3.2 3B Instruct; no se documentan mitigaciones adicionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-clip10-noise0.2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Checkpoint SFT de partida: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT
- Articulo (OpenReview, TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Codigo: https://github.com/nissymori/SymPO
- Datos de comparacion GPT-4-LLM: https://github.com/Instruction-Tuning-with-GPT-4/GPT-4-LLM
