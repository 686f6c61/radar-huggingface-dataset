# Tonic/detectonic-1-KTA-w5-prune-i128

## Resumen

detectonic-1-KTA-w5-prune-i128 es un modelo de clasificación de audio especializado en la detección acústica de drones en escenarios de defensa antiaérea de corto alcance (C-UAS, *counter-unmanned aerial systems*). Lo desarrolla Tonic y forma parte de la familia detectonic, una línea de modelos orientados a despliegue en el borde (edge AI) para vigilancia acústica. El modelo se publica como artefacto ONNX optimizado para onnxruntime, con poda estructural (prune) y una configuración de ventana de 5 segundos con paso de inferencia de 128 muestras, lo que sugiere un diseño de inferencia deslizante sobre flujo continuo de audio.

Técnicamente deriva de un modelo base de la misma familia (detectonic-0.1.1-KTA-w3-squeezenet1_1-s7), sobre el que se aplican técnicas de poda y cuantización. El nombre indica una arquitectura basada en SqueezeNet 1.1 adaptada a espectrogramas de audio, con un tamaño de ventana (w5) y un stride de inferencia (i128). La relevancia actual reside en la detección pasiva de drones mediante micrófonos, una alternativa de bajo coste frente a radar o visión, y en su empaquetado ONNX listo para dispositivos con recursos limitados.

