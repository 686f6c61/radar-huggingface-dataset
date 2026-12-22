# xpuenabler/GR00T-N1.7-3B-brils-seat-button-press-gcr5-pressend

## Resumen

GR00T-N1.7-3B-brils-seat-button-press-gcr5-pressend es un ajuste fino de un modelo de vision-lenguaje-accion (VLA) para robotica, derivado de la familia GR00T N1.7 de NVIDIA. En concreto, parte del checkpoint `geonmin-kim/GR00T-N1.7-3B-brils-seat-button-press-gcr5` (entrenado 20.000 pasos sobre episodios completos) y lo ajusta durante 10.000 pasos adicionales sobre una version recortada del mismo dataset, cortada al final de la pulsacion del boton (100 episodios, 24.673 fotogramas).

El objetivo del ajuste es ensenar a la politica a permanecer sobre el control despues de pulsarlo, en lugar de retirarse: en el ultimo fotograma la accion coincide con el estado. Solo se entrenan el proyector y la cabeza de accion de difusion; el LLM y el codificador de vision permanecen congelados.

Es relevante como ejemplo de especializacion de un VLA de 3B parametros para una tarea de manipulacion concreta (pulsar un boton de asiento) sobre un robot GCR5, con dos camaras (`top` y `wrist`) y acciones de 6 articulaciones en radianes. Su publicacion es muy reciente y su adopcion es practicamente nula (10 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) basada en GR00T N1.7; backbone de vision-lenguaje `nvidia/Cosmos-Reason2-2B` (config compatible con `Qwen/Qwen3-VL-2B-Instruct`) mas cabeza de accion de difusion |
| Parametros totales | 3.144.016.000 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (`nvidia-open-model-license`) |
| Formato de pesos | safetensors (libreria `lerobot`; repo de 35,3 GB con checkpoints en pasos 2500, 5000, 7500 y 10000) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GR00T N1.7: un backbone de vision-lenguaje (`Cosmos-Reason2-2B`, con configuracion y tokenizador compatibles con `Qwen/Qwen3-VL-2B-Instruct`) que procesa observaciones visuales y texto, y una cabeza de accion de difusion que genera fragmentos de accion de 16 pasos relativos al estado actual. La entrada incluye dos camaras (`top` y `wrist`, fotograma actual) y un estado de 6 posiciones articulares en radianes. El embodiment se registra con la etiqueta `NEW_EMBODIMENT` y la configuracion `brils_gcr5_config.py` / `modality.json`.

El ajuste fino parte del checkpoint de `geonmin-kim/GR00T-N1.7-3B-brils-seat-button-press-gcr5` (20.000 pasos sobre episodios completos) y entrena 10.000 pasos con batch global 64, learning rate 1e-4 con warmup del 5% y decaimiento coseno, weight decay 1e-5, y aumento de datos de color jitter (brillo 0,3; contraste 0,4; saturacion 0,5; tono 0,08). Solo se ajustan el proyector y la cabeza de accion de difusion; el LLM y el codificador de vision estan congelados. Las estadisticas de normalizacion se recalcularon sobre el dataset de press-end. El entrenamiento se realizo en una RTX PRO 6000 de 96 GB con el codigo `NVIDIA/Isaac-GR00T` (`main`, commit `83485ee`, script `gr00t/experiment/launch_finetune.py`). No se incluyen estados del optimizador.

## Capacidades

- Generacion de acciones roboticas de 6 articulaciones (chunks de 16 pasos relativos al estado actual) a partir de observaciones visuales y de estado.
- Control de manipulacion especifico: pulsar un boton de asiento y mantener la posicion tras la pulsacion.
- Procesamiento multimodal de dos camaras (`top` y `wrist`) junto con el estado articular.
- Ejecucion mediante la clase `Gr00tPolicy` de Isaac-GR00T con `EmbodimentTag.NEW_EMBODIMENT`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues; el modelo es una politica VLA, no un asistente conversacional.
- El backbone de vision-lenguaje puede requerir acceso al modelo `nvidia/Cosmos-Reason2-2B` (gated) o una copia local de la configuracion y tokenizador de `Qwen/Qwen3-VL-2B-Instruct`.

## Casos de uso

