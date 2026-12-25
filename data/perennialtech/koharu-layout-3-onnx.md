# perennialtech/koharu-layout-3-onnx

## Resumen

koharu-layout-3-onnx es la exportación a ONNX del modelo de análisis de maquetación de página `mayocream/koharu-layout-3-rc` (variante `apexM7`, revisión `7967b2ae8d6a79de0b21ca0181f163f274b33b1b`), publicada por el usuario perennialtech. El modelo resuelve tareas de comprensión de la estructura de una página (detección de regiones de texto, líneas y capas de tinta/detalle) y está empaquetado en cuatro subgrafos secuenciales pensados para ONNX Runtime y TensorRT-RTX.

La relevancia de esta publicación es de despliegue: no añade pesos nuevos, sino que trocea el pipeline en etapas encadenables para buckets de aspecto estático y decodificación de página completa por tiras (strip-tiled). Se ofrecen dos variantes de precisión, `bf16` (Ampere, SM 8.0+) y `fp16` (Turing, SM 7.5+), con un tamaño de repositorio de 1,5 GB.

La arquitectura combina un backbone `ConvNeXt-Tiny` con un `ViT-L/16`, un detector del estilo `RT-DETRv4`/`D-FINE`, decodificadores `BiRefNet-V2` para la máscara de tinta y un refinamiento `ViTMatte Detail`. Los pesos derivan de DINOv3, por lo que la licencia aplicable es la DINOv3 License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de vision hibrido: backbone ConvNeXt-Tiny + ViT-L/16, detector RT-DETRv4/D-FINE, decodificador BiRefNet-V2, cabeza de refinamiento ViTMatte Detail |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision; buckets de aspecto recomendados: 1536x1088, 1088x1536, 1280x1280, 1536x768, 864x1536) |
| Tipos de cuantizacion | bf16 (Ampere/SM 8.0+), fp16 (Turing/SM 7.5+, con residuales ViT y LayerNorm en fp32) |
| Idiomas soportados | no disponible |
| Licencia | DINOv3 License (licencia "other") |
| Formato de pesos | ONNX (4 subgrafos por variante: encode-detect, ink-coarse, ink-strip, detail) |

## Arquitectura y entrenamiento

El modelo se organiza como un pipeline de cuatro etapas exportadas a ONNX: `encode-detect`, que ejecuta el backbone (`ConvNeXt-Tiny` + `ViT-L/16`), el detector (`RT-DETRv4`/`D-FINE`) y las cabezas MLP `Check` y `Letters`; `ink-coarse`, con el decodificador grueso `BiRefNet-V2` (strides 32..4) y el constructor de contexto `Detail`; `ink-strip`, decodificador de tiras a resolución completa (`inward_refs[4]` + `conv_out1`, halo = 8); y `detail`, cabeza de refinamiento `ViTMatte Detail` con BatchNorm plegada (página completa o 2 tiras horizontales, halo = 48).

La variante `fp16` mantiene en FP32 el residual y el LayerNorm del ViT, así como `vit.layer.0.mlp`, para evitar desbordamiento FP16 en el token de prefijo. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF/DPO; el origen de los pesos es DINOv3 según la licencia, con componentes de terceros BiRefNet-V2 y D-FINE.

## Capacidades

- Detección de regiones de maquetación en imágenes de página (bloques de texto, líneas plausibles mediante la cabeza `Letters`).
- Segmentación de tinta a resolución completa mediante decodificación por tiras con solapamiento controlado (halo explícito).
- Refinamiento de bordes mediante `ViTMatte Detail` para recortes limpios de texto/tinta.
- Validación interna con la cabeza `Check` integrada en la etapa de detección.
- Procesamiento de página completa o en dos tiras horizontales (etapa detail).
- Soporte de buckets de aspecto estático con relleno blanco derecho/inferior tras redimensionado con preservación de aspecto.
- Ejecución en ONNX Runtime y TensorRT-RTX.
- Capacidades multilingües: no disponibles (el modelo no procesa texto directamente).
- Tool calling, agentes y razonamiento multi-paso: no aplicable.

## Casos de uso