La información pública disponible es escasa: el repositorio es de acceso restringido (gated), no tiene descargas ni likes registrados y la model card no aporta detalles sobre datos de entrenamiento, composición del dataset ni proceso de alineación. Los benchmarks declarados por el autor muestran un F1 de validación muy alto (0,9967), aunque con un F1 en conjunto reservado (*heldout*) de 0, lo que exige cautela interpretativa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN basada en SqueezeNet 1.1 adaptada a clasificación de audio (derivada de detectonic-0.1.1-KTA-w3-squeezenet1_1-s7); podada (prune) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de 5 s (w5) con stride de inferencia 128 |
| Tipos de cuantización | no disponible (el artefacto es ONNX; el nombre sugiere poda, no cuantización explícita) |
| Idiomas soportados | no disponible (modelo de audio, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (onnxruntime) |
| Pipeline | audio-classification |
| Acceso | restringido (gated) en Hugging Face |
| Tamaño del repositorio | 0,0 GB (según metadatos) |

## Arquitectura y entrenamiento

La arquitectura se basa en SqueezeNet 1.1, una CNN compacta diseñada originalmente para visión y aquí adaptada a clasificación de audio, presumiblemente operando sobre representaciones tiempo-frecuencia (espectrogramas o mel-espectrogramas). El sufijo "KTA" del nombre no está documentado en la información disponible. Sobre el modelo base se aplica poda estructural, lo que reduce el cómputo y el tamaño del artefacto, coherente con el objetivo de despliegue en el borde. La ventana de 5 segundos y el stride de 128 configuran un esquema de inferencia deslizante sobre audio continuo, típico de sistemas de detección de eventos acústicos en tiempo real.

No se dispone de información sobre el número de tokens o horas de audio de entrenamiento, la composición exacta del dataset (Tonic/unified-drone-acoustic-cuas), ni sobre si se aplicaron técnicas de aumento de datos, balanceo de clases o ajuste fino con RLHF/DPO (no aplicable en clasificación de audio, pero no confirmado). Tampoco se documentan innovaciones como atención lineal o decodificación especulativa, impropias de este tipo de modelo.

## Capacidades

- Clasificación de audio binaria o multiclase orientada a detección de dron (*wake detection*) y clasificación de sonido asociada.
- Detección de eventos acústicos en flujo continuo mediante ventana deslizante de 5 s con stride de 128.
- Diseñado para despliegue en el borde (edge AI) por su tamaño reducido y formato ONNX.
- Inferencia con onnxruntime, compatible con CPU y aceleradores que soporten ONNX.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingües, de visión ni de audio generativo.
- No se documenta modo *thinking* ni etiquetas think.

## Casos de uso

- Vigilancia perimetral acústica de instalaciones críticas: el modelo se integra en una red de micrófonos y clasifica ventanas de 5 s para emitir alertas tempranas de presencia de dron, aprovechando su bajo coste computacional para despliegue en nodos edge.
- Protección de infraestructuras aeroportuarias: como capa complementaria a radar y RF, detecta firmas acústicas de drones en zonas donde la visión o el radar tienen sombras, con inferencia ONNX en tiempo real.
- Sistemas C-UAS embarcados en vehículos o puestos móviles: el artefacto ONNX podado permite ejecución en hardware embebido de bajo consumo, alimentando un pipeline de alerta que activa contramedidas o notifica a operadores.
- Monitorización de espacios protegidos (prisiones, recintos feriales, eventos): detección pasiva de vuelos no autorizados sin emitir señal alguna, útil donde el despliegue de radar es inviable por coste o regulación.
- Investigación en acústica de drones: el modelo sirve como baseline reproducible (licencia Apache 2.0) para comparar arquitecturas ligeras en tareas de detección acústica C-UAS sobre el dataset Tonic/unified-drone-acoustic-cuas.
- Integración en plataformas de seguridad como servicio: el modelo puede exponerse tras un microservicio que consuma audio de sensores distribuidos y devuelva puntuaciones de confianza por ventana, facilitando la orquestación de alertas multi-sensor.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Métrica | Conjunto | Valor |
|---|---|---|
| F1 unificado de validación (`unified_val_F1`) | windows_5s validation | 0,9967 |
| Ciclo de trabajo de wake (`wake_duty_cycle`) | windows_5s validation | 0,6468 |
| F1 de wake en conjunto reservado (`heldout_wake_F1`) | no especificado | 0 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por la naturaleza del modelo (SqueezeNet podada, ONNX) se espera un consumo muy bajo, apto para CPU.
- GPU recomendadas: no disponible; el modelo está empaquetado para onnxruntime, por lo que puede ejecutarse en CPU y en GPU compatibles con ONNX Runtime (por ejemplo, CUDA o DirectML).
- Compatibilidad con GPU de consumo: probablemente sí, dado el tamaño reducido implícito en el formato ONNX y la poda, aunque no se dispone de cifras concretas.
- Opciones de despliegue: onnxruntime (CPU/GPU), integrable en servicios propios; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (detección acústica de drones con arquitecturas ligeras) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo.
- El F1 en conjunto reservado (`heldout_wake_F1`) es 0, lo que sugiere una generalización deficiente a datos no vistos; el alto F1 de validación (0,9967) podría reflejar sobreajuste o una partición de validación poco representativa.
- El `wake_duty_cycle` de 0,6468 indica que el detector no está activo en aproximadamente un tercio del tiempo, con posible impacto en la tasa de detección en producción.
- No se documentan sesgos, pero al ser un modelo acústico puede verse afectado por ruido ambiental, condiciones meteorológicas, tipo de dron y distancia al sensor; no hay información sobre robustez frente a estas variables.
- No se especifican limitaciones de idioma (no aplica), pero sí se desconoce la cobertura de escenarios acústicos (ciudad, campo, interior).
- Licencia Apache 2.0 permite uso comercial, pero al ser un modelo gated conviene revisar los términos adicionales de acceso en Hugging Face.
- La falta de documentación sobre el dataset de entrenamiento impide evaluar sesgos de dominio y la validez de los resultados declarados.
- No apto para tareas de lenguaje, razonamiento o generación; su uso está acotado a clasificación de audio.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/detectonic-1-KTA-w5-prune-i128
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7
- Dataset: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas
- No se han encontrado en la búsqueda web enlaces relevantes al modelo, paper, blog o repositorio adicionales.
