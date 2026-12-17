# sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-clip30-noise0.2

## Resumen

Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-clip30-noise0.2 es un ajuste fino de meta-llama/Llama-3.2-3B-Instruct desarrollado por el grupo sympo-paper, asociado al articulo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo se inicializa desde un checkpoint ya sometido a SFT sobre datos Alpaca (sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT) y se entrena con SymPO, una variante de optimizacion de preferencias basada en perdida sigmoide disenada para ser robusta frente a ruido en las etiquetas.

El interes tecnico radica en que el entrenamiento introduce un 20% de ruido controlado: en esa fraccion de pares de preferencia, las respuestas chosen y rejected se intercambian de forma independiente con probabilidad 0,2 (semilla 0). El objetivo es validar empiricamente que la perdida simetrica mantiene la calidad del ajuste aunque las anotaciones de preferencia sean erroneas, un escenario habitual en pipelines de RLHF/DPO con datos anotados a escala. Es un modelo de investigacion, no un lanzamiento de producto: cuenta con 0 descargas y 0 likes en el Hub en el momento de la consulta.

El modelo conserva la arquitectura y el tamano de Llama 3.2 3B Instruct (3.212.749.824 parametros), con licencia Llama 3.2 Community License y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso max length 512 / max prompt length 256) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16/safetensors) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (libreria transformers; repo de 6,4 GB) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct sin modificaciones estructurales: un transformer decoder-only con atencion causal y tokenizer Llama 3, cuyo chat template se conserva. El ajuste se realiza en dos etapas: primero un SFT sobre datos Alpaca (checkpoint base sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT) y despues una etapa de optimizacion de preferencias con SymPO y perdida sigmoide.

Los hiperparametros documentados son: beta = 0,1; clipping de la recompensa implicita beta·log(pi/pi_ref) a [-30, 30]; 1 epoca; learning rate 5e-6; 150 pasos de warmup; optimizador AdamW; batch size 64; longitud maxima 512 y longitud maxima de prompt 256; precision bfloat16; semilla 0. Los datos provienen de comparison_data_v2.json del proyecto GPT-4-LLM (respuestas de tres modelos a cada instruccion Alpaca puntuadas por GPT-4); el par de preferencia se forma con la respuesta mejor y la peor puntuadas, descartando empates, y se reservan 2000 prompts como test. La innovacion destacable es el uso de una perdida simetrica bajo ruido de etiquetas del 20%, donde chosen y rejected se intercambian independientemente con probabilidad 0,2.

## Capacidades

- Generacion de texto conversacional en formato chat de Llama 3, heredada del modelo base.
- Razonamiento y respuesta a instrucciones generales, segun el ajuste SFT sobre Alpaca.
- Generacion de codigo y matematicas: capacidad heredada de Llama 3.2 3B Instruct, no evaluada especificamente en la informacion disponible.
- Soporte de tool calling / function calling: no documentado en la model card; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles; no se especifican idiomas.
- Capacidad especial: no dispone de modo de razonamiento explicito ni vision; es un modelo exclusivamente de texto.

## Casos de uso

- Investigacion en optimizacion de preferencias robusta a ruido: el modelo sirve como referencia empirica para comparar perdidas simetricas frente a DPO estandar bajo un 20% de etiquetas invertidas, reproduciendo los experimentos del articulo con el codigo de nissymori/SymPO.
- Validacion de pipelines de RLHF con anotacion ruidosa: permite medir cuanto degrada el rendimiento un porcentaje conocido de etiquetas erroneas y calibrar tecnicas de mitigacion antes de escalar a modelos mayores.
- Experimentos de ablacion de hiperparametros: el checkpoint fija beta = 0,1 y clipping [-30, 30], por lo que sirve como punto de partida controlado para variar estos valores en nuevos entrenamientos.
- Evaluacion de robustez de recompensas implicitas: el clipping de la recompensa a [-30, 30] permite estudiar el efecto de limitar la divergencia respecto a la politica de referencia en tareas de generacion de texto.
- Fine-tuning academico de bajo coste: al tener 3,2B parametros y pesos bfloat16, se puede reentrenar en una unica GPU de gama alta para estudios comparativos de metodos de alineacion.
- Generacion de texto en entornos de investigacion: uso como modelo de chat en notebooks y scripts con transformers, con el chat template de Llama 3, para pruebas cualitativas de respuestas antes y despues de la etapa SymPO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparaciones numericas con DPO u otros metodos; solo describe la configuracion experimental.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 7 y 10 GB segun longitud de contexto.
- Cuantizacion no documentada en el repo, pero al ser un modelo Llama 3.2 3B es compatible con cuantizacion a 8 y 4 bits mediante herramientas estandar (llama.cpp, bitsandbytes), lo que reduce el requisito a unos 2-4 GB.
- GPU recomendadas: A100, H100 o L40S para entrenamiento o evaluacion a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bfloat16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bfloat16 y en tarjetas con 4-6 GB usando cuantizacion de 4 bits.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (etiqueta text-generation-inference y endpoints_compatible), vLLM, llama.cpp y Ollama mediante conversion a GGUF.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-clip30-noise0.2 | 3,2B | no disponible | SymPO con perdida sigmoide y 20% de ruido | Llama 3.2 Community License | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K (segun documentacion de Meta; no verificado en la informacion proporcionada) | Instruct generalista | Llama 3.2 Community License | Hugging Face |
| sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT | 3,2B | no disponible | SFT sobre Alpaca, sin etapa de preferencias | Llama 3.2 Community License | Hugging Face |
| DPO estandar sobre Llama 3.2 3B | 3,2B | no disponible | Optimizacion de preferencias con perdida logistica | Llama 3.2 Community License | no disponible como checkpoint concreto en esta busqueda |

La comparativa cuantitativa de rendimiento entre estos modelos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion con 0 descargas y 0 likes: no hay evidencia publica de uso en produccion ni evaluaciones independientes.
- Entrenado con un 20% de etiquetas de preferencia invertidas de forma deliberada; aunque el metodo busca robustez, el checkpoint refleja ese regimen de ruido y no debe asumirse equivalente a un ajuste con etiquetas limpias.
- Longitud maxima de entrenamiento de 512 tokens (prompt 256): el rendimiento mas alla de esa longitud no esta validado, aunque el modelo base soporte contextos mayores.
- Riesgo de alucinacion inherente a los modelos de 3,2B parametros; no se han publicado tasas de error.
- Idiomas soportados no documentados; el dataset Alpaca es predominantemente en ingles, por lo que el comportamiento en castellano no esta garantizado.
- Sesgos: no se documentan analisis de sesgo; los datos provienen de instrucciones Alpaca y puntuaciones de GPT-4, con los sesgos que ello implica.
- Restricciones de licencia: sujeta a la Llama 3.2 Community License y a la Llama 3.2 Acceptable Use Policy; el uso comercial requiere cumplir ambas, incluida la atribucion "Built with Llama".
- No dispone de tool calling, agentes ni vision documentados; cualquier uso en esos escenarios depende del modelo base y no esta verificado.
- Repo de 6,4 GB en safetensors: no incluye versiones cuantizadas oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-clip30-noise0.2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Checkpoint SFT inicial: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT
- Articulo (TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Codigo: https://github.com/nissymori/SymPO
- Dataset GPT-4-LLM: https://github.com/Instruction-Tuning-with-GPT-4/GPT-4-LLM
