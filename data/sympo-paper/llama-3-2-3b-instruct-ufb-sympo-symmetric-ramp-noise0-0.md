# sympo-paper/Llama-3.2-3B-Instruct-UFB-SymPO-symmetric-ramp-noise0.0

## Resumen

Llama-3.2-3B-Instruct-UFB-SymPO-symmetric-ramp-noise0.0 es un ajuste fino (fine-tune) de meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario sympo-paper como parte del paper "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo se inicializa desde sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT y se entrena con el metodo SymPO empleando la funcion de perdida symmetric ramp sobre el conjunto de datos HuggingFaceH4/ultrafeedback_binarized (particion train_prefs), sin ruido de etiquetas anadido.

Se trata de un modelo de lenguaje causal de 3.212.749.824 parametros, orientado a generacion de texto conversacional y a la optimizacion de preferencias. Su relevancia es principalmente metodologica: sirve como punto de referencia (baseline sin ruido) para evaluar la robustez de funciones de perdida simetricas frente a preferencias ruidosas, y permite reproducir los experimentos del paper mediante el codigo publicado en el repositorio nissymori/SymPO.

El modelo conserva la plantilla de chat de Llama 3 y el tokenizador originales, y se distribuye en formato safetensors bajo la licencia Llama 3.2 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama 3.2 (no se detallan capas ni dimensiones en la informacion disponible) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento uso max length 512 y max prompt length 256 |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct y se inicializa desde sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT. El ajuste se realiza con SymPO usando la perdida symmetric ramp, con beta = 0.1 y recorte (clipping) de la recompensa implicita beta·log(pi/pi_ref) al intervalo [−20, 20]. No se anade ruido de etiquetas (label noise = none), lo que lo convierte en la configuracion de referencia sin ruido del estudio.

Los hiperparametros de entrenamiento documentados son: 1 epoca, learning rate 5e-6, 150 pasos de warmup, optimizador AdamW, batch size 64, longitud maxima 512 y longitud maxima de prompt 256, precision bfloat16 y semilla 0. Los datos provienen de HuggingFaceH4/ultrafeedback_binarized (particion train_prefs). No se detalla en la informacion disponible el numero total de tokens de entrenamiento ni la composicion completa del dataset mas alla de su identificador.

## Capacidades

- Generacion de texto conversacional en ingles (heredada de Llama 3.2 Instruct; no se documentan otros idiomas).
- Razonamiento y respuesta a instrucciones, al ser un fine-tune de Llama-3.2-3B-Instruct.
- Optimizacion de preferencias: el modelo esta entrenado especificamente para alinear respuestas con preferencias humanas mediante SymPO.
- Soporte de la plantilla de chat de Llama 3 (el tokenizador conserva la chat template con la que se entreno).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Reproduccion de experimentos del paper: usar el modelo como baseline sin ruido en el repositorio nissymori/SymPO para comparar funciones de perdida simetricas frente a configuraciones con ruido de etiquetas.
- Investigacion en optimizacion de preferencias: evaluar el efecto de SymPO con symmetric ramp loss sobre un modelo de 3B y comparar sus respuestas con las del modelo base Llama-3.2-3B-Instruct.
- Generacion de texto conversacional de bajo coste: al tener 3.212 millones de parametros, puede desplegarse en GPU de consumo para tareas de chat y generacion de texto en entornos de desarrollo.
- Prototipado de pipelines de RLHF/DPO: servir como punto de partida para experimentos academicos donde se necesite un modelo ya alineado con UltraFeedback binarizado.
- Evaluacion de robustez a ruido: aunque esta version no tiene ruido, forma parte de la familia de checkpoints con distintos niveles de ruido del mismo autor, util para estudios comparativos.
- Docencia y formacion: ejemplo reproducible de ajuste fino con transformers y bfloat16 sobre un dataset publico de preferencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,4 GB solo para pesos (el tamano del repo es de 6,4 GB), mas memoria para el contexto y el estado de la cache KV; en la practica se recomienda al menos 8-10 GB de VRAM en bfloat16.
- En cuantizacion de 8 bits o 4 bits (si se generan pesos GGUF o similares, no publicados oficialmente) el modelo podria caber en GPUs de consumo con 6-8 GB, aunque no se documentan cuantizaciones disponibles.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16; A100, H100 o RTX 4090 son sobradas para inferencia. En GPUs de consumo, RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores son adecuadas.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag text-generation-inference), endpoints compatibles (tag endpoints_compatible). No se documentan instrucciones para vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-UFB-SymPO-symmetric-ramp-noise0.0 | 3.212.749.824 | no disponible | SymPO (symmetric ramp, sin ruido) | llama3.2 | Hugging Face (sympo-paper) |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | no disponible | RLHF de Meta | llama3.2 | Hugging Face (meta-llama) |
| sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT | no disponible | no disponible | SFT sobre UltraFeedback | llama3.2 | Hugging Face (sympo-paper) |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer diferencias cuantitativas entre estos modelos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al derivar de Llama 3.2, hereda los sesgos del modelo base.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; al ser un modelo de 3B, el riesgo de alucinacion es relevante en tareas factuales.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto soportada en la model card; el entrenamiento se realizo con max length 512, lo que puede limitar el rendimiento en contextos largos. No se documentan idiomas soportados.
- Restricciones de licencia: uso sujeto a la Llama 3.2 Community License y a la Llama 3.2 Acceptable Use Policy; es necesario revisar ambas antes de uso comercial.
- Caveat para produccion: el modelo se publica como artefacto de investigacion (0 descargas y 0 likes en el momento de la consulta) y no se documentan evaluaciones de seguridad, sesgo ni rendimiento en produccion.
- No se documentan cuantizaciones oficiales ni soporte verificado en motores de inferencia distintos de transformers y TGI.

## Enlaces

- Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-SymPO-symmetric-ramp-noise0.0
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Modelo de inicializacion (SFT): https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT
- Paper (OpenReview, TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Codigo: https://github.com/nissymori/SymPO
- Dataset: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
