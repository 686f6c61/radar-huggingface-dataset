# wonderland21127/REAX-G2-M1R

## Resumen

REAX-G2-M1R es un modelo de la familia Gemma 4 (tag `gemma4` en Hugging Face) afinado por el usuario `wonderland21127` a partir del modelo `danyloooah/reax-g2-soup2`. Está orientado a tareas de toma de decisiones y clasificación de texto, en particular a la selección entre opciones múltiples (multiple-choice), según declaran sus etiquetas. El pipeline declarado en el Hub es `text-classification`, aunque el tag `image-text-to-text` sugiere que el modelo base conserva capacidad de procesamiento conjunto de imagen y texto.

El modelo cuenta con 31.273.088.876 parámetros según los pesos en safetensors, lo que lo sitúa en la franja de los 31B, y el repositorio ocupa 62,6 GB. Se distribuye bajo licencia Apache 2.0, pero el acceso está restringido: es necesario aceptar las condiciones en Hugging Face para descargarlo. Es un modelo derivado con muy poca tracción pública (3 descargas y 0 likes en el momento de la consulta), por lo que la documentación disponible es escasa y no se han publicado especificaciones detalladas de contexto, entrenamiento ni benchmarks.

Su relevancia práctica es limitada y muy específica: sirve como ejemplo de afinado de un modelo Gemma de gran tamaño para tareas de decisión y clasificación, y puede interesar a quien quiera evaluar modelos derivados de la familia Gemma 4 en escenarios de elección entre alternativas o etiquetado. No obstante, la ausencia de model card detallada, de idiomas declarados y de resultados de evaluación obliga a tratarlo con cautela en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, segun tag `gemma4`); detalles internos no disponibles |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo pertenece a la familia Gemma 4 y que se ha obtenido por afinado (finetune) del checkpoint `danyloooah/reax-g2-soup2`, que a su vez parece ser un modelo resultado de un "soup" (mezcla de pesos o model soup) de la familia REAX-G2. No se han publicado detalles sobre la arquitectura interna concreta (dimensiones, numero de capas, mecanismo de atencion, uso de atencion lineal o decodificacion especulativa), ni sobre el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado.

Tampoco se documenta el procedimiento de afinado que da lugar a este checkpoint (M1R), ni las diferencias exactas respecto a su modelo base. Dado que el pipeline declarado es `text-classification` y las etiquetas mencionan `decision-making` y `multiple-choice`, es razonable inferir que el ajuste se orienta a tareas de seleccion de respuesta o etiquetado, pero no hay informacion publicada que lo confirme con detalle.

## Capacidades

- Clasificacion de texto: el pipeline declarado en el Hub es `text-classification`.
- Toma de decisiones y seleccion entre opciones multiples (tag `multiple-choice`, `decision-making`).
- Procesamiento imagen-texto: el tag `image-text-to-text` sugiere que el modelo base conserva capacidad multimodal, aunque no se detalla su alcance.
- Generacion de texto: al derivar de un modelo de lenguaje de la familia Gemma, se presupone capacidad generativa, pero no se documenta explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Modo thinking, vision o audio: no disponible (solo el tag `image-text-to-text` apunta a vision).

## Casos de uso

- Clasificacion automatica de tickets o mensajes: usar el pipeline `text-classification` para asignar categorias a textos entrantes en un sistema de soporte, aprovechando el ajuste declarado a tareas de clasificacion.
- Seleccion entre opciones multiples en evaluaciones: emplear el modelo para responder preguntas tipo test o elegir la mejor alternativa en un conjunto cerrado, coherente con el tag `multiple-choice`.
- Toma de decisiones asistida: integrar el modelo en un flujo donde deba escoger entre varias acciones o respuestas candidatas generadas por otro sistema.
- Etiquetado de datos a escala: usar el modelo para preetiquetar corpus de texto en proyectos de anotacion, reduciendo el trabajo manual previo a la revision humana.
- Filtrado y enrutado de contenido: clasificar documentos o mensajes para dirigirlos al modulo o equipo adecuado dentro de una aplicacion.
- Evaluacion de modelos derivados de Gemma 4: emplear este checkpoint como referencia en experimentos comparativos de afinado y clasificacion dentro de la familia Gemma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 31,27B parametros, en precision completa (BF16/FP16) se requieren aproximadamente 62 GB de VRAM solo para los pesos, mas memoria para el contexto y las activaciones. En cuantizacion de 8 bits, en torno a 31-35 GB; en 4 bits, aproximadamente 16-20 GB.
- GPU recomendadas: para precision completa, A100 80 GB o H100 80 GB; para cuantizacion de 8 bits, A100 40 GB o dos GPU de 24 GB; para 4 bits, una RTX 4090 (24 GB) o RTX A6000 (48 GB) puede ser suficiente segun el contexto.
- Cabe en GPU de consumo: si, en cuantizaciones de 4 bits y con contexto moderado, en tarjetas con 24 GB o mas (RTX 3090, RTX 4090). No cabe en GPU de 8-16 GB sin cuantizaciones muy agresivas.
- Opciones de despliegue: al usar `transformers` y safetensors, es compatible con vLLM, TGI y llama.cpp (previo paso a GGUF). No se han publicado conversiones oficiales a GGUF, AWQ ni GPTQ.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| REAX-G2-M1R | 31,27B | no disponible | Apache 2.0 | Acceso restringido (gated) en Hugging Face |
| Modelo base `danyloooah/reax-g2-soup2` | no disponible | no disponible | no disponible | no disponible |
| Gemma 2 27B (referencia de la familia) | 27B | 8K | Gemma license | Publico en Hugging Face |
| Gemma 3 27B (referencia de la familia) | 27B | 128K | Gemma license | Publico en Hugging Face |

Nota: la comparativa con modelos de la familia Gemma se ofrece como referencia de categoria y tamano; no se dispone de datos de rendimiento de REAX-G2-M1R para contrastar resultados. Los datos de contexto y licencia de las versiones oficiales de Gemma pueden variar segun la version concreta.

## Limitaciones y advertencias

- Documentacion muy escasa: no hay model card detallada, ni idiomas declarados, ni especificaciones de contexto o entrenamiento.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que complica la reproducibilidad y el despliegue automatizado.
- Riesgo de alucinacion: al ser un modelo derivado de un LLM de gran tamano, puede generar contenido incorrecto, especialmente en tareas generativas no verificadas.
- Sesgos conocidos: no documentados; se heredan los del modelo base y los del proceso de afinado, sin informacion sobre mitigacion.
- Limitaciones de idioma: al no declararse idiomas, no se garantiza un buen rendimiento fuera del idioma o idiomas usados en el ajuste.
- Uso comercial: la licencia Apache 2.0 lo permite, pero conviene verificar las condiciones del acceso restringido y las obligaciones derivadas del modelo base.
- Traccion minima: 3 descargas y 0 likes indican ausencia de validacion comunitaria; no se recomienda su uso en produccion sin evaluacion propia.
- Incertidumbre sobre capacidades multimodales: el tag `image-text-to-text` sugiere vision, pero no se confirma su funcionamiento ni su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/wonderland21127/REAX-G2-M1R
- Modelo base: https://huggingface.co/danyloooah/reax-g2-soup2
