# wonderland21127/REAX-G2-M1Rn

## Resumen

REAX-G2-M1Rn es un modelo de decisión de la pista generalista REAX (ronda 2), publicado por el usuario wonderland21127 en Hugging Face. Se trata de un fine-tune del modelo danyloooah/reax-g2-soup2, que a su vez es una mezcla de pesos (weight soup) de MachinePulseAI/karpo-decision-31B y tattrongvu/Jeffan-31b-1710. El modelo no genera texto libre: su función es puntuar opciones de respuesta a preguntas de elección múltiple, leyendo el estado oculto final del bloque de pregunta a través de un readout específico y restringiendo la salida a las opciones disponibles.

El modelo mantiene la arquitectura, el tokenizador, la configuración y el formato de decisión de su padre (etiquetado internamente como gemma4), con 31.273.088.876 parámetros en safetensors y un repositorio de 62,6 GB. La innovación principal respecto al padre es un ajuste LoRA sobre todas las proyecciones de atención y MLP de las 60 capas del decodificador del stack de texto, fusionado en los pesos bf16, con un objetivo de entropía cruzada suave que mezcla la etiqueta dorada con la distribución de respuestas del propio padre (self-anchoring).

Es relevante ahora porque ejemplifica una línea de trabajo centrada en modelos de decisión especializados, donde el modelo no conversa sino que clasifica entre opciones con un readout fijo, y porque documenta un pipeline de entrenamiento con destilación desde múltiples profesores y control de contaminación frente a conjuntos de evaluación. Su licencia Apache-2.0 facilita la experimentación, aunque su adopción práctica está limitada por la escasez de documentación propia y por depender enteramente de la model card del padre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (etiquetado gemma4), 60 capas en el stack de texto |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16); incluye readout.safetensors |
| Tamano del repositorio | 62,6 GB |
| Modelo base | danyloooah/reax-g2-soup2 (finetune) |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder de 60 capas (stack de texto) con una parte de visión heredada del padre, etiquetada como gemma4. El modelo conserva byte a byte los embeddings, todas las normalizaciones y la parte de visión del padre; el readout (readout.safetensors) también es el del padre, sin cambios. El formato de decisión es fijo: una pregunta por bloque, se lee el estado oculto tras la normalización final en el último token del bloque, se aplica soft-cap y se restringe la puntuación a las opciones propias de la pregunta. No se genera texto.

El entrenamiento consistió en un LoRA sobre todas las proyecciones de atención y MLP de las 60 capas, entrenado sobre el padre en su propio esquema de puntuación (mismo diseño de bloques, máscaras de atención y readout) y fusionado en los pesos bf16; no se distribuye adaptador. El objetivo es entropía cruzada suave sobre las opciones frente a una diana que mezcla la etiqueta dorada con la distribución de respuestas del padre (self-anchoring: 0,85 en filas amplias, 0,2 en filas nuevas). Los pesos finales resultan de un merge de aritmética de tareas (Ilharco et al. 2023): el padre más 1,0 veces el delta de un LoRA entrenado sobre el padre, más 0,25 veces el delta de un LoRA entrenado igual sobre karpo-decision-31B (con self-anchoring a las respuestas de karpo, por lo que karpo figura como profesor), seguido de un LoRA de consolidación entrenado sobre ese merge (self-anchor 0,9 en filas amplias, 0,5 en filas espejo, y la distribución de preview del propio merge en filas de preview). Ambos LoRA de la línea del padre vieron además unas 1.100 filas de near-tie hold sin etiquetar, en las que la pérdida conserva la distribución y los márgenes del modelo de partida. Antes del entrenamiento se eliminaron filas contaminadas (consultas ToolRet dentro de filas de entrenamiento When2Call) y near-duplicados de una pregunta retenida de Habermas, y las filas de hold se compararon por coincidencia de frase con todos los conjuntos de evaluación.

## Capacidades

- Puntuación de opciones en preguntas de elección múltiple mediante un readout fijo sobre el último token del bloque de pregunta.
- Decisión restringida al conjunto de opciones de cada pregunta, con soft-cap sobre las puntuaciones.
- No genera texto: la salida es una distribución sobre las opciones disponibles.
- Capacidad multimodal heredada del padre (parte de visión conservada byte a byte), aunque la model card no detalla su uso en el pipeline de decisión.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (la model card no declara idiomas).
- Modo thinking: no disponible.
- Entrada en formato de preview: el entrenamiento contempla filas en formato preview con la distribución de preview del padre o del merge.

