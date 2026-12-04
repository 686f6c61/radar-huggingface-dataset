# wonderland21127/REAX-G2-M1Rc

## Resumen

REAX-G2-M1Rc es un modelo de decisión de tipo multiple-choice desarrollado por el usuario wonderland21127 para la pista generalista REAX (ronda 2). No es un modelo generativo: se trata de un fine-tune sobre `danyloooah/reax-g2-soup2` que, dado un bloque de texto con una pregunta y un conjunto de opciones, produce una distribución de probabilidad sobre esas opciones leyendo el estado oculto final del último token del bloque a través de un readout específico. No genera texto libre.

El modelo parte de una arquitectura Gemma 4 de aproximadamente 31.273 millones de parámetros (según los pesos en safetensors), con 60 capas decodificadoras en la pila de texto y un componente de visión heredado del padre. Sobre esa base se aplicó un LoRA en todas las proyecciones de atención y MLP, entrenado en el propio esquema de scoring del padre y fusionado en los pesos bf16. Los embeddings, las normas y la parte de visión son idénticos byte a byte a los del modelo base.

Su relevancia es acotada: se trata de una entrada de competición con muy poca tracción (5 descargas, 0 likes) y sin benchmarks publicados. Resulta interesante como ejemplo de ensamblaje por aritmética de tareas (task arithmetic) y auto-anclaje (self-anchoring) sobre un modelo de decisión, pero no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Gemma 4) con pila de texto de 60 capas y componente de visión; readout de clasificación sobre estado oculto final |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (se conservan LICENSE y NOTICE del padre; `licenses/Gemma-4-LICENSE` como en los ancestros) |
| Formato de pesos | safetensors (bf16); incluye `readout.safetensors` |
| Tamano del repo | 62,6 GB |
| Pipeline | text-classification |
| Modelo base | danyloooah/reax-g2-soup2 (finetune) |

## Arquitectura y entrenamiento

La arquitectura es la del padre: un transformer decoder Gemma 4 con 60 capas en la pila de texto y un módulo de visión, más un mecanismo de lectura (`readout.safetensors`, propiedad de karpo) que toma el estado oculto tras la norma final en el último token del bloque, lo pasa por un soft-cap y lo restringe a las opciones de la pregunta. No hay generación de tokens en ningún punto del pipeline.

El entrenamiento consistió en un LoRA aplicado a todas las proyecciones de atención y MLP de las 60 capas, entrenado sobre el padre en su propio esquema de scoring (mismo layout de bloque, máscaras de atención y readout) y fusionado en los pesos bf16. La función de pérdida es una entropía cruzada suave sobre las opciones, con un objetivo que mezcla la etiqueta gold con la propia distribución de respuestas del padre (auto-anclaje: 0,85 en filas amplias para preservar habilidades previas, 0,2 en filas nuevas para aprenderlas). Los pesos finales resultan de una aritmética de tareas (Ilharco et al. 2023): padre + 1,0 × delta del LoRA entrenado sobre el padre + 0,25 × delta de un LoRA entrenado sobre `karpo-decision-31B` (auto-anclado a las respuestas de karpo, que figura como teacher), seguido de un LoRA de consolidación entrenado sobre esa mezcla y fusionado. Antes del entrenamiento se eliminaron filas con solapamiento con conjuntos de test del Decision Index y casi-duplicados de preguntas reservadas de Habermas.

## Capacidades

- Clasificación de opción múltiple: dada una pregunta con opciones, devuelve una distribución de probabilidad restringida a esas opciones.
- Toma de decisiones (decision-making) en el formato de bloques definido por el ecosistema karpo.
- Soporte del formato de vista previa (preview-format) heredado del padre.
- Componente de visión heredado del modelo base (no reentrenado).
- No genera texto libre, no soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo thinking.
- Capacidades multilingües: no disponibles (no declaradas).

## Casos de uso

- Evaluación comparativa de modelos de decisión: sirve como entrada de referencia en la pista REAX para medir la mejora de un fine-tune sobre su padre en tareas de selección entre opciones.
- Clasificación de intenciones en pipelines cerrados: dado un conjunto fijo de intenciones candidatas, el modelo puntúa cada una sin generar texto, lo que simplifica el post-procesado.
- Enrutamiento de consultas a herramientas: con preguntas del estilo When2Call y opciones predefinidas, puede elegir la herramienta adecuada dentro de un catálogo cerrado.
- Selección de respuesta en sistemas de QA extractivo: puntuar respuestas candidatas ya generadas por otro modelo y elegir la mejor según la distribución del readout.
- Investigación sobre aritmética de tareas: reproducible como caso de estudio de fusión de LoRAs y auto-anclaje sobre un modelo de decisión.
- Filtrado o triaje por lotes: al no generar texto, el coste por ítem es menor que el de un modelo generativo equivalente en tareas de elección cerrada.
- Evaluación de robustez ante opciones: útil para analizar cómo se distribuye la probabilidad entre opciones plausibles en lugar de una única etiqueta dura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 62-65 GB solo para pesos, más overhead de activaciones y del readout; se recomienda al menos 80 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU con tensor parallelism.
- En GPU de consumo (RTX 4090, 24 GB): no cabe en bf16; requeriría cuantización a 4 bits (no publicada ni verificada) o descarga parcial por capas.
- Opciones de despliegue: transformers con el esquema de scoring del padre (no es un modelo de generación estándar, por lo que vLLM, TGI o llama.cpp no son aplicables sin adaptación); el autor remite a la model card del padre para el procedimiento exacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| REAX-G2-M1Rc | 31,27 B | no disponible | Clasificación de opción múltiple | Apache-2.0 | Hugging Face |
| danyloooah/reax-g2-soup2 (padre) | ~31 B (heredado) | no disponible | Clasificación de opción múltiple | Apache-2.0 (según padre) | Hugging Face |
| MachinePulseAI/karpo-decision-31B (ancestro) | ~31 B | no disponible | Decisión / clasificación | no disponible | Hugging Face |
| tattrongvu/Jeffan-31b-1710 (ancestro) | ~31 B | no disponible | Decisión / clasificación | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- Modelo no generativo: no produce texto; cualquier uso que espere generación fallará.
- Sin benchmarks publicados ni validación independiente; el rendimiento real es desconocido.
- Tracción mínima (5 descargas, 0 likes) y creado/actualizado el mismo día, lo que sugiere un artefacto de competición sin mantenimiento.
- Idiomas soportados no declarados; el comportamiento fuera del inglés (o del idioma de entrenamiento) es incierto.
- Riesgo de sobreajuste al formato de bloque y al readout del ecosistema karpo; no es portable a otros pipelines sin adaptación.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de calibración deficiente en las distribuciones de probabilidad.
- La licencia Apache-2.0 se hereda con las salvaguardas de Gemma 4 incluidas (`licenses/Gemma-4-LICENSE`); conviene revisar los términos de uso de Gemma antes de un despliegue comercial.
- El uso de teachers y datasets está documentado en `reax-lineage.json`, pero la procedencia completa no es verificable de forma independiente.
- No apto para producción sin una evaluación propia sobre el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wonderland21127/REAX-G2-M1Rc
- Modelo base: https://huggingface.co/danyloooah/reax-g2-soup2
- Ancestro karpo: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Ancestro Jeffan: https://huggingface.co/tattrongvu/Jeffan-31b-1710
- Referencia de aritmética de tareas: Ilharco et al. 2023 (Editing Models with Task Arithmetic), https://arxiv.org/abs/2212.04089
