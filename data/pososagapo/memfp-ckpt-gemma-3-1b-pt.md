# PososAgapo/memfp-ckpt-gemma-3-1b-pt

## Resumen

`memfp-ckpt-gemma-3-1b-pt` es una coleccion de checkpoints de investigacion publicados por el usuario PososAgapo en Hugging Face. No se trata de un modelo entrenado para uso general, sino de instantaneas intermedias (pesos unicamente) resultantes de ejecuciones cortas de preentrenamiento continuado sobre el modelo base `google/gemma-3-1b-pt` de Google. Cada ejecucion comprende unos pocos cientos de pasos y se almacena en una subcarpeta independiente dentro del repositorio.

El interes del artefacto es experimental: sirve para estudiar la evolucion de las perdidas y del comportamiento de un modelo de 1B parametros durante un ajuste ligero, no para desplegarlo en produccion. El autor advierte explicitamente de que no esta pensado como modelo utilizable. La relevancia actual es limitada y circunscrita al ambito de la investigacion reproducible sobre preentrenamiento continuado de modelos pequenos.

El modelo hereda la arquitectura y el tokenizador de Gemma 3 1B, pero no se documentan detalles del dataset, la configuracion de entrenamiento ni los hiperparametros empleados en las ejecuciones. La licencia es la Gemma Terms of Use, lo que impone restricciones de uso derivadas del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/gemma-3-1b-pt) |
| Parametros totales | aproximadamente 1 000 millones (segun el modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin variantes GGUF declaradas) |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (licencia "gemma") |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,8 GB |
| Modelo base | google/gemma-3-1b-pt |
| Tipo de artefacto | research-checkpoint (preentrenamiento continuado, pocos cientos de pasos) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Gemma 3 1B, un transformer decoder-only de aproximadamente mil millones de parametros. No se aporta informacion adicional sobre la configuracion de capas, atencion o tokenizador mas alla de la que corresponde al modelo original de Google.

El entrenamiento consiste en ejecuciones cortas de preentrenamiento continuado (continued pretraining) de unos pocos cientos de pasos cada una, con pesos guardados por ejecucion y por paso en subcarpetas separadas. No se especifican el numero de tokens procesados, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones tecnicas adicionales. La carga se realiza con `AutoModelForCausalLM.from_pretrained` indicando la subcarpeta correspondiente.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Gemma 3 1B.
- Razonamiento basico y respuesta a instrucciones en la medida en que lo permita un checkpoint intermedio de preentrenamiento continuado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan modos especiales (thinking, vision, audio) en la model card.

## Casos de uso

- Investigacion sobre preentrenamiento continuado: comparar la evolucion de la perdida y de las representaciones internas entre los distintos checkpoints y pasos guardados en el repositorio.
- Analisis de estabilidad del entrenamiento: inspeccionar como cambian los pesos y las salidas tras unos cientos de pasos sobre el modelo base.
- Reproducibilidad experimental: servir como referencia para replicar ejecuciones cortas de ajuste sobre Gemma 3 1B con fines academicos.
- Estudio de catastrophic forgetting: evaluar la degradacion de capacidades del modelo base tras el preentrenamiento continuado.
- Docencia y formacion: ilustrar en un entorno controlado como se guardan y cargan checkpoints intermedios de un transformer pequeno.
- Pruebas de infraestructura de carga: validar pipelines de `from_pretrained` con subcarpetas y pesos safetensors en entornos de investigacion.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni ninguna aplicacion final, dado que el autor lo declara no utilizable como modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): en torno a 4 GB solo para pesos, mas memoria para activaciones y cache KV.
- VRAM estimada en bf16/fp16: aproximadamente 2 GB para pesos, con margen adicional para contexto.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16; A100, H100 o RTX 4090 son sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores con 8 GB o mas.
- Opciones de despliegue: carga mediante `transformers` con `AutoModelForCausalLM.from_pretrained` y subcarpeta; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| PososAgapo/memfp-ckpt-gemma-3-1b-pt | ~1B | no disponible | Gemma Terms of Use | Hugging Face | Checkpoints de investigacion, no aptos para uso final |
| google/gemma-3-1b-pt | ~1B | no disponible | Gemma Terms of Use | Hugging Face | Modelo base original de Google |
| Llama 3.2 1B | ~1,2B | 128k (segun model card oficial) | Llama 3.2 Community License | Hugging Face | Alternativa de tamano similar para investigacion |
| Qwen2.5 1.5B | ~1,5B | 32k (segun model card oficial) | Apache 2.0 | Hugging Face | Alternativa de tamano similar con licencia permisiva |

La comparativa se limita a parametros y licencia; no hay datos de rendimiento de este checkpoint que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- El autor declara explicitamente que estos pesos no estan pensados como modelos utilizables ("Not meant as usable models").
- Al ser checkpoints intermedios de preentrenamiento continuado, la calidad de generacion puede ser inferior a la del modelo base.
- No se documentan sesgos conocidos; al derivar de Gemma 3, pueden heredarse sesgos del modelo original.
- Riesgo de alucinacion elevado por la falta de ajuste supervisado y de alineamiento.
- No se especifican idiomas soportados ni limitaciones de contexto.
- Uso comercial restringido por la Gemma Terms of Use y la Gemma Prohibited Use Policy (seccion 3.2).
- Cualquier redistribucion debe incluir el aviso de licencia y cumplir las restricciones de uso de Gemma.
- No apto para produccion: sin benchmarks, sin evaluacion de seguridad y sin garantias de comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/PososAgapo/memfp-ckpt-gemma-3-1b-pt
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Gemma Terms of Use: https://gemma.ai/resources/terms
- Gemma Prohibited Use Policy: https://gemma.ai/resources/prohibited-use/
