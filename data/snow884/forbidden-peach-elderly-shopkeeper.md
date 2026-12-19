# snow884/forbidden-peach-elderly-shopkeeper

## Resumen

`forbidden-peach-elderly-shopkeeper` es un LoRA de personaje entrenado por el usuario `snow884` sobre el modelo base `Wan-AI/Wan2.2-T2V-A14B`, un generador de video texto-a-video de la familia Wan 2.2. El adaptador se ha entrenado en la plataforma Forbidden Peach para el personaje "Elderly Shopkeeper" (tendero anciano), asociado a la obra "The Swindler Who Can't Lie". No es un modelo de lenguaje: es un adaptador de difusion para generacion de video, por lo que su evaluacion debe hacerse en terminos de fidelidad de personaje y coherencia temporal, no de razonamiento o codigo.

El repo ocupa 0,6 GB e incluye los pesos del LoRA en dos variantes (experto de bajo ruido y experto de alto ruido) que corresponden a la arquitectura de dos expertos de Wan 2.2, ademas de un retrato y el video fuente usados para el entrenamiento. La activacion del personaje se realiza mediante la palabra clave `fpchr1elderlysho`. La licencia es `other` y no se especifican idiomas ni pipeline en la metadata de Hugging Face.

Su relevancia es limitada y muy especifica: sirve como ejemplo de adaptador de bajo coste (0,6 GB) para fijar la identidad visual de un personaje concreto en un pipeline de generacion de video ya existente, sin necesidad de reentrenar el modelo base de 14B parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Wan-AI/Wan2.2-T2V-A14B (modelo de difusion texto-a-video con dos expertos, alto y bajo ruido) |
| Parametros totales | no disponible (pesos del adaptador en repo de 0,6 GB; el modelo base es Wan2.2-T2V-A14B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: modelo de difusion de video) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | other |
| Formato de pesos | no disponible (ficheros del repo, 0,6 GB; se mencionan expertos low-noise y high-noise) |

## Arquitectura y entrenamiento

El adaptador es un LoRA (Low-Rank Adaptation) aplicado sobre `Wan-AI/Wan2.2-T2V-A14B`. Wan 2.2 en su variante T2V-A14B emplea una arquitectura de difusion con dos expertos separados por nivel de ruido (high-noise y low-noise), y el repo proporciona ficheros para ambos, lo que permite aplicar el LoRA en las dos fases del proceso de denoising. No se detalla el rango del LoRA, la tasa de aprendizaje, el numero de pasos ni el tamano del dataset de entrenamiento.

El entrenamiento se realizo sobre la plataforma Forbidden Peach para el personaje "Elderly Shopkeeper" de la obra "The Swindler Who Can't Lie". El repo incluye un retrato y el video fuente, lo que sugiere un entrenamiento a partir de material visual de referencia del personaje. No se indica si se uso regularizacion, captions detallados ni tecnicas como DreamBooth o LoRA clasico. La unica innovacion destacable es la doble variante de expertos, necesaria para que el adaptador funcione correctamente en todo el rango de ruido de Wan 2.2.

## Capacidades

- Generacion de video texto-a-video condicionada por el LoRA, fijando la apariencia del personaje "Elderly Shopkeeper".
- Activacion del personaje mediante la palabra clave `fpchr1elderlysho`.
- Compatible con los dos expertos de Wan 2.2 (low-noise y high-noise) mediante los ficheros incluidos.
- No es un modelo de lenguaje: no soporta generacion de texto, codigo, matematicas ni tool calling.
- No se documentan capacidades de vision, audio, agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles (los prompts dependen del modelo base Wan 2.2).

## Casos de uso

- Produccion de escenas con un personaje recurrente: usar el LoRA junto con Wan2.2-T2V-A14B para generar clips donde el tendero anciano mantenga una apariencia consistente entre tomas, algo critico en narrativa serializada.
- Prototipado de storyboards: generar rapidamente planos de prueba del personaje para validar vestuario, edad y expresividad antes de pasar a produccion con mayor presupuesto.
- Contenido derivado de la obra "The Swindler Who Can't Lie": crear material promocional o escenas adicionales coherentes con el personaje original usando el retrato y el video fuente como referencia.
- Iteracion de guion visual: combinar el trigger `fpchr1elderlysho` con prompts de escena para explorar variaciones de entorno (tienda, calle, interior) manteniendo la identidad del personaje.
- Integracion en pipelines de generacion de video por lotes: al ser un adaptador de 0,6 GB, puede cargarse y descargarse dinamicamente sobre el modelo base en un servidor de inferencia para alternar entre personajes.
- Fine-tuning de un personaje secundario: el LoRA sirve como plantilla para entrenar otros personajes de la misma obra sobre el mismo base model, reutilizando la infraestructura de Forbidden Peach.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un LoRA de personaje para generacion de video, no aplican benchmarks estandar de LLM (MMLU, HumanEval, GSM8K) y no se proporcionan metricas de calidad visual, FVD, CLIP score ni evaluaciones humanas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el LoRA en si; depende del modelo base Wan2.2-T2V-A14B (14B parametros), que requiere GPUs de gama alta para generacion de video.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del base model, se espera necesitar GPUs de datacenter (A100, H100) o consumer de gama alta con cuantizacion, pero no se confirma.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: no disponibles; el LoRA se aplica sobre el pipeline de Wan 2.2, no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM, no a difusion de video).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| snow884/forbidden-peach-elderly-shopkeeper | LoRA de personaje sobre Wan2.2-T2V-A14B | no disponible (repo 0,6 GB) | no aplica | other | Hugging Face, 0 descargas, 0 likes |
| Wan-AI/Wan2.2-T2V-A14B | Modelo base texto-a-video | 14B (segun nombre) | no aplica | no disponible en esta ficha | Hugging Face (modelo base) |
| Otros LoRA de personaje en Forbidden Peach | LoRA de personaje | no disponible | no aplica | no disponible | Plataforma Forbidden Peach |

No se dispone de datos de rendimiento ni de otros LoRA comparables en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Licencia `other`: no se detallan los terminos; es imprescindible revisar la licencia del modelo base Wan2.2-T2V-A14B y las condiciones de Forbidden Peach antes de cualquier uso comercial.
- Modelo muy especializado: solo reproduce el personaje "Elderly Shopkeeper"; no sirve para otras tareas.
- Sin metricas de calidad publicadas: no hay evidencia de fidelidad del personaje, coherencia temporal ni robustez ante prompts fuera de distribucion.
- Dependencia total del modelo base: el rendimiento real depende de Wan2.2-T2V-A14B y de su pipeline de inferencia, no documentado aqui.
- Riesgo de sobreajuste al video fuente: al entrenarse con material limitado (un retrato y un video), puede degradar la variedad de poses y expresiones.
- Sin informacion sobre sesgos, idiomas de prompt ni restricciones de contenido mas alla de la licencia.
- Repo con 0 descargas y 0 likes: no hay validacion comunitaria ni soporte.
- El trigger `fpchr1elderlysho` es obligatorio para activar el personaje; su omision produce generaciones sin el.

## Enlaces

- Hugging Face: https://huggingface.co/snow884/forbidden-peach-elderly-shopkeeper
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- Plataforma Forbidden Peach: https://forbiddenpeach.adamland.net
- Pagina del LoRA en Forbidden Peach: https://forbiddenpeach.adamland.net/browse/loras/39d4f08e-47d4-40cf-b536-d7ae8ce37c51
- Obra "The Swindler Who Can't Lie": https://forbiddenpeach.adamland.net/browse/v/c9e9fee3-2e1c-4d61-af6a-0689016ae648
