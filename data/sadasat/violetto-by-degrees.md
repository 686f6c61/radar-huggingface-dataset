# sadasat/violetto-by-degrees

## Resumen

Violetto by Degrees es un repositorio de pesos empaquetados para inferencia en navegador, desarrollado por el usuario sadasat. No se trata de un modelo nuevo ni reentrenado: es una redistribución de Limite-1B-Violetto de Paradigma, en su cuantización Q4_K_M producida por mradermacher, reorganizada en 137 bundles con descarga progresiva para ejecutar inferencia directamente en el dispositivo del visitante mediante un tutorial de navegador.

El empaquetado divide los 669.623.744 bytes del GGUF fuente en 2.531 packs disjuntos agrupados en ocho "grados" de descarga. El primer grado transfiere 65.772.574 bytes y responde una pregunta concreta; los ocho grados suman 581.895.302 bytes. Los bundles no son checkpoints GGUF ni Transformers ejecutables por sí mismos: el runtime del tutorial verifica cada bundle, dispersa los rangos solicitados sobre una imagen rellenada con ceros y ejecuta la inferencia localmente.

Su relevancia es metodológica más que de rendimiento: demuestra un esquema de descarga progresiva de pesos de un modelo de 1.000 millones de parámetros en el navegador, con verificación por SHA-256 y reconstrucción exacta del GGUF original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Limite-1B-Violetto; no se describe en la información proporcionada) |
| Parámetros totales | aproximadamente 1.000 millones (derivado del nombre Limite-1B-Violetto; no confirmado en la ficha) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (cuantización de origen, realizada por mradermacher) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Bundles propietarios `bank/<sha256>.bin` con rangos de un GGUF comprimidos con gzip; no son GGUF ejecutables individualmente |
| Tamaño del repo | 1,2 GB |
| GGUF fuente reconstruido | 669.623.744 bytes (SHA-256 `5be5ccafe0cbf21a0e0b4067d277ea99800c33288b5112718d9a53b99ec4ea64`) |
| Bundles activos | 137 bundles, 2.531 packs disjuntos, 8 grados de descarga |
| Bundles heredados | 124 bundles de la release anterior de seis grados (revisión `fd75a6d573e8326ffceb908154518d32f655ea6e`), no listados en el índice actual |
| Token embedding | Publicado como 593 páginas de 256 filas de tokens |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base. Lo que sí se detalla es el proceso de empaquetado: los pesos provienen de Limite-1B-Violetto de Paradigma, cuantizado a Q4_K_M por mradermacher, y el modelo no fue reentrenado. El autor indica explícitamente que "the packaging changed; the model was not retrained".

La innovación técnica está en el formato de distribución. El GGUF fuente se trocea en rangos comprimidos con gzip que se agrupan en packs y bundles; `bank/index.json` enumera los 137 bundles activos. El embedding de tokens se publica en 593 páginas de 256 filas, de modo que cada grado descarga únicamente las filas que sus preguntas leen o escriben. El tutorial verifica cada bundle antes de guardarlo, dispersa los rangos en una imagen rellenada con ceros y ejecuta la inferencia en el dispositivo del visitante. El procedimiento de reconstrucción está en `tools/reconstruct.py` y el método de selección de grados en `research/ladder/README.md`.

## Capacidades

- Inferencia local en navegador mediante descarga progresiva de pesos.
- Verificación de integridad por SHA-256 de cada bundle antes de su almacenamiento.
- Reconstrucción exacta del GGUF original a partir de los packs.
- Respuesta a preguntas concretas en cada grado de descarga (el primer grado responde una pregunta probada; los ocho grados completan el modelo).
- Capacidades generales del modelo base Limite-1B-Violetto: no disponibles en la información proporcionada.
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento: no disponible.

## Casos de uso

- Tutorial educativo de inferencia en navegador: el repositorio sirve como material para enseñar cómo trocear, verificar y reconstruir pesos de un LLM en el cliente, usando los 137 bundles y el runtime del tutorial.
- Demostración de descarga progresiva: un sitio web puede cargar el primer grado (65.772.574 bytes) para responder una pregunta concreta y ampliar grados según la interacción del usuario, reduciendo el tiempo hasta la primera respuesta.
- Evaluación de formatos de distribución de pesos: investigadores pueden usar `tools/reconstruct.py` para validar que la reconstrucción produce el SHA-256 esperado del GGUF fuente y estudiar el coste de la descarga parcial.
- Pruebas de inferencia en dispositivos sin GPU: al ejecutarse en el navegador del visitante, el modelo puede correr en equipos de consumo sin infraestructura de servidor.
- Archivado reproducible de releases: los 124 bundles heredados de la revisión `fd75a6d573e8326ffceb908154518d32f655ea6e` permiten que páginas fijadas a esa revisión sigan funcionando.
- Integración en aplicaciones web con presupuesto de ancho de banda limitado: la selección de grados permite ajustar la transferencia (de 65,8 MB a 581,9 MB) según las preguntas que deba responder la aplicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor advierte explícitamente que los grados parciales se demuestran sobre preguntas específicas y no se evalúan como modelos matemáticos de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo base es de aproximadamente 1.000 millones de parámetros en Q4_K_M (GGUF de 669.623.744 bytes), lo que orientativamente requiere menos de 1 GB de memoria para los pesos, aunque este dato no se confirma en la ficha.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el diseño apunta a inferencia en el navegador del visitante, cuyo backend concreto no se especifica.
- Opciones de despliegue: runtime del tutorial de Violetto by Degrees en navegador; el GGUF fuente puede emplearse con herramientas GGUF habituales una vez reconstruido, aunque no se documenta en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros modelos. Como referencia estructural, el modelo base es Limite-1B-Violetto de Paradigma en Q4_K_M de mradermacher, pero no se ofrecen datos de rendimiento para comparar.

## Limitaciones y advertencias

- Los bundles no son ejecutables por sí mismos: no son GGUF ni checkpoints de Transformers válidos de forma individual; requieren el runtime del tutorial para verificar, dispersar y ejecutar.
- Los grados parciales solo se han demostrado en preguntas concretas y no constituyen una evaluación de capacidades generales.
- El modelo no fue reentrenado; cualquier limitación del modelo base Limite-1B-Violetto se hereda.
- Los conteos de bytes (65.772.574 para el primer grado, 581.895.302 para los ocho) excluyen el runtime del navegador, por lo que la transferencia real es mayor.
- El índice actual no lista los 124 bundles heredados; existen solo para mantener operativas páginas fijadas a la revisión anterior.
- Idiomas soportados no disponibles; riesgo de alucinación y sesgos del modelo base no documentados en la información proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero debe atenderse el aviso de distribución (`NOTICE`) y citarse el informe técnico de Paradigma.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sadasat/violetto-by-degrees
- Proyecto y tutorial: https://github.com/sadasant/violetto-by-degrees
- Modelo base original: https://huggingface.co/paradigma-inc/limite-1b-violetto
- Cuantización GGUF de mradermacher: https://huggingface.co/mradermacher/limite-1b-violetto-GGUF/tree/aadad2620806b669ea81ac50f67749aacaed6d04
- Informe técnico (DOI): https://doi.org/10.48550/arXiv.2611.21646
