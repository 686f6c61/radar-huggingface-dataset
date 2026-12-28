# Tinghong-Ye66/Movens-Live

## Resumen

Movens-Live es un modelo de investigación para interacción humanoide en full-duplex, es decir, capaz de generar de forma concurrente habla y movimiento corporal completo mientras recibe audio y vídeo en tiempo real. Lo publica el usuario de Hugging Face Tinghong-Ye66 y se distribuye como pesos de inferencia derivados mediante fine-tuning de Qwen2.5-Omni-3B, un modelo multimodal de audio, vídeo y texto.

El modelo resuelve el problema de la interacción continua y reactiva en robots humanoides: en lugar de esperar a que termine el turno del usuario, procesa audio de forma incremental y produce movimiento corporal (en el espacio de articulaciones del robot G1) junto con eventos de habla y comportamiento. El repositorio pesa 4,5 GB y declara 1.128.931.010 parámetros en los metadatos del Hub.

Es relevante porque combina generación de movimiento a 50 Hz, habla y percepción multimodal en un único bucle de inferencia con ventana deslizante de 0,4 segundos, una arquitectura poco habitual en el ecosistema open source de robótica. La licencia Qwen Research restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivado de Qwen2.5-Omni-3B; el repositorio no detalla si se modifica la arquitectura del backbone) |
| Parametros totales | 1.128.931.010 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible; el runtime usa una ventana deslizante de 0,6 s de audio a 16 kHz, vídeo a 5 fps y movimiento a 50 Hz |
| Tipos de cuantizacion | No disponible (pesos en safetensors sin variantes cuantizadas publicadas) |
| Idiomas soportados | No disponible |
| Licencia | qwen-research (etiqueta `license: other`, `license_name: qwen-research`); el código se distribuye aparte bajo Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), cargados por la librería `movens-live` |

## Arquitectura y entrenamiento

Movens-Live se construye como un fine-tuning sobre Qwen2.5-Omni-3B, un modelo multimodal de 3B parámetros que procesa texto, audio y vídeo. El repositorio incluye configuración del modelo y estadísticas de normalización, y el cargador de la librería `movens-live` lee directamente los parámetros guardados. El checkpoint publicado registra 3.925 pasos de fine-tuning de movimiento según el manifiesto `checkpoint.json`; el paper reporta resultados de un checkpoint anterior.

El bucle de inferencia es incremental: cada 0,4 segundos se leen los últimos 0,6 segundos de audio a 16 kHz, se muestrea vídeo opcional a 5 fps y se generan movimiento G1 a 50 Hz junto con eventos de habla y comportamiento. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de movimiento corporal completo para el robot humanoide G1 a 50 Hz.
- Generación de habla concurrente con el movimiento (interacción full-duplex).
- Percepción multimodal: entrada de audio a 16 kHz y vídeo opcional a 5 fps.
- Generación de eventos de comportamiento además de movimiento y habla.
- Operación en streaming con ventana deslizante de 0,6 s y paso de 0,4 s.
- Razonamiento multimodal heredado de Qwen2.5-Omni-3B (no cuantificado en la documentación disponible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Recepción e interacción en robots humanoides: el modelo procesa audio continuamente con una ventana de 0,6 s y genera movimiento G1 a 50 Hz, lo que permite que el robot responda con gestos mientras el usuario habla.
- Asistentes de atención presencial: con vídeo opcional a 5 fps y audio a 16 kHz, el modelo puede detectar presencia y responder con habla y gestos en un mismo bucle de 0,4 s.
- Teleoperación aumentada: el modelo puede generar movimiento reactivo del G1 a partir de la entrada de audio y vídeo, reduciendo la latencia percibida frente a esquemas turn-based.
- Investigación en interacción full-duplex: el dataset Movens-Duplex y el benchmark Movens-Duplex-Bench permiten evaluar la generación concurrente de habla y movimiento.
- Prototipado de comportamientos en robótica social: los eventos de comportamiento generados junto al movimiento facilitan la definición de estados de interacción.
- Evaluación comparativa de modelos omni en tareas de robótica: el modelo sirve como baseline al estar construido sobre Qwen2.5-Omni-3B con fine-tuning de movimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor referencia un benchmark propio (Movens-Duplex-Bench) y una guía de evaluación, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repo pesa 4,5 GB y los pesos suman 1.128.931.010 parámetros; en punto flotante de 16 bits se situaría en torno a 2,3 GB de pesos más el backbone Qwen2.5-Omni-3B y el coste de vídeo/audio.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU consumer: no disponible en la información proporcionada.
- Opciones de despliegue: la librería `movens-live` (cargador propio) sobre Qwen2.5-Omni-3B, con descarga mediante `hf download`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el runtime está diseñado para un ciclo de 0,4 s con ventana de audio de 0,6 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Notas |
|---|---|---|---|---|---|
| Movens-Live | 1.128.931.010 (metadatos Hub) | Ventana deslizante de 0,6 s | Audio, vídeo, movimiento, habla | qwen-research | Fine-tuning de Qwen2.5-Omni-3B; full-duplex |
| Qwen2.5-Omni-3B | 3B | No disponible | Texto, audio, vídeo | qwen-research | Modelo base del que deriva |
| Otras alternativas de robótica full-duplex | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información |

## Limitaciones y advertencias

- La licencia `qwen-research` restringe el uso comercial; el código se licencia aparte bajo Apache-2.0.
- El modelo está diseñado específicamente para el robot G1 y su espacio de movimiento; no se documenta generalización a otras plataformas.
- El checkpoint publicado es posterior al reportado en el paper (3.925 pasos de fine-tuning), por lo que las cifras del paper no corresponden necesariamente a estos pesos.
- El runtime asume una ventana de audio de 0,6 s y un paso de 0,4 s; configuraciones distintas no están documentadas.
- No se documentan idiomas soportados ni sesgos conocidos.
- Riesgo de alucinación en la generación de habla y eventos de comportamiento: no evaluado en la información disponible.
- Requiere cargar por separado Qwen2.5-Omni-3B y el cargador `movens-live`; el proceso no está integrado en ecosistemas de despliegue habituales.

## Enlaces

- Hugging Face: https://huggingface.co/Tinghong-Ye66/Movens-Live
- Repositorio de código: https://github.com/yediong/Movens-Live
- Paper: https://arxiv.org/abs/2612.33213
- Dataset: https://huggingface.co/datasets/Tinghong-Ye66/Movens-Duplex
- Benchmark: https://huggingface.co/datasets/Tinghong-Ye66/Movens-Duplex-Bench
- Guía de evaluación: https://huggingface.co/datasets/Tinghong-Ye66/Movens-Duplex-Bench/blob/main/EVALUATION.md
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Omni-3B
