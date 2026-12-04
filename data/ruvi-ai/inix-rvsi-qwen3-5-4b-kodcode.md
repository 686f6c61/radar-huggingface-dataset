# RuVI-AI/inix-rvsi-qwen3.5-4b-kodcode

## Resumen

inix-rvsi-qwen3.5-4b-kodcode es un adaptador LoRA publicado por RuVI-AI sobre el modelo base unsloth/Qwen3.5-4B. No se trata de un modelo completo, sino de un conjunto de pesos PEFT (0,1 GB en el repositorio) que debe cargarse junto al checkpoint base para funcionar. El ajuste se ha realizado con GRPO (Group Relative Policy Optimization), una variante de aprendizaje por refuerzo, lo que sugiere un entrenamiento orientado a tareas de razonamiento o generación de codigo mas que a un simple ajuste supervisado.

El modelo hereda del base una arquitectura transformer de aproximadamente 4.000 millones de parametros, aunque la model card no documenta ni el contexto, ni los idiomas, ni la licencia, ni los datos de entrenamiento. Toda la informacion tecnica especifica del adaptador esta marcada como pendiente en la model card original.

Su relevancia actual es limitada pero ilustrativa: muestra el patron habitual de adaptadores comunitarios de bajo coste entrenados con RL sobre modelos pequenos, utiles para experimentacion local en GPU de consumo. Cualquier evaluacion en produccion exige verificar primero el modelo base y la licencia del adaptador, que no se declara.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (heredada del base Qwen3.5-4B); adaptador LoRA/PEFT |
| Parametros totales | ~4.000 millones en el modelo base; adaptador de 0,1 GB (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para el adaptador; el base admite las cuantizaciones habituales de la familia Qwen (no confirmado en la informacion) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT); requiere cargar el base por separado |

## Arquitectura y entrenamiento

El adaptador se monta sobre unsloth/Qwen3.5-4B, un transformer decoder-only de unos 4.000 millones de parametros. El ajuste se ha realizado con GRPO, un algoritmo de aprendizaje por refuerzo sin modelo critico que estima ventajas relativas dentro de un grupo de respuestas generadas para el mismo prompt. La libreria declarada es PEFT 0.22.0, con tags de TRL y Unsloth, lo que apunta a un pipeline de entrenamiento sobre GPU unica con optimizaciones de memoria de Unsloth.

No se documentan el numero de tokens de entrenamiento, la composicion del dataset, la existencia de una fase SFT previa ni hiperparametros como tasa de aprendizaje, rango del LoRA o numero de pasos. Tampoco se especifica la funcion de recompensa usada en GRPO, dato critico para entender que comportamiento se ha reforzado. La model card es una plantilla sin rellenar.

## Capacidades

- Generacion de texto conversacional, segun el pipeline declarado (text-generation, conversational).
- Razonamiento y generacion de codigo como objetivo probable del ajuste GRPO, a juzgar por el sufijo "kodcode" del nombre; no confirmado en la documentacion.
- Soporte de tool calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Modo thinking, vision o audio: no disponible en la informacion.

## Casos de uso

- Experimentacion con RLHF/GRPO en local: el adaptador sirve para reproducir el flujo de carga de un LoRA entrenado con GRPO sobre un base de 4B en una GPU de consumo, util para investigadores que estudian el efecto del refuerzo en modelos pequenos.
- Generacion de codigo asistida en entornos de desarrollo: si el ajuste "kodcode" cumple lo que sugiere el nombre, podria emplearse como autocompletado o generacion de funciones en editores, siempre validando la salida con tests.
- Fine-tuning incremental: al ser un adaptador PEFT, se puede fusionar con el base o combinar con otros adaptadores para prototipar variantes de comportamiento sin reentrenar el modelo completo.
- Evaluacion comparativa de tecnicas de RL: util como punto de referencia en estudios que comparen GRPO frente a DPO o SFT sobre la misma familia base.
- Prototipado de asistentes conversacionales de bajo coste: el tamano de 4B permite desplegar en una sola GPU consumer para demos internas.
- Investigacion sobre alineacion y recompensas: el adaptador permite inspeccionar como un reward especifico moldea las respuestas de un modelo pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base de 4B en bf16 requiere aproximadamente 8-9 GB; en cuantizacion de 4 bits, unos 3-4 GB. El adaptador anade un consumo marginal (0,1 GB).
- GPU recomendadas: RTX 4090, RTX 3090, A10G o A100 para el base en precision completa; RTX 3060 de 12 GB o superior para cuantizaciones de 4 bits.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en cuantizacion, y con 12-16 GB en bf16.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; llama.cpp u Ollama tras fusionar el adaptador con el base y convertir a GGUF; vLLM requiere fusion previa de los pesos.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| inix-rvsi-qwen3.5-4b-kodcode | ~4B (base) + adaptador | no disponible | no disponible | safetensors (PEFT) | Adaptador GRPO comunitario, sin documentacion |
| Qwen3.5-4B (base) | ~4B | no disponible en esta ficha | segun el modelo base | safetensors, GGUF | Modelo completo, documentado por su autor |
| Adaptadores LoRA comunitarios sobre Qwen | ~4B | depende del base | variable | safetensors (PEFT) | Requieren el base; calidad heterogenea |

La comparacion con alternativas cerradas como GPT-4o-mini o Claude Haiku no procede por diferencia de escala y por la ausencia de benchmarks publicados para este adaptador.

## Limitaciones y advertencias

- La model card esta practicamente vacia: no hay datos de entrenamiento, evaluacion, sesgos ni uso previsto.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor y al modelo base.
- Riesgo de alucinacion inherente a un modelo de 4B ajustado con RL sin evaluacion publicada.
- El adaptador no funciona de forma autonoma: exige cargar unsloth/Qwen3.5-4B y respetar su licencia.
- Sin informacion sobre idiomas: el rendimiento en castellano no esta verificado.
- Sin datos de contexto maximo: no se puede planificar su uso en tareas de contexto largo.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.
- El entrenamiento con GRPO puede haber reforzado sesgos del reward utilizado; no se documenta cual es.

## Enlaces

- Hugging Face: https://huggingface.co/RuVI-AI/inix-rvsi-qwen3.5-4b-kodcode
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Paper de referencia sobre impacto computacional citado en la model card: https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact#compute
