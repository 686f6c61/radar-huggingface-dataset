# thefynnbe/xenopus-stardist3d-nuclei

## Resumen

Xenopus StarDist 3D Nuclei es un modelo de segmentación de instancias de núcleos celulares en 3D, especializado en pilas confocales de epitelio mucociliar de *Xenopus* con marcaje fluorescente H2B-RFP. El modelo original fue desarrollado por V. Kapoor y colaboradores en el marco del trabajo de Tolonen et al. (Molecular Systems Biology, 2026) sobre morfodinámica unicelular en la diferenciación del epitelio mucociliar, y se basa en la arquitectura StarDist 3D de Weigert et al. (WACV 2020), que predice poliedros estrellado-convexos para la detección y segmentación de objetos en microscopía.

Esta ficha corresponde a un reempaquetado del modelo original `nuclei_xenopus_mari` (VollSeg) para el ecosistema bioimage.io, con exportación a ONNX con tamaño de entrada dinámico y post-procesamiento StarDist. El paquete lo generó un asistente de IA (Claude, Anthropic) por encargo de Fynn Beuttenmueller, sin revisión por parte de los autores originales. El modelo pesa 4,79 MB y se distribuye bajo licencia BSD 3-Clause.

Se trata de un modelo de visión por computador para bioimagen, no de un modelo de lenguaje: no genera texto ni razona, sino que produce etiquetas de instancia de núcleos a partir de un volumen 3D. Su relevancia radica en la reproducibilidad del pipeline (ONNX + bioimageio.core) y en la disponibilidad de un formato estándar para su uso en herramientas de análisis de imagen biológica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StarDist 3D (CNN con predicción de poliedros estrellado-convexos y supresión de no-máximos 3D); exportado a ONNX |
| Parametros totales | no disponible (tamaño del modelo: 4,79 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 3D con shape dinámico: z mínimo 8 paso 4, y/x mínimo 128 paso 8, 1 canal) |
| Tipos de cuantizacion | no disponible (exportación ONNX float32) |
| Idiomas soportados | en (metadatos; el modelo no procesa lenguaje) |
| Licencia | BSD 3-Clause |
| Formato de pesos | ONNX (empaquetado bioimageio; framework original Keras HDF5) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura StarDist 3D, una red neuronal convolucional que predice, para cada vóxel candidato, un poliedro estrellado-convexo que representa la forma del objeto, junto con un mapa de probabilidad de objeto. La salida se refina mediante supresión de no-máximos 3D para producir etiquetas de instancia (0 = fondo). La entrada es una pila confocal 3D monocanal de núcleos marcados con H2B-RFP, con tamaño de vóxel aproximado de 2,0 × 0,69 × 0,69 µm (z, y, x). El reempaquetado introduce un export ONNX con tamaño de entrada dinámico, lo que permite procesar volúmenes de dimensiones variables sin recompilar el grafo.

Los detalles de entrenamiento (número de tokens, composición del dataset, número de imágenes, aumentos de datos, uso de RLHF/DPO) no están disponibles en la información proporcionada; la model card indica explícitamente "missing" en la sección de datos de entrenamiento. El framework original de entrenamiento fue Keras HDF5. No se documentan innovaciones técnicas adicionales más allá de la exportación ONNX con post-procesamiento StarDist y el empaquetado conforme a bioimageio.spec >= 0.5.12.0.

## Capacidades

- Segmentación de instancias de núcleos celulares en volúmenes 3D de microscopía confocal de fluorescencia.
- Detección y separación de núcleos adyacentes mediante poliedros estrellado-convexos y NMS 3D.
- Procesamiento de pilas con tamaño de entrada dinámico (z variable en pasos de 4, y/x en pasos de 8).
- Salida de etiquetas de instancia en int32 con eje de canal unitario.
- Integración con `bioimageio.core` (Python) y la CLI `bioimageio` mediante el identificador de recurso del Hub.
- Compatibilidad con herramientas asociadas de bioimage.io (informes de compatibilidad publicados en la colección).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; no es un modelo generativo de texto.
- No dispone de modo thinking, visión 2D general, audio ni otras modalidades fuera de la microscopía 3D de núcleos.

## Casos de uso

