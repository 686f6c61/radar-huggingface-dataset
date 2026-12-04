# Tonic/challenge5-acoustic-w10prune-squeezenet1_1-s7-i224

## Resumen

El modelo `Tonic/challenge5-acoustic-w10prune-squeezenet1_1-s7-i224` es un clasificador acústico publicado en Hugging Face por el usuario Tonic. Por su identificador y sus etiquetas (`acoustic-wake`, `drone-detection`, `c-uas`, `wave10`, `multitask`), se trata de un modelo de detección de drones basado en audio, orientado a sistemas de contramedidas contra UAV (C-UAS, *counter-unmanned aerial systems*). El nombre indica una variante de SqueezeNet 1.1 podada, con ventana de análisis de 10 (probablemente 10 muestras o 10 tramas), tamaño de entrada 224 y un esquema de entrenamiento multitarea.

El modelo se distribuye en formato ONNX, lo que sugiere que está pensado para inferencia en producción, posiblemente en dispositivos de borde o entornos embebidos, donde la eficiencia de SqueezeNet resulta ventajosa. La etiqueta `littlebit` y la referencia a `detectonic-0.2.4-KTA` apuntan a un pipeline propio de la organización Tonic, no a un modelo de lenguaje de propósito general.

La información pública disponible es muy escasa: el repositorio tiene 0 GB de tamaño declarado, 0 descargas y 0 likes, y el acceso está restringido (gated). No se han publicado datos sobre arquitectura detallada, dataset de entrenamiento, métricas ni idiomas soportados. Esta ficha recoge únicamente lo que puede inferirse del identificador, las etiquetas y el formato de distribución, marcando como "no disponible" todo aquello que no se puede confirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SqueezeNet 1.1 podada (inferida del identificador); clasificador acústico |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo acústico, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; cuantización posible vía ONNX Runtime, no confirmada) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La arquitectura se infiere del identificador: una SqueezeNet 1.1 con poda (`w10prune`), tamaño de entrada 224 y una ventana de análisis denotada como `w10`. SqueezeNet es una CNN compacta diseñada para eficiencia computacional, con bloques *fire* que combinan convoluciones 1x1 y 3x3. La poda sugiere una reducción de pesos para despliegue en entornos con recursos limitados. La etiqueta `multitask` indica que el modelo se entrena con varias cabezas o objetivos simultáneos, aunque se desconoce cuáles.

No se dispone de información sobre el número de tokens o muestras de entrenamiento, la composición del dataset acústico, ni si se aplicaron técnicas de aumento de datos, destilación o ajuste fino. La referencia `detectonic-0.2.4-KTA` parece aludir a una versión interna del pipeline de detección de Tonic, pero no hay documentación pública que lo confirme.

## Capacidades

- Clasificación acústica binaria o multiclase orientada a la detección de drones (etiqueta `drone-detection`).
- Detección de eventos acústicos de corta duración mediante ventana de análisis (`w10`).
- Entrenamiento multitarea (`multitask`), posiblemente combinando detección y clasificación de firmas acústicas.
- Inferencia en formato ONNX, apta para despliegue en CPU y dispositivos de borde.
- No se ha confirmado soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, por tratarse de un modelo acústico y no lingüístico.

## Casos de uso

- Detección de drones en perímetros críticos: el modelo puede procesar flujos de audio de micrófonos distribuidos para alertar de la presencia de UAV en infraestructuras sensibles, gracias a su diseño compacto y su formato ONNX.
- Vigilancia de espacios aéreos en eventos multitudinarios: integrado en un sistema C-UAS, permite clasificar firmas acústicas de drones frente a ruido ambiental y otras fuentes.
- Monitorización de fronteras y recintos penitenciarios: al ser un modelo podado, puede ejecutarse en dispositivos de bajo consumo conectados a sensores acústicos.
- Sistemas de alerta temprana en aeropuertos o plantas industriales: la inferencia ONNX permite desplegarlo en pasarelas locales sin depender de la nube.
- Investigación en acústica ambiental: útil como componente de pipelines de clasificación de eventos sonoros, aunque su especialización en drones limita su uso genérico.
- Prototipado rápido en entornos embebidos: la licencia Apache 2.0 y el formato ONNX facilitan su integración en pruebas de concepto con ONNX Runtime o TensorRT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Por el tamaño de SqueezeNet 1.1 (del orden de 1,2 M de parámetros en su versión original), la huella debería ser muy reducida, pero no se confirma el tamaño tras la poda.
- GPU recomendadas: no disponible. Un modelo de esta familia podría ejecutarse en GPUs de gama baja o incluso en CPU.
- Cabe en GPU consumer: probablemente sí, dado el reducido tamaño de SqueezeNet, aunque no se confirma.
- Opciones de despliegue: ONNX Runtime, TensorRT, OpenVINO; no se ha confirmado compatibilidad con vLLM, llama.cpp u Ollama (no aplicables a un modelo acústico).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de detección acústica de drones con características verificables.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face para descargar los pesos.
- Información pública muy escasa: no hay model card detallada, métricas ni descripción del dataset, lo que dificulta evaluar su robustez.
- Riesgo de falsos positivos y negativos en entornos con ruido acústico intenso; no se han publicado curvas ROC ni matrices de confusión.
- Especialización limitada: está entrenado para detección de drones, por lo que no es adecuado para otras tareas acústicas sin reentrenamiento.
- Posibles sesgos derivados del dataset de entrenamiento (condiciones ambientales, tipos de dron, micrófonos), no documentados.
- Aunque la licencia es Apache 2.0, el acceso gated puede imponer condiciones adicionales de uso que deben revisarse antes de un despliegue comercial.
- No se dispone de información sobre el mantenimiento del modelo ni sobre versiones posteriores.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/challenge5-acoustic-w10prune-squeezenet1_1-s7-i224
- No se han encontrado en la búsqueda web enlaces relevantes al modelo, su paper, repositorio o demo. Los resultados obtenidos (Tonic App, agua tónica, boutique Tonic) no guardan relación con este modelo.
