# xpuenabler/GR00T-N1.7-3B-brils-seat-button-press-gcr5-pressend-mla100-mxq

## Resumen

GR00T-N1.7-3B-brils-seat-button-press-gcr5-pressend-mla100-mxq es una compilación cuantizada en formato MXQ del modelo base GR00T-N1.7-3B, un modelo de visión-lenguaje-acción (VLA) orientado a robótica desarrollado sobre la arquitectura GR00T de NVIDIA. El modelo ha sido ajustado (fine-tuning) por el usuario xpuenabler para una tarea concreta de manipulación robótica: pulsar el botón de un asiento en un entorno simulado con el embodiment "brils-seat-button-press-gcr5-pressend", y posteriormente compilado para el acelerador NPU Mobilint MLA100 (ARIES, target `aries-rb`) mediante qbcompiler 1.4.1.

El paquete contiene cuatro bloques MXQ separados (vision, language, encode y denoise_step) que suman aproximadamente 2,6 GB de pesos cuantizados, más un archivo tar de artefactos de compilación de 19,5 GB con datos de calibración y salidas de referencia. El modelo base tiene 3B parámetros y sigue un esquema de difusión para la generación de acciones (denoise_step), combinando un codificador de visión, un backbone de lenguaje y un módulo de difusión para producir trayectorias de acción.

