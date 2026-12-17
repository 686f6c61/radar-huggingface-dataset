# OpenRAL/rskill-diffusion-pusht-pusht-fp32

## Resumen

rskill-diffusion-pusht-pusht-fp32 es un paquete de política de difusión (Diffusion Policy) publicado por OpenRAL, que envuelve el checkpoint `lerobot/diffusion_pusht` de LeRobot mediante un manifiesto `rskill.yaml`. El modelo subyacente es una U-Net 1-D de aproximadamente 263 millones de parámetros entrenada con el algoritmo Diffusion Policy de Chi et al. (2023) para el benchmark de manipulación PushT 2-D, en el que un efector final empuja un bloque en forma de T sobre un lienzo de 512 × 512 píxeles.

No se trata de un modelo de lenguaje: es una política visuomotora que genera secuencias de acciones (chunks de longitud 8 dentro de un horizonte de 16) a partir de observaciones de cámara RGB de 96 × 96 píxeles y del estado del robot. Su relevancia radica en que sirve como prueba extrema del contrato de "queue-drain" de OpenRAL: el coste de inferencia por chunk está dominado por el bucle de desruido de 100 pasos DDPM, de modo que las extracciones en caché resultan prácticamente gratuitas.

El paquete se distribuye en precisión fp32, con licencia Apache-2.0 y uso comercial permitido. Está etiquetado como VLA (vision-language-action) y rol `s1` dentro del ecosistema OpenRAL, aunque sus capacidades reales se limitan a la política de control para el entorno simulado `gym_pusht`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 1-D con denoiser DDPM (Diffusion Policy) |
| Parametros totales | ~263 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control; horizonte de acción de 16 pasos, chunk de 8) |
| Tipos de cuantizacion | fp32 (única variante publicada) |
| Idiomas soportados | en (etiqueta de la model card; el modelo no procesa lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | pesos referenciados desde `hf://lerobot/diffusion_pusht` (no se copian en este paquete) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Diffusion Policy propuesta por Chi et al. (2023): una U-Net 1-D de ~263 M de parámetros que actúa como denoiser dentro de un proceso DDPM de 100 pasos. En cada inferencia se genera un chunk de 8 acciones dentro de un horizonte de 16, condicionado por la observación visual (cámara RGB de 96 × 96 píxeles en `float32`) y el estado del efector. El coste por chunk está dominado por el bucle de desruido de 100 pasos, lo que motiva el diseño de ejecución por chunks de OpenRAL.

El entrenamiento se realizó sobre el benchmark PushT 2-D (`gym_pusht` con `pymunk` como motor de cuerpos rígidos), donde un efector final debe empujar un bloque en forma de T hasta una pose objetivo. No se dispone de información sobre el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables a una política de difusión). La innovación técnica destacable es el propio paradigma de difusión para políticas visuomotoras, que modela la distribución multimodal de acciones mediante un proceso generativo iterativo en lugar de una regresión directa.

## Capacidades

- Generación de acciones de control visuomotoras para el entorno PushT 2-D (empuje de un bloque en forma de T).
- Producción de chunks de acción de longitud 8 dentro de un horizonte de 16, con 100 pasos de desruido DDPM por chunk.
- Procesamiento de observaciones de cámara RGB de 96 × 96 píxeles en `float32` (clave `observation.images.camera1`, renombrada a `observation.image` mediante el manifiesto).
- Ejecución en entorno simulado `gym_pusht/PushT-v0` con `pymunk`.
- Integración con el runtime de OpenRAL mediante manifiesto `rskill.yaml` y contrato de ejecución por chunks (`ChunkedExecutor`).
- No soporta tool calling, function calling, agentes multi-paso, razonamiento textual ni capacidades multilingües: es una política de control, no un modelo de lenguaje.
- No dispone de modo de razonamiento (thinking), visión general ni audio.

## Casos de uso