## Casos de uso

- Evaluación automática de respuestas en entornos de benchmark de decisión: el modelo puntúa cada opción de una pregunta y devuelve una distribución restringida, lo que permite integrarlo como clasificador en pipelines de evaluación tipo Decision Index.
- Selección de herramientas en agentes: dado un conjunto cerrado de herramientas candidatas y una consulta, el modelo puede puntuar cada opción para elegir la más probable, siempre que se respete el formato de bloques y el readout del padre.
- Enrutamiento de consultas en atención al cliente: clasificar una consulta entrante entre categorías predefinidas puntuando cada categoría como opción, sin generación de texto y con salida acotada al conjunto de etiquetas.
- Triaje de documentación técnica: puntuar qué artículo o sección de un conjunto cerrado responde mejor a una pregunta, usando el modelo como ranker de opciones.
- Investigación sobre modelos de decisión: servir como punto de comparación frente al padre y a karpo-decision-31B en experimentos de destilación y aritmética de tareas, dado que comparte arquitectura y readout.
- Clasificación de texto con etiquetas cerradas: aprovechar el pipeline text-classification declarado para tareas donde las clases se presentan como opciones de una pregunta.
- Filtrado de candidatos en sistemas de recomendación con catálogo finito: puntuar cada ítem del catálogo como opción frente a una consulta de usuario, restringiendo la salida al conjunto disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 62,6 GB solo para pesos, más overhead de activaciones y del readout; no cabe en GPUs de consumo de 24 GB en bf16.
- Cuantización: la model card no documenta tipos de cuantización ni versiones GGUF; al no generar texto y depender de un readout específico, la cuantización puede alterar las puntuaciones y requiere validación propia.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, el despliegue en bf16 exige GPUs de 80 GB (A100, H100) o reparto multi-GPU.
- ¿Cabe en GPU de consumo? No en bf16 completo; no se documenta una ruta de cuantización que lo permita.
- Opciones de despliegue: la model card indica uso con transformers y formato compatible con endpoints; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el esquema de readout fijo probablemente requiere implementación propia sobre transformers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| REAX-G2-M1Rn | 31.273.088.876 | no disponible | Decisión por puntuación de opciones | Apache-2.0 | Hugging Face (2 descargas) |
| danyloooah/reax-g2-soup2 (padre) | no disponible | no disponible | Decisión por puntuación de opciones | no disponible | Hugging Face |
| MachinePulseAI/karpo-decision-31B | 31B (según nombre) | no disponible | Decisión, setup karpo | no disponible | Hugging Face |
| tattrongvu/Jeffan-31b-1710 | 31B (según nombre) | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- No genera texto: cualquier caso de uso que requiera respuestas en lenguaje natural queda fuera de su alcance.
- Depende del readout y del formato de bloques del padre; usarlo fuera de ese esquema (mismo block layout, máscaras de atención y readout) produce resultados no válidos.
- La model card remite enteramente a la del padre para el uso; no hay documentación propia sobre contexto máximo, idiomas ni cuantización.
- Riesgo de alucinación: al ser un clasificador restringido a opciones, el riesgo se traslada a puntuaciones mal calibradas entre opciones plausibles, no a texto inventado.
- Sesgos: no documentados en la información disponible; el entrenamiento usa datos públicos, preguntas propias y traducciones de Qwen3-30B-A3B-Instruct-2507, lo que puede introducir sesgos de esos conjuntos y del traductor.
- El modelo se apoya en profesores (el padre y karpo-decision-31B) mediante self-anchoring, por lo que puede heredar sus errores sistemáticos.
- Licencia Apache-2.0, con LICENSE y NOTICE del padre conservados y licenses/Gemma-4-LICENSE como en los ancestros; conviene revisar las condiciones de la licencia Gemma-4 heredada antes de uso comercial.
- Repositorio con 2 descargas y 0 likes: sin validación comunitaria ni resultados de benchmarks publicados.
- Los near-tie hold rows conservan la distribución del modelo de partida, lo que puede limitar la capacidad de separar casos muy ajustados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wonderland21127/REAX-G2-M1Rn
- Modelo base: https://huggingface.co/danyloooah/reax-g2-soup2
- Ancestro karpo-decision-31B: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Ancestro Jeffan-31b-1710: https://huggingface.co/tattrongvu/Jeffan-31b-1710
- Referencia de aritmética de tareas: Ilharco et al. 2023 (mencionado en la model card, sin enlace directo en la información disponible)
