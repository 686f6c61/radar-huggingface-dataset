# patrol114/Yeti2

## Resumen

Yeti2 es un adaptador LoRA (PEFT) publicado por el usuario patrol114 sobre el modelo base DavidAU/Qwen3.8-40B-Ultimate-Heretic-Uncensored, una variante de la familia Qwen con aproximadamente 39.070 millones de parámetros. El adaptador se distribuye con pesos en safetensors y también en formato GGUF, e incorpora las etiquetas peft, lora, sft, distillation, uncensored, polish y agentic, lo que sugiere un ajuste fino supervisado orientado a conversación sin censura, destilación y uso en flujos agénticos, con atención especial al idioma polaco y al inglés.

El modelo resuelve el problema de adaptar un modelo base grande y sin restricciones de contenido a tareas conversacionales y agénticas mediante un adaptador de bajo rango, lo que reduce el coste de almacenamiento y permite reutilizar el modelo base. Es relevante ahora porque combina un tamaño de 39B con licencia Apache 2.0, lo que facilita su uso comercial, aunque el acceso está restringido en Hugging Face y requiere aceptar condiciones.

La información disponible es limitada: no se detallan la longitud de contexto, los idiomas soportados ni los resultados de benchmarks. La ficha se completa con los datos verificables del repositorio y se indica explícitamente cuando un dato no está disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen), adaptador LoRA sobre modelo base |
| Parametros totales | 39.072.596.736 (39,07B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (incluido en el repo); niveles concretos no disponibles |
| Idiomas soportados | no disponible (etiquetas pl y en sugieren polaco e inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) y GGUF |

## Arquitectura y entrenamiento

El modelo se basa en un transformer de la familia Qwen con 39,07B parámetros, sobre el que se aplica un adaptador LoRA (PEFT) entrenado mediante SFT (supervised fine-tuning). Las etiquetas del repositorio indican también destilación (distillation) y un enfoque uncensored, además de un sesgo hacia capacidades agénticas y hacia el polaco. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

No se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal. El repositorio incluye pesos GGUF, lo que facilita la inferencia en CPU y GPU de consumo, pero no se detallan los niveles de cuantización disponibles ni el proceso de conversión.

## Capacidades

- Generación de texto conversacional multi-turno, con orientación a respuestas sin censura según las etiquetas del repositorio.
- Razonamiento y matemáticas: no se documentan capacidades específicas ni benchmarks.
- Generación de código: no se documenta explícitamente, aunque el modelo base Qwen suele incluir capacidades de código.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: la etiqueta agentic sugiere orientación a flujos agénticos, sin detalles concretos.
- Capacidades multilingües: las etiquetas pl y en indican soporte para polaco e inglés; no se confirma el resto de idiomas.
- Capacidades especiales: no se documentan modos de pensamiento, visión ni audio.

## Casos de uso

- Asistente conversacional en polaco e inglés: el adaptador está etiquetado para ambos idiomas y puede gestionar diálogos multi-turno, aunque la longitud de contexto no está documentada.
- Generación de contenido sin restricciones de censura: útil para investigación sobre modelos sin filtros, con las advertencias de seguridad correspondientes.
- Prototipado de agentes: la etiqueta agentic permite experimentar con flujos de razonamiento multi-paso, siempre que se valide el comportamiento real del modelo.
- Ajuste fino adicional: al ser un adaptador LoRA, se puede combinar con el modelo base para tareas específicas sin reentrenar los 39B parámetros.
- Despliegue en entornos con recursos limitados: la disponibilidad de GGUF permite ejecutar versiones cuantizadas en hardware de consumo.
- Investigación sobre destilación: la etiqueta distillation sugiere que el adaptador se entrenó con técnicas de destilación, útil para estudiar su efecto en modelos grandes.
- Evaluación comparativa de adaptadores: sirve como caso de estudio de LoRA sobre modelos base uncensored de la familia Qwen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; para un modelo de 39B en FP16 se necesitan aproximadamente 78 GB, y en cuantizaciones de 4 bits alrededor de 20-24 GB, aunque no se confirman los niveles GGUF incluidos.
- GPU recomendadas: A100 80GB o H100 para FP16; RTX 4090 (24 GB) podría ejecutar cuantizaciones de 4 bits, sujeto a verificación.
- Cabe en GPU de consumo: probablemente en RTX 4090 o similares con cuantización agresiva, no confirmado.
- Opciones de despliegue: llama.cpp u Ollama para GGUF; vLLM o TGI para safetensors, aunque la naturaleza LoRA requiere cargar el adaptador junto al modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Yeti2 (patrol114) | 39,07B | no disponible | Apache 2.0 | Gated en Hugging Face |
| Modelo base DavidAU/Qwen3.8-40B-Ultimate-Heretic-Uncensored | ~40B | no disponible | no disponible | no disponible |
| Qwen2.5-32B | 32B | 128K (según documentación pública de Qwen) | Apache 2.0 | Pública |

No se dispone de datos de rendimiento comparativos para Yeti2. La comparativa con Qwen2.5-32B se ofrece como referencia de categoría, no como equivalencia verificada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face.
- Sesgos conocidos: no documentados; el carácter uncensored del modelo base implica riesgo de contenido inapropiado.
- Riesgo de alucinación: no evaluado; al ser un adaptador SFT sin benchmarks publicados, no hay garantías de fiabilidad.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada y los idiomas confirmados se limitan a polaco e inglés según las etiquetas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base, que no está disponible en la información proporcionada.
- Caveat para producción: la ausencia de benchmarks y de documentación técnica detallada desaconseja su uso en producción sin una evaluación previa.

## Enlaces

- Hugging Face: https://huggingface.co/patrol114/Yeti2
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-40B-Ultimate-Heretic-Uncensored
