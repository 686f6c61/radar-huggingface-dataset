# Tonic/detectonic-0.1.1-KTA-w3-cnn6_custom-s0

## Resumen

Detectonic 0.1.1 KTA w3 cnn6_custom s0 es un clasificador acústico de audio orientado a la detección de drones y a la clasificación de sonidos en escenarios de defensa antiaérea de bajo coste (C-UAS, *counter-unmanned aircraft systems*). Lo desarrolla el usuario Tonic y se publica como un artefacto ONNX pensado para inferencia en el borde (*edge*), con un modelo base identificado como Tonic/detectonic-0.1.0-KTA, del que esta versión es una variante afinada y cuantizada.

El modelo resuelve el problema de la detección temprana de aeronaves no tripuladas a partir de señal acústica, combinando una etapa de "wake" (detección de actividad relevante en ventanas de audio de 5 segundos) con una etapa de clasificación del tipo de sonido. La nomenclatura indica una arquitectura de tipo convolucional (cnn6) con mecanismo de compuerta (*gated*) sobre una variante KTA, y un sufijo *custom* que sugiere ajuste específico sobre un conjunto de datos propio.

Es relevante para desarrolladores e investigadores que despliegan sistemas de vigilancia acústica en dispositivos con recursos limitados, ya que el formato ONNX y la etiqueta *edge-ai* apuntan a ejecución en hardware de bajo consumo. El repositorio es de acceso restringido (gated), la licencia es Apache 2.0 y no se declaran idiomas soportados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Convolucional (cnn6) con mecanismo de compuerta (*gated*), variante KTA |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (clasificación sobre ventanas de audio de 5 s) |
| Tipos de cuantizacion | el identificador indica una variante cuantizada del modelo base; tipos concretos no disponibles |
| Idiomas soportados | no disponible (modelo acústico, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (runtime: onnxruntime) |

## Arquitectura y entrenamiento

La arquitectura declarada es una red convolucional de seis capas (cnn6) con mecanismo de compuerta, sobre una base KTA. El modelo se presenta como una variante afinada y cuantizada de Tonic/detectonic-0.1.0-KTA, orientada a la detección de *wake* acústico y a la clasificación de sonidos de dron. El pipeline de Hugging Face es `audio-classification` y el modelo se ejecuta mediante onnxruntime, lo que indica un diseño para inferencia ligera en el borde.

El entrenamiento se asocia al conjunto de datos Tonic/unified-drone-acoustic-cuas, con validación sobre la partición `windows_5s`, es decir, ventanas de audio de 5 segundos. No se dispone de información sobre número de tokens, composición del dataset, técnicas de RLHF/DPO ni innovaciones de decodificación; estos datos no están disponibles en la información proporcionada.

## Capacidades

- Clasificación de audio para detección de presencia de drones en señal acústica.
- Detección de *wake* acústico: identificación de ventanas de 5 segundos con actividad relevante antes de la clasificación.
- Clasificación del tipo de sonido dentro del conjunto de datos unificado de C-UAS.
- Inferencia en el borde mediante ONNX Runtime, adecuada para dispositivos de bajo consumo.
- Soporte de tool calling, agentes, razonamiento multi-paso, visión o audio generativo: no disponible (no son capacidades de este modelo).
- Capacidades multilingües: no aplicables (modelo acústico, no lingüístico).

## Casos de uso

- Vigilancia acústica perimetral: el modelo procesa ventanas de 5 segundos de audio de micrófonos distribuidos para detectar la aproximación de drones y activar alertas tempranas en instalaciones sensibles.
- Sistemas C-UAS de bajo coste: integración del modelo ONNX en nodos de borde con onnxruntime para clasificar señales acústicas sin depender de conectividad a la nube.
- Monitorización de infraestructuras críticas: despliegue en aeropuertos, plantas industriales o recintos penitenciarios para detectar actividad de aeronaves no tripuladas en tiempo casi real.
- Filtrado previo de señal (*wake*) en pipelines de audio: uso de la etapa de wake para reducir el cómputo de clasificación posterior, activando el clasificador solo cuando hay indicios de dron.
- Investigación en detección acústica: base reproducible para comparar arquitecturas convolucionales y estrategias de compuerta en tareas de clasificación de sonidos de dron.
- Despliegue en dispositivos empotrados: ejecución en placas con aceleración ONNX o CPU de bajo consumo para sensores acústicos autónomos en campo.
- Prototipado de sistemas de alerta temprana: combinación del modelo con lógica de agregación temporal para reducir falsos positivos en entornos con ruido urbano.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| unified_val_F1 | windows_5s validation | 0.9672 |
| wake_duty_cycle | windows_5s validation | 0.7675 |
| heldout_wake_F1 | windows_5s validation | 0 |

El valor de `heldout_wake_F1` igual a 0 indica que el modelo no generaliza la detección de wake a la partición reservada, lo que supone una limitación crítica para producción. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (0.0 GB) y el formato ONNX, se trata de un modelo muy ligero, apto para CPU.
- GPU recomendadas: no disponible; el modelo está etiquetado como *edge-ai*, por lo que su despliegue típico es en CPU o aceleradores de borde, no en GPU de datacenter.
- Compatibilidad con GPU de consumo: probable en cualquier GPU con soporte ONNX Runtime, aunque no se especifican requisitos.
- Opciones de despliegue: ONNX Runtime (declarado); otras opciones como vLLM, llama.cpp, Ollama o TGI no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de detección acústica de drones con los que establecer una comparación de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El modelo es de acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de su descarga.
- El valor `heldout_wake_F1` de 0 en la partición reservada sugiere una generalización deficiente de la etapa de wake; no debe asumirse un rendimiento equivalente al de validación.
- Los resultados de benchmarks están declarados por el autor y no están verificados (`verified: false`).
- No se dispone de información sobre sesgos, composición del dataset ni dominios de audio cubiertos, lo que limita la evaluación de riesgos.
- Es un modelo acústico especializado; no debe emplearse para generación de texto, código ni tareas lingüísticas.
- La licencia Apache 2.0 permite uso comercial, pero el acceso gated puede imponer condiciones adicionales que deben revisarse.
- El tamaño del repositorio es 0.0 GB, lo que puede indicar que los pesos no están publicados o que el artefacto es de tamaño despreciable; conviene verificar la integridad antes de desplegar.
- No se declaran idiomas ni requisitos de hardware, lo que dificulta planificar el despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/detectonic-0.1.1-KTA-w3-cnn6_custom-s0
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.0-KTA
- Dataset: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas
- Los resultados de búsqueda web no contienen enlaces relevantes al modelo (corresponden a entidades no relacionadas).
