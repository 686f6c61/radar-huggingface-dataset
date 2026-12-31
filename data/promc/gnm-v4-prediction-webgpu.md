# promc/gnm-v4-prediction-webgpu

## Resumen

GNM v4 Prediction — WebGPU es una conversión empaquetada en SafeTensors de los modelos de predicción GLR y GMR de Google (GNM v4) para inferencia en navegador mediante WebGPU. No es un modelo de lenguaje: es un sistema de visión por computador para reconstrucción facial 3D, que predice puntos de referencia faciales (729 pares de coordenadas con sus varianzas) y geometría paramétrica de identidad y expresión a partir de recortes RGB de la cara.

El paquete lo mantiene el usuario `promc` e incluye tres variantes: GLR Edge XXS (FP32, entrada 448 × 448), GLR ViT-Large (FP16/FP32 mixto, 448 × 448) y GMR ViT-Large (FP16/FP32 mixto, 252 × 252 más intrínsecos de cámara). El repositorio ocupa 1,8 GB y se distribuye bajo Apache-2.0, manteniendo la atribución de los pesos originales de Google.

Su relevancia radica en que permite ejecutar reconstrucción facial 3D directamente en el navegador sin backend, con checkpoints específicos para el runtime Head Prediction y kernels WGSL, y sin reentrenamiento: conserva la arquitectura y la precisión mixta de los modelos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GNM v4: GLR (Edge XXS y ViT-Large) y GMR (ViT-Large) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada RGB de 448 × 448 o 252 × 252) |
| Tipos de cuantizacion | FP32 en GLR Edge XXS; almacenamiento mixto FP16/FP32 en GLR Large y GMR Large |
| Idiomas soportados | no disponible (no es un modelo de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | SafeTensors empaquetado para WebGPU (no es un state dict de PyTorch ni Transformers) |

## Arquitectura y entrenamiento

El paquete es una conversión independiente de los tres modelos TFLite oficiales de GNM v4 a ficheros SafeTensors y manifiestos específicos para el runtime Head Prediction. No hubo reentrenamiento: los pesos conservan la arquitectura original y el almacenamiento en precisión mixta. SafeTensors solo describe los bytes de los tensores; el grafo computacional y los kernels WGSL los aporta el runtime consumidor (`@bb-studio/head-prediction@0.1.0`).

GLR devuelve 729 pares de coordenadas de landmarks y 729 varianzas en el espacio de píxeles del recorte, a partir de una entrada RGB de 448 × 448 en Float32 HWC con valores crudos 0–255 y batch fijo de 1. GMR recibe un recorte RGB de 252 × 252 más una matriz intrínseca de cámara pinhole calibrada y transformada a coordenadas del recorte, y devuelve 253 coeficientes de identidad, 383 coeficientes de expresión, cuatro matrices de rotación 3×3 en orden row-major y tres valores de traslación. El exportador del repositorio GitHub convierte los modelos TFLite oficiales en los SafeTensors y manifiestos exactos, con revisiones upstream fijadas, digests de origen y comprobaciones de hash.

## Capacidades

- Predicción de landmarks faciales 2D: 729 pares de coordenadas con varianzas asociadas en el espacio del recorte.
- Reconstrucción de geometría facial paramétrica: coeficientes de identidad (253) y expresión (383).
- Estimación de pose: cuatro matrices de rotación 3×3 y vector de traslación (tres valores).
- Condicionamiento por cámara: GMR incorpora intrínsecos pinhole calibrados en coordenadas del recorte.
- Ejecución en navegador mediante WebGPU, con modos residente y en streaming para GLR Large en dispositivos con memoria GPU limitada.
- Verificación de integridad: manifiestos con diseños SHA-256 e inventario de release autenticado por el runtime antes de subir pesos.
- No cubre detección de cara, recorte/seguimiento, ajuste, assets de forma 3D ni retargeting de animación: quedan fuera del paquete.

## Casos de uso

- Reconstrucción facial 3D en navegador sin backend: el runtime WebGPU ejecuta GLR Edge XXS o GLR ViT-Large sobre recortes RGB de 448 × 448 y devuelve 729 landmarks con varianzas para visualización interactiva en cliente.
- Estimación de pose de cabeza para avatares: GMR devuelve cuatro matrices de rotación y traslación, adecuado para retargeting de animación si se combina con un pipeline externo.
- Efectos de realidad aumentada en web: filtros y superposiciones que necesitan landmarks faciales en tiempo real, ejecutados localmente sin enviar imágenes a un servidor.
- Aplicaciones de cámara en móvil: la cualificación de inferencia se realizó en REDMAGIC 8 Pro con WebGPU, lo que indica viabilidad en dispositivos de gama alta con soporte WebGPU.
- Edición facial paramétrica: los coeficientes de identidad y expresión de GMR permiten manipular parámetros de forma y expresión de forma interpretable.
- Verificación biométrica no identificativa (con advertencias de uso): extracción de geometría facial para comprobaciones de presencia o accesibilidad, siempre respetando las limitaciones de uso de los modelos originales.
- Herramientas de desarrollo y prototipado: integración con Vite y `examples/predict.ts`, con descarga selectiva de carpetas de modelo por CLI de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona `validation.md` con el alcance y resultados numéricos de la cualificación en WebGPU (DGX Spark y REDMAGIC 8 Pro), pero no incluye las cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 1,8 GB y cada carpeta de modelo se descarga por separado.
- GLR Edge XXS en FP32: la variante más ligera del paquete, pensada para dispositivos con recursos limitados.
- GLR Large y GMR Large: almacenamiento mixto FP16/FP32; GLR Large ofrece un modo `weightPolicy: 'streamed'` para memoria GPU reducida.
- GPU recomendadas: no disponibles; la cualificación se realizó con WebGPU en DGX Spark y REDMAGIC 8 Pro. El comportamiento depende de las características WebGPU, los límites de memoria y el driver.
- No requiere CUDA ni PyTorch: la ejecución es vía WebGPU en navegador.
- Despliegue: runtime `@bb-studio/head-prediction@0.1.0` instalado con npm en un proyecto con WebGPU; assets autoalojados o servidos desde Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GNM v4 Prediction — WebGPU (este) | GLR/GMR para WebGPU | RGB 448 × 448 o 252 × 252 + intrínsecos | 729 landmarks + varianzas; 253 identidad + 383 expresión + pose | Apache-2.0 | Hugging Face, SafeTensors WebGPU |
| GNM v4 Prediction — ONNX | Conversión interoperable ONNX | Igual que GNM v4 | Igual que GNM v4 | Apache-2.0 | Hugging Face (`promc/gnm-v4-prediction-onnx`) |
| google/glr-v4 | Modelo original GLR | Recorte facial | Landmarks y varianzas | Según model card original | Hugging Face |
| google/gmr-v4 | Modelo original GMR | Recorte + cámara | Identidad, expresión y pose | Según model card original | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de texto ni de propósito general: no tiene capacidades lingüísticas, de razonamiento ni de generación de código.
- Los checkpoints son específicos del runtime Head Prediction: no son compatibles con PyTorch ni Transformers sin conversión adicional.
- Requiere entradas correctamente recortadas y una matriz de cámara calibrada; el paquete no incluye detección de cara, recorte, seguimiento, ajuste ni assets de forma 3D.
- El rendimiento y la compatibilidad dependen de las capacidades WebGPU, los límites de memoria y el comportamiento del driver del dispositivo.
- Las model cards originales de GLR v4 y GMR v4 señalan la identificación biométrica, la vigilancia y el diagnóstico médico como usos fuera de alcance; aunque no son condiciones adicionales de la licencia Apache-2.0, deben tenerse en cuenta en producción.
- No es una publicación oficial de Google; los pesos y metadatos originales conservan la atribución upstream.
- No se han publicado métricas de benchmarks ni de latencia en la información disponible, por lo que la evaluación de precisión y rendimiento requiere validación propia.
- El repositorio no registra descargas ni valoraciones en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/promc/gnm-v4-prediction-webgpu
- Conversión ONNX: https://huggingface.co/promc/gnm-v4-prediction-onnx
- Repositorio GitHub Head Prediction: https://github.com/promto-c/head-prediction
- Exportador: https://github.com/promto-c/head-prediction/tree/main/tools/export
- Modelo base GLR v4: https://huggingface.co/google/glr-v4
- Modelo base GMR v4: https://huggingface.co/google/gmr-v4