La relevancia de esta ficha es limitada y muy específica: se trata de un artefacto de despliegue en hardware propietario (Mobilint MLA100) para una tarea robótica concreta, no de un modelo de propósito general. Además, el propio autor advierte de que la compilación solo ha completado la Parte 1 (compilación en GPU RTX 3090) y no ha sido verificada en el MLA100 (`verified: false`), por lo que no debe usarse en producción sin ejecutar los pasos de verificación de la Parte 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) basada en GR00T N1.7: codificador de visión + backbone de lenguaje + módulo de difusión para acciones (denoise_step) |
| Parametros totales | 3B (según el nombre del modelo base GR00T-N1.7-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXQ (formato propietario de Mobilint, compilado con qbcompiler 1.4.1); rotación aplicada al bloque language |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license (etiqueta `license: other`) |
| Formato de pesos | MXQ (4 bloques: vision 418 MB, language 820 MB, encode 205 MB, denoise_step 1.222 MB); checkpoint base en safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GR00T N1.7 de NVIDIA para robótica, que combina un codificador de visión, un backbone de lenguaje y un módulo de difusión que genera acciones mediante un proceso de denoising iterativo (bloque `denoise_step`). El paquete MXQ separa explícitamente estos componentes en cuatro bloques compilados de forma independiente: `vision`, `language`, `encode` y `denoise_step`. El bloque `language` lleva una rotación de pesos (`rotation.npy`) aplicada durante la cuantización.

El fine-tuning se realizó sobre el dataset `geonmin-kim/brils-seat-button-press-gcr5-pressend`, que contiene instrucciones y trayectorias para la tarea de pulsar un botón de asiento. La calibración para la cuantización MXQ utilizó 320 frames de ese dataset (5 instrucciones × 64, distribuidas a lo largo del progreso de la trayectoria y de los episodios), pasados por la política de referencia en GPU con el mismo recorder que `run_server.py --capture-dir`. Los conteos de muestras de calibración fueron: vision 640, language 320, encode 320 y denoise_step 1.280, con longitudes de token de 194/195.

La compilación se ejecutó en una RTX 3090 (GPU 0) con qbcompiler 1.4.1, con tiempos y picos de memoria por bloque: encode 4m16s (10.357 MiB), language 17m52s (10.739 MiB), denoise_step 59m38s (18.947 MiB) y vision 21m38s (23.821 MiB). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de preentrenamiento ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de acciones robóticas (action policy) para el embodiment `brils-seat-button-press-gcr5-pressend`, orientada a la tarea de pulsar un botón de asiento.
- Procesamiento multimodal: el bloque `vision` procesa observaciones visuales y el bloque `language` procesa instrucciones en lenguaje natural.
- Generación de trayectorias de acción mediante difusión iterativa (`denoise_step`).
- Ejecución en hardware NPU Mobilint MLA100 (ARIES, target `aries-rb`) tras completar la Parte 2 de verificación.
- No se dispone de información sobre soporte de tool calling, function calling, agentes multi-paso, capacidades multilingües ni modos de razonamiento (thinking mode).

## Casos de uso

- Automatización de tareas de manipulación en simulación Isaac Sim: el modelo está ajustado para pulsar el botón de un asiento en el entorno `brils-seat-button-press-gcr5-pressend`, por lo que su uso principal es la evaluación de políticas VLA en ese simulador concreto.
- Despliegue en NPU Mobilint MLA100 para inferencia de bajo consumo: el paquete MXQ está compilado específicamente para el acelerador MLA100, lo que permite ejecutar la política en hardware de borde una vez verificada la Parte 2.
- Validación de pipelines de cuantización MXQ: el paquete incluye datos de calibración, salidas de referencia y scripts de verificación (`part2_verify_brils.sh`, `part2_action_compare_brils.sh`) que permiten comparar la política en CPU frente a NPU mediante coseno de acciones.
- Benchmark de latencia en MLA100: el script `part2_latency.sh` permite medir la latencia de inferencia del modelo compilado en el NPU.
- Investigación en políticas VLA para robótica: el modelo base GR00T N1.7-3B y este fine-tuning sirven como punto de partida para experimentos de ajuste fino en tareas de manipulación específicas.
- Integración en pipelines de robótica con Isaac Sim: el modelo puede integrarse en el bucle de control del simulador para evaluar políticas entrenadas antes de transferirlas a hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas de compilación (tiempos y picos de memoria GPU por bloque) y una comparación de compatibilidad de checkpoint entre versiones de código: coseno de acción mínimo 1.00000, MAE medio 1,8e-04 rad y error absoluto máximo 0,011 rad (1/320 muestras por encima de 0,01). No hay datos de MMLU, HumanEval, GSM8K ni de éxito en la tarea robótica.

## Requisitos de hardware

- Compilación (Parte 1): RTX 3090 con 24 GB de VRAM; pico máximo de 23.821 MiB en el bloque `vision`, 18.947 MiB en `denoise_step`, 10.739 MiB en `language` y 10.357 MiB en `encode`.
- Inferencia en producción: NPU Mobilint MLA100 (ARIES, target `aries-rb`); no se dispone de datos de VRAM para inferencia en GPU.
- Peso de los artefactos: 22,2 GB de repositorio, de los cuales 19,5 GB corresponden al tar de la Parte 1 y aproximadamente 2,6 GB a los cuatro bloques MXQ.
- Opciones de despliegue: el paquete está diseñado para el stack `xpu-vla-for-mla100` (scripts `part2_unpack.sh`, `setup_brils_pressend_model.sh`, `part2_verify_brils.sh`, `part2_action_compare_brils.sh`, `part2_latency.sh`). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el script `part2_latency.sh` está pensado para medirlos en el MLA100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GR00T-N1.7-3B-brils-seat-button-press-gcr5-pressend-mla100-mxq (este) | 3B | no disponible | VLA robótica, tarea de pulsar botón | nvidia-open-model-license | Hugging Face, MXQ para MLA100 |
| GR00T-N1.7-3B-brils-seat-button-press-gcr5-pressend (base) | 3B | no disponible | VLA robótica, mismo fine-tuning | nvidia-open-model-license | Hugging Face, safetensors |
| GR00T N1.7-3B (modelo original de NVIDIA) | 3B | no disponible | VLA robótica general | nvidia-open-model-license | no disponible en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Estado de verificación: el manifiesto indica `verified: false`; la compilación solo ha completado la Parte 1 (GPU) y no ha sido verificada en el MLA100. No debe usarse en producción sin ejecutar la Parte 2 en el servidor MLA100.
- Especificidad extrema: el modelo está ajustado para una única tarea (pulsar el botón de un asiento en el embodiment `brils-seat-button-press-gcr5-pressend`); no es un modelo de propósito general.
- Hardware propietario: los pesos MXQ solo son ejecutables en el NPU Mobilint MLA100 con el stack `xpu-vla-for-mla100`; no hay soporte indicado para GPU de consumo ni para frameworks estándar.
- Compatibilidad de código: el código GR00T incluido es más antiguo que el usado en entrenamiento y rechaza la clave `strict_action_padding_mask`; se requiere aplicar `processor_config.compat.json` (solo elimina esa clave, los pesos no cambian).
- Simulador: los pasos LIBERO 2-4, 2-8 y 2-9 del guide no aplican; el simulador de este modelo es Isaac Sim.
- Conflicto de logs: si el set MXQ anterior `brils-seat-button-press-gcr5` está en el mismo servidor, hay que mover su `gr00t/logs/part1/` antes de ejecutar `part2_unpack.sh`.
- Licencia: nvidia-open-model-license; es necesario revisar sus términos para uso comercial.
- Sesgos y alucinación: no se dispone de información sobre sesgos conocidos ni sobre tasas de alucinación.
- Idiomas: no se dispone de información sobre los idiomas soportados.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/xpuenabler/GR00T-N1.7-3B-brils-seat-button-press-gcr5-pressend-mla100-mxq
- Modelo base (fine-tuning): https://huggingface.co/xpuenabler/GR00T-N1.7-3B-brils-seat-button-press-gcr5-pressend
- Dataset de entrenamiento: https://huggingface.co/datasets/geonmin-kim/brils-seat-button-press-gcr5-pressend
- Guía de despliegue: `nota-github/xpu-vla-for-mla100` (referenciada en la model card; no se proporciona URL directa)
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
