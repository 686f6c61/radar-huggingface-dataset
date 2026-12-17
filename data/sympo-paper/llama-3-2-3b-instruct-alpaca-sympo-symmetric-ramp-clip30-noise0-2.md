# sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-clip30-noise0.2

## Resumen

`Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-clip30-noise0.2` es un ajuste fino del modelo `meta-llama/Llama-3.2-3B-Instruct` publicado por el grupo `sympo-paper` como artefacto asociado al articulo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo parte de un checkpoint intermedio con SFT sobre datos Alpaca (`sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT`) y aplica una optimizacion de preferencias con una funcion de perdida simetrica (symmetric ramp loss) disenada para ser robusta frente a ruido en las etiquetas.

La particularidad del checkpoint es que se entreno sobre los datos de comparacion de GPT-4-LLM (Alpaca) introduciendo un 20% de ruido: en ese porcentaje de pares, las respuestas chosen y rejected se intercambian de forma aleatoria. El objetivo es demostrar que la perdida simetrica de SymPO mantiene el rendimiento bajo preferencias corruptas, donde metodos clasicos como DPO degradan. La relevancia es metodologica: sirve como referencia reproducible para investigacion en RLHF robusto a ruido, no como un modelo de proposito general para produccion.

El modelo conserva la arquitectura y el tokenizador de Llama 3.2 3B Instruct, con 3.212.749.824 parametros y licencia Llama 3.2 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; heredada de Llama 3.2 3B Instruct (hasta 128K tokens segun Meta) |
| Tipos de cuantizacion | no disponible en la model card; pesos en bfloat16, cuantizable a 8/4 bits con herramientas estandar |
| Idiomas soportados | no disponibles en los metadatos del Hub; Llama 3.2 3B Instruct soporta oficialmente ingles y varios idiomas adicionales |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 6.4 GB |
| Modelo base | sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT |
| Metodo de ajuste | SymPO con symmetric ramp loss |
| Beta | 0.1 |
| Reward clipping | cada recompensa implicita beta·log(pi/pi_ref) recortada a [-30, 30] |
| Ruido de etiquetas | 20% de pares con chosen/rejected intercambiados (semilla 0) |
| Datos | Alpaca comparison data de GPT-4-LLM (`comparison_data_v2.json`), 2.000 prompts en test |
| Epocas | 1 |
| Learning rate | 5e-6 |
| Warmup steps | 150 |
| Optimizador | AdamW |
| Batch size | 64 |
| Max length / max prompt length | 512 / 256 |
| Precision | bfloat16 |
| Semilla | 0 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 3.200 millones de parametros, identico en arquitectura al Llama 3.2 3B Instruct de Meta. El entrenamiento se realiza en dos fases: primero un SFT sobre datos Alpaca que produce el checkpoint `Llama-3.2-3B-Instruct-Alpaca-SFT`, y despues una etapa de optimizacion de preferencias con SymPO sobre los pares de comparacion de GPT-4-LLM (`comparison_data_v2.json`), donde tres respuestas de modelos distintos a cada instruccion Alpaca fueron puntuadas por GPT-4 y se formo el par con la respuesta mejor y peor puntuada (descartando empates).

La innovacion tecnica es la funcion de perdida: una symmetric ramp loss aplicada a la optimizacion de politicas, con un coeficiente beta de 0.1 y un recorte de la recompensa implicita a [-30, 30]. Ademas, se inyecta ruido sintetico en el 20% de los pares de entrenamiento (intercambiando chosen y rejected con probabilidad 0.2, semilla 0), de modo que el checkpoint sirve como evidencia experimental de robustez ante preferencias corruptas. El entrenamiento usa 1 epoca, learning rate 5e-6, 150 pasos de warmup, AdamW, batch 64, longitud maxima 512 tokens y longitud maxima de prompt 256, en precision bfloat16. No se reporta RLHF adicional, DPO posterior ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en formato instruct, heredada del Llama 3.2 3B Instruct base.
- Razonamiento y respuesta a instrucciones de proposito general en el rango de capacidad de un modelo de 3B.
- Generacion de codigo y matematicas basicas, limitada por el tamano del modelo.
- Soporte multilingue heredado del modelo base (no verificado de forma independiente para este checkpoint).
- Uso de la plantilla de chat de Llama 3 (el tokenizador conserva la chat template con la que fue entrenado).
- No se documenta soporte de tool calling, function calling, modo de razonamiento extendido, vision ni audio para este checkpoint.
- Capacidad de investigacion: proporciona un punto de comparacion reproducible para estudiar optimizacion de preferencias con ruido en las etiquetas.

