# ShipBuilding/eleniGPT

## Resumen

eleniGPT es un modelo de lenguaje de tipo tinyLM con 354 millones de parámetros, publicado por el usuario ShipBuilding en Hugging Face. Se trata de un modelo de completado de texto (completion only) entrenado desde cero sobre el dataset *eleni*, un corpus de los debates del Parlamento griego entre 1862 y 1967 recopilado por Paris Aslanidis. El modelo está especializado exclusivamente en griego antiguo parlamentario (código de idioma `el`).

La implementación se basa en nanoGPT de Andrej Karpathy, lo que implica una arquitectura transformer decoder-only de escala reducida, orientada a la experimentación y al entrenamiento reproducible más que a la competición con modelos de frontera. Su relevancia radica en el nicho: es un modelo de dominio muy específico para el estudio filológico e histórico del discurso político griego del siglo XIX y XX, con licencia Apache 2.0 y pesos de 4,3 GB en el repositorio.

No se dispone de información sobre el pipeline de la tarea, el número de tokens de entrenamiento ni resultados de benchmarks en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (basado en nanoGPT de Karpathy) |
| Parámetros totales | 354M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | Griego (`el`) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repo ocupa 4,3 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer decoder-only de nanoGPT, un proyecto de referencia de Karpathy para entrenar modelos de lenguaje pequeños de forma reproducible. Con 354M de parámetros, se sitúa en la categoría de tinyLM, adecuada para entrenamiento desde cero en recursos limitados y para tareas de completado de texto en dominios acotados.

El entrenamiento se realizó sobre el dataset *eleni* de Paris Aslanidis, que recoge los debates del Parlamento griego desde 1862 hasta 1967. No se ha proporcionado información sobre el número de tokens, la composición exacta del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. El modelo es de tipo "completion only", es decir, no está ajustado para seguir instrucciones ni para mantener conversaciones multi-turno.

## Capacidades

- Generación de texto por completado (completion only), a partir de una frase inicial.
- Especialización en griego parlamentario histórico (1862-1967), con vocabulario y estilo propios del discurso político de la época.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso.
- Capacidad multilingüe limitada al griego (`el`); no se documentan otros idiomas.
- No se documentan capacidades especiales como modo de razonamiento, visión o audio.

## Casos de uso

- Investigación filológica e histórica: generar continuaciones de discursos parlamentarios griegos de los siglos XIX y XX para estudiar estilos retóricos, fórmulas de apertura y evolución del lenguaje político a partir de una frase semilla como "ὁ ὑπουργὸς".
- Análisis de corpus parlamentario: usar el modelo para completar fragmentos incompletos de actas y comparar las continuaciones generadas con los textos originales del corpus *eleni*.
- Docencia de griego histórico: crear ejercicios de completado de texto con vocabulario y sintaxis propios del griego parlamentario de la época.
- Experimentación educativa con nanoGPT: servir como ejemplo reproducible de entrenamiento de un tinyLM desde cero sobre un corpus monolingüe, con código y detalles de entrenamiento publicados por el autor.
- Generación de datos sintéticos de dominio: producir textos de estilo parlamentario griego para aumentar corpus de investigación en humanidades digitales.
- Demostraciones de inferencia local: al ser un modelo de 354M parámetros, puede ejecutarse en CPU o en GPU de consumo para prototipos de generación de texto en griego sin infraestructura de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 354M de parámetros, la inferencia en precisión completa requeriría aproximadamente 1,4 GB de VRAM (4 bytes por parámetro), y menos con cuantización, aunque no se documentan tipos de cuantización soportados.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del modelo, cualquier GPU de consumo moderna sería suficiente.
- Cabe en GPU de consumo: sí, por el tamaño de 354M de parámetros, aunque no se especifican modelos concretos.
- Opciones de despliegue: el autor documenta inferencia mediante un script `eleni.py` con dependencias `transformers`, `datasets`, `sentencepiece` y `torch`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| eleniGPT | 354M | no disponible | Apache 2.0 | Hugging Face (ShipBuilding/eleniGPT) |
| nanoGPT (referencia) | configurable | no disponible | MIT (repositorio) | GitHub (karpathy/nanoGPT) |
| GPT-2 small | 124M | 1024 tokens | MIT | Hugging Face |

La comparativa se limita a modelos de referencia de la misma categoría (tinyLM basados en transformer decoder-only). No se dispone de datos de rendimiento comparativo para eleniGPT frente a estas alternativas.

## Limitaciones y advertencias

- Modelo "completion only": no está ajustado para seguir instrucciones ni para conversación multi-turno; su uso esperado es el completado de texto a partir de una frase inicial.
- Dominio muy restringido: entrenado exclusivamente sobre debates parlamentarios griegos de 1862 a 1967, por lo que su conocimiento fuera de ese dominio y época es limitado.
- Idioma único: solo griego (`el`); no se documenta soporte para otros idiomas.
- Riesgo de alucinación: al ser un modelo pequeño de 354M de parámetros y sin ajuste por instrucciones, las continuaciones pueden ser incoherentes o factualmente incorrectas.
- Sesgos conocidos: no se documentan sesgos específicos, pero el corpus de origen (discurso parlamentario histórico) puede reflejar sesgos políticos y sociales de la época.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y aviso de licencia; no se documentan restricciones adicionales.
- Caveats para producción: no se documentan benchmarks, longitud de contexto ni cuantizaciones soportadas, lo que dificulta evaluar su idoneidad en entornos productivos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ShipBuilding/eleniGPT
- Blog del autor (detalles de entrenamiento, en griego): https://alexandros-koutsioumpas.github.io/jekyll/update/2026/12/19/eleniGPT.html
- Repositorio nanoGPT de Karpathy: https://github.com/karpathy/nanogpt
- Dataset *eleni* de Paris Aslanidis: https://huggingface.co/datasets/parisaslanidis/eleni
