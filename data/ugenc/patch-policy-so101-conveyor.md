# ugenc/patch-policy-so101-conveyor

## Resumen

Patch Policy SO-101 Conveyor es un checkpoint de política robótica entrenada mediante aprendizaje por imitación para la tarea de clasificación en cinta transportadora ("conveyor-sorting") sobre el brazo robótico SO-101 en simulación MuJoCo. Lo publica el usuario `ugenc` bajo el ecosistema `physicalai` (Physical AI Studio) y se distribuye con licencia Apache 2.0.

El modelo emplea la arquitectura Patch Policy, que combina un extractor visual DINOv2 con un cabezal de generación de acciones VQ-BeT. La política consume historiales de 5 fotogramas procedentes de dos cámaras (`overview` y `wrist`) y devuelve un vector de 6 articulaciones para el brazo SO-101, a una frecuencia nativa de 30 Hz.

Es relevante porque ejemplifica el flujo completo de un proyecto de robótica de imitación reproducible: dataset fijado por revisión, receta de entrenamiento incluida, checkpoint seleccionado por validación y exportaciones listas para despliegue en Torch y OpenVINO. El repositorio ocupa 0,9 GB e incluye `model.ckpt`, `config.yaml` y los directorios `exports/torch/` y `exports/openvino/`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Patch Policy (DINOv2 como extractor visual + VQ-BeT como cabezal de acciones) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; historial de observación de 5 fotogramas |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.ckpt`; exportaciones Torch (`patchpolicy.pt`) y OpenVINO (`patch_policy`) |

## Arquitectura y entrenamiento

La política sigue el paradigma Patch Policy: un backbone visual DINOv2 procesa las observaciones de las cámaras `overview` y `wrist`, y un cabezal VQ-BeT (Vector-Quantized Behavior Transformer) genera las acciones discretizadas y decodificadas a 6 articulaciones del SO-101. La entrada es un historial de 5 fotogramas, lo que aporta contexto temporal corto para inferir velocidad y dirección del movimiento en la cinta.

El entrenamiento se realizó sobre el dataset `physicalai-studio/conveyor-sort-sim-demos-100-episodes` (revisión `17db8f758b32141d795a71a064cfa9f5c6341b5b`), con 100 episodios de demostración en simulación, a 30 Hz de frecuencia de acciones. Se ejecutaron 60 épocas y se seleccionó el checkpoint de la época 56 mediante top-5 por pérdida de validación. La receta exacta está en `config.yaml`. No se documenta el número de tokens ni si hubo etapas de RLHF/DPO, algo esperable en un modelo de imitación supervisada.

## Capacidades

- Generación de acciones de control para el brazo robótico SO-101 (6 articulaciones) a partir de observaciones visuales.
- Procesamiento multimodal visual con dos cámaras simultáneas (`overview` y `wrist`).
- Razonamiento temporal corto mediante historial de 5 fotogramas.
- Ejecución de la tarea de clasificación en cinta transportadora en simulación MuJoCo.
- Exportación a Torch y OpenVINO para despliegue en distintos runtimes.
- No soporta tool calling, agentes, ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Clasificación automatizada en cinta transportadora simulada: la política consume las cámaras `overview` y `wrist` y emite acciones de 6 articulaciones a 30 Hz para recoger y clasificar objetos según su posición en la cinta, integrándose en un bucle de control MuJoCo.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible con dataset fijado por revisión, receta `config.yaml` y checkpoint seleccionado por validación, útil para comparar variantes de Patch Policy o VQ-BeT.
- Benchmarking de políticas visuales: al estar exportado a Torch y OpenVINO, permite medir latencia y throughput en distintos backends (CUDA, CPU con OpenVINO) y comparar frente a otras políticas robóticas.
- Prototipado de pipelines de robótica en Physical AI Studio: el flujo de importación del dataset, entrenamiento y exportación está documentado y enlazado a la PR #1655, lo que facilita reproducir el ciclo completo en un proyecto de Studio.
- Evaluación de estrategias de control a distinta frecuencia: el modelo permite probar 30 Hz (nativo) frente a 10 Hz como alternativa de throughput cuando el host no sostiene la frecuencia de entrenamiento.
- Base para transferencia a otras tareas de sorting: al separar backbone visual (DINOv2) y cabezal (VQ-BeT), es posible reentrenar el cabezal con nuevos episodios manteniendo el extractor visual.
- Validación de exportaciones OpenVINO en hardware de borde: la exportación canónica `patch_policy` permite desplegar en CPU/edge sin GPU dedicada, algo relevante para brazos SO-101 de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta validación cualitativa: el checkpoint de la época 56 se exportó a Torch y se cargó en CUDA a través de Physical AI Studio, aceptando historiales de 5 fotogramas y devolviendo un paso de acción de 6 articulaciones. No se incluyen tasas de éxito, métricas de pérdida numéricas ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 0,9 GB, por lo que el checkpoint en precisión original cabe holgadamente en GPUs consumer de 8 GB o menos.
- GPU recomendadas: cualquier GPU con soporte CUDA para la exportación Torch; para OpenVINO, CPU o iGPU son suficientes.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060/4060 o superiores; no se especifica el mínimo exacto.
- Opciones de despliegue: Physical AI Studio (carga CUDA), exportación Torch (`patchpolicy.pt`) y exportación OpenVINO (`patch_policy`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: la model card exige 30 Hz de inferencia para paridad con el entrenamiento; sugiere 10 Hz como alternativa si el host no sostiene 30 Hz. No se publican latencias en milisegundos ni throughput medido.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no cita alternativas de la misma categoría (políticas de imitación para SO-101 o tareas de conveyor-sorting) ni ofrece métricas que permitan una comparación cuantitativa. Por tanto, la comparativa se marca como no disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente en simulación MuJoCo; no hay evidencia de transferencia a un SO-101 físico ni de robustez ante cambios de iluminación, cámara o dinámica real.
- La tarea está acotada a conveyor-sorting con 100 episodios de demostración; el rendimiento fuera de esa distribución no está caracterizado.
- La frecuencia nativa es 30 Hz; usar 10 Hz puede degradar el rendimiento porque no coincide con la frecuencia de entrenamiento.
- No se publican métricas cuantitativas (tasa de éxito, pérdida de validación, comparativas), lo que dificulta evaluar su calidad frente a alternativas.
- El checkpoint seleccionado es la época 56 de 60; no se documenta si existe sobreajuste ni cómo se comporta en episodios no vistos.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene revisar las obligaciones de atribución y el estado de los componentes subyacentes (DINOv2 y VQ-BeT tienen sus propias licencias que deben verificarse antes de producción).
- El modelo no tiene capacidades lingüísticas ni de razonamiento simbólico; no debe emplearse fuera de su dominio robótico.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ugenc/patch-policy-so101-conveyor
- Physical AI Studio PR #1655: https://github.com/open-edge-platform/physical-ai-studio/pull/1655
- Dataset: `physicalai-studio/conveyor-sort-sim-demos-100-episodes` (revisión `17db8f758b32141d795a71a064cfa9f5c6341b5b`)
