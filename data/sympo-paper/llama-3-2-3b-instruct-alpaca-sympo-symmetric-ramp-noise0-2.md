# sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-noise0.2

## Resumen

Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-noise0.2 es un ajuste fino del modelo Llama 3.2 3B Instruct de Meta, desarrollado por el grupo de investigacion sympo-paper (Soichiro Nishimori, Yu-Jie Zhang, Thanawat Lodkaew y Masashi Sugiyama) y publicado junto al articulo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo parte de un checkpoint intermedio entrenado con SFT sobre datos Alpaca y aplica posteriormente optimizacion de preferencias con el metodo SymPO y una funcion de perdida simetrica de tipo ramp.

La particularidad del experimento es que el 20% de las etiquetas de preferencia del conjunto de entrenamiento fueron invertidas aleatoriamente, y el objetivo es demostrar que la perdida simetrica permite aprender de forma robusta pese a ese ruido. Se trata, por tanto, de un modelo de investigacion orientado a validar una tecnica de optimizacion con preferencias ruidosas, no de un modelo pensado para produccion generalista.

Con 3.212.749.824 parametros, arquitectura transformer densa y una ventana de contexto heredada de Llama 3.2 (hasta 128.000 tokens en la familia original), el modelo es ligero y desplegable en GPU de consumo, lo que facilita la reproduccion de los experimentos del articulo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Llama 3.2) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Llama 3.2, inicializado desde el checkpoint `sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT`, que a su vez deriva de `meta-llama/Llama-3.2-3B-Instruct`. El ajuste final se realiza con SymPO empleando la perdida simetrica ramp, con beta = 0.1 y clipping de la recompensa implicita beta·log(pi/pi_ref) al intervalo [-20, 20].

Los datos de entrenamiento provienen del conjunto de comparaciones Alpaca de GPT-4-LLM (`comparison_data_v2.json`): respuestas de tres modelos a cada instruccion Alpaca, puntuadas por GPT-4, donde la respuesta mejor y la peor forman el par de preferencia (se descartan empates). Se reservan 2.000 prompts como split de test. El ruido se introduce invirtiendo las etiquetas de forma independiente con probabilidad 0.2 (semilla 0), lo que afecta al 20% de los pares.

Hiperparametros de entrenamiento: 1 epoca, learning rate 5e-6, 150 pasos de warmup, optimizador AdamW, batch size 64, longitud maxima 512 tokens, longitud maxima de prompt 256 tokens, precision bfloat16 y semilla 0. El tokenizador conserva la plantilla de chat de Llama 3 con la que se entreno el modelo.

## Capacidades

- Generacion de texto conversacional en formato chat (plantilla de Llama 3).
- Razonamiento y respuesta a instrucciones generales, heredados del modelo base Llama 3.2 3B Instruct y del SFT sobre Alpaca.
- Generacion de codigo basica, propia de la familia Llama 3.2 Instruct.
- Capacidad de seguir instrucciones multi-turno mediante la plantilla de chat.
- No se documenta soporte explicito de tool calling ni de function calling en la model card.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- No se documenta soporte multimodal (el modelo es solo texto).
- Capacidades multilingues: no disponibles en la informacion proporcionada (la familia Llama 3.2 soporta varios idiomas, pero el autor no lo detalla).

## Casos de uso

