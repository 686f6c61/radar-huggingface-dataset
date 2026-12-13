# sathwikreddy0400/SPIRO-Qwen2.5-VL-3B

## Resumen

SPIRO-Qwen2.5-VL-3B es un adaptador LoRA sobre el modelo vision-lenguaje Qwen2.5-VL-3B-Instruct, desarrollado por Sathwik Reddy y colaboradores en el marco del metodo SPIRO (Probe-Guided Reinforcement Learning for Vision-Language Models). El adaptador esta disenado especificamente para reducir las alucinaciones en la generacion de descripciones detalladas de imagenes, un problema critico en tareas de image captioning donde los modelos tienden a inventar objetos o atributos ausentes.

La innovacion principal reside en el mecanismo de recompensa: en lugar de emplear un modelo juez externo, un detector de objetos o anotaciones ground-truth durante el aprendizaje por refuerzo, SPIRO entrena pequenas sondas (probes) MLP sobre los estados ocultos de la capa 27 del modelo base congelado. Estas sondas predicen si un span de texto nombra un objeto, si ese objeto esta ausente en la imagen y si un juez lo marco como alucinacion, generando una senal de recompensa puramente interna.

El adaptador mantiene intacto el codificador visual del modelo base y solo modifica las proyecciones query, key, value y output del modelo de lenguaje mediante LoRA de rango 16. Se distribuye bajo licencia Qwen Research, heredada del modelo base, y esta pensado para investigadores que trabajen en mitigacion de alucinaciones en modelos vision-lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer vision-lenguaje (Qwen2.5-VL-3B-Instruct) |
| Parametros totales | ~3B (modelo base) + adaptador LoRA rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-VL-3B-Instruct) |
| Tipos de cuantizacion | no disponible (adaptador en safetensors, base en bfloat16) |
| Idiomas soportados | ingles (en) |
| Licencia | qwen-research (Qwen Research License) |
| Formato de pesos | safetensors (adaptador LoRA) + reward_probe.pt (sondas) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-VL-3B-Instruct, un transformer vision-lenguaje de aproximadamente 3.000 millones de parametros. El LoRA tiene rango 16 y alpha 32, y se aplica unicamente a las proyecciones query, key, value y output del modelo de lenguaje; el codificador visual permanece congelado. El repositorio incluye ademas el checkpoint de recompensa (`reward_probe.pt`) con las sondas de claim, object y hallucination, sus calibraciones y los parametros de recompensa.

El entrenamiento sigue el metodo SPIRO. Primero se entrenan offline tres cabezas MLP sobre 8.000 captiones muestreados del modelo base para 1.000 imagenes de COCO train2014. Cada caption se divide en spans de cinco tokens, representados por la media de sus estados ocultos en la capa 27: la sonda de claim detecta si el span nombra por primera vez una categoria de objeto COCO, la sonda de object determina si ese objeto esta ausente (etiquetas de anotaciones COCO) y la sonda de hallucination indica si un juez GPT-5.1 marco el span como alucinado. La recompensa combina estas senales con parametros tau=0,35, theta=0,3, lambda=0,1 y tau_r=0,35, comparando cada caption solo con los demas muestreados para la misma imagen y truncados a la misma longitud.

El ajuste por refuerzo emplea GRPO con TRL 0.29 durante 300 pasos, con 4 imagenes por paso y 8 captiones muestreados por imagen (temperatura 1,0, top-p 0,95), presupuesto de 200 tokens de completion, learning rate 2e-5, coeficiente KL de 0,04 y semilla 42. Cada ejecucion ve 1.200 imagenes no etiquetadas de COCO train2014. El prompt de entrenamiento y evaluacion es "Describe this image in detail." con imagenes limitadas a 1.003.520 pixeles.

## Capacidades

- Generacion de descripciones detalladas de imagenes (image captioning) en ingles.
- Reduccion de alucinaciones en la descripcion de objetos y atributos visuales.
- Comprension de imagen y texto combinados (pipeline image-text-to-text).
- Razonamiento visual basado en el modelo base Qwen2.5-VL-3B-Instruct.
- Capacidades heredadas del modelo base: respuesta a preguntas visuales, seguimiento de instrucciones multimodales.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para el adaptador.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking o vision especial adicional: no disponible.

