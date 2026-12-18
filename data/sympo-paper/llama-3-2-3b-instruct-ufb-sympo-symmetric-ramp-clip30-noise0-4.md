# sympo-paper/Llama-3.2-3B-Instruct-UFB-SymPO-symmetric-ramp-clip30-noise0.4

## Resumen

Llama-3.2-3B-Instruct-UFB-SymPO-symmetric-ramp-clip30-noise0.4 es un ajuste fino del modelo meta-llama/Llama-3.2-3B-Instruct desarrollado por el grupo de investigacion sympo-paper. Se trata de un modelo de lenguaje de 3.212.749.824 parametros, basado en la arquitectura transformer de Llama 3.2, entrenado mediante optimizacion de preferencias con la perdida simetrica ramp (SymPO) sobre el conjunto de datos UltraFeedback binarizado.

La particularidad de este modelo es que fue entrenado con un 40% de las etiquetas de preferencia invertidas aleatoriamente (ruido de etiqueta), lo que lo convierte en una pieza experimental para validar la robustez de la perdida simetrica SymPO frente a preferencias ruidosas. Se publica junto con el articulo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026) y el codigo en el repositorio nissymori/SymPO.

El modelo esta pensado para investigacion en optimizacion de preferencias y no como un asistente conversacional de proposito general. Su relevancia radica en demostrar que una funcion de perdida simetrica permite aprender de datos de preferencia con ruido sin colapsar el rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.2), decoder-only |
| Parametros totales | 3.212.749.824 (aproximadamente 3,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento uso max length 512 y max prompt length 256 |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | no disponible (heredados del modelo base Llama 3.2: ingles principalmente, con soporte multilingue limitado) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct y se inicializa desde sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT, un ajuste fino previo sobre el mismo corpus. Sobre esa base se aplica SymPO con la perdida simetrica ramp, con beta = 0.1 y un recorte del recompensa implicita beta·log(pi/pi_ref) al intervalo [-30, 30]. El conjunto de entrenamiento es HuggingFaceH4/ultrafeedback_binarized (particion train_prefs).

El entrenamiento se realizo durante 1 epoca con tasa de aprendizaje 5e-6, 150 pasos de warmup, optimizador AdamW, tamano de lote 64, precision bfloat16 y semilla 0. La innovacion clave es la inyeccion de ruido: en el 40% de los pares de entrenamiento se intercambian elegido y rechazado de forma independiente con probabilidad 0.4 (semilla 0). Esto evalua la capacidad de la perdida simetrica para tolerar etiquetas corruptas en optimizacion de preferencias.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Llama-3.2-3B-Instruct.
- Razonamiento y respuesta a instrucciones en formato chat, con la plantilla de chat de Llama 3.
- Capacidad de seguir el formato de conversacion multi-turno del tokenizer de Llama 3.
- No se documentan capacidades especificas de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la model card.
- Capacidades multilingues: no disponibles de forma explicita; el modelo base Llama 3.2 tiene soporte limitado fuera del ingles.

## Casos de uso

- Investigacion en optimizacion de preferencias con ruido: el modelo sirve como referencia experimental para reproducir los resultados del articulo SymPO y comparar perdidas simetricas frente a DPO estandar bajo etiquetas corruptas.
- Evaluacion de robustez de metodos de alineacion: permite medir cuanto degrada el rendimiento un 40% de ruido en las preferencias y validar si la perdida ramp mantiene la calidad.
- Ablaciones academicas sobre recorte de recompensa: el valor clip30 permite estudiar el efecto del recorte de la recompensa implicita en el rango [-30, 30] frente a otros valores.
- Generacion de texto en entornos de investigacion: puede usarse con la libreria transformers para producir respuestas de chat en pruebas controladas donde no se requiera un asistente pulido.
- Reproducibilidad de experimentos: al fijar semilla 0 y configuracion completa, sirve para replicar exactamente el entrenamiento en estudios comparativos.
- Linea base en benchmarks de alineacion: util como punto de comparacion para nuevos metodos de optimizacion de preferencias con ruido de etiqueta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,4 GB de pesos mas overhead de activaciones y cache KV; en la practica se recomienda al menos 8 GB de VRAM.
- En cuantizacion de 8 bits: aproximadamente 3,5-4 GB; en 4 bits: aproximadamente 2-2,5 GB.
- GPU recomendadas: A100, H100 o L40S para inferencia en bfloat16 con margen; RTX 4090, RTX 3090 o RTX 4080 son suficientes para bfloat16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 y, con cuantizacion 4 bits, en GPUs de 6-8 GB como RTX 3060.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (el tag endpoints_compatible esta presente), y potencialmente vLLM, llama.cpp u Ollama si se generan pesos GGUF a partir del modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-UFB-SymPO-symmetric-ramp-clip30-noise0.4 | 3,2B | no disponible (entrenado con max 512) | SymPO con ruido 40% | Llama 3.2 Community License | Hugging Face (47 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K tokens | Instruct general | Llama 3.2 Community License | Hugging Face |
| sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT | 3,2B | no disponible | SFT sobre UltraFeedback | Llama 3.2 Community License | Hugging Face |

El modelo comparte tamano y arquitectura con el Llama-3.2-3B-Instruct original, pero se diferencia por el metodo de alineacion (SymPO con ruido inyectado) y por su proposito experimental. Frente al SFT del mismo grupo, anade la etapa de optimizacion de preferencias con perdida simetrica. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo fue entrenado con un 40% de etiquetas de preferencia invertidas de forma deliberada; su calidad conversacional puede ser inferior a la del Llama-3.2-3B-Instruct original.
- Es un artefacto de investigacion, no un asistente listo para produccion.
- Riesgo de alucinacion: heredado del modelo base de 3B parametros, sin mitigaciones adicionales documentadas.
- Longitud de contexto: el entrenamiento uso max length 512 y max prompt length 256; no se documenta la ventana efectiva en inferencia, pero el uso con contextos largos no esta validado.
- Idiomas: no se documenta soporte multilingue especifico; se espera un comportamiento dominante en ingles heredado del base.
- Restricciones de licencia: sujeto a la Llama 3.2 Community License y a la Llama 3.2 Acceptable Use Policy; el uso comercial esta permitido bajo esas condiciones, con obligaciones de atribucion y restricciones de uso.
- El modelo tiene muy pocas descargas (47) y un like, por lo que no hay validacion comunitaria extensa.
- No se han publicado benchmarks que confirmen su rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-SymPO-symmetric-ramp-clip30-noise0.4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Modelo SFT de inicializacion: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT
- Articulo (TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Codigo: https://github.com/nissymori/SymPO
- Dataset: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
