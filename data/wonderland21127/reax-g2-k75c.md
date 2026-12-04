# wonderland21127/REAX-G2-K75c

## Resumen

REAX-G2-K75c es un ajuste fino (fine-tune) del modelo MachinePulseAI/karpo-decision-31B, desarrollado por el usuario wonderland21127 para la pista generalista REAX (ronda 2). No es un modelo generativo al uso: se trata de un modelo de decisión que, dado un bloque con una pregunta y un conjunto de opciones, lee el estado oculto tras la normalización final del ultimo token del bloque a través de un cabezal de lectura (`readout.safetensors`) y devuelve una distribución de probabilidad restringida a las opciones de esa pregunta. En ningún momento genera texto.

El modelo conserva la arquitectura, el tokenizador, la configuración y el formato de lectura del padre, por lo que se sirve con la infraestructura `karpo` del modelo base sin cambios. Cuenta con 31.273.088.876 parámetros (unos 31,3 mil millones) distribuidos en 60 capas de decodificador en la pila de texto, más un componente de visión heredado del padre. El repositorio ocupa 62,6 GB en safetensors en bf16.

Su relevancia es acotada pero específica: sirve como pieza de evaluación y selección de opciones (multiple-choice, decision-making) dentro del ecosistema REAX, y resulta útil para quien necesite un clasificador de decisiones de gran tamaño con licencia Apache-2.0. El número de descargas (4) y de likes (0) indica que se trata de un artefacto de investigación de nicho, no de un modelo de producción ampliamente adoptado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (familia gemma4), 60 capas en la pila de texto, con componente de visión; cabezal de lectura sobre el estado oculto normalizado |
| Parametros totales | 31.273.088.876 (31,3 B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16); incluye `readout.safetensors` y `decision_config.json` |
| Pipeline declarado | text-classification |
| Modelo base | MachinePulseAI/karpo-decision-31B (fine-tune, share 1.0) |
| Tamano del repositorio | 62,6 GB |

## Arquitectura y entrenamiento

La arquitectura es la del modelo padre: un transformer decoder de tipo gemma4 con 60 capas en la pila de texto y un módulo de visión, más un mecanismo de lectura específico del formato de decisión. El modelo no genera tokens; en su lugar, procesa un bloque con una pregunta y sus opciones, toma el estado oculto tras la normalización final en el último token del bloque, lo pasa por `readout.safetensors` (heredado sin cambios del padre), aplica un soft-cap y restringe la salida a las opciones de la pregunta. Las embeddings, todas las normalizaciones y la parte de visión son idénticas byte a byte a las del padre.

El entrenamiento consistió en un LoRA aplicado a todas las proyecciones de atención y MLP de las 60 capas del decodificador, entrenado en el propio esquema de scoring del padre (mismo diseño de bloques, máscaras de atención y lectura) y fusionado en los pesos bf16; no se distribuye adaptador. El objetivo fue entropía cruzada suave sobre las opciones de cada pregunta, con una diana que mezcla la etiqueta gold con la distribución de respuestas del propio padre sobre las filas públicas de entrenamiento de REAX (autodestilación, 0,7 padre / 0,3 gold), y etiqueta gold suavizada en el resto de conjuntos. Se realizó una única ejecución de LoRA fusionada al 0,75 de su delta (escalado estilo WiSE-FT, Wortsman et al. 2022) para conservar las ganancias en las familias objetivo y reducir la deriva en el resto de habilidades del padre. Antes del entrenamiento se eliminaron filas con texto de pregunta presente en test sets del Decision Index (consultas ToolRet dentro de filas When2Call) y casi-duplicados de una pregunta Habermas reservada. Los profesores y conjuntos de datos se detallan en `reax-lineage.json`; no se usó ningún ítem de test del Decision Index ni de los kits de evaluación de REAX.

## Capacidades

- Clasificación de decisiones en formato de elección múltiple: dada una pregunta con opciones, devuelve una distribución de probabilidad restringida a esas opciones.
- Lectura de estado oculto con cabezal dedicado (`readout.safetensors`) y soft-cap, sin generación de texto.
- Herencia del componente de visión del padre (el modelo base se etiqueta como image-text-to-text), aunque la model card no detalla su uso en esta variante.
- Soporte de múltiples familias de tareas de decisión, incluidas las de los conjuntos de entrenamiento de REAX y familias de datos abiertos convertidos al formato de decisión.
- Capacidad multilingüe: no disponible (los idiomas no se declaran).
- Tool calling / function calling: no disponible como capacidad generativa; el modelo puntúa opciones, no emite llamadas.
- Agentes y razonamiento multi-paso: no disponible; el modelo resuelve una decisión por bloque.
- Modo thinking: no disponible; no genera texto ni etiquetas think.

