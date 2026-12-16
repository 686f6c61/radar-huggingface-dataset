# ramithuh/ablang2-webgpu

## Resumen

AbLang2-webgpu es un repositorio de pesos en formato safetensors preparados para su ejecución nativa en navegador mediante WebGPU. Contiene los modelos AbLang2 (`ablang2-paired`) y TCRLang (`tcrlang-paired`), dos modelos de lenguaje de proteínas de 12 capas y 44,8 millones de parámetros especializados en cadenas emparejadas de anticuerpos (cadena pesada y ligera) y de receptores de células T (cadenas alfa y beta), respectivamente. El trabajo original procede del Oxford Protein Informatics Group (oxpig) y este repositorio es una redistribución de terceros (autor `ramithuh`) que reempaqueta los pesos en fragmentos de como máximo 25 MB para su carga en el navegador.

La relevancia de esta ficha radica en que demuestra un caso de despliegue de modelos biológicos en el cliente: en lugar de ejecutar la inferencia en servidor, los pesos se cuantizan a int8 o fp16 y se cargan mediante WebGPU en Chromium con backend Vulkan. El autor reporta verificación frente al modelo original `ablang2.pretrained` con 43 de 43 pruebas superadas y errores relativos RMS del orden de 10^-6. No se trata de un modelo nuevo, sino de una conversión de formato y precisión del modelo upstream.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de 12 capas (modelo de lenguaje de proteínas enmascarado, emparejado) |
| Parámetros totales | 44,8 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 y fp16 |
| Idiomas soportados | no aplica (secuencias de aminoácidos; idiomas naturales no disponibles) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (fragmentos de <= 25 MB) |

## Arquitectura y entrenamiento

Los modelos subyacentes son AbLang2 y TCRLang, modelos de lenguaje de proteínas basados en transformer con 12 capas y 44,8 millones de parámetros, diseñados para representar secuencias emparejadas de anticuerpos (cadena pesada y ligera) y de receptores de células T (cadena alfa y beta). El repositorio no documenta el procedimiento de entrenamiento, el número de tokens, la composición del corpus ni si se aplicaron técnicas de ajuste como RLHF o DPO; esa información corresponde al trabajo original de oxpig y no está incluida en la model card de esta conversión.

La innovación técnica de este repositorio es de despliegue, no de arquitectura: los pesos se han reempaquetado en shards de safetensors de tamaño reducido (aproximadamente 44 MB en int8 y 86 MB en fp16 por modelo) para permitir su carga y ejecución en un navegador mediante WebGPU. La verificación reportada compara la salida del modelo convertido frente al `ablang2.pretrained` sin modificar, con un error relativo RMS máximo de 6,75e-6 en fp16 y 4,85e-6 en int8, y una comprobación cruzada con el anticuerpo Adalimumab (relRMS de 1,34e-6 en rescoring y 4,52e-7 en likelihood, con restauración exacta de CDRH3).

## Capacidades

- Representación y puntuación de secuencias emparejadas de anticuerpos (cadena pesada y ligera) mediante AbLang2.
- Representación y puntuación de secuencias emparejadas de receptores de células T (cadena alfa y beta) mediante TCRLang.
- Cálculo de verosimilitudes (likelihood) de secuencias de aminoácidos.
- Tareas de rescoring y restauración de regiones determinantes, como CDRH3, según la verificación reportada.
- Ejecución nativa en navegador con WebGPU (Chromium con backend Vulkan).
- Soporte de dos precisiones: int8 y fp16.
- No disponible: tool calling, function calling, razonamiento multi-paso, capacidades multilingües de lenguaje natural, visión o audio.

## Casos de uso

- Anotación de repertorios de anticuerpos en el navegador: un usuario puede cargar secuencias de cadenas pesada y ligera y obtener representaciones o puntuaciones sin enviar datos a un servidor, lo que resulta adecuado para datos biológicos sensibles o propietarios.
- Filtrado previo de candidatos terapéuticos: el modelo permite calcular verosimilitudes de secuencias candidatas en el cliente para descartar diseños improbables antes de pasar a validación experimental.
- Restauración de regiones CDR en pipelines de diseño: la verificación reportada incluye restauración exacta de CDRH3, lo que permite usar el modelo en tareas de completado o reconstrucción de regiones variables.
- Análisis de repertorios de receptores de células T: TCRLang cubre cadenas alfa y beta emparejadas, útil en estudios de inmunología de tumores o de respuesta a infecciones.
- Demos educativas y herramientas interactivas: al ejecutarse con WebGPU y pesos de aproximadamente 44 MB en int8, es viable integrarlo en aplicaciones web de visualización de proteínas sin infraestructura de backend.
- Prototipado rápido de pipelines bioinformáticos: investigadores pueden validar hipótesis sobre puntuación de secuencias en un portátil con GPU integrada antes de escalar a un entorno HPC con el modelo upstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la fidelidad numérica frente al modelo upstream: 43 de 43 pruebas superadas, relRMS máximo de 6,75e-6 en fp16 y 4,85e-6 en int8, y comprobaciones cruzadas con Adalimumab (relRMS de 1,34e-6 en rescoring, 4,52e-7 en likelihood y restauración exacta de CDRH3).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 44 MB en int8 y 86 MB en fp16 por modelo (según el tamaño de los shards reportados).
- GPU recomendadas: cualquier GPU con soporte WebGPU; el autor verificó en una NVIDIA GB10 con Chromium y backend Vulkan.
- Cabe en GPU de consumo: sí, el tamaño de pesos es muy reducido (menos de 100 MB), por lo que es viable en GPU integradas y dedicadas de gama baja con WebGPU.
- Opciones de despliegue: navegador con WebGPU (Chromium/Vulkan); para el modelo upstream, el repositorio oxpig/AbLang2 ofrece la vía de ejecución en Python.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AbLang2-webgpu (esta ficha) | 44,8 M | no disponible | BSD-3-Clause | Hugging Face, pesos safetensors para WebGPU |
| AbLang2 upstream (oxpig) | 44,8 M | no disponible | BSD-3-Clause | GitHub oxpig/AbLang2, ejecución en Python |
| TCRLang upstream | 44,8 M | no disponible | BSD-3-Clause | GitHub oxpig/AbLang2 (incluye TCRLang) |
| Otros modelos de lenguaje de proteínas (ESM-2, AntiBERTy) | no disponible en la información proporcionada | no disponible | no disponible | no disponible |

La comparativa se limita a las variantes del mismo modelo, ya que la información proporcionada no incluye datos de modelos alternativos de lenguaje de proteínas.

## Limitaciones y advertencias

- Es una conversión de terceros, no el repositorio oficial: el mantenimiento y la trazabilidad dependen del autor `ramithuh`, no de oxpig.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria independiente.
- La verificación se realizó en un único entorno (NVIDIA GB10 con Chromium y Vulkan); el comportamiento en otras GPU o navegadores no está documentado.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de contexto para este modelo en la información disponible.
- La licencia BSD-3-Clause permite uso comercial, pero exige mantener el aviso de copyright y la atribución a Tobias Hegelund Olsen y al Oxford Protein Informatics Group.
- El modelo está especializado en secuencias de anticuerpos y TCR; no es un modelo de lenguaje general y no debe usarse para tareas de texto en lenguaje natural.
- No hay información sobre el pipeline de inferencia ni sobre el formato de entrada esperado más allá de las etiquetas de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/ramithuh/ablang2-webgpu
- Repositorio upstream AbLang2: https://github.com/oxpig/AbLang2
- Referencia de commit upstream: `586af30` (OTS.Publication)
