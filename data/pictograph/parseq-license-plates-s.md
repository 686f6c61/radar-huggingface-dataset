# pictograph/parseq-license-plates-s

## Resumen

PARSeq-License-Plates-S es un modelo de reconocimiento de texto especializado en matrículas de vehículos, publicado por Pictograph y distribuido en formato ONNX. Se basa en la arquitectura PARSeq (Permuted Autoregressive Sequence) en su variante Small, un modelo de visión por computador para la tarea image-to-text que combina un codificador visual con un decodificador autorregresivo para transcribir texto de imágenes.

El modelo se entrenó sobre un conjunto de 4.500 imágenes durante 20 épocas y declara una precisión del 91,6 % con una tasa de error por carácter del 2,55 % en su conjunto de evaluación. Su relevancia práctica radica en que es un modelo ligero (repo de 0,1 GB), con licencia Apache 2.0 y pesos ONNX listos para inferencia local sin GPU, lo que lo hace adecuado para integrarse en pipelines de visión en producción, como lectura automática de matrículas en aparcamientos, control de accesos o procesado de flotas.

Al tratarse de un modelo de nicho centrado en un único dominio (matrículas), no compite en capacidades generales de lenguaje, sino en precisión y coste computacional para una tarea muy concreta y repetitiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PARSeq Small (codificador visual + decodificador autorregresivo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en FP32) |
| Idiomas soportados | no disponible (alfabeto de matrículas no especificado) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (parseq-license-plates-s-d6d8ddc0.onnx) + config.json |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura PARSeq, un sistema de reconocimiento de texto en escenas basado en un codificador visual y un decodificador autorregresivo con permutación de secuencias. La variante Small reduce el número de capas y dimensiones respecto a los modelos PARSeq base, priorizando velocidad y despliegue en entornos con recursos limitados. La imagen de entrada se procesa en formato NCHW float32, con el tamaño y la normalización definidos en el archivo `config.json`.

El entrenamiento se realizó con 4.500 imágenes, 20 épocas, tamaño de lote de 64 y tasa de aprendizaje de 0,0002, en precisión FP32, según la versión 2.0.0. La model card no detalla la composición del dataset, el uso de técnicas de aumento de datos ni si se aplicaron fases de ajuste fino adicionales. Tampoco se especifica la existencia de decodificación especulativa o mecanismos de atención lineal; la innovación técnica relevante es la propia decodificación autorregresiva permutada de PARSeq frente a enfoques CRNN clásicos.

## Capacidades

- Reconocimiento de texto en imágenes (image-to-text), orientado a matrículas de vehículos.
- Detección y transcripción de múltiples instancias de texto en una misma imagen.
- Devuelve cajas delimitadoras en píxeles de la imagen original junto con una puntuación de confianza por predicción.
- Inferencia mediante ONNX Runtime en CPU, sin necesidad de GPU.
- Integración con el SDK de Pictograph, que aplica el preprocesado y postprocesado específicos del modelo.
- Capacidad multilingüe: no disponible (no se especifica el conjunto de caracteres reconocidos).
- No dispone de tool calling, agentes ni capacidades de razonamiento multimodal generalista.

## Casos de uso

- Control de accesos en aparcamientos: el modelo lee matrículas de fotografías de entrada y salida y devuelve el texto junto con la caja delimitadora, permitiendo cruzar la lectura con una base de datos de vehículos autorizados en tiempo real.
- Gestión de flotas y logística: en la carga de imágenes de vehículos en almacén o puertos, la transcripción automática de matrículas elimina la introducción manual y alimenta sistemas de inventario o trazabilidad.
- Aplicaciones móviles de aparcamiento y peaje: al ser un modelo ONNX pequeño, puede ejecutarse en dispositivos con CPU, transcribiendo matrículas desde la cámara del usuario para iniciar sesiones de pago.
- Verificación en aseguradoras y peritajes: extracción de la matrícula desde fotos de vehículos siniestrados para cotejar con pólizas, combinando la confianza por predicción para marcar lecturas dudosas.
- Analítica de tráfico y videovigilancia: procesado por lotes de fotogramas para obtener recuentos y registros de matrículas con un coste de cómputo reducido.
- Auditoría de calidad en modelos de detección: el modelo sirve como etapa de reconocimiento posterior a un detector de regiones de matrícula, aprovechando el preprocesado incluido en el SDK.
- Prototipado rápido de aplicaciones de visión: al distribuir pesos ONNX y licencia Apache 2.0, permite validar la viabilidad de una funcionalidad de lectura de matrículas antes de invertir en entrenamiento propio.

## Benchmarks y rendimiento

Datos declarados por el autor (sin verificación externa) sobre el conjunto de evaluación del modelo:

| Metrica | Valor |
|---|---:|
| Accuracy | 91,56 % |
| Character error rate (Character errors) | 2,55 % |

No se han publicado resultados de benchmarks en la información disponible para comparar con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo ocupa 0,1 GB en FP32 y el modelo se distribuye en ONNX para ejecución en CPU.
- GPU recomendadas: no disponibles; el modelo declara ejecución con `CPUExecutionProvider` de ONNX Runtime.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer actual, aunque no se especifican requisitos mínimos.
- Opciones de despliegue: ONNX Runtime (CPU), SDK de Pictograph para inferencia local, API alojada de Pictograph y despliegue como endpoint en Pictograph.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada para plantear una comparativa con cifras (parámetros, contexto, rendimiento, licencia o disponibilidad).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse con 4.500 imágenes, el modelo puede tener un sesgo hacia los formatos y condiciones de matrícula presentes en ese conjunto.
- Riesgo de alucinación: como modelo de reconocimiento, puede producir transcripciones incorrectas; el error por carácter declarado es del 2,55 %, lo que implica una letra o dígito erróneo aproximadamente cada 40 caracteres.
- Limitaciones de idioma: no se especifica el conjunto de caracteres ni los países de matrícula soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y conservación de avisos, pero conviene verificar las obligaciones de la licencia en el producto final.
- Caveats para producción: los valores de precisión y error son declarados por el autor y no han sido verificados de forma independiente; la decodificación del ONNX es específica de la arquitectura y requiere el SDK de Pictograph o una implementación propia del postprocesado; el tamaño del dataset de entrenamiento (4.500 imágenes) es reducido y puede afectar a la generalización en dominios nuevos.

## Enlaces

- Hugging Face: https://huggingface.co/pictograph/parseq-license-plates-s
- Página del modelo en Pictograph: https://pictograph.io/models/pictograph-research/parseq-license-plates-s
- Organización Pictograph Research: https://pictograph.io/org/pictograph-research
- Documentación del SDK de Pictograph: https://pictograph.io/docs
- Guía de inferencia local: https://pictograph.io/docs/local-inference
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
