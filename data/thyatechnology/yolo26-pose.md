# ThyaTechnology/yolo26-pose

## Resumen

YOLO26n-pose es un modelo de estimación de pose humana basado en la arquitectura YOLO26, exportado a formato ONNX para su despliegue en navegador mediante ONNX Runtime Web. Lo publica el usuario ThyaTechnology en Hugging Face como copia sin modificar del export ONNX de unileon-robotics, que a su vez deriva del modelo Ultralytics YOLO26. El modelo detecta hasta 17 puntos clave del cuerpo (keypoints COCO) por persona en una única imagen, junto con una puntuación de persona y la caja delimitadora asociada.

La variante "n" (nano) prioriza la eficiencia computacional, lo que permite ejecutarlo en dispositivos móviles dentro de una aplicación web de cámara en tiempo real. El modelo requiere non-maximum suppression (NMS) en la aplicación cliente, ya que el export no la incluye. Su relevancia radica en que ofrece una tubería de estimación de pose lista para producción en el navegador, sin infraestructura de servidor GPU, aunque con las limitaciones propias de un modelo nano y de la licencia AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (variante nano, "n") |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP32 (export dinámico ONNX); no se documentan otras |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (opset 12, export dinámico FP32) |

## Arquitectura y entrenamiento

Se trata de un detector de objetos de la familia YOLO26 en su variante nano, especializado en estimación de pose. La salida `output0` tiene forma `[1, 56, 8400]` para una entrada de `[1, 3, 640, 640]`: cada propuesta contiene centro x, centro y, ancho, alto, una puntuación de persona y 17 triples de coordenadas x, y y confianza (17 keypoints COCO). El export usa opset 12 de ONNX y es dinámico en FP32.

No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento ni si se aplicaron técnicas de RLHF o DPO (no aplica a un modelo de visión). El modelo card indica que es una copia sin modificar del export de unileon-robotics del modelo Ultralytics YOLO26, por lo que los detalles de entrenamiento corresponden al modelo upstream y no se documentan en esta ficha.

## Capacidades

- Detección de personas y estimación de 17 keypoints corporales COCO por persona en una imagen.
- Salida de caja delimitadora (centro x, centro y, ancho, alto) y puntuación de persona por propuesta.
- Ejecución en navegador mediante ONNX Runtime Web (demo móvil de Thya).
- Procesamiento de flujos de cámara con asignación de IDs de seguimiento por parte de la aplicación cliente (no del modelo).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No es un modelo multilingüe ni de generación de texto.
- No incluye NMS en el export; la aplicación debe aplicarla.

## Casos de uso

- **Aplicaciones web de fitness o rehabilitación en el navegador**: el modelo se ejecuta con ONNX Runtime Web sobre la cámara del dispositivo, permitiendo contar repeticiones o evaluar posturas sin enviar vídeo a un servidor, gracias a su tamaño nano y a la entrada fija de 640 × 640.
- **Demos interactivas de visión por computador en móvil**: la demo de Thya centra la imagen redimensionada en un lienzo negro de 640 × 640, preserva la relación de aspecto y pasa valores RGB normalizados entre 0 y 1, lo que facilita prototipos rápidos sin backend.
- **Análisis de postura en tiempo real con seguimiento de sesión**: la aplicación cliente asigna IDs de seguimiento locales a la sesión, útil para contar personas o seguir movimientos en una retransmisión de cámara, siempre que se acepte que los IDs pueden cambiar tras una oclusión.
- **Control gestual o de movimiento en interfaces web**: los 17 keypoints permiten mapear posiciones de brazos y piernas a acciones de interfaz, con la ventaja de que todo el cómputo ocurre en el cliente.
- **Investigación y evaluación de modelos de pose ligeros**: al ser un export ONNX reproducible con SHA-256 documentado, sirve como referencia para comparar latencia y precisión de variantes nano en dispositivos de borde.
- **Integración en pipelines de visión con NMS personalizada**: el formato de salida `[1, 56, 8400]` permite implementar NMS y filtrado de confianza a medida en el cliente, adaptando umbrales según la aplicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al ser un modelo nano en FP32 con entrada 640 × 640, el requisito es bajo, pero no se documenta una cifra concreta.
- GPU recomendadas: no disponible; el caso de uso documentado es ejecución en navegador con ONNX Runtime Web (CPU/GPU del dispositivo cliente).
- Cabe en GPU de consumo: no se documenta explícitamente, pero el despliegue previsto es en dispositivos móviles y navegadores, lo que sugiere que es viable en hardware de consumo.
- Opciones de despliegue: ONNX Runtime Web (documentado); otras opciones como vLLM, llama.cpp, Ollama o TGI no aplican a un modelo de visión ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26n-pose (este) | no disponible | no aplica | no disponible | AGPL-3.0 | Hugging Face (ONNX) |
| Ultralytics YOLO26 (upstream) | no disponible | no aplica | no disponible | AGPL-3.0 | Hugging Face / GitHub |
| unileon-robotics YOLO26-ONNX | no disponible | no aplica | no disponible | AGPL-3.0 | Hugging Face |

No se dispone de datos de benchmarks ni de parámetros para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Algunas articulaciones pueden estar ocultas y las poses parciales pueden ser incorrectas.
- Los IDs de seguimiento pueden cambiar tras una oclusión.
- El modelo no debe usarse para identificación de personas.
- El export no incluye NMS; la aplicación debe implementarla.
- La licencia AGPL-3.0 impone obligaciones de copyleft para uso comercial y distribución, incluido el código derivado.
- Es una copia sin modificar de un export de terceros; los detalles de entrenamiento y parámetros no están documentados en esta ficha.
- No es un modelo de lenguaje: no soporta texto, tool calling ni razonamiento multi-paso.
- El tamaño del repositorio se indica como 0.0 GB en los metadatos, lo que puede reflejar un problema de indexación; no se ha verificado el contenido real del archivo de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/ThyaTechnology/yolo26-pose
- Export ONNX de unileon-robotics: https://huggingface.co/unileon-robotics/YOLO26-ONNX/blob/e046fc5125ee6b579f1801f0b6df68a60b949c42/dynamic/yolo26n-pose.onnx
- Ultralytics YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
- Código fuente de Ultralytics: https://github.com/ultralytics/ultralytics
- Instrucciones de exportación: https://docs.ultralytics.com/modes/export/
- Demo móvil de Thya: https://demo.thya-technology.com/mobile/