- Análisis de morfodinámica nuclear en epitelio mucociliar de *Xenopus*: el modelo segmenta núcleos en pilas confocales H2B-RFP para cuantificar volúmenes y formas nucleares a lo largo de la diferenciación, tal como en el estudio de Tolonen et al. (2026).
- Seguimiento de linajes celulares en live imaging: al producir etiquetas de instancia por fotograma, se puede alimentar un pipeline de tracking temporal para estudiar divisiones y migraciones en el epitelio.
- Cuantificación de densidad y organización nuclear: las etiquetas permiten calcular número de núcleos por volumen, espaciado y patrones de empaquetamiento en tejido epitelial.
- Control de calidad de adquisición confocal: la comparación entre máscaras predichas y segmentación manual sirve para detectar desenfoque, deriva o artefactos en las pilas.
- Reproducibilidad de pipelines de bioimagen: al estar empaquetado como recurso bioimage.io con ONNX, se puede invocar desde `bioimageio.core` en scripts de análisis reproducibles y en la CLI.
- Integración en flujos de análisis de alto rendimiento: el tamaño de entrada dinámico y el bajo peso (4,79 MB) permiten procesar lotes de volúmenes en CPU/GPU sin recompilar el modelo.
- Docencia y prototipado en análisis de imagen biológica: sirve como ejemplo de modelo StarDist 3D empaquetado según el estándar bioimage.io para enseñar segmentación de instancias en 3D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo pesa 4,79 MB, por lo que la huella de pesos es mínima y el consumo vendrá dominado por el tamaño del volumen de entrada y las activaciones intermedias.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del modelo, cualquier GPU con soporte ONNX Runtime debería ser suficiente, pero no se documentan pruebas.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo, aunque no se confirma en la model card.
- Opciones de despliegue: `bioimageio.core` (Python) y CLI `bioimageio`; ONNX Runtime como backend de ejecución del grafo exportado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros / tamaño | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thefynnbe/xenopus-stardist3d-nuclei (este) | 4,79 MB | Volumen 3D dinámico (z≥8, y/x≥128) | Segmentación 3D de núcleos | BSD 3-Clause | Hugging Face Hub (bioimage.io) |
| KapoorLabs-Copenhagen/xenopus-stardist3d-nuclei-mari | no disponible | no disponible | Segmentación 3D de núcleos (modelo original VollSeg) | no disponible en la información | Hugging Face Hub |
| StarDist 3D genérico (Weigert et al., WACV 2020) | no disponible | Volúmenes 3D | Segmentación 3D de objetos | no disponible en la información | Publicación y código asociado |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo empaquetado por un asistente de IA y no revisado por los autores originales; la validez del export ONNX y del post-procesamiento no está avalada por ellos.
- Sesgos por protocolo de imagen: entrenado para confocal de fluorescencia con H2B-RFP y tamaño de vóxel concreto (≈2,0 × 0,69 × 0,69 µm); probable degradación con otras modalidades, marcajes o resoluciones.
- Sesgo por tipo celular y especie: limitado a núcleos de epitelio mucociliar de *Xenopus*; no se garantiza generalización a otros tejidos u organismos.
- Riesgo de generalización errónea a condiciones experimentales no vistas y de confiar en salidas sin validación.
- Riesgo de interpretación incorrecta de resultados (p. ej., fusiones o divisiones erróneas de núcleos adyacentes).
- No apto para fines diagnósticos según las advertencias típicas de la model card.
- Requiere validación en el conjunto de datos del usuario antes de uso en producción.
- Licencia BSD 3-Clause: permite uso comercial con obligaciones de atribución y sin aval implícito; conviene revisar los términos exactos.
- Datos de entrenamiento no documentados ("missing"), lo que dificulta evaluar cobertura y sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thefynnbe/xenopus-stardist3d-nuclei
- Modelo original VollSeg: https://huggingface.co/KapoorLabs-Copenhagen/xenopus-stardist3d-nuclei-mari
- Repositorio VollSeg: https://github.com/Kapoorlabs-CAPED/KapoorLabs-VollSeg
- Paper Tolonen et al., Mol Syst Biol 2026: https://www.doi.org/10.1038/s44320-026-00212-x
- Paper StarDist 3D (Weigert et al., WACV 2020): https://www.doi.org/10.1109/WACV45572.2020.9093435
- Documentación bioimageio.core: https://bioimage-io.github.io/core-bioimage-io-python/latest/get-started
- Informes de compatibilidad bioimage.io: https://bioimage-io.github.io/collection/latest/compatibility/#compatibility-by-resource
- Perfil del autor original: https://github.com/kapoorlab
