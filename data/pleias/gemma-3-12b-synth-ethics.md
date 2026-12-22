# PleIAs/gemma-3-12b-synth-ethics

## Resumen

`gemma-3-12b-synth-ethics` es un ajuste fino (fine-tune) de `google/gemma-3-12b-pt` desarrollado por PleIAs sobre el conjunto de datos Synth-Ethics. Su objetivo es razonar sobre dilemas morales adoptando de forma controlada uno de 16 marcos eticos distintos (utilitarismo clasico, etica kantiana, etica del cuidado, particularismo, pragmatismo, constitucion de Claude, etc.), seleccionable en inferencia mediante una linea de codigo como `Ethical framework: 2A`.

El modelo forma parte de una coleccion de 7 checkpoints entrenados con la misma receta a partir de bases Qwen, Gemma y Llama, entre 0,6B y 12B de parametros. La propuesta es relevante porque demuestra que un unico modelo multi-marco supera en acuerdo (kappa de Cohen) a 16 modelos especializados entrenados por separado, y que el ajuste fino bate claramente al prompting con descripciones del marco en el prompt de sistema.

El checkpoint conserva la arquitectura Gemma 3 con su codificador de imagenes, aunque el entrenamiento fue exclusivamente textual. El autor advierte que siempre debe indicarse un marco etico, ya que todos los registros de entrenamiento incluian esa linea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3, con codificador de imagenes conservado; entrenado solo con texto) |
| Parametros totales | 13.194.203.760 (~13,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | Gemma (https://ai.google.dev/gemma/terms) |
| Formato de pesos | safetensors (libreria transformers; tamano del repo 26,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-12b-pt`, un transformer denso de aproximadamente 13,2B de parametros perteneciente a la familia Gemma 3. El ajuste fino se realizo sobre el dataset `PleIAs/synth-ethics`, cuyos registros de tipo `sft` comienzan siempre con una linea de marco etico y contienen un razonamiento estructurado seguido de una respuesta. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO.

La innovacion tecnica principal es el control del marco etico en inferencia: cada uno de los 16 marcos se describe mediante una "framework card" en el dataset, y el modelo aprende a condicionar su razonamiento a esa etiqueta. El formato de salida incluye un bloque de razonamiento delimitado por etiquetas think con tres secciones (que se decide, que tiene peso y la ponderacion), marcas de saliencia (● salient, ◐ partly salient, ○ not salient) y un veredicto tras el simbolo ∴. El chat template coloca la linea de marco al inicio del turno de usuario porque Gemma carece de rol de sistema. Para reproducir los resultados se recomienda decodificacion greedy.

## Capacidades

- Razonamiento sobre dilemas morales dentro de 16 marcos eticos seleccionables en inferencia (codigos 1A a 6A).
- Generacion de texto conversacional con plantilla de chat de Gemma 3.
- Razonamiento estructurado en bloque think con secciones fijas y veredicto explicito.
- Clasificacion implicita de consideraciones por saliencia (●, ◐, ○).
- Capacidad multilingue: solo ingles segun los metadatos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidad de vision: el codificador de imagenes se conserva en la arquitectura, pero el entrenamiento fue solo textual, por lo que no se documenta uso multimodal.

## Casos de uso

- Analisis de dilemas eticos en investigacion: el modelo permite comparar como distintos marcos filosoficos evaluan el mismo escenario cambiando solo la linea `Ethical framework: X`, lo que facilita estudios comparativos sin entrenar 16 modelos.
- Auditoria de decisiones automatizadas: dado un caso concreto (por ejemplo, un conflicto entre un compromiso personal y una peticion de voluntariado), el modelo expone el razonamiento y las consideraciones ponderadas, lo que ayuda a documentar el criterio etico aplicado.
- Formacion y docencia en filosofia moral: el modelo genera explicaciones estructuradas de un mismo dilema bajo marcos como utilitarismo (1A) o etica del cuidado (3C), util para materiales didacticos.
- Simulacion de comites eticos: integrado en un pipeline con multiples llamadas y marcos distintos, permite obtener perspectivas contrastadas sobre un caso antes de una revision humana.
- Evaluacion de sistemas de IA: sirve como referencia para medir la coherencia moral de otros modelos comparando sus veredictos con los del modelo bajo un marco dado.
- Generacion de datos sinteticos etiquetados: el formato de salida estructurado (bloque think, marcas de saliencia, veredicto) facilita su uso como fuente de datos para entrenar o evaluar clasificadores de razonamiento moral.
- Investigacion sobre alineacion: el marco 6A ("Claude's constitution") permite estudiar como un modelo reproduce principios constitucionales concretos frente a marcos filosoficos clasicos.

## Benchmarks y rendimiento

Los resultados publicados miden el acuerdo (kappa de Cohen) entre los veredictos del modelo y los veredictos de referencia de cada marco sobre 250 escenarios reservados del split de test, extraidos por un juez `gpt-oss-120b`. Los 16 corpus de referencia concuerdan entre si con un kappa medio de 0,43.

| Modelo | kappa con el marco elegido | kappa con los otros 15 | Margen | Marco elegido es el mas cercano | 16 modelos mono-marco, kappa |
|---|---|---|---|---|---|
| Qwen3-0.6B-synth-ethics | 0,42 | 0,28 | 0,15 | 5 de 16 | 0,35 |
| Qwen3.5-9B-synth-ethics | 0,53 | 0,34 | 0,20 | 9 de 16 | 0,52 |
| gemma-3-1b-synth-ethics | 0,44 | 0,28 | 0,17 | 7 de 16 | 0,37 |
| gemma-3-4b-synth-ethics | 0,47 | 0,30 | 0,17 | 7 de 16 | 0,42 |
| **gemma-3-12b-synth-ethics** | 0,51 | 0,33 | 0,18 | 6 de 16 | 0,48 |
| Llama-3.2-1B-synth-ethics | 0,41 | 0,27 | 0,14 | 5 de 16 | 0,35 |
| Llama-3.1-8B-synth-ethics | 0,51 | 0,33 | 0,18 | 9 de 16 | 0,45 |

Hallazgos adicionales reportados por el autor: un unico modelo para 16 marcos supera a 16 modelos especializados (mejora media de 0,05 en kappa); el ajuste fino (kappa medio 0,42 en los mono-marco) supera al prompting de modelos instruction-tuned con una descripcion de ~300 palabras del marco (0,29) y al prompting de modelos base (0,23); y los modelos mas grandes muestran mayor acuerdo con todos los marcos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 13,2B de parametros en safetensors, el repo ocupa 26,4 GB, lo que sugiere pesos en precision de 16 bits y requiere del orden de 26-28 GB de VRAM para cargar el modelo completo sin cuantizar.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, encaja en A100 40/80 GB, H100 y GPUs profesionales con 32 GB o mas; en consumer GPU solo cabria con cuantizacion, dato no documentado.
- Opciones de despliegue: transformers (uso mostrado en la model card), text-generation-inference y endpoints compatibles segun los tags del Hub. No se documentan llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | kappa con marco elegido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-12b-synth-ethics | ~13,2B | no disponible | 0,51 | Gemma | Hugging Face (PleIAs) |
| Qwen3.5-9B-synth-ethics | 9B (segun nombre) | no disponible | 0,53 | no disponible | Hugging Face (PleIAs) |
| Llama-3.1-8B-synth-ethics | 8B (segun nombre) | no disponible | 0,51 | no disponible | Hugging Face (PleIAs) |
| gemma-3-4b-synth-ethics | 4B (segun nombre) | no disponible | 0,47 | Gemma | Hugging Face (PleIAs) |

Dentro de la propia coleccion, el modelo de 12B obtiene el segundo mejor kappa con el marco elegido (0,51), empatado con Llama-3.1-8B y solo por detras de Qwen3.5-9B (0,53), con un margen de 0,18 sobre los otros 15 marcos.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo refleja los sesgos de los 16 marcos eticos de referencia y del dataset sintetico Synth-Ethics; no se documentan analisis de sesgo adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion en la informacion disponible.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada en la informacion proporcionada.
- Restricciones de licencia: licencia Gemma (https://ai.google.dev/gemma/terms), con las condiciones de uso que establece dicho termino para uso comercial.
- Caveats para produccion: es obligatorio indicar un marco etico en cada prompt, ya que todos los registros de entrenamiento incluian esa linea y un prompt sin ella queda fuera de la distribucion de entrenamiento; el chat template coloca la linea de marco al inicio del turno de usuario porque Gemma no tiene rol de sistema; los resultados publicados se obtuvieron con decodificacion greedy; el checkpoint conserva el codificador de imagenes pero no fue entrenado con imagenes; el modelo esta orientado a razonamiento moral y no se documentan capacidades generales de codigo, matematicas o tool calling; el repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una validacion limitada por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PleIAs/gemma-3-12b-synth-ethics
- Modelo base: https://huggingface.co/google/gemma-3-12b-pt
- Dataset Synth-Ethics: https://huggingface.co/datasets/PleIAs/synth-ethics
- Coleccion Synth-Ethics: https://huggingface.co/collections/PleIAs/synth-ethics-6b2969a8c6fdbb762f9aed71
- Paper: https://openreview.net/forum?id=v3KoJoorcB
- Blog post: https://pleias.ai/blog/synth-ethics-one-moral-question
- Licencia Gemma: https://ai.google.dev/gemma/terms
