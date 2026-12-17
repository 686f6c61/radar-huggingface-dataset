# sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-noise0.4

## Resumen

Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-noise0.4 es un ajuste fino del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el grupo sympo-paper junto con el articulo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo se inicializa desde un checkpoint intermedio entrenado con SFT sobre datos Alpaca (sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT) y se optimiza con SymPO, una variante de optimizacion de preferencias basada en perdidas simetricas, sobre el conjunto de datos de comparacion de GPT-4-LLM.

El proposito del modelo es servir como artefacto de investigacion para validar que las perdidas simetricas permiten aprender de preferencias con ruido de etiquetas: durante el entrenamiento se invirtieron aleatoriamente el 40% de las etiquetas de preferencia (chosen y rejected intercambiados con probabilidad 0,4, semilla 0). Con 3.212.749.824 parametros y una arquitectura transformer decoder-only de la familia Llama 3.2, es un modelo pequeno orientado a experimentacion academica mas que a despliegue en produccion.

Su relevancia radica en que demuestra, con un caso reproducible, que la optimizacion de preferencias robusta frente a ruido de etiquetas es viable sin necesidad de modelos de recompensa explicitos ni filtrado previo de datos. El repo ocupa 6,4 GB en formato safetensors y la licencia es la Llama 3.2 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso max_length 512, max_prompt_length 256) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16 / safetensors) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Checkpoint de inicializacion | sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT |
| Metodo de ajuste | SymPO con perdida sigmoid, beta = 0,1 |
| Clipping de recompensa | recompensa implicita beta * log(pi/pi_ref) recortada a [-20, 20] |
| Ruido de etiquetas | 40% de los pares de entrenamiento (intercambio con probabilidad 0,4, semilla 0) |
| Epocas | 1 |
| Learning rate | 5e-6 |
| Warmup steps | 150 |
| Optimizador | AdamW |
| Batch size | 64 |
| Precision de entrenamiento | bfloat16 |
| Semilla | 0 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Llama 3.2 con 3.212.749.824 parametros, inicializado desde el checkpoint SFT sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT, que a su vez deriva de meta-llama/Llama-3.2-3B-Instruct. El ajuste se realiza con SymPO, un metodo de optimizacion de preferencias que sustituye la perdida logistica estandar de DPO por una perdida sigmoid simetrica, con beta = 0,1 y un recorte de la recompensa implicita (beta * log(pi/pi_ref)) al intervalo [-20, 20]. La innovacion principal es la robustez frente a ruido de etiquetas: se corrompio deliberadamente el 40% de los pares de preferencia intercambiando chosen y rejected con probabilidad 0,4 (semilla 0).

Los datos provienen del conjunto de comparacion de GPT-4-LLM (comparison_data_v2.json), que contiene respuestas de tres modelos a cada instruccion Alpaca puntuadas por GPT-4; el par de preferencia se forma con las respuestas de mayor y menor puntuacion (descartando empates), y se reservan 2000 prompts como split de test. El entrenamiento se ejecuto durante 1 epoca con learning rate 5e-6, 150 pasos de warmup, optimizador AdamW, batch size 64, longitud maxima 512 y longitud maxima de prompt 256, en precision bfloat16. No se menciona en la informacion disponible el uso de RLHF, DPO clasico ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en formato chat, heredando la plantilla de chat de Llama 3 con la que fue entrenado el tokenizer.
- Razonamiento y respuesta a instrucciones generales, capacidades procedentes del modelo base Llama-3.2-3B-Instruct y del ajuste SFT sobre Alpaca.
- Aprendizaje de preferencias robusto frente a ruido de etiquetas: el modelo se entrena con un 40% de pares invertidos, lo que lo convierte en una referencia para estudiar optimizacion de preferencias con datos ruidosos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (no se documenta explicitamente).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card no lista idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible; es un modelo de texto unicamente.

## Casos de uso

