# sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-beta0.3-noise0.2

## Resumen

El modelo `Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-beta0.3-noise0.2` es un ajuste fino de `meta-llama/Llama-3.2-3B-Instruct`, inicializado a partir del checkpoint SFT `sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT` y entrenado con el metodo SymPO (preferencia simetrica) sobre datos de comparacion de Alpaca con un 20 % de etiquetas de preferencia invertidas aleatoriamente. Lo publica el grupo `sympo-paper` como artefacto reproducible del articulo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026).

Su relevancia es metodologica: sirve como referencia empirica de como una funcion de perdida simetrica (en concreto, la perdida sigmoide con recorte de recompensa) permite optimizar politicas con preferencias ruidosas sin colapsar, un escenario frecuente cuando las anotaciones humanas o las puntuaciones automaticas contienen errores. El modelo tiene 3.212.749.824 parametros y una ventana de contexto de 128 000 tokens heredada de la familia Llama 3.2, aunque el entrenamiento se realizo con longitud maxima de 512 tokens.

No es un modelo pensado para produccion generalista, sino una pieza de investigacion reproducible: el repositorio pesa 6,4 GB, no registra descargas ni "likes" y su licencia es la Llama 3.2 Community License, con las restricciones que ello implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.212.749.824 (aproximadamente 3,2 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 000 tokens (heredada de Llama 3.2); entrenado con max length 512 y max prompt length 256 |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors en bfloat16 es convertible a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | no disponible en la model card (Llama 3.2 declara oficialmente 8 idiomas: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (bfloat16), compatible con transformers |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Checkpoint de inicializacion | sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT |
| Metodo de ajuste | SymPO con perdida sigmoide |
| Beta | 0.3 |
| Recorte de recompensa | recompensa implicita beta·log(pi/pi_ref) recortada a [-20, 20] |
| Ruido de etiquetas | 20 % de los pares de entrenamiento con chosen y rejected intercambiados (probabilidad 0.2, semilla 0) |
| Epocas | 1 |
| Learning rate | 5e-6 |
| Warmup steps | 150 |
| Optimizador | AdamW |
| Batch size | 64 |
| Precision de entrenamiento | bfloat16 |
| Semilla | 0 |
| Tamano del repositorio | 6,4 GB |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct: un transformer decoder-only con atencion agrupada por consultas (GQA), normalizacion RMSNorm y activaciones SwiGLU, con 3.212.749.824 parametros en bfloat16. El modelo parte del checkpoint SFT `Llama-3.2-3B-Instruct-Alpaca-SFT`, es decir, ya ha pasado por un ajuste supervisado sobre instrucciones de Alpaca antes de la fase de optimizacion de preferencias.

La fase de preferencias usa SymPO, una variante de optimizacion de preferencias disenada para ser robusta frente a ruido en las etiquetas. Se entrena una sola epoca con learning rate 5e-6, 150 pasos de warmup, AdamW, batch size 64 y longitud maxima de 512 tokens (prompt maximo de 256). Los datos son `comparison_data_v2.json` del proyecto GPT-4-LLM: para cada instruccion de Alpaca se comparan respuestas de tres modelos puntuadas por GPT-4, formando el par de preferencia con la respuesta mejor y peor puntuada (los empates se descartan). Se reservan 2000 prompts como split de test. Sobre esos pares se inyecta ruido: en cada par, chosen y rejected se intercambian de forma independiente con probabilidad 0,2 y semilla 0, de modo que aproximadamente un 20 % de las etiquetas quedan corruptas. La innovacion tecnica clave es la perdida sigmoide simetrica junto con el recorte de la recompensa implicita a [-20, 20], que evita la divergencia que sufren los metodos estandar (tipo DPO) cuando las preferencias son ruidosas.

## Capacidades

- Generacion de texto conversacional en formato chat, con la plantilla de chat de Llama 3 que conserva el tokenizer.
- Razonamiento de un solo turno y multi-turno dentro de los limites de la ventana de contexto.
- Generacion de codigo y matematicas basicas, heredadas de Llama 3.2 3B Instruct.
- Soporte de tool calling / function calling: no disponible de forma explicita en la model card; el modelo base Llama 3.2 3B Instruct si lo soporta, pero no se documenta que el ajuste lo preserve.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la model card.
- Capacidades multilingues: no disponibles en la model card (el modelo base declara 8 idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponibles; Llama 3.2 3B es un modelo solo de texto.
- Ajuste especifico: entrenado para resistir ruido de etiquetas en preferencias, lo que lo hace adecuado para experimentos de robustez, no como asistente generalista.

## Casos de uso

- Investigacion en optimizacion de preferencias con ruido: el modelo es el artefacto de referencia del articulo de TMLR 2026 y permite reproducir la curva de rendimiento de SymPO frente a DPO bajo un 20 % de etiquetas invertidas.
- Evaluacion de robustez de metodos de alineamiento: sirve como baseline para comparar nuevas funciones de perdida simetricas usando el mismo split de 2000 prompts de Alpaca.
- Experimentos de destilacion de preferencias con anotadores automaticos: al tolerar ruido en las etiquetas, es util cuando las puntuaciones provienen de un LLM juez con errores conocidos.
- Generacion de respuestas de chat en entornos de laboratorio: con 3,2 B de parametros y contexto de 128 000 tokens, puede ejecutarse en una GPU consumer para prototipos de conversacion multi-turno.
- Estudio de sensibilidad a hiperparametros: la configuracion (beta 0.3, recorte [-20, 20], ruido 0.2) permite analizar el efecto de cada componente en el colapso de la politica.
- Base para ajustes posteriores: al estar inicializado desde un checkpoint SFT, puede reutilizarse como punto de partida para nuevos experimentos de RLHF/DPO en dominios especificos.
- Benchmarking de infraestructura de inferencia: su tamano (6,4 GB en bfloat16) lo hace adecuado para probar vLLM, TGI o llama.cpp en GPUs de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 8-10 GB para secuencias cortas.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3,5-4 GB; en 4 bits (GGUF Q4_K_M): alrededor de 2-2,5 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para inferencia en bfloat16 con lotes grandes; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia de un solo usuario con contexto largo.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4070 12 GB, RTX 4080 16 GB y superiores en bfloat16; en GPUs de 8 GB es necesario cuantizar a 8 o 4 bits.
- Opciones de despliegue: transformers (soporte nativo, la model card incluye ejemplo), vLLM, TGI (el tag `text-generation-inference` y `endpoints_compatible` estan presentes en el Hub), llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-beta0.3-noise0.2 | 3,2 B | 128 000 tokens | SymPO, perdida sigmoide, beta 0.3, ruido 20 % | Llama 3.2 Community License | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 000 tokens | RLHF (DPO + SFT) de Meta | Llama 3.2 Community License | Hugging Face, ampliamente usado |
| sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT | 3,2 B | 128 000 tokens | SFT sobre Alpaca | Llama 3.2 Community License | Hugging Face, checkpoint previo |
| Modelos DPO equivalentes sobre Llama 3.2 3B | 3,2 B | 128 000 tokens | DPO estandar | variable | no disponible en la informacion proporcionada |

La comparativa de rendimiento numerico entre estas variantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos de Llama 3.2 3B Instruct y de los datos de Alpaca y GPT-4-LLM, que estan sesgados hacia el ingles y hacia el estilo de GPT-4.
- Riesgo de alucinacion: presente como en cualquier modelo de 3,2 B; el ajuste de preferencias no reduce la tendencia a inventar hechos.
- Limitaciones de contexto: aunque la ventana es de 128 000 tokens, el entrenamiento se hizo con longitud maxima 512 y prompt maximo 256, por lo que el rendimiento mas alla de esas longitudes no esta garantizado.
- Limitaciones de idioma: la model card no declara idiomas; el entrenamiento con Alpaca y GPT-4-LLM es predominantemente en ingles.
- Restricciones de licencia: Llama 3.2 Community License y Acceptable Use Policy de Meta; el uso comercial esta sujeto a esas condiciones y a la atribucion "Built with Llama".
- Caveat para produccion: es un artefacto de investigacion con 0 descargas y 0 "likes"; no hay garantia de calidad conversacional y no se documenta soporte de tool calling ni de agentes.
- El ruido de etiquetas del 20 % es intencional en el entrenamiento; el modelo puede mostrar comportamientos menos alineados que el Llama 3.2 3B Instruct original en tareas de preferencia limpia.
- No se han publicado benchmarks, por lo que cualquier evaluacion de rendimiento debe realizarse por el usuario antes de un uso serio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-beta0.3-noise0.2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Checkpoint de inicializacion: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT
- Articulo (TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Codigo: https://github.com/nissymori/SymPO
- Datos GPT-4-LLM: https://github.com/Instruction-Tuning-with-GPT-4/GPT-4-LLM
