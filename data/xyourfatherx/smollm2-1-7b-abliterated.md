# XyourfatherX/smollm2-1.7b-abliterated

## Resumen

`XyourfatherX/smollm2-1.7b-abliterated` es un derivado del modelo SmolLM2 de 1.700 millones de parámetros en su variante "abliterated", publicada por el usuario XyourfatherX en Hugging Face. La model card es la plantilla autogenerada por el Hub y no contiene información sustantiva: ni autoría real, ni datos de entrenamiento, ni licencia, ni idiomas. El nombre indica que parte de SmolLM2-1.7B (familia desarrollada por Hugging Face) y que se le ha aplicado una técnica de "abliteration", que consiste en eliminar o suprimir direcciones de activación asociadas a rechazos de seguridad para reducir las negativas del modelo.

El repositorio ocupa 3,4 GB en formato safetensors, con 1.711.376.384 parámetros totales según los metadatos del Hub, y está etiquetado como `llama`, `text-generation` y `conversational`. No hay descargas ni "likes" registrados en el momento de la consulta, y el modelo se creó y actualizó el 20 de diciembre de 2026. Dada la ausencia total de documentación, cualquier uso en producción debería ir precedido de una evaluación propia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en la model card; etiqueta del Hub: `llama` (transformer decoder-only) |
| Parámetros totales | 1.711.376.384 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura ni el entrenamiento. Por la etiqueta `llama` del Hub y por el nombre del repositorio, se trata presumiblemente de un transformer decoder-only derivado de SmolLM2-1.7B de Hugging Face, con 1.711.376.384 parámetros totales. No hay información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF, DPO o ajuste por instrucciones.

El sufijo "abliterated" indica que se ha aplicado una técnica de abliteration, que identifica direcciones en el espacio de activaciones responsables de los comportamientos de rechazo y las proyecta fuera de los pesos. El resultado es un modelo que responde con más frecuencia a peticiones que el modelo base rechazaría. No se documenta el método exacto, los datos usados para calcular la dirección de rechazo, ni el impacto sobre capacidades generales.

## Capacidades

- Generación de texto y conversación multi-turno (etiqueta `conversational`), presumiblemente heredadas de SmolLM2-1.7B.
- Reducción de rechazos ante peticiones sensibles gracias a la abliteration, aunque no hay evaluación que lo cuantifique.
- Capacidades de razonamiento, código y matemáticas: no documentadas para este derivado; las del modelo base SmolLM2-1.7B no se reflejan en la ficha.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas.
- Capacidades especiales (modo thinking, visión, audio): no documentadas.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la abliteration afecta a la tasa de rechazos y a la calidad general de las respuestas, comparándolo con SmolLM2-1.7B original en el mismo conjunto de prompts.
- Experimentación con modelos pequeños en local: con 1,7 mil millones de parámetros cabe en GPUs de consumo (por ejemplo, una RTX 3060 de 12 GB o una RTX 4090) en cuantización de 8 o 4 bits, lo que facilita prototipos de generación de texto sin infraestructura de servidor.
- Generación de texto creativo sin filtros excesivos: escritura de ficción o guiones donde el modelo base tiende a rechazar contenido sensible; el uso debe ir acompañado de revisión humana por los riesgos de contenido inapropiado.
- Evaluación de robustez de pipelines de moderación: sirve como generador adversario para probar clasificadores de contenido o sistemas de moderación en producción.
- Fine-tuning posterior para dominios específicos: al ser un modelo pequeño y con pesos abiertos en safetensors, es viable ajustarlo con LoRA en una sola GPU para tareas de clasificación o generación acotadas.
- Docencia y demostraciones de mecánica de transformers: su tamaño reducido permite ejecutar inferencia en portátiles con llama.cpp u Ollama para ilustrar conceptos de decodificación y cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 3,4 GB en bf16/fp16 (coincide con el tamaño del repo); aproximadamente 1,8-2 GB en cuantización de 8 bits y 1-1,2 GB en 4 bits.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más en fp16 y en tarjetas con 2 GB o más en cuantización de 4 bits.
- Opciones de despliegue: transformers (etiqueta oficial), text-generation-inference (etiqueta `text-generation-inference`), y presumiblemente llama.cpp, Ollama y vLLM si se convierte a GGUF o se carga el checkpoint safetensors; no hay documentación que lo confirme.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| XyourfatherX/smollm2-1.7b-abliterated | 1.711.376.384 | No disponible | No disponible | Hugging Face, 0 descargas |
| SmolLM2-1.7B (Hugging Face) | 1.700 millones aprox. | No disponible en esta ficha | Licencia Apache 2.0 según el modelo original (no verificada aquí) | Hugging Face, ampliamente usado |
| Otros derivados abliterated de modelos de 1-2B | Variable | Variable | Variable | Hugging Face |

No se dispone de datos de rendimiento de este derivado que permitan compararlo con el modelo base ni con alternativas de la misma categoría.

## Limitaciones y advertencias

- La model card está vacía: no hay información sobre licencia, idiomas, datos de entrenamiento ni evaluación. El uso comercial queda en un limbo legal hasta verificar la licencia del modelo base SmolLM2-1.7B.
- La abliteration reduce los rechazos de seguridad, lo que aumenta el riesgo de generar contenido dañino, sesgado o inapropiado; no es apto para aplicaciones orientadas al público sin moderación adicional.
- Riesgo de alucinación: no evaluado en este derivado; los modelos de 1,7B parámetros tienen una tasa de alucinación relativamente alta en tareas de conocimiento factual.
- La abliteration puede degradar capacidades generales (razonamiento, código, seguimiento de instrucciones) respecto al modelo base; no hay mediciones que lo confirmen o desmientan.
- Sin datos de longitud de contexto: no se puede asumir la ventana del modelo base sin verificar la configuración de `config.json`.
- Repositorio sin descargas ni "likes": no hay evidencia de uso comunitario ni de revisión por terceros.
- El nombre del autor y la fecha de creación (diciembre de 2026) no aportan garantías de procedencia; conviene inspeccionar los pesos y la configuración antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/XyourfatherX/smollm2-1.7b-abliterated
- Paper citado en los tags (Lacoste et al., 2019, impacto ambiental): https://arxiv.org/abs/1910.09700
- Modelo base presumible (SmolLM2-1.7B de Hugging Face): no se proporciona enlace en la información disponible.
