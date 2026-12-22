# Qkaoru123/Blender-RSI

## Resumen

Blender-RSI es un conjunto de dos adaptadores LoRA PEFT publicados por el usuario Qkaoru123 sobre el modelo base multimodal `Dyfcalid/code-any-shape-4b`. El proyecto se enmarca en el trabajo titulado "Auditable Metric-Blind 3D Program Repair: Evaluator Leakage and Abstention Fragility under Group-Relative RL", orientado a la reparacion de programas 3D (scripts de Blender) mediante politicas entrenadas con aprendizaje por refuerzo relativo al grupo (GRPO) y regularizacion KL frente a una referencia congelada.

El repositorio incluye dos adaptadores: `blind_sft_lora/`, que actua como politica inicial de SFT ciega a metricas, y `blind_grpo_kl_lora/`, la politica final tras GRPO-KL. Ambos usan rango 16, alpha 32, dropout cero y 38.993.920 elementos entrenables, con ficheros `adapter_model.safetensors` de 156.077.736 bytes cada uno. El modelo base es un modelo imagen-texto de 4B de parametros segun su identificador, y el entorno de evaluacion requiere Blender 5.0.1.

La relevancia de esta publicacion es acotada: se trata de un artefacto de investigacion con 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni idiomas especificados. Su interes radica en documentar un caso de estudio sobre fuga de evaluador y fragilidad de abstenccion en RL con recompensas relativas al grupo aplicado a reparacion de codigo 3D, mas que en ofrecer un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA PEFT sobre un modelo base multimodal imagen-texto (`Dyfcalid/code-any-shape-4b`); la arquitectura interna del base no se detalla en la informacion disponible |
| Parametros totales | 38.993.920 elementos entrenables por adaptador (rango 16, alpha 32); el modelo base se identifica como 4B en su nombre, sin desglose confirmado |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los adaptadores se distribuyen en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT); cada `adapter_model.safetensors` ocupa 156.077.736 bytes |

## Arquitectura y entrenamiento

El artefacto no es un modelo completo, sino dos adaptadores LoRA de rango 16 y alpha 32, sin dropout, montados sobre el modelo base `Dyfcalid/code-any-shape-4b` en la revision `6d3cb28aff374fb8b54148b7d9e088ff0a48af74`. El primer adaptador, `blind_sft_lora/`, corresponde a una politica de SFT ciega a metricas inicializada en frio desde el modelo base. El segundo, `blind_grpo_kl_lora/`, se inicializa a partir del primero y se entrena con GRPO con penalizacion KL frente a una copia congelada con la misma inicializacion, que actua como referencia.

El encuadre del trabajo es la reparacion de programas 3D evaluada de forma auditable y ciega a metricas, con atencion a dos fenomenos: la fuga de informacion del evaluador (evaluator leakage) y la fragilidad de la abstenccion bajo RL con recompensas relativas al grupo. El codigo de entrenamiento, evaluacion y pruebas se distribuye en un repositorio de GitHub companion, y el sandbox de evaluacion exige Blender 5.0.1. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni detalles de la arquitectura interna del modelo base.

## Capacidades

- Generacion de codigo orientado a programas 3D para Blender, en el marco de tareas de reparacion de programas.
- Razonamiento multimodal imagen-texto, heredado del modelo base cargado con `AutoModelForImageTextToText`.
- Aprendizaje por refuerzo con recompensas relativas al grupo (GRPO) y regularizacion KL, aplicado a politicas de reparacion.
- Comportamiento de abstenccion entrenado de forma explicita, orientado a mitigar la fragilidad de abstenccion bajo RL.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se declaran idiomas.
- Modo thinking, vision o audio: no disponible; el base es de tipo imagen-texto pero no se detallan capacidades adicionales.

## Casos de uso

