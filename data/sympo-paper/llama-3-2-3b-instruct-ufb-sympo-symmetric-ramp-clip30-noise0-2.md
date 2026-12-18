# sympo-paper/Llama-3.2-3B-Instruct-UFB-SymPO-symmetric-ramp-clip30-noise0.2

## Resumen

Llama-3.2-3B-Instruct-UFB-SymPO-symmetric-ramp-clip30-noise0.2 es un ajuste fino del modelo Llama-3.2-3B-Instruct de Meta, desarrollado por el grupo sympo-paper como artefacto de investigacion asociado al articulo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo aplica SymPO (Symmetric Preference Optimization) con una funcion de perdida symmetric ramp sobre el conjunto de datos UltraFeedback binarizado, en el que se han invertido aleatoriamente el 20 % de las etiquetas de preferencia para simular ruido en la anotacion.

Se trata de un modelo de 3.212.749.824 parametros (3,2 B) con arquitectura transformer decoder-only de la familia Llama 3.2, orientado a generacion de texto conversacional. Su relevancia es metodologica: sirve como referencia reproducible para evaluar tecnicas de optimizacion de preferencias robustas frente a ruido en las etiquetas, un problema frecuente en pipelines de RLHF cuando los datos provienen de anotadores humanos o de modelos juez imperfectos.

El checkpoint se inicializa desde sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT y se entrena durante 1 epoca con beta = 0,1, clipping del reward implicito en [-30, 30], learning rate 5e-6 y precision bfloat16. El repositorio ocupa 6,4 GB y se distribuye en formato safetensors bajo la licencia Llama 3.2 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.212.749.824 (3,2 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Llama 3.2 3B Instruct) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en bfloat16; compatible con cuantizacion estandar via transformers/GGUF no confirmada) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct y se inicializa desde el checkpoint SFT sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT. Sobre esa base se aplica SymPO con la perdida symmetric ramp, un metodo de optimizacion de preferencias disenado para ser teoricamente robusto ante etiquetas de preferencia ruidosas. El entrenamiento usa el split `train_prefs` de HuggingFaceH4/ultrafeedback_binarized con un 20 % de pares en los que "chosen" y "rejected" se intercambian de forma independiente con probabilidad 0,2 (semilla 0).

Los hiperparametros documentados son: beta = 0,1, clipping del reward implicito beta·log(pi/pi_ref) a [-30, 30], 1 epoca, learning rate 5e-6, 150 pasos de warmup, optimizador AdamW, batch size 64, longitud maxima 512, longitud maxima de prompt 256, precision bfloat16 y semilla 0. El tokenizador conserva la plantilla de chat de Llama 3 con la que se entreno el modelo. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal; la contribucion tecnica reside en la funcion de perdida SymPO.

## Capacidades

- Generacion de texto conversacional con la plantilla de chat de Llama 3.
- Razonamiento y respuesta a instrucciones heredados del modelo base Llama-3.2-3B-Instruct.
- Generacion de codigo y matematicas basicas (capacidades del modelo base, no verificadas especificamente en este checkpoint).
- Soporte de tool calling / function calling: no documentado en la model card; se asume el del modelo base, sin confirmacion.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; Llama 3.2 3B es un modelo solo de texto.

## Casos de uso

- Investigacion en optimizacion de preferencias robusta: el modelo sirve como checkpoint de referencia para reproducir los experimentos del articulo de SymPO y comparar el efecto de la perdida symmetric ramp frente a DPO estandar bajo ruido del 20 %.
- Evaluacion de robustez ante ruido en etiquetas: permite medir cuanto degrada el rendimiento la inversion aleatoria de etiquetas y validar tecnicas de mitigacion en pipelines de RLHF.
- Generacion de texto conversacional ligera: con 3,2 B de parametros puede desplegarse en entornos con recursos limitados para tareas de chat y respuesta a instrucciones.
- Experimentos academicos de alineacion: util como linea base en estudios sobre sesgo de preferencia y calidad de anotaciones.
- Prototipado de asistentes con plantilla de chat Llama 3: el tokenizador conserva la plantilla original, lo que facilita integrarlo en flujos existentes basados en Llama.
- Benchmarking de metodos de preferencia: comparar sus salidas con las de DPO, IPO u otros metodos sobre el mismo conjunto UltraFeedback binarizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,5-7 GB para los pesos, mas memoria para el contexto y el estado de la KV cache (estimacion orientativa basada en 3,2 B parametros a 2 bytes por parametro).
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3,5-4 GB; en 4 bits, alrededor de 2-2,5 GB (estimaciones orientativas; no se confirma compatibilidad de cuantizacion en la model card).
- GPU recomendadas: A100, H100 o L40S para entrenamiento o inferencia de alto throughput; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bfloat16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bfloat16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y en principio llama.cpp, Ollama o vLLM si se generan pesos GGUF o se usa el checkpoint safetensors, aunque no se documenta explicitamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo de alineacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-UFB-SymPO-symmetric-ramp-clip30-noise0.2 | 3,2 B | No disponible | SymPO con symmetric ramp y ruido 20 % | Llama 3.2 Community License | Hugging Face (39 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | No disponible en la informacion | RLHF / instruccion de Meta | Llama 3.2 Community License | Hugging Face (oficial) |
| sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT | 3,2 B | No disponible | SFT sobre UltraFeedback | Llama 3.2 Community License | Hugging Face |
| Llama-3.2-3B-Instruct con DPO estandar | 3,2 B | No disponible | DPO sin robustez a ruido | Llama 3.2 Community License | No disponible como checkpoint concreto en la informacion |

Los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo se ha entrenado con un 20 % de etiquetas de preferencia invertidas de forma deliberada; su comportamiento en uso real puede diferir del de un modelo alineado con datos limpios.
- Riesgo de alucinacion inherente a los modelos de 3,2 B de la familia Llama 3.2, no cuantificado en la informacion disponible.
- Sesgos conocidos del modelo base Llama-3.2-3B-Instruct no documentados en la model card.
- Idiomas soportados no especificados; se asume el multilingue limitado del modelo base, sin confirmacion.
- La licencia Llama 3.2 Community License impone restricciones de uso comercial y obliga a cumplir la Acceptable Use Policy; es necesario revisar `LICENSE.txt` y `USE_POLICY.md`.
- Es un artefacto de investigacion con 39 descargas y 0 likes; no hay evidencia de validacion en produccion.
- No se documentan resultados de benchmarks ni evaluaciones de seguridad.
- La longitud de contexto no se especifica en la informacion proporcionada; debe consultarse la model card del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-SymPO-symmetric-ramp-clip30-noise0.2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Checkpoint SFT de partida: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT
- Articulo (TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Codigo SymPO: https://github.com/nissymori/SymPO
- Dataset: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
