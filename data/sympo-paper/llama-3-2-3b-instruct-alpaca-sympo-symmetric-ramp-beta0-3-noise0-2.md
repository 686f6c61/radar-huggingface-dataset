# sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-beta0.3-noise0.2

## Resumen

Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-beta0.3-noise0.2 es un ajuste fino de meta-llama/Llama-3.2-3B-Instruct publicado por el grupo sympo-paper, entrenado con el metodo SymPO (optimizacion de politica con perdidas simetricas) sobre datos de comparacion de Alpaca en los que se invirtio aleatoriamente el 20 % de las etiquetas de preferencia. El modelo acompana al articulo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026) y sirve como artefacto reproducible para estudiar la robustez de la optimizacion de preferencias frente a ruido en las etiquetas.

Se trata de un transformer decoder-only de 3.212.749.824 parametros (aproximadamente 3,2 mil millones), inicializado desde un checkpoint SFT previo (sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT) y refinado durante una unica epoca con beta = 0.3, recorte del recompensa implicita en [-20, 20], longitud maxima de 512 tokens y precision bfloat16. Su relevancia es principalmente metodologica: demuestra que una perdida simetrica tipo ramp permite alinear un modelo pequeno con preferencias ruidosas sin colapsar, algo relevante para pipelines de RLHF/DPO donde el etiquetado humano es costoso o imperfecto.

El modelo no esta pensado como un asistente general de produccion, sino como referencia experimental. Aun asi, conserva las capacidades conversacionales de Llama 3.2 3B Instruct y puede desplegarse con transformers o text-generation-inference bajo la licencia Llama 3.2 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el entrenamiento uso max length 512 y max prompt length 256 |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bfloat16) |
| Idiomas soportados | no disponible (heredados de Llama 3.2, sin listado explicito en la model card) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6,4 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Checkpoint inicial | sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT |
| Metodo | SymPO con perdida symmetric ramp |
| Beta | 0.3 |
| Recorte de recompensa implicita | [-20, 20] |
| Ruido de etiquetas | 20 % de pares invertidos (seed 0) |
| Epocas | 1 |
| Learning rate | 5e-6 |
| Warmup steps | 150 |
| Optimizador | AdamW |
| Batch size | 64 |
| Precision de entrenamiento | bfloat16 |
| Seed | 0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atencion causal, normalizacion RMSNorm y embeddings rotatorios (RoPE), disenado para generacion de texto y conversacion. El modelo no introduce cambios estructurales; la innovacion reside en el procedimiento de alineamiento.

El entrenamiento parte del checkpoint SFT sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT y aplica SymPO con la perdida symmetric ramp sobre los datos de comparacion de GPT-4-LLM (comparison_data_v2.json): tres respuestas por instruccion Alpaca puntuadas por GPT-4, formando pares con la mejor y la peor respuesta (descartando empates). Se reservaron 2000 prompts como split de test. El 20 % de los pares de entrenamiento se invirtieron aleatoriamente (chosen y rejected intercambiados con probabilidad 0.2, seed 0). El entrenamiento fue de una epoca, con lr 5e-6, 150 pasos de warmup, AdamW, batch 64, longitud maxima 512 y longitud maxima de prompt 256, en bfloat16. La recompensa implicita beta·log(pi/pi_ref) se recorta al intervalo [-20, 20].

## Capacidades

- Generacion de texto conversacional en formato chat, con la plantilla de chat de Llama 3 conservada por el tokenizer.
- Razonamiento basico y respuesta a instrucciones heredados de Llama 3.2 3B Instruct.
- Generacion de codigo y matematicas a nivel de modelo de 3B, sin refuerzo especifico en este ajuste.
- Capacidad multilingue potencial heredada del modelo base, aunque no se documenta en la model card.
- No se documenta soporte explicito de tool calling, function calling, modo thinking, vision ni audio en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso especifico.

## Casos de uso