## Casos de uso

- Descripcion automatica de imagenes para accesibilidad: el adaptador genera captiones detallados con menor tasa de objetos inventados, adecuado para sistemas de alt text donde la fidelidad visual es critica.
- Anotacion asistida de datasets de vision: util para pregenerar descripciones de imagenes que luego se revisan manualmente, reduciendo el esfuerzo de correccion al disminuir las alucinaciones.
- Moderacion y verificacion de contenido visual: el modelo puede describir el contenido de una imagen para pipelines de revision, con menor riesgo de reportar objetos inexistentes.
- Investigacion en mitigacion de alucinaciones: sirve como referencia reproducible del metodo SPIRO para experimentos academicos sobre recompensas internas en RL para modelos vision-lenguaje.
- Catalogacion de productos en comercio electronico: genera descripciones de imagenes de producto centradas en los objetos presentes, minimizando atributos inventados.
- Indexacion y busqueda semantica de imagenes: produce descripciones textuales de imagenes para motores de busqueda internos, donde la precision sobre el contenido real es esencial.
- Generacion de metadata en pipelines de documentacion tecnica: describe capturas de pantalla o diagramas con menor tasa de elementos ficticios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper (Reddy et al., 2026, arXiv preprint) para la evaluacion y sus limitaciones, pero no incluye cifras numericas en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-8 GB en bfloat16 para el modelo base de 3B mas el adaptador LoRA; menor si se cuantiza el modelo base.
- GPU recomendadas: A100, H100 para produccion a escala; RTX 4090, RTX 3090, A10G para inferencia individual.
- Cabe en GPU de consumo: si, en GPUs con 8 GB o mas de VRAM (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 4070) usando bfloat16 o cuantizacion.
- Opciones de despliegue: transformers con peft (probado con transformers==5.5.0 y peft==0.18.1); vLLM y TGI requeririan fusionar el adaptador con el modelo base; llama.cpp/Ollama dependerian de la conversion del modelo base a GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Nota: el adaptador requiere cargar el modelo base completo; el repositorio del adaptador ocupa 0.0 GB segun Hugging Face.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SPIRO-Qwen2.5-VL-3B | ~3B + LoRA | no disponible | Mitigacion de alucinaciones via RL con sondas | qwen-research | Hugging Face |
| Qwen2.5-VL-3B-Instruct | ~3B | no disponible | Modelo base vision-lenguaje generalista | qwen-research | Hugging Face |
| Otros adaptadores anti-alucinacion para VLM de 3B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con alternativas especificas de mitigacion de alucinaciones en modelos vision-lenguaje de 3B no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador reduce las alucinaciones en descripciones detalladas de imagenes, pero no las elimina por completo.
- Entrenado y evaluado exclusivamente en ingles y en tarea de descripcion de imagenes; su comportamiento en otros idiomas o tareas no esta validado.
- Las sondas de recompensa se entrenaron sobre categorias de objetos COCO, por lo que la cobertura de objetos fuera de ese vocabulario puede ser limitada.
- Riesgo de sesgos heredados del modelo base Qwen2.5-VL-3B-Instruct y de los datos COCO train2014.
- Licencia Qwen Research: restricciones para uso comercial; es necesario revisar los terminos de la Qwen Research License antes de cualquier despliegue en produccion.
- El checkpoint de recompensa (`reward_probe.pt`) requiere el codigo del repositorio SPIRO para cargarse; no es un artefacto autonomo.
- Dependencia de versiones especificas de librerias (transformers==5.5.0, peft==0.18.1) para el funcionamiento probado.
- El prompt de entrenamiento es fijo ("Describe this image in detail."); otros prompts pueden degradar el comportamiento anti-alucinacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sathwikreddy0400/SPIRO-Qwen2.5-VL-3B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Codigo del metodo SPIRO: https://github.com/vishnusathwikreddy/SPIRO
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct/blob/main/LICENSE
- Paper (referencia en model card): Reddy, Sathwik et al., "Probe-Guided Reinforcement Learning for Vision-Language Models", arXiv preprint, 2026 (enlace directo no disponible)
