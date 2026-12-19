# snow884/forbidden-peach-the-statue-woman

## Resumen

`forbidden-peach-the-statue-woman` es un LoRA de personaje (character LoRA) publicado por el usuario snow884 en Hugging Face, entrenado sobre el modelo base de generación de vídeo texto-a-vídeo `Wan-AI/Wan2.2-T2V-A14B`. Su función es fijar la identidad visual de un personaje concreto, denominado "The Statue Woman", dentro de la plataforma Forbidden Peach, de modo que el modelo base genere vídeos coherentes con ese personaje al activar la palabra clave `fpchr0thestatuew`.

El repositorio incluye los adaptadores de ruido bajo y ruido alto (low-noise y high-noise experts) propios de la arquitectura de dos expertos de Wan 2.2, además de un retrato y el vídeo fuente empleados como referencia. El tamaño del repositorio es de 0,6 GB, coherente con un conjunto de pesos LoRA más material de muestra, no con un modelo completo.

Su relevancia es acotada: no es un modelo generalista, sino un artefacto de personalización para un pipeline de generación de vídeo concreto. Resulta útil para quien ya trabaje con Wan 2.2 T2V A14B y necesite reproducir un personaje consistente entre planos sin reentrenar el modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Wan-AI/Wan2.2-T2V-A14B; incluye expertos low-noise y high-noise |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | other |
| Formato de pesos | no disponible (el repositorio contiene los ficheros LoRA y material de muestra; no se detalla el formato) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo autónomo. Se aplica sobre `Wan-AI/Wan2.2-T2V-A14B`, un modelo de generación de vídeo texto-a-vídeo de Wan AI que emplea una arquitectura de dos expertos (high-noise y low-noise) para el proceso de difusión. El LoRA se distribuye en dos conjuntos de pesos, uno por experto, lo que permite inyectar el concepto de personaje en ambas fases del muestreo.

La model card indica que el entrenamiento se realizó sobre la plataforma Forbidden Peach para el personaje "Lady of the Tombstone", con la palabra de activación `fpchr0thestatuew`. No se especifican el número de pasos de entrenamiento, el dataset, la resolución de entrenamiento, el rango del LoRA ni si se aplicaron técnicas de regularización o aumento de datos. Tampoco se documenta el proceso de captura o curaduría del vídeo fuente más allá de su inclusión en el repositorio.

## Capacidades

- Personalización de identidad de personaje en generación de vídeo texto-a-vídeo con Wan 2.2 T2V A14B.
- Activación mediante la palabra clave `fpchr0thestatuew`.
- Compatibilidad con los dos expertos de Wan 2.2 (low-noise y high-noise).
- Reproducción de coherencia visual del personaje entre planos, limitada a lo que permita el modelo base.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- No dispone de capacidades multilingües declaradas ni de modo de pensamiento.
- Incluye un retrato y un vídeo fuente como referencias visuales del personaje.

## Casos de uso

- Producción de vídeo narrativo con personaje recurrente: aplicar el LoRA en un pipeline de Wan 2.2 para mantener la apariencia de "The Statue Woman" en varias escenas sin reentrenar el modelo base.
- Prototipado de storyboards: generar planos de prueba con el personaje antes de una producción mayor, usando el retrato incluido como referencia de consistencia.
- Creación de contenido para la plataforma Forbidden Peach: el LoRA está diseñado para integrarse en el ecosistema de esa plataforma y su flujo de personajes.
- Iteración de prompts de cámara y vestuario: al fijar la identidad del personaje, el esfuerzo de prompting se concentra en la puesta en escena y no en describir su apariencia.
- Generación de variaciones de escena para evaluación de coherencia: útil para comparar resultados entre los expertos low-noise y high-noise del modelo base.
- Integración en flujos de postproducción asistida: como capa de personalización sobre un pipeline T2V existente, sin cambiar la infraestructura de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende íntegramente del modelo base Wan 2.2 T2V A14B, no del LoRA.
- GPU recomendadas: no disponible; el requisito real lo marca Wan 2.2 T2V A14B.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el LoRA debe cargarse en el pipeline de inferencia de Wan 2.2 T2V A14B.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Licencia | Disponibilidad |
|---|---|---|---|---|
| snow884/forbidden-peach-the-statue-woman | LoRA de personaje para T2V | Wan-AI/Wan2.2-T2V-A14B | other | Hugging Face |
| Wan-AI/Wan2.2-T2V-A14B | Modelo base T2V | — | no disponible en esta ficha | Hugging Face |
| Otros LoRA de personaje sobre Wan 2.2 | LoRA de personaje para T2V | Wan-AI/Wan2.2-T2V-A14B | variable | no disponible |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La licencia es `other`: no se detallan los términos de uso comercial, por lo que debe revisarse el texto completo de la licencia antes de cualquier despliegue en producción.
- El LoRA solo funciona con el modelo base `Wan-AI/Wan2.2-T2V-A14B`; no es utilizable con otras arquitecturas.
- No hay información sobre sesgos, calidad de generación ni tasa de alucinación visual.
- La palabra de activación `fpchr0thestatuew` es obligatoria para invocar el concepto; sin ella el adaptador puede no tener efecto o introducir artefactos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria del resultado.
- No se documentan los datos de entrenamiento ni posibles restricciones de derechos sobre el personaje o el vídeo fuente.
- Al ser un adaptador de personalización, la calidad final depende del prompt, la resolución y la configuración de muestreo del pipeline de Wan 2.2.

## Enlaces

- Hugging Face: https://huggingface.co/snow884/forbidden-peach-the-statue-woman
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- Plataforma Forbidden Peach: https://forbiddenpeach.adamland.net
- Personaje "Lady of the Tombstone": https://forbiddenpeach.adamland.net/browse/v/557c2154-3ab8-4d3b-88b7-12877659e64a
- Página del LoRA en Forbidden Peach: https://forbiddenpeach.adamland.net/browse/loras/da2f6135-a887-4eba-906f-88636af04124
