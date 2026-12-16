# riri1101/Qwen3.5-2B-Base-MED

## Resumen

`riri1101/Qwen3.5-2B-Base-MED` es un modelo publicado en Hugging Face por el usuario `riri1101` el 16 de diciembre de 2026. Por su identificador y sus etiquetas (`qwen3_5`, `image-text-to-text`, `trl`, `sft`, `conversational`), se trata de un ajuste fino supervisado (SFT) de un modelo base de la familia Qwen 3.5, orientado a tareas de vision-lenguaje (entrada de imagen y texto, salida de texto) y con un enfoque declarado en el sufijo `MED`, que sugiere dominio medico, aunque el autor no lo documenta.

El repositorio ocupa 4,4 GB y los metadatos del Hub indican 2.213.241.664 parametros de pesos, lo que encaja con un modelo denso de aproximadamente 2,2 mil millones de parametros. El pipeline declarado es `image-text-to-text` y la libreria es `transformers`, con pesos en formato `safetensors` y compatibilidad con endpoints de inferencia.

La relevancia de esta ficha es limitada pero informativa: la model card es la plantilla autogenerada de Hugging Face sin ningun campo completado, no hay descargas ni likes, y no se publican datos de entrenamiento, licencia, idiomas ni evaluaciones. Cualquier uso en produccion exigiria verificar el modelo base subyacente y la licencia aplicable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `qwen3_5`; se infiere familia Qwen 3.5, sin detalle de capas ni atencion) |
| Parametros totales | 2.213.241.664 (2,2 B, segun metadatos de pesos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos `safetensors`; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Tamano del repositorio | 4,4 GB |
| Metodo de ajuste | SFT (etiquetas `trl`, `sft`) |
| Fecha de creacion | 2026-12-16 |
| Ultima actualizacion | 2026-12-16 |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura interna. Las etiquetas del Hub apuntan a la familia `qwen3_5` y al pipeline `image-text-to-text`, lo que implica un modelo multimodal con codificador de vision y un decodificador de lenguaje, pero no se especifican tipo de atencion, numero de capas, dimensiones ocultas, mecanismo de fusion visual ni resolucion de imagen soportada.

Respecto al entrenamiento, las unicas senales son las etiquetas `trl` y `sft`, que indican un ajuste fino supervisado realizado con la libreria TRL de Hugging Face sobre un modelo base de Qwen 3.5. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF o DPO, ni hiperparametros. El sufijo `MED` sugiere un corpus de dominio medico, pero es una inferencia no confirmada por el autor. Tampoco se describe ninguna innovacion tecnica (decodificacion especulativa, atencion lineal, modo de razonamiento, etiquetas think, etc.).

## Capacidades

- Generacion de texto a partir de entrada multimodal (imagen y texto), segun el pipeline `image-text-to-text` declarado.
- Conversacion multi-turno: la etiqueta `conversational` indica formato de chat, aunque no se detalla la plantilla de prompt.
- Ajuste supervisado con TRL/SFT, lo que sugiere capacidad de seguir instrucciones en el dominio de ajuste.
- Capacidades de codigo, matematicas, tool calling, function calling, agentes o razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, audio, vision detallada): solo se confirma el caracter multimodal imagen-texto por el pipeline; el resto no disponible.

## Casos de uso

