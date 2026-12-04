# Tonic/detectonic-0.1.1-KTA-w3-mobilenet_v3_small-s7

## Resumen

detectonic-0.1.1-KTA-w3-mobilenet_v3_small-s7 es un modelo de clasificación de audio desarrollado por Tonic, orientado a la detección acústica de drones en escenarios de contra-UAS (counter-unmanned aerial systems). Se distribuye como artefacto ONNX para inferencia con onnxruntime y está pensado para despliegue en el borde (edge AI), no como un modelo generativo de lenguaje. Deriva del modelo base Tonic/detectonic-0.1.0-KTA mediante cuantización, y su nombre codifica la configuración: ventana de audio de 5 segundos (w5), backbone MobileNetV3-Small y un parámetro de stride o escala "s7".

El modelo resuelve dos tareas combinadas: una función de "wake" acústico (detección temprana de presencia de dron) y una clasificación de sonido asociada, sobre el dataset Tonic/unified-drone-acoustic-cuas. Por su tamaño reducido y formato ONNX, está concebido para ejecutarse en dispositivos con recursos limitados, como sensores acústicos empotrados o pasarelas de borde, donde el coste computacional y la latencia importan más que la expresividad de un modelo grande.

Es relevante ahora porque la detección acústica de drones es una línea activa en seguridad y defensa, y este modelo representa un eslabón específico: un clasificador ligero, cuantizado y exportable a ONNX, listo para integrarse en pipelines de vigilancia. Su acceso es restringido (gated) y no hay descargas ni interacciones registradas, lo que indica un lanzamiento muy reciente o de baja difusión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3-Small (backbone de clasificación de audio), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 5 s segun el nombre del modelo) |
| Tipos de cuantizacion | modelo ya cuantizado respecto al base (w3); esquema exacto no disponible |
| Idiomas soportados | no disponible (modelo de audio, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (inferencia con onnxruntime) |

## Arquitectura y entrenamiento

El modelo emplea MobileNetV3-Small como backbone, una arquitectura convolucional ligera originalmente diseñada para visión y aquí adaptada a clasificación de audio, presumiblemente sobre representaciones espectrales (mel-espectrogramas u otras). La ventana de trabajo es de 5 segundos, según indica el identificador "w5". El sufijo "w3" sugiere una variante cuantizada o de anchura reducida respecto al modelo base Tonic/detectonic-0.1.0-KTA, y "s7" un parámetro de stride o escala no documentado en la información disponible.

El entrenamiento se realizó sobre el dataset Tonic/unified-drone-acoustic-cuas, orientado a escenarios de contra-UAS. No se dispone de información sobre el número de tokens o muestras, la composición exacta del dataset, ni si se aplicaron técnicas de aumento de datos o ajuste fino específico. El modelo incorpora una lógica de "wake" (activación) además de la clasificación de sonido, lo que sugiere un diseño en dos etapas: detección de evento y clasificación posterior.

## Capacidades

- Clasificación de audio binaria o multiclase orientada a la detección de drones.
- Función de "wake" acústico: detección temprana de presencia de dron con un ciclo de trabajo (duty cycle) declarado.
- Clasificación de sonido asociada a la ventana de audio analizada.
- Inferencia en el borde mediante onnxruntime, sin dependencia de GPU dedicada.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo generativo).
- No dispone de capacidades multilingües ni de generación de texto.
- No dispone de modo "thinking", visión ni audio generativo.

## Casos de uso

- Vigilancia perimetral acústica: el modelo puede desplegarse en sensores empotrados para detectar la aproximación de drones y activar alertas, aprovechando su formato ONNX y su bajo coste computacional.
- Contra-UAS en infraestructuras críticas: integrado en pasarelas de borde para monitorizar aeropuertos, plantas industriales o recintos, con la función de wake reduciendo el consumo al no procesar audio continuamente.
- Detección en dispositivos de bajo consumo: al estar basado en MobileNetV3-Small y cuantizado, puede ejecutarse en hardware tipo Raspberry Pi o SoC con acelerador NPU.
- Filtrado previo en pipelines de audio: como primera etapa que descarta ventanas sin dron antes de un clasificador más pesado, reduciendo carga aguas abajo.
- Monitorización distribuida de flotas de sensores: su tamaño reducido permite replicarlo en muchos nodos con actualizaciones sencillas vía ONNX.
- Investigación en acústica de drones: como línea base reproducible para comparar detección acústica de UAV en entornos controlados.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| unified_val_F1 | windows_5s validation (Tonic/unified-drone-acoustic-cuas) | 0.9981 |
| wake_duty_cycle | windows_5s validation | 0.7718 |
| heldout_wake_F1 | windows_5s validation | 0 |

El F1 de validación unificada es muy alto (0.9981), pero el F1 en el conjunto heldout de wake es 0, lo que indica un fallo de generalización en la tarea de wake fuera de la distribución de validación. El duty cycle de wake es 0.7718. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K no aplican a este tipo de modelo).

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamaño del backbone MobileNetV3-Small y el formato ONNX, la huella es muy reducida (del orden de decenas de MB o menos), aunque no se confirma en la información.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Para lotes grandes podría beneficiarse de cualquier GPU moderna, pero no es el objetivo del modelo.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo e incluso en CPU y NPUs de borde.
- Opciones de despliegue: onnxruntime (principal), potencialmente integrable en TensorRT, OpenVINO u otros runtimes compatibles con ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de detección acústica de drones con los que contrastar parámetros, contexto o licencia.

## Limitaciones y advertencias

- El F1 en el conjunto heldout de wake es 0, lo que sugiere que la función de wake no generaliza fuera de la distribución de validación; no debe asumirse su fiabilidad en producción sin validación propia.
- El F1 de validación unificada (0.9981) es declarado por el autor y no está verificado; puede reflejar sobreajuste al conjunto de validación.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su uso y redistribución.
- Modelo de audio, no lingüístico: no soporta texto, tool calling ni razonamiento; no debe evaluarse con benchmarks de lenguaje.
- No hay información sobre sesgos, composición del dataset ni condiciones de grabación, lo que dificulta evaluar su robustez ante ruido, reverberación o distintos tipos de dron.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated puede imponer condiciones adicionales que deben revisarse.
- No hay descargas ni validación comunitaria; el soporte y la documentación son mínimos.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/detectonic-0.1.1-KTA-w3-mobilenet_v3_small-s7
- Dataset: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.0-KTA
- Los resultados de búsqueda web no contienen enlaces relevantes al modelo (corresponden a entidades no relacionadas).
