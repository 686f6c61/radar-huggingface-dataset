# stegsoph/llama-3.2-1b-langgame-uni-lora

## Resumen

llama-3.2-1b-langgame-uni-lora es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base meta-llama/Llama-3.2-1B de Meta. Lo desarrolla el usuario stegsoph y se distribuye a traves de Hugging Face con la libreria PEFT. No es un modelo completo, sino un conjunto de pesos de adaptacion que deben cargarse junto al modelo base para funcionar; el repositorio pesa 0.0 GB porque solo contiene los tensores del adaptador.

El adaptador se ha entrenado sobre la tarea LangGame empleando una tokenizacion de tipo "uni" durante 1.500 pasos de optimizacion con semilla 0. Forma parte del trabajo experimental descrito en el paper "Stochasticity in Tokenization Improves Robustness" (arXiv:2604.16037), que investiga como la variabilidad en la tokenizacion afecta a la robustez de los modelos de lenguaje.

Su relevancia es fundamentalmente de investigacion: sirve como artefacto reproducible para estudiar los efectos de la tokenizacion estocastica sobre un modelo pequeno de 1B parametros. No esta pensado como modelo de produccion ni como asistente general, y su model card no documenta capacidades, benchmarks ni idiomas soportados. El contexto heredado del modelo base es de 128.000 tokens, aunque el adaptador no modifica esa ventana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (Llama 3.2 1B) |
| Parametros totales | no disponible (adaptador LoRA; el base tiene 1.240 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (adaptador PEFT) |
| Modelo base | meta-llama/Llama-3.2-1B (revision 4e20de362430cd3b72f300e6b0f18e50e7166e08) |
| Pasos de entrenamiento | 1.500 pasos de optimizacion, semilla 0 |
| Libreria | PEFT |

## Arquitectura y entrenamiento

El adaptador se aplica sobre meta-llama/Llama-3.2-1B, un transformer decoder denso de 1.240 millones de parametros con atencion causal estandar y un vocabulario de 128.256 tokens. La tecnica LoRA congela los pesos del modelo base e inserta matrices de bajo rango en determinadas capas, de modo que solo se entrenan esos parametros adicionales; el resultado es un fichero de adaptador de tamano reducido que se combina con el base en tiempo de inferencia.

El entrenamiento se realizo sobre la tarea LangGame con tokenizacion "uni" durante 1.500 pasos de optimizacion y semilla 0, segun el protocolo del paper "Stochasticity in Tokenization Improves Robustness". La model card no detalla la composicion del dataset, el numero de tokens vistos, la tasa de aprendizaje, el rango LoRA ni si hubo fases de RLHF o DPO. La innovacion tecnica asociada no reside en el adaptador en si, sino en el marco experimental del paper, centrado en introducir estocasticidad en la tokenizacion para mejorar la robustez del modelo.

## Capacidades

- Generacion de texto condicionada al modelo base Llama 3.2 1B.
- Entrenamiento especifico sobre la tarea LangGame, cuyo comportamiento concreto no se describe en la model card.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues especificas del adaptador.
- No se documenta modo de razonamiento (thinking mode), vision ni audio.
- Capacidad de contexto largo (128.000 tokens) heredada del base, no verificada en el adaptador.

## Casos de uso

- Reproduccion de experimentos de tokenizacion: cargar el adaptador sobre Llama 3.2 1B con la revision exacta del base para replicar los resultados del paper sobre tokenizacion estocastica.
- Investigacion sobre robustez: comparar el comportamiento del adaptador frente al modelo base sin adaptar en tareas de LangGame y medir el efecto de la tokenizacion "uni".
- Estudio de LoRA en modelos pequenos: usar el adaptador como ejemplo de ajuste fino de bajo rango sobre un modelo de 1B para analizar el impacto en la perplexidad y en la estabilidad del entrenamiento.
- Base para ablaciones: partir de estos pesos y reentrenar con distintas semillas o esquemas de tokenizacion para aislar la contribucion de cada variable.
- Docencia y formacion: ilustrar en un entorno controlado como se combina un adaptador PEFT con su modelo base y como se gestiona la revision concreta del base.
- Evaluacion de pipelines PEFT: probar la carga del adaptador con la libreria PEFT y verificar la compatibilidad con la revision 4e20de362430cd3b72f300e6b0f18e50e7166e08 del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa practicamente nada; el modelo base Llama 3.2 1B requiere aproximadamente 2,5 GB en FP16 y en torno a 0,8-1 GB en cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente para el base en cuantizacion; una RTX 3060, RTX 4060 o superior permite FP16 sin problemas.
- Cabe en GPU consumer: si, en la mayoria de tarjetas modernas con al menos 4 GB de VRAM.
- Opciones de despliegue: PEFT con Transformers para cargar el adaptador; llama.cpp u Ollama si se fusiona el adaptador con el base y se convierte a GGUF; vLLM y TGI son viables una vez fusionado el adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llama-3.2-1b-langgame-uni-lora | Adaptador sobre 1,24B | 128.000 | LoRA de investigacion | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-1B | 1,24B | 128.000 | Modelo base denso | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B | 3,21B | 128.000 | Modelo base denso | llama3.2 | Hugging Face |
| Adaptadores LoRA similares sobre Llama 3.2 1B | Variable | 128.000 | LoRA | segun autor | Hugging Face |

No se dispone de datos de rendimiento comparativo del adaptador frente a estas alternativas.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: sin el modelo base en la revision exacta no funciona.
- Entrenado especificamente para LangGame; su comportamiento fuera de esa tarea es incierto y no esta documentado.
- La model card no documenta sesgos, riesgos de alucinacion ni evaluaciones de seguridad.
- No se especifican idiomas soportados; se heredan los del base, sin verificacion.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribucion; debe revisarse antes de cualquier despliegue.
- Sin descargas ni likes en el momento de la consulta, lo que sugiere ausencia de validacion comunitaria.
- No apto para produccion sin una evaluacion propia previa: es un artefacto de investigacion.
- El contexto de 128.000 tokens es una caracteristica del base; no hay evidencia de que el adaptador preserve el rendimiento en ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/stegsoph/llama-3.2-1b-langgame-uni-lora
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Paper: https://arxiv.org/abs/2604.16037