- Investigacion reproducible en optimizacion de preferencias con ruido: el checkpoint permite replicar los experimentos del articulo SymPO y comparar la robustez de la perdida symmetric ramp frente a DPO estandar bajo un 20 % de etiquetas invertidas.
- Estudio de sensibilidad a beta y al recorte de recompensa: al fijar beta = 0.3 y clipping [-20, 20], sirve como punto de referencia para analizar como varian las curvas de recompensa y KL con otros hiperparametros.
- Evaluacion de metodos de alineamiento en modelos pequenos: util para laboratorios que quieren medir el efecto del ruido de etiquetas en un modelo de 3,2B sin incurrir en costes de entrenamiento de modelos mayores.
- Generacion de texto asistida en entornos de bajo presupuesto: con 3,2B parametros y pesos safetensors de 6,4 GB, puede ejecutarse en una GPU consumer para tareas de chat simples, siempre que se acepte su naturaleza experimental.
- Base para ajustes posteriores: al estar inicializado desde un SFT de Alpaca, puede servir como punto de partida para nuevos experimentos de RLHF/DPO en dominios concretos.
- Docencia y formacion: ejemplo practico de pipeline completo (SFT, generacion de pares, ruido sintetico, SymPO) para cursos de alineamiento de LLM.
- Comparacion de tokenizers y plantillas de chat: el tokenizer conserva la plantilla de Llama 3, lo que facilita integrarlo en pipelines existentes de transformers y TGI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 8-10 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3,5-4 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 2-2,5 GB de pesos.
- GPU recomendadas: A100, H100 o L40S para inferencia en bfloat16 con throughput alto; RTX 4090, RTX 3090 o RTX 4080 son suficientes para inferencia en bfloat16 o cuantizada.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en bfloat16 y en tarjetas con 4-6 GB si se cuantiza a 4 u 8 bits.
- Opciones de despliegue: transformers (soporte nativo documentado), text-generation-inference (tag text-generation-inference en el Hub) y endpoints compatibles; llama.cpp, Ollama o vLLM no estan documentados en la informacion disponible, aunque al ser un transformer Llama 3.2 estandar son compatibles en principio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-beta0.3-noise0.2 | 3,21B | no disponible (entrenado con max 512) | SymPO con perdida symmetric ramp y 20 % de ruido | Llama 3.2 Community License | Hugging Face (sympo-paper) |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | no disponible en esta ficha | Instruct base de Meta | Llama 3.2 Community License | Hugging Face (meta-llama) |
| sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT | 3,21B | no disponible | SFT sobre Alpaca, checkpoint inicial | Llama 3.2 Community License | Hugging Face (sympo-paper) |
| Modelos DPO equivalentes sobre Llama 3.2 3B | no disponible | no disponible | DPO estandar | variable | no disponible |

## Limitaciones y advertencias

- Modelo experimental de investigacion: no ha sido evaluado con benchmarks publicos en la informacion disponible, por lo que su calidad conversacional real frente a Llama 3.2 3B Instruct no esta cuantificada.
- Entrenado con un 20 % de etiquetas de preferencia invertidas de forma intencional: aunque el metodo SymPO busca robustez, el modelo puede presentar comportamientos menos alineados que un ajuste sin ruido.
- Longitud de entrenamiento limitada a 512 tokens (prompt maximo 256): el rendimiento en contextos largos no esta garantizado aunque el modelo base soporte ventanas mayores.
- Riesgo de alucinacion propio de un modelo de 3,2B sin verificacion factual; no se documentan mitigaciones especificas.
- Idiomas soportados no documentados en la model card; se asume el comportamiento multilingue de Llama 3.2 pero sin garantia.
- Restricciones de licencia: uso sujeto a Llama 3.2 Community License y a la Llama 3.2 Acceptable Use Policy; revisar LICENSE.txt y USE_POLICY.md antes de uso comercial.
- Sin soporte documentado de tool calling, agentes, vision ni audio; no recomendado como base para pipelines de agentes sin ajuste adicional.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopcion ni de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-beta0.3-noise0.2
- Checkpoint SFT inicial: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Articulo (TMLR 2026, OpenReview): https://openreview.net/forum?id=cBWGLmSeao
- Codigo SymPO: https://github.com/nissymori/SymPO
- Datos GPT-4-LLM (Alpaca comparison data): https://github.com/Instruction-Tuning-with-GPT-4/GPT-4-LLM
- Licencia Llama 3.2: LICENSE.txt y USE_POLICY.md en el repositorio del modelo