## Casos de uso

- Investigacion en RLHF robusto a ruido: el modelo sirve como referencia para evaluar como se degrada (o no) la alineacion cuando un 20% de las preferencias estan corruptas, comparando perdidas simetricas frente a DPO estandar.
- Reproduccion de resultados del articulo TMLR: permite replicar las curvas de recompensa y evaluacion del paper usando el codigo de `nissymori/SymPO` con el identificador del checkpoint.
- Estudio de tecnicas de preference optimization: util como baseline en experimentos que varian beta, clipping y tasa de ruido, manteniendo fijo el resto del pipeline.
- Evaluacion de metodos de deteccion de ruido en etiquetas: al conocerse la tasa exacta de ruido (20%) y la semilla, se puede medir la precision de algoritmos que intentan identificar pares corruptos.
- Prototipado de asistentes conversacionales ligeros en entornos de investigacion donde se quiera un modelo de 3B con chat template de Llama 3 y sin requisitos de produccion.
- Docencia y formacion: ejemplo didactico de un pipeline completo SFT + optimizacion de preferencias con ruido controlado, con hiperparametros y datos publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,4 GB solo de pesos, mas overhead de activaciones y KV cache; en la practica se recomienda al menos 8-10 GB de VRAM para contexto moderado.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 3,5-4 GB de pesos; en 4 bits, aproximadamente 2-2,5 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion o evaluacion a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia local en bfloat16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bfloat16 (por ejemplo RTX 3060 Ti 8 GB, RTX 3070, RTX 4060 Ti 8 GB) y en tarjetas de 6 GB o mas con cuantizacion 4 bits.
- Opciones de despliegue: transformers (soporte nativo documentado), text-generation-inference (etiqueta `text-generation-inference` en el Hub), endpoints compatibles; tambien es convertible a GGUF para llama.cpp u Ollama mediante herramientas estandar, aunque no se documenta en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-clip30-noise0.2 | 3.212.749.824 | no disponible (heredado de Llama 3.2 3B Instruct) | SymPO con symmetric ramp loss y 20% de ruido en preferencias | llama3.2 | Hugging Face, 0 descargas, 0 likes |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | hasta 128K tokens segun Meta | Instruct general de Meta | llama3.2 | Hugging Face, ampliamente utilizado |
| sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT | 3.212.749.824 | no disponible | SFT sobre Alpaca, checkpoint previo a SymPO | llama3.2 | Hugging Face |
| Modelos de 3B comparables (p. ej. Qwen2.5-3B-Instruct) | ~3B | hasta 32K tokens | Instruct general | Apache 2.0 o similar | Hugging Face |

La diferencia clave frente al Llama 3.2 3B Instruct original no es de capacidad bruta, sino de proposito: este checkpoint esta optimizado para servir de evidencia experimental sobre robustez a ruido en preferencias, no para maximizar rendimiento en tareas generales.

## Limitaciones y advertencias

- Es un checkpoint de investigacion: no se han publicado evaluaciones de calidad, seguridad ni alineacion para este modelo concreto.
- El entrenamiento con un 20% de etiquetas de preferencia invertidas puede degradar la calidad de las respuestas respecto al Llama 3.2 3B Instruct original, aunque el metodo SymPO busca mitigarlo.
- Riesgo de alucinacion propio de un modelo de 3.000 millones de parametros, sin datos que lo cuantifiquen.
- La longitud de contexto efectiva del checkpoint no esta documentada; el entrenamiento se hizo con max length 512 y max prompt 256, por lo que el comportamiento mas alla de esas longitudes no esta verificado.
- Idiomas soportados no declarados en los metadatos del Hub; el modelo base soporta oficialmente varios idiomas, pero este ajuste se entreno con datos Alpaca en ingles.
- Restricciones de licencia: se aplica la Llama 3.2 Community License y la Llama 3.2 Acceptable Use Policy; el uso comercial esta permitido bajo esas condiciones, con obligaciones de atribucion y restricciones de uso.
- No se documenta soporte de tool calling ni modo de razonamiento; no asumir esas capacidades en produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-clip30-noise0.2
- Checkpoint SFT previo: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Articulo (OpenReview, TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Codigo SymPO: https://github.com/nissymori/SymPO
- Datos Alpaca comparison (GPT-4-LLM): https://github.com/Instruction-Tuning-with-GPT-4/GPT-4-LLM
