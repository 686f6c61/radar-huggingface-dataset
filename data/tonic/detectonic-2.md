# Tonic/detectonic-2

## Resumen

detectonic-2 es un modelo de clasificación de audio orientado a la detección acústica de drones en escenarios de defensa antidrón (C-UAS, *counter-unmanned aircraft systems*). Lo desarrolla Tonic y se distribuye bajo licencia Apache 2.0 con acceso restringido (gated) en Hugging Face. Su función concreta es doble: actúa como etapa de activación (*wake*) que decide cuándo hay que despertar un sistema de análisis más costoso, y como clasificador de sonido que distingue entre eventos acústicos relevantes. Está pensado para despliegue en el borde (*edge*), con formatos ONNX y TFLite y menciones explícitas a ESP32 en sus etiquetas.

El modelo deriva de `Tonic/detectonic-0.2.0-KTA-w8-multih-i224`, un modelo base cuantizado a 8 bits, y se ha entrenado sobre los conjuntos de datos `Tonic/unified-drone-acoustic-cuas-v2` y `v2p1`. La variante que nos ocupa se publica como artefacto ONNX ejecutable con onnxruntime, sin pesos en safetensors ni GGUF y con un tamaño de repositorio que figura como 0.0 GB, lo que sugiere que los binarios se sirven aparte o que la métrica de tamaño no está actualizada.

La relevancia actual del modelo está en su nicho: la detección acústica de drones es una alternativa de bajo coste y bajo consumo frente a radar o visión, y un clasificador ligero que quepa en microcontroladores permite desplegar sensores distribuidos. Los resultados declarados por el autor en validación son muy altos en la métrica agregada (F1 de 0,9957), pero conviene leerlos junto a las métricas desglosadas, que muestran un rendimiento mucho más modesto en el conjunto retenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de clasificación de audio derivado de `detectonic-0.2.0-KTA-w8-multih-i224`; la nomenclatura sugiere entrada multirresolución de audio con ventana de 224) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se declara como MoE) |
| Longitud de contexto | no aplica (clasificación de ventanas de audio; la validación usa ventanas de 5 s) |
| Tipos de cuantizacion | pesos de 8 bits en el modelo base (`w8`); exportación a ONNX y TFLite |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | Apache 2.0, con acceso restringido (gated) |
| Formato de pesos | ONNX (onnxruntime) y TFLite; no se publican safetensors ni GGUF |
| Tarea | audio-classification (detección de wake de dron y clasificación de sonido) |
| Modelo base | `Tonic/detectonic-0.2.0-KTA-w8-multih-i224` (cuantizado) |
| Datasets de entrenamiento | `Tonic/unified-drone-acoustic-cuas-v2`, `Tonic/unified-drone-acoustic-cuas-v2p1` |
| Tamano del repositorio | 0.0 GB (según Hugging Face) |

## Arquitectura y entrenamiento

No se dispone de la model card completa en la información proporcionada, por lo que la arquitectura interna no está documentada aquí. Los indicios disponibles apuntan a un clasificador de audio de tipo red convolucional o transformer ligero, con entrada multirresolución (`multih`) y ventanas de 224 muestras o frames, cuantizado a 8 bits (`w8`) para reducir huella y coste de cómputo. La etiqueta `KTA` aparece en el nombre del modelo base, pero su significado no se detalla.

El entrenamiento se realizó sobre los conjuntos unificados de audio antidrón `unified-drone-acoustic-cuas-v2` y su revisión `v2p1`, que combinan grabaciones de drones y ruido de fondo para la tarea de activación y clasificación. No se especifican el número de horas de audio, la composición exacta del dataset, ni si hubo ajuste fino con RLHF/DPO (poco habitual en clasificación de audio). La validación declarada emplea ventanas de 5 segundos sobre `v2p1`. No hay información sobre aumentación de datos, balanceo de clases ni procedimiento de evaluación más allá de las métricas del model-index.

## Capacidades

- Detección de activación (*wake*) acústica de drones: decide si una ventana de audio contiene un dron y merece procesamiento posterior.
- Clasificación de sonido en categorías acústicas relevantes para el dominio C-UAS.
- Inferencia en el borde: exportación a ONNX y TFLite, con soporte declarado para ESP32 y otros microcontroladores.
- Ejecución de baja latencia por ventana: la validación usa ventanas de 5 s, apta para un ciclo de detección continuo.
- Cuantización a 8 bits: reduce el tamaño del modelo y el consumo energético, adecuado para sensores alimentados por batería.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio general ni multilingüismo textual.
- No se declara modo de razonamiento (*thinking*) ni etiquetas think.

## Casos de uso

