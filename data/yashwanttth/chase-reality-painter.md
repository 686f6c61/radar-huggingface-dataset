# yashwanttth/chase-reality-painter

## Resumen

Chase Reality Painter es un conjunto de pesos LoRA y adaptadores para SD-Turbo (`stabilityai/sd-turbo`) diseñado para convertir un "andamio" renderizado (RGB, profundidad y semántica) en un fotograma fotorrealista de conducción en un solo paso. Lo desarrolla el usuario `yashwanttth` como parte de Chase, un visor de código abierto para el conjunto de datos Argoverse 2, orientado a conducción autónoma. El modelo no es una red completa: es un fine-tuning de SD-Turbo con LoRA de rango 16 en el UNet, LoRA de rango 4 en el decodificador VAE, `conv_in` ampliado con 12 canales de condición y atención de referencia, entrenado sobre andamios de Argoverse 2.

Su relevancia es práctica: permite generar vistas fotorrealistas de escenas de tráfico a partir de geometría y semántica ya conocidas, lo que resulta útil para aumentación de datos, validación visual de reconstrucciones 3D y depuración de pipelines de percepción. Al estar construido sobre SD-Turbo, hereda la inferencia en un solo paso y un coste computacional bajo. El repositorio ocupa 0,1 GB y contiene únicamente los pesos modificados (`painter.safetensors`, `taesd.safetensors`, `null.safetensors`); el UNet y el VAE base se descargan de `stabilityai/sd-turbo` y el config de TAESD de `madebyollin/taesd`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet + VAE (difusión, base SD-Turbo) con LoRA y atención de referencia |
| Parametros totales | no disponible (pesos LoRA: rango 16 en UNet, rango 4 en decodificador VAE) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, sin contexto textual variable; usa embedding de prompt vacío) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen; sin prompt textual en inferencia) |
| Licencia | Stability AI Community License (uso gratuito para investigación, no comercial y comercial por debajo de 1.000.000 USD de ingresos anuales; registro obligatorio para uso comercial) |
| Formato de pesos | safetensors (`painter.safetensors`, `taesd.safetensors`, `null.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte de SD-Turbo, un modelo de difusión de un solo paso, y lo adapta mediante LoRA: rango 16 en el UNet y rango 4 en el decodificador del VAE. Además, se amplía `conv_in` con 12 canales de condición para inyectar el andamio de entrada (RGB, profundidad y semántica) y se añade atención de referencia. El fine-tuning se realizó sobre andamios del conjunto Argoverse 2, orientados a escenas de conducción.

El repositorio incluye tres ficheros: `painter.safetensors` (los pesos modificados), `taesd.safetensors` (un TAESD destilado a los latentes y la salida del decodificador del painter, para decodificación rápida) y `null.safetensors` (el embedding de texto del prompt vacío de SD-Turbo y el `alphas_cumprod` del scheduler). No se incluyen el UNet ni el VAE base de SD-Turbo ni el config de TAESD; Chase los descarga de `stabilityai/sd-turbo` y `madebyollin/taesd` en commits fijados. No se han publicado detalles sobre número de tokens, composición del dataset de entrenamiento ni uso de RLHF o DPO.

## Capacidades

- Generación de imágenes fotorrealistas de escenas de conducción a partir de un andamio renderizado (RGB, profundidad y semántica).
- Traducción imagen-a-imagen en un solo paso (herencia de SD-Turbo), sin necesidad de prompt textual.
- Condicionamiento geométrico y semántico mediante los 12 canales añadidos en `conv_in`.
- Atención de referencia para mantener coherencia entre el andamio y el fotograma generado.
- Decodificación rápida mediante TAESD destilado.
- Integración con el visor Chase (Argoverse 2) como "Reality View".
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un modelo exclusivamente de imagen.

## Casos de uso

- Aumentación de datos para percepción: generar fotogramas fotorrealistas a partir de andamios de Argoverse 2 para ampliar datasets de entrenamiento de detectores y segmentadores con variaciones visuales controladas por la geometría y la semántica de entrada.
- Validación visual de reconstrucciones 3D: comparar el render del andamio con la salida fotorrealista para detectar errores de calibración, oclusiones mal modeladas o etiquetas semánticas incoherentes.
- Depuración de pipelines de conducción autónoma: inspeccionar cómo se vería una escena reconstruida en condiciones fotorrealistas antes de desplegar un módulo de percepción o planificación.
- Simulación y visualización interactiva en Chase: ofrecer la "Reality View" dentro del visor para que investigadores exploren escenas de Argoverse 2 con apariencia realista sin salir de la herramienta.
- Prototipado de gemelos digitales de tráfico: convertir mapas y trayectorias renderizadas en imágenes realistas para presentaciones, demos o evaluación cualitativa de algoritmos.
- Generación de material para documentación técnica: producir ilustraciones realistas de escenarios de conducción a partir de andamios sintéticos, útil en informes y publicaciones.
- Investigación en difusión condicionada: servir como referencia reproducible de fine-tuning LoRA sobre SD-Turbo con canales de condición extra y atención de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Al estar basado en SD-Turbo con LoRA y decodificación TAESD, se espera un consumo propio de un modelo de difusión de un solo paso de tamaño SD, pero no se han publicado cifras concretas.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible (no se especifica).
- Opciones de despliegue: la model card indica su uso dentro de Chase (descarga desde Settings > Reality painter > Download, o colocando los ficheros en `reality/plans` y siguiendo `ml/reality_view/README.md`). No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión de este tipo. La librería declarada es `diffusers`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chase Reality Painter | LoRA + adaptadores sobre SD-Turbo (imagen-a-imagen, 1 paso) | no disponible (LoRA r16 UNet, r4 VAE) | no aplica | Stability AI Community License | Hugging Face (repo de 0,1 GB) |
| stabilityai/sd-turbo | Difusión texto-a-imagen / imagen-a-imagen, 1 paso | no disponible en la información | no aplica | Stability AI Community License | Hugging Face |
| madebyollin/taesd | Autoencoder destilado para decodificación rápida | no disponible en la información | no aplica | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: los pesos derivan de SD-Turbo y se rigen por la Stability AI Community License; el uso comercial por encima de 1.000.000 USD de ingresos anuales requiere acuerdo con Stability AI, y los usuarios comerciales deben registrarse.
- `taesd.safetensors` deriva tanto de TAESD (MIT) como del decodificador del painter, por lo que se le aplica la misma licencia que al resto.
- El modelo está especializado en escenas de conducción de Argoverse 2; su generalización a otros dominios o datasets no está documentada.
- No hay prompt textual en inferencia (se usa el embedding del prompt vacío), por lo que no se puede guiar la generación mediante lenguaje natural.
- Riesgo de alucinación visual: al ser un modelo generativo, puede introducir objetos o texturas no presentes en el andamio de entrada.
- No se han publicado evaluaciones cuantitativas (FID, LPIPS, etc.) ni análisis de sesgos.
- Requiere descargar el UNet y el VAE base de `stabilityai/sd-turbo` y el config de TAESD de `madebyollin/taesd` en commits fijados; el repositorio por sí solo no es autosuficiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso comunitario.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/yashwanttth/chase-reality-painter
- Modelo base: https://huggingface.co/stabilityai/sd-turbo
- TAESD: https://huggingface.co/madebyollin/taesd
- Licencia (referenciada en la model card): `LICENSE.md` dentro del repositorio
- Atribuciones y cambios: `NOTICE` dentro del repositorio
- Documentación de uso en Chase: `ml/reality_view/README.md` en el código fuente de Chase (no se proporciona URL en la información disponible)
