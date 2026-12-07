# sathwikreddy0400/SPIRO-Gemma-4-12B

## Resumen

SPIRO-Gemma-4-12B es un adaptador LoRA sobre el modelo vision-lenguaje `google/gemma-4-12B-it`, desarrollado por sathwikreddy0400. Su objetivo es reducir las alucinaciones en la generacion de descripciones detalladas de imagenes mediante un metodo de aprendizaje por refuerzo llamado SPIRO (Mitigating Hallucinations in Vision-Language Models using Probes as Rewards). El adaptador no modifica el codificador visual; solo ajusta las proyecciones query, key, value y output del modelo de lenguaje.

La innovacion principal es que la recompensa del RL proviene exclusivamente de pequenas sondas (probes) entrenadas sobre los estados ocultos de la capa 36 del modelo base congelado. No se utiliza un modelo juez, un detector de objetos ni anotaciones de referencia durante el RL, lo que reduce costes y dependencias externas. El repositorio incluye tambien el checkpoint de las sondas de recompensa (`reward_probe.pt`).

El modelo es relevante para quienes trabajan en fiabilidad de modelos vision-lenguaje, ya que propone una via de alineamiento ligera (adaptador de rango 16) que se puede aplicar sobre un modelo base ya desplegado sin reentrenar el codificador visual ni el modelo completo. El contexto, el numero de parametros totales y activos del modelo base no se detallan en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer vision-lenguaje (base: google/gemma-4-12B-it) |
| Parametros totales | no disponible (adaptador LoRA de rango 16 sobre proyecciones q, k, v y o) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (sujeta a la licencia Gemma 4) |
| Formato de pesos | safetensors (adaptador PEFT), reward_probe.pt (sondas) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado unicamente a las proyecciones query, key, value y output del modelo de lenguaje del base `google/gemma-4-12B-it`. El codificador visual permanece congelado. El entrenamiento se realiza con GRPO (TRL 0.29) durante 300 pasos, con 4 imagenes por paso, 8 captiones muestreados por imagen (temperatura 1.0, top-p 0.95), presupuesto de 180 tokens por completion, learning rate 2e-5 y coeficiente KL de 0.04. Cada ejecucion ve 1.200 imagenes no etiquetadas de COCO train2014, con semilla 44.

La recompensa se construye a partir de tres sondas MLP entrenadas offline sobre 8.000 captiones muestreados del modelo base para 1.000 imagenes de COCO train2014. Cada caption se divide en spans de cinco tokens y se representa por la media de sus estados ocultos en la capa 36 del modelo base congelado. Las sondas son: claim probe (si el span nombra por primera vez una categoria de objeto COCO), object probe (si ese objeto esta ausente en la imagen, con etiquetas de anotaciones COCO) y hallucination probe (si un juez GPT-5.1 marco el span como alucinado). La recompensa combina estos terminos con hiperparametros tau=0.2, theta=0.4, lambda=0.1 y tau_r=0.25, y compara cada caption solo con los demas captiones muestreados para la misma imagen, todos truncados a la misma longitud.

## Capacidades

- Generacion de descripciones detalladas de imagenes en ingles con menor tasa de alucinacion que el modelo base.
- Procesamiento de entrada imagen-texto (pipeline image-text-to-text).
- Razonamiento visual basado en el modelo base Gemma 4 12B-it.
- Soporte de tool calling y function calling heredado del modelo base (no verificado en la informacion disponible).
- Capacidades multilingues limitadas al ingles en el adaptador; el modelo base puede tener otras, pero no se detallan.
- Modo de generacion determinista en el ejemplo de uso (do_sample=False).

## Casos de uso

- Descripcion automatica de imagenes en catalogos de producto: el adaptador reduce la invencion de objetos ausentes, lo que mejora la fiabilidad de las fichas generadas a partir de fotos.
- Accesibilidad: generacion de texto alternativo detallado para imagenes en aplicaciones web, con menor riesgo de describir elementos que no estan presentes.
- Moderacion de contenido visual: uso del modelo para generar descripciones auditables de imagenes subidas por usuarios, donde una alucinacion puede tener consecuencias legales.
- Anotacion asistida de datasets: generacion de captiones preliminares para imagenes no etiquetadas, con menos falsos positivos que el modelo base, que luego revisa un humano.
- Investigacion en alineamiento: reproduccion del metodo SPIRO como baseline para experimentos de reduccion de alucinaciones en modelos vision-lenguaje.
- Sistemas de documentacion de imagenes medicas o tecnicas (con supervision humana): descripciones mas conservadoras que evitan afirmar la presencia de elementos no visibles.
- Evaluacion comparativa de adaptadores LoRA: el checkpoint `reward_probe.pt` permite reutilizar las sondas para medir alucinaciones en otros captiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper (aun sin identificador arXiv) para la evaluacion y sus limitaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al cargar el modelo base en bfloat16 con `device_map="auto"` se requiere memoria suficiente para el modelo completo de 12B mas el adaptador.
- GPU recomendadas: no disponible en la informacion; por tamano del base (12B), se necesitarian GPUs con al menos 24 GB de VRAM en bfloat16, aunque este dato no se confirma en la model card.
- Cabe en GPU consumer: no confirmado; el ejemplo de uso emplea `device_map="auto"` y bfloat16.
- Opciones de despliegue: transformers (5.20.2) y peft (0.18.1) segun el ejemplo; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SPIRO-Gemma-4-12B | LoRA r16 sobre base 12B | no disponible | Reduccion de alucinaciones via GRPO con probes | apache-2.0 (sujeta a Gemma 4) | Hugging Face |
| google/gemma-4-12B-it | 12B (base) | no disponible | Modelo vision-lenguaje generalista | Gemma 4 license | Hugging Face |
| Alternativas de reduccion de alucinaciones en VLM | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador reduce las alucinaciones en descripciones detalladas de imagenes, pero no las elimina por completo.
- Entrenado y evaluado unicamente en ingles y en tarea de descripcion de imagenes; no se garantiza su comportamiento en otros idiomas o tareas.
- El prompt de entrenamiento y evaluacion es fijo ("Describe this image in detail."); otros prompts pueden degradar el efecto del adaptador.
- La licencia del adaptador es apache-2.0 pero el uso esta sujeto a la licencia Gemma 4 del modelo base; es necesario revisar las restricciones de uso comercial de dicha licencia.
- Las sondas de recompensa se entrenaron con etiquetas de COCO y juicios de un modelo GPT-5.1, lo que puede introducir sesgos del dataset y del juez en el comportamiento final.
- Riesgo de alucinacion residual y de sesgos heredados del modelo base Gemma 4 12B-it.
- El adaptador solo modifica las proyecciones del modelo de lenguaje; no corrige posibles errores del codificador visual.
- No se han publicado benchmarks ni metricas cuantitativas en la informacion disponible, lo que impide verificar la magnitud de la mejora.

## Enlaces

- Hugging Face: https://huggingface.co/sathwikreddy0400/SPIRO-Gemma-4-12B
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Codigo SPIRO: https://github.com/vishnusathwikreddy/SPIRO
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
