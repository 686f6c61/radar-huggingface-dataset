# snow884/forbidden-peach-swindler

## Resumen

`forbidden-peach-swindler` es un LoRA de personaje (character LoRA) entrenado por el usuario snow884 sobre el modelo base Wan-AI/Wan2.2-T2V-A14B, un modelo de generacion de video texto-a-video (T2V) de la familia Wan 2.2. El adaptador esta asociado a la plataforma Forbidden Peach y modela al personaje "The Swindler Who Can't Lie", identificado mediante la palabra de activacion (trigger) `fpchr0swindler`.

El repositorio ocupa aproximadamente 0,6 GB e incluye los archivos correspondientes a los dos expertos de Wan 2.2 (low-noise y high-noise), un retrato y el video fuente utilizado para el entrenamiento. Se trata de un adaptador de bajo rango (LoRA) que no modifica los pesos del modelo base, sino que se carga sobre el mismo para condicionar la generacion de video hacia la apariencia del personaje.

Por su naturaleza, no es un modelo de lenguaje ni un modelo fundacional, sino un adaptador especializado para generacion de video. Su relevancia es limitada fuera del contexto de la plataforma Forbidden Peach y del ecosistema Wan 2.2: el repositorio no presenta descargas ni likes, y la informacion tecnica publicada es minima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Wan-AI/Wan2.2-T2V-A14B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Wan2.2-T2V-A14B es de tipo MoE con 14B por experto) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | no disponible (el repo contiene archivos de los expertos low-noise y high-noise de Wan 2.2) |

## Arquitectura y entrenamiento

El adaptador es un LoRA entrenado sobre Wan-AI/Wan2.2-T2V-A14B, un modelo texto-a-video de la familia Wan 2.2 que emplea una arquitectura de mezcla de expertos (MoE) con dos expertos diferenciados por nivel de ruido (high-noise y low-noise). El repositorio incluye archivos separados para ambos expertos, lo que indica que el LoRA se aplica de forma coordinada sobre las dos ramas del modelo base.

El entrenamiento se realizo sobre imagenes y video del personaje "The Swindler Who Can't Lie" alojados en la plataforma Forbidden Peach. El repositorio incluye un retrato y el video fuente empleados para el ajuste. No se dispone de informacion sobre el numero de pasos, el rango del LoRA, la tasa de aprendizaje, el dataset exacto ni si se aplicaron tecnicas adicionales de regularizacion o aumento de datos.

## Capacidades

- Generacion de video texto-a-video condicionada al personaje "The Swindler Who Can't Lie" mediante la palabra de activacion `fpchr0swindler`.
- Aplicacion sobre los dos expertos de Wan 2.2 (low-noise y high-noise), lo que permite integrarse en el flujo de inferencia estandar del modelo base.
- Consistencia de personaje en la generacion de video, al ser un LoRA de caracter entrenado con material visual especifico.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues, al no ser un modelo de lenguaje.
- No se documentan capacidades de vision, audio ni modos de razonamiento adicionales.

## Casos de uso

- Generacion de clips de video con el personaje "The Swindler Who Can't Lie": el LoRA se carga sobre Wan 2.2 y se activa con `fpchr0swindler` para producir escenas coherentes con la apariencia del personaje.
- Creacion de contenido narrativo en la plataforma Forbidden Peach: el adaptador esta disenado para el ecosistema de la plataforma y su pagina de LoRA asociada, por lo que encaja en flujos de creacion de historias o videos dentro de ese entorno.
- Prototipado de personajes para proyectos de video generativo: sirve como ejemplo de ajuste de bajo rango sobre Wan 2.2 para quien quiera replicar el proceso con otros personajes.
- Pruebas de integracion de LoRA en pipelines de Wan 2.2: el repositorio incluye los dos expertos, lo que permite validar la carga coordinada de adaptadores en arquitecturas MoE de difusion de video.
- Experimentacion en investigacion sobre personalizacion de modelos de video: util como caso de estudio de character LoRA en modelos T2V.
- Demostraciones y comparativas de fidelidad de personaje: el retrato y el video fuente incluidos permiten evaluar visualmente la fidelidad del adaptador frente al material original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende del modelo base Wan-AI/Wan2.2-T2V-A14B, no del LoRA (0,6 GB), que anade una sobrecarga minima.
- GPU recomendadas: no disponible. La inferencia de Wan 2.2 T2V A14B requiere habitualmente GPU de gama alta (A100, H100 o similares), pero no se documenta en la ficha.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible. El adaptador debe cargarse sobre el modelo base Wan 2.2 mediante el flujo de inferencia que soporte LoRA para dicho modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de informacion sobre adaptadores LoRA comparables de la misma plataforma ni sobre resultados que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- La licencia es "other": no se detallan los terminos, por lo que el uso comercial debe verificarse con el autor y con la licencia del modelo base Wan-AI/Wan2.2-T2V-A14B.
- El adaptador esta ligado a un personaje concreto de la plataforma Forbidden Peach; su uso fuera de ese contexto puede no ser relevante.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma, al no ser un modelo de lenguaje.
- El repositorio no presenta descargas ni likes, lo que sugiere un uso muy limitado y ausencia de validacion comunitaria.
- La informacion tecnica publicada es minima: no se especifican rango del LoRA, pasos de entrenamiento, dataset ni formato exacto de los pesos.
- El uso del adaptador depende de la disponibilidad y de la licencia del modelo base Wan 2.2; sin el, el LoRA no es funcional.
- La fecha de creacion del repositorio (2026-12-19) y la ausencia de datos de rendimiento impiden confirmar su calidad en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/snow884/forbidden-peach-swindler
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- Plataforma Forbidden Peach: https://forbiddenpeach.adamland.net
- Personaje "The Swindler Who Can't Lie": https://forbiddenpeach.adamland.net/browse/v/c9e9fee3-2e1c-4d61-af6a-0689016ae648
- Pagina del LoRA en Forbidden Peach: https://forbiddenpeach.adamland.net/browse/loras/4c58589b-a759-4cf2-923f-788d6f45cdde