- Automatizacion de pulsacion de botones en robot GCR5: la politica genera acciones de 6 articulaciones para aproximarse, pulsar y mantener la posicion sobre el control, gracias al ajuste especifico de press-end que evita la retirada tras la pulsacion.
- Integracion en pipelines de Isaac-GR00T: se carga con `Gr00tPolicy` usando la etiqueta `NEW_EMBODIMENT` y se ejecuta en CUDA, lo que facilita su despliegue en entornos de simulacion o laboratorio con el robot GCR5.
- Investigacion en ajuste fino de VLA: sirve como referencia de como un ajuste corto (10.000 pasos) sobre un subconjunto de episodios modifica el comportamiento final de una politica preentrenada.
- Evaluacion de estrategias de recorte de datos: el dataset de press-end (24673 fotogramas) permite comparar el efecto de truncar episodios en el momento de la pulsacion frente al entrenamiento con episodios completos.
- Prototipado de tareas de manipulacion con dos camaras: el uso de vistas `top` y `wrist` es adecuado para tareas donde la precision de la punta del efector es critica.
- Base para nuevos ajustes finos en tareas relacionadas con botones o controles: al estar congelados el LLM y el codificador de vision, se puede reentrenar solo el proyector y la cabeza de accion con nuevos datos de la misma morfologia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El repo ocupa 35,3 GB e incluye cuatro checkpoints completos; un unico checkpoint de 3,14B parametros en safetensors en precision completa rondaria los 6-7 GB, aunque no se especifica la precision de los pesos.
- GPU recomendadas: el entrenamiento se realizo en 1x RTX PRO 6000 de 96 GB. Para inferencia no se indica GPU concreta; por tamano del backbone (2B) y la cabeza de difusion, se requiere una GPU con CUDA y VRAM suficiente para el checkpoint completo.
- Cabe en GPU consumer: no disponible (no se documenta).
- Opciones de despliegue: `Gr00tPolicy` de `NVIDIA/Isaac-GR00T` con `device="cuda"`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GR00T-N1.7-3B-brils-seat-button-press-gcr5-pressend (este) | 3,14B | no disponible | NVIDIA Open Model License | Hugging Face, 10 descargas |
| geonmin-kim/GR00T-N1.7-3B-brils-seat-button-press-gcr5 (modelo base del ajuste) | 3,14B (misma familia) | no disponible | NVIDIA Open Model License (derivado) | Hugging Face |
| nvidia/GR00T-N1.7-3B (modelo raiz) | ~3B (familia N1.7) | no disponible | NVIDIA Open Model License | Hugging Face (posible acceso restringido) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: entrenado unicamente para la tarea de pulsar un boton de asiento con el robot GCR5; no es un VLA generalista.
- El backbone `nvidia/Cosmos-Reason2-2B` es un modelo con acceso restringido (gated); sin acceso hay que apuntar `model_name` en `config.json` y `processor_config.json` a una copia local de la configuracion y tokenizador de `Qwen/Qwen3-VL-2B-Instruct`, y la ruta local debe contener `Qwen/Qwen3-VL`.
- Licencia NVIDIA Open Model License: es necesario revisar sus terminos para uso comercial y redistribucion; no es una licencia permisiva tipo Apache o MIT.
- La model card incluye una nota de confidencialidad y propiedad de Nota Inc. (2026), lo que anade una restriccion adicional a tener en cuenta.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de robustez; al ser una politica de control, los fallos se manifiestan como acciones incorrectas, no como texto.
- No se especifican idiomas soportados ni longitud de contexto; las entradas de texto del backbone no estan cuantificadas en la documentacion.
- El repo incluye cuatro checkpoints y ocupa 35,3 GB, lo que complica su despliegue en entornos con almacenamiento limitado.
- No se incluyen estados del optimizador, por lo que reanudar el entrenamiento exacto no es posible sin reconstruirlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xpuenabler/GR00T-N1.7-3B-brils-seat-button-press-gcr5-pressend
- Modelo base del ajuste: https://huggingface.co/geonmin-kim/GR00T-N1.7-3B-brils-seat-button-press-gcr5
- Dataset de press-end: https://huggingface.co/datasets/geonmin-kim/brils-seat-button-press-gcr5-pressend
- Modelo raiz de NVIDIA: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Backbone de vision-lenguaje: https://huggingface.co/nvidia/Cosmos-Reason2-2B
- Configuracion alternativa de backbone: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Codigo de entrenamiento e inferencia: https://github.com/NVIDIA/Isaac-GR00T
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