## Casos de uso

- Evaluación de modelos de decisión en la pista REAX: sirve como participante de la ronda 2 para comparar su distribución de respuestas frente al padre y a otros fine-tunes sobre el mismo formato de lectura.
- Selección de opciones en pipelines de decisión cerrada: se integra en el setup `karpo` del padre para puntuar alternativas (por ejemplo, elegir una herramienta o una respuesta entre un conjunto fijo) sin generar texto.
- Investigación sobre autodestilación y escalado de deltas LoRA: el modelo documenta una receta concreta (0,7 padre / 0,3 gold, fusión al 0,75) útil para estudiar cómo el escalado WiSE-FT afecta a la retención de habilidades.
- Clasificación de decisiones con licencia permisiva: al ser Apache-2.0, puede incorporarse en entornos comerciales que necesiten un cabezal de decisión de 31 B, siempre que se respeten las obligaciones de atribución del padre.
- Filtrado y enrutado en pipelines internos: dado un bloque con opciones predefinidas, el modelo puede actuar como clasificador de gran tamaño para enrutar consultas a la opción más probable.
- Reproducción de experimentos de linaje: el archivo `reax-lineage.json` y la receta de limpieza de datos permiten reproducir o auditar el proceso de entrenamiento en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 62,6 GB solo para pesos, más overhead de activaciones y del cabezal de lectura; en la práctica se necesita al menos una GPU de 80 GB para bf16.
- Cuantización: no se documentan tipos de cuantización ni pesos GGUF; no hay cifras de VRAM para cuantizaciones de 8 o 4 bits.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para bf16. No cabe en GPUs de consumo (RTX 4090 de 24 GB, RTX 3090 de 24 GB) en bf16 sin cuantización, y no se ofrecen pesos cuantizados.
- Despliegue: la model card indica que se sirve con el setup `karpo` del padre; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y al no ser un modelo generativo estándar su integración en esos servidores no está documentada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| REAX-G2-K75c | 31,3 B | no disponible | Decisión por lectura de estado oculto (multiple-choice) | Apache-2.0 | Hugging Face, 4 descargas |
| MachinePulseAI/karpo-decision-31B (padre) | no disponible en la información | no disponible | Decisión por lectura de estado oculto | no disponible en la información | Hugging Face |
| Alternativas generativas de ~30 B para elección múltiple | no disponible | no disponible | Generación/clasificación | variable | no disponible |

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, solo distribuciones sobre opciones predefinidas; no sirve para tareas de generación abierta.
- Sesgos: no documentados; al heredar embeddings y normalizaciones del padre, arrastra los sesgos de este, que no se detallan.
- Riesgo de alucinación: bajo en el sentido generativo (no inventa texto), pero puede asignar alta probabilidad a opciones incorrectas cuando la pregunta queda fuera de las familias de entrenamiento.
- Cobertura de idiomas no declarada; se desconoce su comportamiento fuera de los idiomas presentes en los datos de entrenamiento.
- Deriva limitada pero no eliminada: la fusión al 0,75 del delta reduce la pérdida en habilidades del padre, pero no la garantiza nula.
- Licencia Apache-2.0 con `LICENSE` y `NOTICE` del padre conservados; es obligatorio mantener la atribución correspondiente en usos derivados.
- Artefacto de investigación con muy poca adopción (4 descargas, 0 likes) y creado en 2026; no hay evidencia de validación en producción.
- No se documentan requisitos de contexto, cuantizaciones ni servidores de inferencia estándar, lo que complica su despliegue fuera del setup `karpo`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wonderland21127/REAX-G2-K75c
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Referencia WiSE-FT (Wortsman et al. 2022): no disponible en la información proporcionada
- Linaje y conjuntos de datos (`reax-lineage.json`): incluido en el repositorio del modelo
- Configuración de decisión (`decision_config.json`): incluido en el repositorio del modelo
