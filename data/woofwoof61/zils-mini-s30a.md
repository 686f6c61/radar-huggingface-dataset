# woofwoof61/zils-mini-s30a

## Resumen

Zils mini s30a es un modelo base de 4.659.865.088 parámetros publicado por el usuario woofwoof61 en Hugging Face bajo licencia Apache 2.0. Se trata de un fine-tune de decido-ai/decido-vision-1-fast, que a su vez deriva de Qwen/Qwen3.5-4B, por lo que hereda la arquitectura y los pesos de lenguaje y visión del modelo original sin modificaciones. El autor lo describe como un "body" (cuerpo) para el pool d3-mini de la subnet 127 de Zils, un contexto de competición o evaluación distribuida.

La particularidad del modelo es que no incluye la capa de lectura (readout) del modelo original: según la model card, el pool ejecuta cada body con su propia capa de respuesta fijada. Por tanto, este repositorio contiene únicamente los pesos de lenguaje y visión, no un modelo autónomo listo para generar texto de forma directa. El tamaño del repositorio es de 9,3 GB en formato safetensors.

La relevancia de esta ficha es limitada: el modelo tiene cero descargas y cero likes, no se ha publicado información sobre benchmarks, idiomas soportados ni pipeline, y su uso previsto está restringido al ecosistema del pool d3-mini de Zils. Cualquier evaluación práctica debe realizarse sobre el modelo base decido-ai/decido-vision-1-fast o sobre Qwen/Qwen3.5-4B, de los que hereda sus capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (heredada de Qwen/Qwen3.5-4B vía decido-ai/decido-vision-1-fast) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de información específica sobre la arquitectura interna en la model card proporcionada. El modelo es un fine-tune de decido-ai/decido-vision-1-fast (revisión c43eead3428bb0a83bbe5e0047a39270c86b58ac), que a su vez es un fine-tune de Qwen/Qwen3.5-4B. Dado que la model card indica que los pesos de lenguaje y visión son "unchanged" (sin cambios) respecto al modelo base, se puede inferir que la arquitectura corresponde a la de Qwen3.5-4B, pero no se detalla en la información disponible.

No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se describen innovaciones técnicas como decodificación especulativa o atención lineal. La única innovación organizativa es la separación entre el body (pesos de lenguaje y visión) y el readout (capa de respuesta), que en este repositorio no se incluye porque el pool d3-mini de Zils ejecuta cada body con su propia capa de respuesta fijada.

## Capacidades

- Generación de texto: heredada de Qwen3.5-4B, aunque no verificable directamente en este repositorio al faltar la capa de readout.
- Capacidades de visión: heredadas de decido-vision-1-fast, que a su vez deriva de un modelo con soporte visual.
- Razonamiento y matemáticas: no disponible en la información proporcionada.
- Generación de código: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Evaluación en el pool d3-mini de Zils: el uso previsto explícito es servir como body en la subnet 127, donde el pool aplica su propia capa de respuesta. Es el único caso documentado por el autor.
- Investigación sobre separación body/readout: permite estudiar cómo distintos readouts afectan al rendimiento sobre unos pesos de lenguaje y visión fijos, útil para experimentos de composición modular.
- Reutilización de pesos de Qwen3.5-4B: al ser pesos sin cambios, puede emplearse como punto de partida para fine-tunes propios que necesiten una base de 4,6 mil millones de parámetros con licencia Apache 2.0.
- Fine-tune con visión: al heredar los pesos visuales de decido-vision-1-fast, sirve como base para tareas multimodales personalizadas, siempre que se añada una capa de salida adecuada.
- Benchmarking de capas de respuesta: investigadores pueden comparar el rendimiento de distintas answer layers sobre el mismo body, aislando el efecto del readout.
- Docencia y experimentación con modelos de decisión: el etiquetado "decision-model" sugiere su uso en entornos educativos para estudiar arquitecturas de decisión, aunque no se detalla el mecanismo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 4,66 mil millones de parámetros en fp16 requiere aproximadamente 9,3 GB solo para los pesos, a los que hay que sumar la capa de readout y el espacio de activaciones.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs de 24 GB como la RTX 4090 en fp16, y en GPUs de 16 GB con cuantización a 8 bits, pero son estimaciones no confirmadas por el autor.
- ¿Cabe en GPU de consumo? Probablemente sí en RTX 4090 (24 GB) y RTX 4080 (16 GB) con cuantización, pero no hay confirmación oficial.
- Opciones de despliegue: no disponible. Al faltar la capa de readout, no es desplegable directamente con vLLM, llama.cpp, Ollama o TGI sin añadir dicha capa.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zils mini s30a | 4,66 B | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| decido-ai/decido-vision-1-fast | No disponible | No disponible | Apache 2.0 | Hugging Face (modelo base) |
| Qwen/Qwen3.5-4B | ~4 B | No disponible | No disponible en la información | Hugging Face (modelo raíz) |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas. La comparación se limita a la relación de derivación: Zils mini s30a es un fine-tune sin cambios de pesos respecto a decido-vision-1-fast, que a su vez deriva de Qwen3.5-4B.

## Limitaciones y advertencias

- El repositorio no incluye la capa de readout, por lo que no es un modelo autónomo listo para inferencia directa; requiere una capa de respuesta externa.
- No se han publicado resultados de benchmarks, lo que impide evaluar su calidad de forma objetiva.
- Cero descargas y cero likes: no hay evidencia de uso en producción ni validación por parte de la comunidad.
- No se especifican los idiomas soportados, lo que limita su adopción en entornos multilingües sin evaluación previa.
- No se detalla la longitud de contexto, un dato crítico para aplicaciones de conversación o documentos largos.
- Riesgo de sesgos y alucinaciones: heredado de Qwen3.5-4B y de los datos de entrenamiento originales, no documentado en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero el autor remite a LICENSE y NOTICE para los créditos de los pesos originales; conviene revisar ambos archivos antes de un despliegue comercial.
- El modelo está etiquetado como "decision-model" y "d3-mini", términos específicos del ecosistema Zils que no se explican en la model card; su comportamiento en tareas de decisión no está documentado.
- La fecha de creación (2026-11-30) es posterior a la fecha actual en muchos entornos, lo que puede indicar un artefacto de generación o un error en los metadatos; conviene verificar la integridad del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/woofwoof61/zils-mini-s30a
- Modelo base decido-ai/decido-vision-1-fast: https://huggingface.co/decido-ai/decido-vision-1-fast
- Modelo raíz Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