- Investigacion en RL para generacion de codigo: los adaptadores sirven como referencia reproducible para estudiar fuga de evaluador y fragilidad de abstenccion en politicas entrenadas con GRPO-KL sobre tareas de reparacion de programas.
- Reparacion automatizada de scripts de Blender: el modelo puede recibir un script 3D defectuoso y una descripcion del fallo para proponer una version corregida, aprovechando el dominio de entrenamiento en programas de Blender.
- Evaluacion auditable de pipelines de RL: el par de adaptadores (SFT ciega y GRPO-KL final) permite comparar el efecto del entrenamiento por refuerzo sobre la misma inicializacion y con una referencia congelada.
- Generacion asistida de geometria y escenas 3D: al estar orientado a codigo de Blender, puede emplearse para producir scripts que construyan o modifiquen escenas a partir de instrucciones en lenguaje natural, siempre que el modelo base aporte la capacidad multimodal.
- Analisis de abstenccion en sistemas de reparacion: util para medir cuando el modelo decide no responder frente a cuando alucina una correccion, un aspecto critico en pipelines donde una reparacion erronea es peor que una abstenccion.
- Reproduccion de experimentos academicos: junto con el repositorio companion y el sandbox con Blender 5.0.1, permite replicar los resultados del trabajo sobre politicas ciegas a metricas.
- Prototipado de asistentes para artistas tecnicos: como punto de partida para experimentar con reparacion de scripts en entornos de produccion 3D, aunque no se recomienda su uso directo en produccion sin validacion adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Los adaptadores suman unos 156 MB por fichero en safetensors; el consumo dominante proviene del modelo base de 4B, que en precision completa requiere del orden de 8-16 GB y en cuantizacion de 4 bits puede situarse en torno a 3-5 GB, cifras estimadas y no confirmadas en la informacion proporcionada.
- GPU recomendadas: no disponible. Por el tamano del base (4B), cabria esperar ejecucion en GPUs consumer de gama alta como RTX 4090 o RTX 3090, pero no se documenta.
- Cabe en GPU consumer: no confirmado; depende de la cuantizacion del modelo base, no especificada.
- Opciones de despliegue: carga mediante `peft.PeftModel.from_pretrained` junto con `transformers` (`AutoModelForImageTextToText` y `AutoProcessor`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Requisito adicional de entorno: Blender 5.0.1 para el sandbox de evaluacion.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas del modelo base en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas de la misma categoria. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Blender-RSI (adaptadores sobre code-any-shape-4b) | 38,99 M entrenables por adaptador; base 4B segun nombre | no disponible | Apache-2.0 | Hugging Face, 0 descargas |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Artefacto de investigacion: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni idiomas especificados; no hay evidencia de validacion fuera del trabajo original.
- Dependencia estricta del modelo base: los adaptadores solo funcionan montados sobre `Dyfcalid/code-any-shape-4b` en la revision indicada; cualquier cambio de revision puede invalidar el comportamiento.
- Dependencia de entorno: el sandbox de evaluacion requiere Blender 5.0.1, lo que limita la reproducibilidad fuera de ese entorno.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion ni evaluaciones de fiabilidad; el propio trabajo aborda la fragilidad de abstenccion, lo que sugiere que el modelo puede fallar al abstenerse cuando deberia.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible; no se declaran idiomas ni longitud de contexto.
- Restricciones de licencia: los adaptadores son Apache-2.0, pero los datos CAS-600K/CAS-Bench y los activos de terceros no se redistribuyen y quedan sujetos a sus terminos upstream; el uso comercial puede verse condicionado por dichos terminos.
- Caveat para produccion: no se recomienda su despliegue directo en produccion sin evaluacion propia; se trata de una politica entrenada para un entorno de evaluacion concreto y ciego a metricas.

## Enlaces

- Hugging Face: https://huggingface.co/Qkaoru123/Blender-RSI
- Modelo base: https://huggingface.co/Dyfcalid/code-any-shape-4b
- Repositorio companion de entrenamiento, evaluacion y pruebas: no disponible (se menciona un GitHub release companion en la model card, sin URL)
- Paper: no disponible
- Demo: no disponible
