# Tbs4y/LivePortrait-ONNX

## Resumen

LivePortrait-ONNX es una conversión a formato ONNX de las redes del modelo LivePortrait (KwaiVGI, licencia MIT), orientada a ejecutar reanimación facial (reenactment) en el navegador o en CPU sin GPU. El repositorio lo mantiene el usuario Tbs4y bajo licencia MIT y contiene cuatro grafos ONNX empaquetados como ficheros `.lpq.zst` con pesos cuantizados a 8 bits y compresión Zstandard. El tamaño total del repositorio es de 0,1 GB.

El paquete cubre la cadena completa de LivePortrait: extracción de apariencia y movimiento (`face-reader.lpq.zst`), deformación de la cara (`face-motion.lpq.zst`), generación de imagen con SPADE (`face-painter.lpq.zst`) y redes de reorientación ocular y costura (`face-moves.lpq.zst`). La conversión no es una exportación directa: aplica formulación de Winograd F(4x4, 3x3) para convoluciones 3x3, descompone convoluciones 3D en 2D y evalúa la máscara de movimiento en filas y columnas alternas, de modo que la inferencia es más barata manteniendo los pesos oficiales.

La relevancia de esta conversión es práctica: permite integrar la reanimación facial de LivePortrait en aplicaciones web mediante ONNX Runtime Web, sin depender de CUDA ni de Python, algo útil para demos interactivas, filtros de vídeo en cliente y prototipos de bajo coste. Al no incluir el detector de caras de InsightFace (no comercial), el repositorio se puede usar con licencia MIT siempre que la detección previa se resuelva con un componente propio o compatible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes de LivePortrait (extractor de apariencia y movimiento, red de warping, generador SPADE, retargeting ocular y stitching) exportadas a ONNX; conversiones Winograd F(4x4,3x3), 3D a 2D |
| Parametros totales | no disponible (repositorio de 0,1 GB en formato comprimido) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (modelo imagen-imagen) |
| Tipos de cuantizacion | Pesos a 8 bits con una escala por bloque de 64; ficheros empaquetados con Zstandard, descomprimibles a ONNX con pesos de 32 bits mediante `conversion/pack-int8.py --unpack` |
| Idiomas soportados | no disponible (no es un modelo de texto) |
| Licencia | MIT (pesos oficiales de LivePortrait, licencia MIT); excluye los modelos de deteccion facial de InsightFace |
| Formato de pesos | ONNX empaquetado en `.lpq.zst` (INT8 + Zstandard) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: convierte a ONNX los pesos oficiales de LivePortrait. El pipeline consta de cuatro etapas. `face-reader` procesa una imagen de entrada de 1x3x256x256 en rango 0-1 y devuelve un volumen de apariencia y un vector de pose de 21 puntos con expresión, pitch, yaw, roll en grados, desplazamiento y escala. `face-motion` aplica warping sobre ese volumen con los vectores `still` y `moved` (1x21x3) y produce `drawing`, `flow` y `seen`. `face-painter` es el generador SPADE que sintetiza una imagen de salida de 1x3x512x512. `face-moves` agrupa las redes de retargeting ocular y de costura, tomando entradas `eyes` (1x66) y `pair` (1x126) y devolviendo `close` y `settle`.

La optimización técnica se centra en reducir coste de cómputo sin reentrenar: las convoluciones 3x3 se expresan como Winograd F(4x4, 3x3), las convoluciones 3D se reformulan como 2D y la máscara de movimiento se evalúa en filas y columnas alternas. La matriz `wino` (36x9, constante `GG` en `conversion/living_face.py`) se pasa como entrada para calcular las capas ampliadas de forma incremental y evitar mantener todos los pesos descomprimidos en memoria. No se detallan datos de entrenamiento, número de tokens ni fases de RLHF/DPO porque se reutilizan los pesos de LivePortrait original.

## Capacidades