- **Sensores antidrón distribuidos de bajo coste**: desplegar el modelo en nodos ESP32 con micrófono para activar una alarma local cuando se detecte un dron, reduciendo el ancho de banda necesario al enviar solo eventos positivos al servidor central.
- **Etapa de wake en pipelines de vigilancia**: usar el clasificador como primer filtro que decide cuándo arrancar un modelo más pesado (visión, radar o un clasificador de audio de mayor resolución), ahorrando cómputo y energía en el resto del tiempo.
- **Monitorización perimetral de instalaciones críticas**: aeropuertos, plantas industriales o recintos penitenciarios pueden instalar micrófonos con este modelo para detectar aproximaciones de drones y activar protocolos de respuesta.
- **Protección de privacidad en el borde**: al procesar el audio localmente y no transmitir la señal cruda, el modelo permite cumplir requisitos de privacidad en entornos donde no es aceptable enviar audio a la nube.
- **Sistemas de bajo consumo alimentados por batería o energía solar**: la cuantización a 8 bits y el formato TFLite permiten ejecución en dispositivos sin GPU, con ciclos de trabajo intermitentes.
- **Investigación en acústica C-UAS**: servir como línea base reproducible para comparar técnicas de detección de drones sobre el dataset `unified-drone-acoustic-cuas-v2p1`.
- **Integración en plataformas de seguridad como servicio**: exponer el modelo como microservicio ONNX detrás de un broker de eventos para que clientes reciban alertas de detección acústica.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Conjunto | Valor |
|---|---|---|
| F1 unificado de validación (`unified_val_F1`) | `Tonic/unified-drone-acoustic-cuas-v2p1`, windows_5s validation | 0,9957 |
| Ciclo de trabajo de wake (`wake_duty_cycle`) | mismo conjunto | 0,698 |
| F1 en wake retenido (`heldout_wake_F1`) | mismo conjunto | 0,5 |

La diferencia entre el F1 agregado (0,9957) y el F1 en el conjunto retenido de wake (0,5) es sustancial y debe tenerse en cuenta al evaluar el modelo: el rendimiento en datos no vistos para la tarea de activación es notablemente inferior al agregado. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo cuantizado a 8 bits y exportado a ONNX/TFLite, es probable que quepa en memoria de dispositivos sin GPU dedicada, pero no se confirma el tamaño exacto.
- GPU recomendadas: no disponibles; el modelo está orientado a CPU y microcontroladores (ESP32), no a GPU de datacenter.
- ¿Cabe en GPU de consumo? No se especifica; por su naturaleza de borde, no requiere GPU.
- Opciones de despliegue: onnxruntime (formato principal), TFLite (para microcontroladores y móviles); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; la ventana de validación es de 5 s, lo que sugiere un ciclo de inferencia por ventana, pero no se publican cifras de latencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La búsqueda web realizada no devolvió resultados relacionados con modelos de detección acústica de drones, sino con la aplicación médica Tonic, agua tónica y recetas de cócteles, por lo que no es posible establecer una comparativa fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| detectonic-2 | no disponible | no aplica (audio) | F1 0,9957 (agregado), F1 0,5 (wake retenido) | Apache 2.0 (gated) | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Brecha entre métricas**: el F1 agregado de 0,9957 contrasta con el F1 de 0,5 en el conjunto retenido de wake; el rendimiento real en condiciones no vistas puede ser mucho menor de lo que sugiere la métrica principal.
- **Acceso restringido**: el modelo es gated en Hugging Face y requiere aceptar condiciones, lo que limita su uso automatizado y su reproducibilidad.
- **Documentación escasa**: no se detallan arquitectura, número de parámetros, composición del dataset ni procedimiento de evaluación, lo que dificulta auditar el modelo.
- **Dominio estrecho**: está especializado en detección acústica de drones; no es un modelo de propósito general y no debe usarse para otras tareas de audio o texto.
- **Riesgo de falsos positivos y negativos**: en un sistema C-UAS, un falso negativo puede tener consecuencias graves; el modelo debe combinarse con otras modalidades (radar, visión) y no usarse como única fuente de decisión.
- **Sesgos de dominio**: el dataset puede no representar todos los tipos de dron, entornos acústicos ni condiciones meteorológicas; el rendimiento fuera de la distribución de entrenamiento es incierto.
- **Licencia Apache 2.0**: permite uso comercial, pero el acceso gated añade condiciones adicionales que deben revisarse antes de desplegar en producción.
- **Sin datos de latencia ni consumo**: no se publican cifras que permitan dimensionar un despliegue real en ESP32 u otros dispositivos.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/detectonic-2
- Modelo base: https://huggingface.co/Tonic/detectonic-0.2.0-KTA-w8-multih-i224
- Dataset de entrenamiento: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas-v2
- Dataset de entrenamiento (revisión): https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas-v2p1
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la búsqueda web realizada.
