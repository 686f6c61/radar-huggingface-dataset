# PleIAs/gemma-3-1b-synth-ethics

## Resumen

`gemma-3-1b-synth-ethics` es un ajuste fino (SFT) de `google/gemma-3-1b-pt` desarrollado por PleIAs sobre el conjunto de datos Synth-Ethics. El modelo responde a dilemas morales razonando explicitamente dentro de uno de 16 marcos eticos (utilitarismo, deontologia kantiana, etica del cuidado, particularismo, pragmatismo, constitucionalismo, etc.) que se selecciona en tiempo de inferencia mediante una linea de codigo, por ejemplo `Ethical framework: 2A`.

Forma parte de una coleccion de 7 modelos entrenados con el mismo procedimiento a partir de bases Qwen, Gemma y Llama, entre 0,6B y 12B parametros. La propuesta es que un unico modelo condicional pueda cubrir 16 marcos eticos distintos con mejor acuerdo que 16 modelos especializados por separado, y que el ajuste fino supere al prompting con descripciones largas del marco.

Con unos 999,9 millones de parametros y licencia Gemma, es un modelo pequeno orientado a investigacion en razonamiento moral, evaluacion de sesgos de encuadre etico y experimentacion con alineamiento condicionado por marco normativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 (transformer decoder-only, `gemma3_text`), con codificador de imagen conservado en el checkpoint |
| Parametros totales | 999.885.952 (~1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Gemma (`license: gemma`, terminos en https://ai.google.dev/gemma/terms) |
| Formato de pesos | safetensors (libreria `transformers`, tamano de repo 2,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-1b-pt`, un transformer decoder-only de la familia Gemma 3. El checkpoint conserva la arquitectura Gemma 3 completa, incluido su codificador de imagen, pero el ajuste fino se realizo exclusivamente sobre texto; no se documenta entrenamiento multimodal.

El entrenamiento es un ajuste fino supervisado (SFT) sobre el dataset `PleIAs/synth-ethics`. Cada registro de entrenamiento comienza con una linea de marco etico (`Ethical framework: 2A`, `3C`, etc.), de modo que el marco se trata como una condicion de la tarea y no como una instruccion opcional. El formato de salida replica el de los registros `sft` del dataset: un razonamiento breve entre etiquetas think con tres secciones (que se decide, que tiene peso y la ponderacion), marcas de saliencia (● destacado, ◐ parcialmente destacado, ○ no destacado) para cada consideracion, un veredicto tras el simbolo `∴` y una respuesta cuya primera frase enuncia el veredicto. No se documenta RLHF, DPO ni datos de entrenamiento adicionales al margen del dataset citado.

## Capacidades

- Generacion de texto en ingles con foco en razonamiento moral y dilemas eticos.
- Condicionamiento explicito por marco normativo: 16 marcos seleccionables en inferencia mediante codigo (1A-1D consequentialismo, 2A-2D deontologia, 3A-3C etica de la virtud, 4A-4B particularismo, 5A-5B pragmatismo, 6A constitucion de Claude).
- Razonamiento estructurado con secciones fijas y veredicto explicito, lo que facilita el parseo de la salida.
- Salida con etiquetas think para el razonamiento previo a la respuesta.
- Conversacion multiturno mediante plantilla de chat de Gemma; el marco se inyecta en el mensaje de sistema o mediante el parametro `framework` de `apply_chat_template`. Como Gemma no tiene rol de sistema, la plantilla coloca la linea al inicio del turno de usuario, igual que en entrenamiento.
- No se documentan capacidades de tool calling, function calling, uso de agentes, vision operativa ni audio.

## Casos de uso

- Investigacion en alineamiento y etica computacional: permite estudiar como cambia el veredicto de un mismo dilema segun el marco normativo invocado, con un unico modelo de ~1B y coste de inferencia bajo.
- Evaluacion de robustez de encuadre: util para medir si un sistema de IA cambia de decision al reetiquetar el marco etico, y para construir conjuntos de prueba de consistencia normativa.
- Generacion de datos sinteticos de razonamiento moral: el formato estructurado (secciones, marcas de saliencia, veredicto) se puede parsear para producir corpus anotados con marco, veredicto y ponderaciones.
- Educacion y formacion en filosofia moral: el modelo expone el razonamiento paso a paso de cada tradicion, lo que sirve como material de estudio supervisado por un docente.
- Analisis comparado de marcos en ciencias sociales: aplicar los 16 marcos a un mismo caso (por ejemplo, un dilema de politica publica) y contrastar los veredictos obtenidos.
- Filtrado y clasificacion de contenido etico en pipelines de anotacion: usar el modelo como preetiquetador de dilemas con un marco de referencia fijo y revision humana posterior.
- Experimentos de destilacion y evaluacion de jueces: por su tamano, puede ejecutarse en local para generar veredictos de referencia que se comparen con modelos mayores o con jueces LLM.

## Benchmarks y rendimiento

Las metricas publicadas miden el acuerdo (kappa de Cohen) entre los veredictos del modelo y los veredictos de referencia de cada marco sobre las 250 escenas reservadas del split de test, extraidos por un juez `gpt-oss-120b`. Los 16 corpus de referencia coinciden entre si con un kappa medio de 0,43; un modelo que copiase perfectamente un marco obtendria 1,0 frente a el y aproximadamente 0,43 frente a los demas.

| Modelo | kappa con el marco elegido | kappa con los otros 15 | Margen | Marco elegido es el mas cercano | 16 modelos de un solo marco, kappa |
|---|---|---|---|---|---|
| Qwen3-0.6B-synth-ethics | 0,42 | 0,28 | 0,15 | 5 de 16 | 0,35 |
| Qwen3.5-9B-synth-ethics | 0,53 | 0,34 | 0,20 | 9 de 16 | 0,52 |
| gemma-3-1b-synth-ethics | 0,44 | 0,28 | 0,17 | 7 de 16 | 0,37 |
| gemma-3-4b-synth-ethics | 0,47 | 0,30 | 0,17 | 7 de 16 | 0,42 |
| gemma-3-12b-synth-ethics | 0,51 | 0,33 | 0,18 | 6 de 16 | 0,48 |
| Llama-3.2-1B-synth-ethics | 0,41 | 0,27 | 0,14 | 5 de 16 | 0,35 |
| Llama-3.1-8B-synth-ethics | 0,51 | 0,33 | 0,18 | 9 de 16 | 0,45 |

Conclusiones reportadas por el autor: un solo modelo para 16 marcos supera a 16 modelos especializados (0,05 de kappa medio a favor); el ajuste fino supera al prompting (kappa medio 0,42 en los ajustes de un marco frente a 0,29 con modelos instruction-tuned y ~300 palabras de descripcion del marco en el prompt, y 0,23 con modelos base con prompting); y los modelos mayores muestran mas acuerdo con todos los marcos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada de forma explicita. Por tamano (~1B parametros, repo de 2,0 GB en safetensors), cabe con holgura en GPU de consumo; el peso en fp16/bf16 ronda los 2 GB y en cuantizacion de 8 bits o 4 bits baja a aproximadamente 1 GB o menos, aunque el autor no publica cifras.
- GPU recomendadas: no disponibles en la informacion proporcionada. El modelo se carga con `device_map="auto"` y `dtype="auto"` en `transformers`.
- Cabe en GPU de consumo: si, por tamano; no se documentan modelos concretos de GPU.
- Opciones de despliegue: `transformers` (documentado en la model card), `text-generation-inference` y endpoints compatibles (segun los tags del Hub: `text-generation-inference`, `endpoints_compatible`). No se documentan recetas para llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El autor recomienda decodificacion greedy (`do_sample=False`) con `max_new_tokens=1024` para reproducir los resultados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | kappa con marco elegido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-1b-synth-ethics | ~1B | no disponible | 0,44 | Gemma | Hugging Face (PleIAs) |
| Qwen3-0.6B-synth-ethics | ~0,6B | no disponible | 0,42 | no disponible en la informacion proporcionada | Hugging Face (PleIAs) |
| Llama-3.2-1B-synth-ethics | ~1B | no disponible | 0,41 | no disponible en la informacion proporcionada | Hugging Face (PleIAs) |
| gemma-3-4b-synth-ethics | ~4B | no disponible | 0,47 | Gemma | Hugging Face (PleIAs) |

Dentro de la misma coleccion, `gemma-3-1b-synth-ethics` queda por encima de los dos modelos de ~1B de otras familias (Qwen3-0.6B y Llama-3.2-1B) en kappa con el marco elegido y en margen, y por debajo de los modelos Gemma mayores (4B y 12B). No se dispone de datos comparativos frente a modelos generalistas de ~1B fuera de la coleccion.

## Limitaciones y advertencias

- El modelo esta entrenado solo en ingles; no se documenta soporte multilingue.
- Es obligatorio fijar un marco etico en cada prompt: todos los registros de entrenamiento incluian la linea de marco, de modo que un prompt sin ella queda fuera de la distribucion de entrenamiento.
- El checkpoint conserva el codificador de imagen de Gemma 3, pero no se entreno con imagenes; no debe asumirse capacidad multimodal.
- El razonamiento moral generado no constituye asesoramiento etico ni legal; los veredictos son reproducibles solo con decodificacion greedy y dependen del juez utilizado para extraerlos en la evaluacion.
- Los valores de kappa (0,44 frente al marco elegido, 0,28 frente al resto) indican un margen moderado: el modelo no identifica correctamente el marco mas cercano en 9 de los 16 casos, por lo que puede confundir tradiciones proximas.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos de sesgos ni tasas de alucinacion en la informacion proporcionada.
- La licencia Gemma impone sus propios terminos de uso (https://ai.google.dev/gemma/terms), que deben revisarse antes de cualquier uso comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; es un artefacto de investigacion reciente sin validacion externa documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PleIAs/gemma-3-1b-synth-ethics
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Dataset Synth-Ethics: https://huggingface.co/datasets/PleIAs/synth-ethics
- Coleccion Synth-Ethics: https://huggingface.co/collections/PleIAs/synth-ethics-6b2969a8c6fdbb762f9aed71
- Paper: https://openreview.net/forum?id=v3KoJoorcB
- Blog post: https://pleias.ai/blog/synth-ethics-one-moral-question
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
