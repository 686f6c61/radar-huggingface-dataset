# sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-clip30-noise0.4

## Resumen

Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-clip30-noise0.4 es un ajuste fino del modelo Llama-3.2-3B-Instruct de Meta, desarrollado por el grupo sympo-paper y asociado al articulo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo se entrena sobre los datos de comparacion Alpaca de GPT-4-LLM aplicando SymPO, un metodo de optimizacion de preferencias basado en una funcion de perdida simetrica (symmetric ramp loss), con un 40% de las etiquetas de preferencia invertidas aleatoriamente para simular ruido en las anotaciones.

El objetivo es demostrar que las perdidas simetricas permiten aprender de forma robusta a partir de preferencias ruidosas, un escenario habitual en la practica cuando las anotaciones humanas o las puntuaciones automaticas contienen errores. Se trata de un modelo de investigacion de 3.212.749.824 parametros, con arquitectura transformer densa heredada de Llama 3.2, contexto de 128.000 tokens (segun la familia Llama 3.2) y licencia Llama 3.2 Community License.

Su relevancia es metodologica: sirve como referencia reproducible para evaluar tecnicas de RLHF/DPO robustas al ruido, no como un modelo orientado a produccion. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que confirma su caracter experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (la familia Llama 3.2 soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en bfloat16; compatible con cuantizacion estandar de llama.cpp/transformers) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT`, que a su vez deriva de `meta-llama/Llama-3.2-3B-Instruct`. La arquitectura es la de Llama 3.2 3B: transformer decoder-only con atencion por grupos (GQA) y tokenizador Llama 3 con su plantilla de chat. El ajuste se realiza con SymPO y la funcion de perdida symmetric ramp loss, con los siguientes hiperparametros: beta = 0.1, clipping de la recompensa implicita beta·log(pi/pi_ref) a [-30, 30], 1 epoca, learning rate 5e-6, 150 pasos de warmup, optimizador AdamW, batch size 64, longitud maxima 512 tokens y longitud maxima de prompt 256, precision bfloat16 y semilla 0.

Los datos provienen de `comparison_data_v2.json` del proyecto GPT-4-LLM: respuestas de tres modelos a cada instruccion Alpaca, puntuadas por GPT-4, formando pares de preferencia con la respuesta mejor y peor puntuada (se descartan empates). Se reservan 2.000 prompts como test. El elemento diferenciador es la inyeccion de ruido: en el 40% de los pares de entrenamiento, las etiquetas chosen y rejected se intercambian de forma independiente con probabilidad 0.4 (semilla 0). El clipping de recompensa a [-30, 30] actua como mecanismo de estabilizacion frente a pares mal etiquetados.

## Capacidades

- Generacion de texto conversacional en formato chat, usando la plantilla de Llama 3.
- Razonamiento y respuesta a instrucciones heredados del modelo base Llama-3.2-3B-Instruct.
- Generacion de codigo y matematicas basicas, en la medida en que las capacidades del modelo base se conservan tras el ajuste.
- Capacidad multilingue limitada a la del modelo base (no se documenta en la model card).
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento extendido en la informacion disponible.
- No se documenta soporte de vision ni audio (Llama-3.2-3B-Instruct es un modelo solo de texto).
- El modelo esta pensado como artefacto de investigacion para evaluar robustez al ruido en preferencias, no como asistente generalista.

## Casos de uso

- Reproduccion de experimentos de RLHF robusto al ruido: el modelo permite verificar los resultados del articulo SymPO sobre datos Alpaca con un 40% de etiquetas invertidas, usando el codigo público del repositorio nissymori/SymPO.
- Estudio comparativo de funciones de perdida: sirve como linea base frente a DPO o IPO entrenados con el mismo ruido, para medir la degradacion de la recompensa y de la calidad de las respuestas.
- Evaluacion de tecnicas de clipping de recompensa: el valor de clipping [-30, 30] es un hiperparametro concreto que puede compararse con otros valores en experimentos controlados.
- Analisis de estabilidad del entrenamiento con preferencias ruidosas: util para investigar como afecta la tasa de ruido (0.4 en este caso) a la convergencia y a la politica resultante.
- Generacion de respuestas en tareas Alpaca de dominio general: el modelo puede usarse para inspeccionar cualitativamente las respuestas producidas tras el ajuste, aunque no esta orientado a produccion.
- Docencia e investigacion en aprendizaje por preferencias: como ejemplo reproducible de un pipeline completo (SFT, generacion de pares, inyeccion de ruido, optimizacion con perdida simetrica).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas comparativas (MMLU, HumanEval, GSM8K ni evaluaciones de recompensa) para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,4 GB solo de pesos (el tamano del repo es de 6,4 GB), mas overhead de activaciones y cache KV; en la practica suele requerir entre 8 y 10 GB en bfloat16.
- En cuantizacion de 8 bits, aproximadamente 3,5-4 GB de VRAM; en 4 bits, aproximadamente 2-2,5 GB.
- GPU recomendadas: A100, H100 o L40S para inferencia en bfloat16 con margen; RTX 4090 y RTX 3090 son suficientes en bfloat16 con contexto moderado.
- Cabe en GPUs de consumo: si, en RTX 4070 Ti, RTX 4080, RTX 4090 y, con cuantizacion de 4 bits, en GPUs con 6-8 GB de VRAM.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (el tag `text-generation-inference` aparece en los metadatos), vLLM, llama.cpp y Ollama mediante conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-clip30-noise0.4 | 3.212.749.824 | no disponible (familia Llama 3.2: 128.000) | SymPO con perdida simetrica y 40% de ruido | Llama 3.2 Community License | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | 128.000 tokens | Ajuste por instrucciones de Meta | Llama 3.2 Community License | Hugging Face, ampliamente utilizado |
| sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT | 3.212.749.824 | no disponible | SFT sobre datos Alpaca | Llama 3.2 Community License | Hugging Face |
| Modelos DPO estandar sobre Llama-3.2-3B | 3.212.749.824 | 128.000 tokens | DPO sin robustez al ruido | Llama 3.2 Community License | Comunidad |

La diferencia clave frente al modelo base y al checkpoint SFT es el procedimiento de optimizacion de preferencias con perdida simetrica y ruido controlado; frente a un DPO estandar, el objetivo es mantener el rendimiento cuando las etiquetas de preferencia contienen errores.

## Limitaciones y advertencias

- Modelo de investigacion: no esta disenado para uso en produccion y no se han publicado evaluaciones de calidad de respuesta.
- Sesgos: hereda los sesgos del modelo base Llama-3.2-3B-Instruct y de los datos Alpaca generados con GPT-4, que no se documentan en la model card.
- Riesgo de alucinacion: presente, como en cualquier modelo de 3B; el ajuste con preferencias ruidosas puede aumentar la variabilidad de las respuestas.
- Limitaciones de contexto: la model card no documenta la longitud de contexto efectiva tras el ajuste; el entrenamiento se realizo con longitud maxima de 512 tokens y prompt maximo de 256, por lo que el comportamiento con contextos largos no esta garantizado.
- Idioma: no se documentan los idiomas soportados; los datos de entrenamiento Alpaca son predominantemente en ingles.
- Restricciones de licencia: sujeto a la Llama 3.2 Community License y a la Llama 3.2 Acceptable Use Policy; el uso comercial requiere cumplir con esas condiciones.
- Caveat de produccion: el 40% de ruido en las etiquetas es una condicion experimental; el modelo no debe interpretarse como un asistente fiable para tareas generales sin evaluacion previa.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria ni mantenimiento documentado.

## Enlaces

- Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-clip30-noise0.4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Checkpoint SFT de partida: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT
- Articulo (OpenReview, TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Codigo: https://github.com/nissymori/SymPO
- Datos Alpaca de GPT-4-LLM: https://github.com/Instruction-Tuning-with-GPT-4/GPT-4-LLM