- Clasificacion y triaje de imagenes medicas en prototipos de investigacion: el modelo acepta imagen y texto y puede generar una descripcion o etiqueta; su tamano de 2,2 B permite ejecutarlo en una unica GPU consumer para experimentacion academica.
- Asistente conversacional con soporte de imagenes en demos locales: la etiqueta `conversational` y el pipeline multimodal permiten montar un chatbot que reciba capturas o fotografias y responda en texto, siempre que se valide la plantilla de chat del modelo base.
- Extraccion de informacion estructurada a partir de documentos escaneados en un pipeline de I+D: se puede combinar con un orquestador que envie la imagen y un prompt de extraccion, aunque sin benchmarks publicados el rendimiento es incierto.
- Generacion de descripciones de imagenes para accesibilidad en entornos controlados: el modelo puede producir texto descriptivo; requiere evaluacion manual de calidad y sesgos antes de cualquier despliegue real.
- Fine-tuning adicional sobre datos propios: al ser un checkpoint SFT con pesos `safetensors` y libreria `transformers`, sirve como punto de partida para ajustes con TRL en tareas especificas de vision-lenguaje.
- Evaluacion comparativa de ajustes SFT en investigacion: util como referencia de un modelo de 2,2 B ajustado con SFT para medir el efecto del ajuste frente al modelo base Qwen 3.5, si se dispone de acceso a este ultimo.
- Prototipado de asistentes de dominio medico en entornos de laboratorio: el sufijo `MED` sugiere ese enfoque, pero sin model card ni evaluaciones no es apto para uso clinico ni para decisiones sobre pacientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`/`float16`: aproximadamente 4,4-5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 6 y 8 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2,5-3 GB de pesos; en 4 bits, alrededor de 1,5-2 GB, aunque no se distribuyen cuantizaciones oficiales y habria que generarlas con herramientas externas.
- GPU recomendadas para produccion: A100 40 GB, H100, L40S o A10G para servir con margen; tambien cabe en RTX 4090, RTX 4080, RTX 3090 y GPUs con 8 GB o mas en precision reducida.
- GPU consumer: si cabe en tarjetas de 8 GB (RTX 3060 Ti, RTX 4060 Ti, RTX 3070) en `fp16` con contexto corto; en 4-6 GB solo mediante cuantizacion no oficial.
- Opciones de despliegue: `transformers` con `pipeline("image-text-to-text")`; vLLM y TGI son opciones plausibles si el modelo base Qwen 3.5 tiene soporte, pero no se confirma en la informacion disponible; llama.cpp y Ollama requeririan conversion a GGUF no publicada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a parametros y disponibilidad. Los modelos alternativos de tamano similar en el ecosistema multimodal abierto son Qwen2-VL-2B, SmolVLM-2B y PaliGemma-3B; sus cifras se listan como referencia general y no como comparacion medida frente a este checkpoint.

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| riri1101/Qwen3.5-2B-Base-MED | 2,2 B | no disponible | imagen-texto | no disponible | Hugging Face, 0 descargas |
| Qwen2-VL-2B-Instruct | ~2,2 B | 32 k tokens (referencia) | imagen-texto | Apache 2.0 (referencia) | Hugging Face, ampliamente usado |
| SmolVLM-2B-Instruct | ~2,2 B | 8 k tokens (referencia) | imagen-texto | Apache 2.0 (referencia) | Hugging Face |
| PaliGemma-3B | ~3 B | 8 k tokens (referencia) | imagen-texto | Gemma Terms (referencia) | Hugging Face |

## Limitaciones y advertencias

- La model card es la plantilla autogenerada de Hugging Face sin ningun campo completado: no hay descripcion, datos de entrenamiento, evaluacion ni instrucciones de uso.
- La licencia no esta declarada, lo que impide determinar si el uso comercial es legalmente viable; ademas, la licencia del modelo base Qwen 3.5 condiciona la del ajuste.
- No se especifican los idiomas soportados; el comportamiento fuera del idioma de ajuste es desconocido.
- No hay benchmarks ni evaluaciones de seguridad, sesgo o alucinacion; el riesgo de alucinacion es indeterminado.
- El sufijo `MED` sugiere dominio medico sin documentacion; no debe usarse en contextos clinicos, diagnosticos ni decisiones sobre pacientes.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el mismo dia, lo que indica un checkpoint no validado por la comunidad.
- No se publican cuantizaciones GGUF ni formatos alternativos, lo que limita el despliegue en entornos sin GPU o con herramientas tipo llama.cpp.
- La longitud de contexto es desconocida, por lo que no se puede garantizar el manejo de conversaciones largas ni de imagenes de alta resolucion.
- No se detalla la plantilla de chat ni el formato de prompt, lo que puede provocar respuestas degradadas si se usa con plantillas incorrectas.

## Enlaces

- Hugging Face: https://huggingface.co/riri1101/Qwen3.5-2B-Base-MED
- Articulo citado en la model card (Machine Learning Impact calculator, Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto: https://mlco2.github.io/impact#compute