- Evaluación de referencia del contrato queue-drain de OpenRAL: el modelo sirve como prueba extrema porque el coste por chunk está dominado por el bucle DDPM de 100 pasos, permitiendo verificar que las extracciones en caché son prácticamente gratuitas.
- Benchmark reproducible de manipulación 2-D: ejecutar el protocolo completo de 50 episodios (`openral benchmark run --suite pusht --rskill diffusion-pusht`) para comparar políticas de control en condiciones controladas.
- Desarrollo y depuración de pipelines de ejecución por chunks: usar el chunk de 8 acciones y horizonte de 16 para validar la lógica de `ChunkedExecutor` y el vaciado de cola en un caso con latencia dominada por el denoiser.
- Validación de integración VLA × Robot × Sim: el paquete forma parte de la matriz de compatibilidad documentada en `docs/reference/vla_compatibility.md`, útil para comprobar la interoperabilidad entre manifiestos de robot, escenas y políticas.
- Demostración educativa de Diffusion Policy: reproducir el entrenamiento y la inferencia de Chi et al. (2023) sobre PushT con un entorno simulado ligero que puede ejecutarse incluso en CPU para un episodio de demostración.
- Pruebas de integración continua en simulación: el test `tests/sim/test_pusht_2d_diffusion_pusht.py` permite validar cambios en el runtime de OpenRAL sin necesidad de hardware robótico real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita (`min_vram_gb: null` en el manifiesto). Con ~263 M de parámetros en fp32, la estimación teórica ronda los 1-2 GB de VRAM para pesos, más overhead del runtime.
- GPU recomendadas: no se especifican modelos concretos. El manifiesto reporta una medición en RTX 4070 Laptop con latencia de chunk completo en caliente de aproximadamente 1 756 ms, dominada por el bucle DDPM de 100 pasos.
- Cabe en GPU de consumo: sí, según la medición en RTX 4070 Laptop; el episodio de demostración de un solo paso puede ejecutarse en CPU (`just sim-diffusion-pusht`).
- Opciones de despliegue: runtime PyTorch de OpenRAL (`runtime: pytorch`), con ejecución vía `openral benchmark scene` y `openral benchmark run`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política de difusión).
- Latencia y throughput estimados: `latency_budget.per_chunk_ms` de 1 250 ms; latencia medida en caliente de ~1 756 ms por chunk completo en RTX 4070 Laptop. El campo `latency_ms` del manifiesto indica 1 250,0 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenRAL/rskill-diffusion-pusht-pusht-fp32 | ~263 M | Horizonte 16, chunk 8 | No disponible | Apache-2.0 | Hugging Face (paquete rSkill) |
| lerobot/diffusion_pusht | ~263 M | Horizonte 16, chunk 8 | No disponible | Apache-2.0 | Hugging Face (checkpoint upstream) |
| Otras políticas de manipulación 2-D (p. ej. ACT, TDMPC) | no disponible | no disponible | no disponible | no disponible | no disponible |

El paquete de OpenRAL no copia los pesos: referencia `hf://lerobot/diffusion_pusht` como `weights_uri`, por lo que comparte arquitectura y pesos con el checkpoint upstream de LeRobot. La diferencia es el manifiesto `rskill.yaml` que añade metadatos de ejecución (rol `s1`, etiqueta de embodiment `pusht`, presupuesto de latencia y contrato de chunks). No se dispone de datos de benchmarks para establecer comparaciones cuantitativas con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Al ser una política entrenada en simulación sobre PushT, su comportamiento está restringido al dominio de ese benchmark y no generaliza a otros entornos o robots.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje; el riesgo equivalente es la generación de acciones fuera de distribución si la observación se aleja de las condiciones de entrenamiento.
- Limitaciones de contexto o idioma: el modelo no procesa lenguaje; la etiqueta `en` de la model card es administrativa. El horizonte de acción está fijado en 16 pasos con chunks de 8, lo que limita la planificación a largo plazo.
- Restricciones de licencia: Apache-2.0, con `is_commercial_use_allowed: true`. El paquete (`rskill.yaml`, `README.md`) y los pesos upstream comparten licencia.
- Caveats para producción: la latencia por chunk (~1 756 ms en RTX 4070 Laptop) está dominada por el bucle DDPM de 100 pasos, lo que puede ser prohibitivo en control en tiempo real; el modelo solo está validado en simulación (`gym_pusht`), no en hardware físico; requiere la clave de observación `observation.image` (renombrada desde `camera1` por el manifiesto); la inferencia está marcada como `inference: false` en los metadatos de la model card, lo que conviene verificar antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/OpenRAL/rskill-diffusion-pusht-pusht-fp32
- Checkpoint upstream: https://huggingface.co/lerobot/diffusion_pusht
- Paper Diffusion Policy: https://arxiv.org/abs/2303.04137
- Repositorio OpenRAL: https://github.com/OpenRAL/openral
- Vídeo de demostración: https://huggingface.co/datasets/OpenRAL/website-media/resolve/main/benchmarks/pusht_diffusion_success/full.mp4
- Catálogo de rSkills: https://openral.com/rskills