- Investigacion sobre optimizacion de preferencias con ruido: el modelo sirve como referencia reproducible para comparar SymPO con DPO y otras variantes bajo un 40% de etiquetas invertidas, usando el split de test de 2000 prompts de Alpaca.
- Validacion de perdidas simetricas en RLHF/DPO: permite reproducir el experimento del articulo TMLR 2026 con el codigo nissymori/SymPO y comprobar si la perdida sigmoid mantiene el rendimiento frente al ruido.
- Generacion de texto conversacional de bajo coste: con 3,2B parametros y pesos en bfloat16, puede ejecutarse en una GPU consumer para prototipos de chatbot y evaluacion cualitativa de respuestas.
- Experimentos de ablation sobre datos de preferencia: al estar inicializado desde un checkpoint SFT concreto, permite aislar el efecto del ajuste SymPO respecto al SFT previo.
- Docencia y formacion: util como ejemplo practico de pipeline de ajuste fino con transformers, tokenizer Llama 3 y datos de comparacion de GPT-4-LLM.
- Evaluacion de robustez de pipelines de alineacion: puede integrarse en comparativas que midan la degradacion de modelos cuando los datos de preferencia contienen errores de anotacion.
- Base para ajustes posteriores: al mantener la plantilla de chat de Llama 3, puede reutilizarse como punto de partida para nuevos ajustes con transformers o con el codigo SymPO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numericas con otros modelos; unicamente describe la configuracion del entrenamiento y remite al articulo TMLR 2026 para los resultados experimentales.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,4 GB en bfloat16 (coincide con el tamano del repo, 6,4 GB); en cuantizacion de 8 bits rondaria los 3,5-4 GB y en 4 bits los 2-2,5 GB, aunque la informacion proporcionada no publica cuantizaciones oficiales.
- GPU recomendadas: A100, H100 o L40S para inferencia en bfloat16 con margen; tambien cabe en GPUs consumer de gama alta.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM en bfloat16 (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090) y en tarjetas de 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers (soporte nativo documentado en la model card), text-generation-inference (tag text-generation-inference y endpoints_compatible), y en principio llama.cpp, Ollama o vLLM si se generan pesos GGUF o se convierte el checkpoint, aunque no se documenta en la informacion disponible.
- Latencia y throughput estimados: no disponible; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo de ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-noise0.4 | 3,21B | no disponible | SymPO sigmoid con 40% de ruido de etiquetas | Llama 3.2 Community License | Hugging Face (sympo-paper) |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | no disponible en la informacion proporcionada | Instruct (RLHF/DPO de Meta) | Llama 3.2 Community License | Hugging Face (meta-llama) |
| sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT | 3,21B | no disponible | SFT sobre Alpaca | Llama 3.2 Community License | Hugging Face (sympo-paper) |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens (segun documentacion publica de Qwen) | Instruct con RLHF | Apache 2.0 | Hugging Face (Qwen) |

La comparativa se limita a modelos de la misma familia y tamano; no se dispone de resultados de benchmarks del modelo SymPO que permitan comparar rendimiento numerico frente a estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al derivar de Llama 3.2 y de datos Alpaca generados con GPT-4, hereda los sesgos de esas fuentes.
- Riesgo de alucinacion: no se cuantifica; es un modelo de 3,2B parametros, por lo que la fiabilidad factica es limitada en comparacion con modelos mayores.
- Limitaciones de contexto o idioma: no se documenta la longitud de contexto efectiva del checkpoint; el entrenamiento uso max_length 512 y max_prompt_length 256, lo que puede limitar el rendimiento mas alla de esas longitudes. Los idiomas soportados no estan disponibles.
- Restricciones de licencia: la Llama 3.2 Community License y la Llama 3.2 Acceptable Use Policy imponen condiciones al uso comercial y a la redistribucion; es necesario revisar LICENSE.txt y USE_POLICY.md antes de usarlo en produccion.
- Caveat de investigacion: el modelo fue entrenado deliberadamente con un 40% de etiquetas de preferencia invertidas, por lo que su comportamiento puede diferir del de un modelo alineado con datos limpios; no esta pensado como modelo de produccion sino como artefacto experimental.
- Descargas y likes: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y ausencia de validacion comunitaria.
- Sin benchmarks publicados: no hay evidencia numerica en la informacion disponible sobre su calidad frente al modelo base o al checkpoint SFT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-noise0.4
- Checkpoint SFT de inicializacion: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Articulo (TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Codigo: https://github.com/nissymori/SymPO
- Datos GPT-4-LLM: https://github.com/Instruction-Tuning-with-GPT-4/GPT-4-LLM