- Digitalización de documentos escaneados: encadenar los cuatro subgrafos ONNX para obtener máscaras de tinta limpias y regiones de texto sobre páginas a 1536x1088 o 1088x1536, adecuado para pipelines OCR previos al reconocimiento.
- Extracción de regiones para OCR en servidores con Ampere: la variante `bf16` aprovecha tensor cores sin pérdida de precisión respecto al checkpoint nativo.
- Despliegue en GPUs Turing (T4, RTX 20xx): la variante `fp16` con residuales FP32 permite ejecutar el pipeline completo en hardware sin soporte bf16.
- Procesado por lotes de páginas largas con tiras: la etapa `ink-strip` con halo 8 y `detail` con halo 48 permiten reconstruir máscaras a resolución completa limitando la memoria pico.
- Reducción de ruido de fondo en escaneos: la máscara de tinta generada por `BiRefNet-V2` puede usarse para limpiar páginas antes de archivado.
- Integración en aplicaciones de escritorio o edge con ONNX Runtime: el formato ONNX y los buckets fijos simplifican la compilación con TensorRT-RTX y el empaquetado de 1,5 GB.
- Segmentación de ilustraciones/maquetación en pipelines editoriales: la cabeza `Detail` (ViTMatte) produce recortes con bordes suavizados útiles para composición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con un repositorio de 1,5 GB repartido en dos variantes, cada variante ronda cientos de MB de pesos, pero la memoria de activaciones a 1536x1088 o 1280x1280 no está documentada.
- GPUs recomendadas: Ampere o superior (A100, H100, RTX 30xx/40xx) para `bf16` (SM 8.0+); Turing (T4, RTX 20xx, SM 7.5+) para `fp16`.
- GPU consumer: sí, variante `bf16` en RTX 30xx/40xx y `fp16` en RTX 20xx; no confirmado para GPUs sin soporte TensorRT-RTX.
- Opciones de despliegue: ONNX Runtime (CPU/GPU) y TensorRT-RTX; el resto (vLLM, llama.cpp, Ollama, TGI) no aplican a este modelo de visión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| koharu-layout-3-onnx | Vision (layout + matting) | no disponible | buckets hasta 1536x1088 | DINOv3 License | HF (repo actual) |
| mayocream/koharu-layout-3-rc | Vision (checkpoint nativo) | no disponible | no disponible | no disponible en la información | HF |
| BiRefNet-V2 | Segmentación saliente | no disponible | no disponible | según componente upstream | citado como componente |
| D-FINE | Detección | no disponible | no disponible | según componente upstream | citado como componente |

Nota: el resto de comparativas detalladas no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Licencia DINOv3: restringe el uso y la redistribución; revisar el texto verbatim en `licenses/DINOv3.md` antes de uso comercial.
- Incluye componentes de terceros con avisos propios (`BiRefNet-V2.txt`, `D-FINE-seg.txt`); es necesario cumplir también esos términos.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni idiomas declarados.
- Los buckets de aspecto son fijos: entradas fuera de las cinco resoluciones recomendadas requieren relleno/redimensionado y pueden degradar la calidad de detección.
- La variante `fp16` necesita el tratamiento especial en FP32 del ViT para evitar desbordamiento; usar configuraciones que lo omitan puede producir artefactos.
- No hay benchmarks publicados ni métricas de calidad en la información disponible; la evaluación en producción debe hacerse con datos propios.
- Riesgo de sesgo y alucinación: no evaluado en la información disponible; al ser un modelo discriminativo, el riesgo se traduce en falsos positivos/negativos de detección.
- Repositorio recién creado (0 descargas, 1 like en el momento de la consulta); sin señales de adopción ni soporte comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/perennialtech/koharu-layout-3-onnx
- Modelo origen: https://huggingface.co/mayocream/koharu-layout-3-rc
- Licencia DINOv3: https://huggingface.co/perennialtech/koharu-layout-3-onnx/blob/main/licenses/DINOv3.md
- Avisos BiRefNet-V2: https://huggingface.co/perennialtech/koharu-layout-3-onnx/blob/main/licenses/BiRefNet-V2.txt
- Avisos D-FINE: https://huggingface.co/perennialtech/koharu-layout-3-onnx/blob/main/licenses/D-FINE-seg.txt