- Reproduccion de experimentos de investigacion: el modelo sirve para validar el metodo SymPO frente a DPO u otras perdidas con preferencias ruidosas, usando el codigo publicado en `nissymori/SymPO` y el modelo como checkpoint de referencia.
- Estudio de robustez al ruido de etiquetas: permite comparar el comportamiento del modelo entrenado con 20% de etiquetas invertidas frente a variantes con otras tasas de ruido o perdidas estandar.
- Evaluacion de perdidas simetricas en RLHF: util como punto de partida para experimentos que sustituyan la perdida ramp por otras perdidas simetricas o asimetricas.
- Fine-tuning posterior en dominio especifico: al ser un modelo de 3B con licencia Llama 3.2, puede servir de base para ajustes ligeros en tareas concretas cuando se quiere un modelo pequeno y desplegable en GPU de consumo.
- Generacion de texto en entornos con recursos limitados: con 3.2B de parametros y pesos en bfloat16 (unos 6.4 GB en el repositorio), cabe en GPUs consumer de gama alta para inferencia cuantizada.
- Docencia y formacion: ejemplo practico de pipeline completo SFT + optimizacion de preferencias con ruido controlado, reproducible con hiperparametros documentados.
- Comparativa de metodos de alineacion: linea base para medir el impacto de la perdida simetrica frente a DPO estandar en el mismo conjunto Alpaca con el mismo ruido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6.4 GB de pesos mas overhead de activaciones y cache KV; en la practica, entre 8 y 12 GB segun longitud de contexto y batch.
- VRAM estimada con cuantizacion de 8 bits: alrededor de 3.5-4 GB; con 4 bits, alrededor de 2-2.5 GB (cuantizaciones no publicadas por el autor, pero generables con llama.cpp o herramientas equivalentes).
- GPU recomendadas: A100, H100 o L40S para entrenamiento y evaluacion a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bfloat16 con comodidad.
- Cabe en GPU consumer: si, en RTX 4090/3090 sin cuantizar y en GPUs de 8 GB o menos con cuantizacion de 4 bits.
- Opciones de despliegue: transformers (soporte oficial en la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), vLLM, llama.cpp y Ollama tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-noise0.2 | 3.2B | no disponible en la model card | SymPO con perdida ramp y 20% de ruido en etiquetas | Llama 3.2 Community License | Hugging Face (sympo-paper) |
| meta-llama/Llama-3.2-3B-Instruct | 3.2B | 128.000 tokens (familia Llama 3.2) | Instruct base de Meta | Llama 3.2 Community License | Hugging Face (meta-llama) |
| sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT | 3.2B | no disponible | SFT sobre Alpaca, checkpoint previo al SymPO | Llama 3.2 Community License | Hugging Face (sympo-paper) |
| Modelos DPO equivalentes sobre Llama 3.2 3B | 3.2B | variable | DPO estandar | Llama 3.2 Community License | multiples en Hugging Face |

La comparativa directa con modelos DPO sobre el mismo conjunto Alpaca no esta disponible en la informacion proporcionada; el articulo de TMLR 2026 es la referencia para esa comparacion.

## Limitaciones y advertencias

- Modelo de investigacion: no se han publicado benchmarks ni evaluaciones de calidad en la informacion disponible, por lo que su rendimiento real frente al modelo base no esta cuantificado aqui.
- Entrenado con el 20% de las etiquetas de preferencia invertidas de forma deliberada; el objetivo es demostrar robustez, no maximizar la calidad final del modelo.
- Ventana de contexto no documentada en la model card; aunque la familia Llama 3.2 soporta 128.000 tokens, el entrenamiento se realizo con longitud maxima 512 y prompt maximo 256, por lo que el comportamiento en contextos largos no esta garantizado.
- Idiomas soportados no documentados; el ajuste se realizo sobre datos Alpaca en ingles, lo que puede degradar el rendimiento en castellano respecto al modelo base.
- Riesgo de alucinacion propio de un modelo de 3B ajustado con datos sinteticos (respuestas puntuadas por GPT-4).
- Licencia Llama 3.2 Community License: uso comercial permitido bajo condiciones, con obligaciones de atribucion y cumplimiento de la Acceptable Use Policy; revisar `LICENSE.txt` y `USE_POLICY.md` antes de desplegar.
- Sin soporte documentado de tool calling, agentes ni modo de razonamiento extendido; no recomendado como base para pipelines de agentes sin validacion previa.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de uso muy limitado y sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-noise0.2
- Checkpoint SFT previo: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Articulo (TMLR 2026, OpenReview): https://openreview.net/forum?id=cBWGLmSeao
- Codigo: https://github.com/nissymori/SymPO
- Datos Alpaca de GPT-4-LLM: https://github.com/Instruction-Tuning-with-GPT-4/GPT-4-LLM