- Reanimación facial imagen-a-imagen: transfiere la pose, expresión y movimiento ocular de un vídeo o imagen conductora a una imagen fuente.
- Detección y codificación de pose facial implícita: el extractor devuelve 21 puntos con expresión, pitch, yaw, roll, desplazamiento y escala.
- Warping geométrico y generación de imagen a 512x512 mediante generador SPADE.
- Retargeting ocular y stitching para integrar la región ocular en la cara generada.
- Ejecución en CPU y navegador mediante ONNX Runtime Web (no requiere CUDA).
- Desempaquetado a ONNX estándar con pesos de 32 bits para uso en otros runtimes ONNX.
- No soporta generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Filtros de vídeo en cliente: ejecutar la cadena ONNX en ONNX Runtime Web para animar una foto con la expresión del usuario desde el navegador, sin enviar vídeo a un servidor.
- Demos interactivas de robótica o avatares: usar el vector de pose de 21 puntos para controlar un avatar 2D o un rig facial en tiempo real sobre CPU.
- Prototipado de investigación en reanimación facial: inspeccionar y sustituir etapas individuales (`face-motion`, `face-painter`) en un pipeline ONNX reproducible.
- Aplicaciones de videollamada con privacidad: aplicar la conversión completa en local para evitar salida de datos biométricos a la nube.
- Integración en apps móviles o embebidas: el formato `.lpq.zst` con INT8 por bloques de 64 reduce la huella en disco y memoria, útil en dispositivos con 0,1 GB de almacenamiento disponible para el modelo.
- Tests de regresión de exportación: comparar la salida de los grafos optimizados (Winograd, 3D a 2D) frente a los `.pth` oficiales para validar fidelidad de la conversión.
- Edición creativa por lotes en servidor: ejecutar los ONNX con un runtime ONNX generalista para animar retratos en colas de renderizado sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ejecutarse en CPU/ONNX Runtime Web no requiere VRAM dedicada. El repositorio ocupa 0,1 GB comprimido en `.lpq.zst`.
- GPU recomendadas: no aplica de forma obligatoria; cualquier GPU con soporte ONNX Runtime puede acelerar la ejecución, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, al estar diseñado para CPU y navegador; no se detallan requisitos de VRAM por etapa.
- Opciones de despliegue: ONNX Runtime (incluido ONNX Runtime Web), con desempaquetado previo con `conversion/pack-int8.py --unpack`; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo imagen-imagen).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| LivePortrait-ONNX (Tbs4y) | Reanimación facial ONNX INT8 | Imagen 256x256 de entrada, 512x512 de salida | MIT | Hugging Face, 0 descargas, 0 likes |
| LivePortrait (KwaiVGI) | Reanimación facial original en PyTorch | Imagen 256x256 de entrada, 512x512 de salida | MIT | Hugging Face, repositorio oficial |
| Detectores de InsightFace | Detección facial auxiliar | no aplica | No comercial | Requeridos por LivePortrait original, no incluidos en este repo |

No se dispone de datos de benchmarks para comparar rendimiento numérico entre alternativas.

## Limitaciones y advertencias

- Los pesos proceden de LivePortrait y se redistribuyen bajo MIT; los modelos de detección facial de InsightFace usados por el flujo original no son de uso comercial y no están incluidos en este repositorio.
- El repositorio tiene 0 descargas y 0 likes y se creó el 2026-12-27, por lo que no hay evidencia pública de validación comunitaria de la fidelidad de la conversión.
- Las optimizaciones (Winograd F(4x4,3x3), 3D a 2D, máscara en filas/columnas alternas) pueden introducir diferencias numéricas frente a los pesos `.pth` originales; no se publican métricas de error.
- La cuantización INT8 por bloques de 64 puede degradar la calidad de la imagen generada; no se documenta el impacto.
- El pipeline no incluye detección facial; el usuario debe aportar el recorte y alineación de la cara antes de llamar a `face-reader`.
- Es un modelo imagen-imagen sin capacidades de texto, razonamiento ni multilingües; no debe evaluarse con benchmarks de LLM.
- No se especifican requisitos de memoria ni latencias, lo que dificulta planificar despliegues en producción.
- Riesgo de uso indebido en deepfakes: no se incluyen salvaguardas ni marcas de agua en los grafos.

## Enlaces

- Hugging Face: https://huggingface.co/Tbs4y/LivePortrait-ONNX
- Modelo base LivePortrait (KwaiVGI): https://huggingface.co/KwaiVGI/LivePortrait
- Repositorio de conversión citado en la model card: `conversion/living_face.py` y `conversion/pack-int8.py` (dentro del repositorio de Hugging Face)
