# variante/MWMs-CALVIN

## Resumen

MWMs-CALVIN es el conjunto de checkpoints publicados para los modelos Motion World Models for Robot Control (MWMs), desarrollados por investigadores de Stony Brook University (Xiang Li, Yichi Zhang, Kanchana Ranasinghe, Ryan Burgert y Michael S. Ryoo). Se trata de un modelo de politica robotica que combina un modelo del mundo generativo de video con una cabeza de accion (Action Expert), construido sobre el modelo de difusion de video Wan-AI/Wan2.2-TI2V-5B mediante tecnicas de LoRA. El repositorio aloja tres checkpoints: un LoRA base de "Motion Dreamer" y dos politicas completas (MWMs y MWMs-Plus) entrenadas y evaluadas en el benchmark CALVIN ABC→D.

El modelo resuelve el problema del control robotico de proposito general aprendiendo a predecir la dinamica visual del entorno (RGB, flujo optico y profundidad) y derivando de ello las acciones del robot. La relevancia actual reside en que demuestra que un modelo del mundo de difusion de video preentrenado a gran escala puede adaptarse eficientemente a tareas de manipulacion con LoRA de rango 32/64 y una cabeza ligera, alcanzando un `avg_seq_len` de 4,625 a 4,743 en CALVIN ABC→D con solo 12 acciones ejecutadas por plan.

El modelo base Wan2.2-TI2V-5B aporta la arquitectura de difusion de video (DiT, aproximadamente 5.000 millones de parametros), mientras que los checkpoints publicados son adaptadores ligeros (161 MB, 523 MB y 846 MB) que requieren los pesos base congelados para ejecutarse. La licencia es MIT para los checkpoints y Apache 2.0 para el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo del mundo de difusion de video (DiT) con LoRA de rango 32/64 y cabeza Action Expert |
| Parametros totales | No disponible (adaptadores: 161 MB, 523 MB y 846 MB; base Wan2.2-TI2V-5B ~5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoints almacenados en float32) |
| Idiomas soportados | No disponible |
| Licencia | MIT (checkpoints); Apache 2.0 (pesos base Wan2.2-TI2V-5B) |
| Formato de pesos | safetensors (archivos unicos con LoRA `lora.*` y cabeza `head.*` en float32) |

## Arquitectura y entrenamiento

MWMs se construye sobre el modelo de difusion de video Wan2.2-TI2V-5B, un transformer de difusion (DiT) preentrenado. El entrenamiento se divide en dos etapas. En la etapa 1 (Motion Dreamer), se entrena un LoRA de rango 32 sobre el DiT para predecir rejillas de 2x3 de RGB estatico y del gripper, flujo optico en HSV y profundidad a partir del RGB del frame inicial (checkpoint `step-64000`). En la etapa 2, se ajusta el LoRA (rango 32 en MWMs, rango 64 en MWMs-Plus) y se anade una cabeza Action Expert que produce las acciones; MWMs-Plus incorpora ademas 4 bandas de Fourier sobre el estado del robot. Los checkpoints de politica almacenan ambas etapas de forma autocontenida.

Los datos de entrenamiento corresponden al benchmark CALVIN (configuracion ABC→D), aunque no se especifica en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. Como innovacion destacable, el modelo predice explicitamente flujo optico y profundidad como objetivos auxiliares del modelo del mundo, y la evaluacion en bucle cerrado es reproducible de forma bit-exacta en la misma GPU, con diferencias minimas entre arquitecturas (4,743 en RTX A5000 frente a 4,721 en RTX 5090, dentro del error estandar de 0,025).

## Capacidades

- Generacion de video predictivo del entorno: predice rejillas de RGB, flujo optico (HSV) y profundidad a partir de un frame inicial.
- Control robotico de manipulacion: produce secuencias de acciones (chunks de 17 pasos, ejecutando 12 por plan) para tareas de CALVIN.
- Razonamiento implicito sobre dinamica fisica: el modelo del mundo aprende la evolucion visual del entorno para guiar la politica.
- Adaptacion eficiente mediante LoRA: los adaptadores ligeros permiten reutilizar el modelo base congelado.
- Evaluacion en bucle cerrado: soporta rollouts multi-paso con cadenas de 1.000 episodios en CALVIN.
- Inferencia de alta frecuencia: hasta ~123 Hz de tasa efectiva de acciones con embeddings de texto cacheados.
- Capacidades multilingues: no disponibles.
- Tool calling / function calling: no disponible (modelo de robotica, no de lenguaje).
- Modo thinking, vision o audio: no disponible mas alla de la entrada visual RGB.

## Casos de uso

- Manipulacion robotica de proposito general en laboratorio: el modelo puede controlar un brazo robotico en tareas de CALVIN (abrir cajones, girar perillas, mover objetos) ejecutando 12 acciones por plan con un `avg_seq_len` de 4,7, lo que lo hace adecuado para investigacion en aprendizaje por imitacion.
- Investigacion en modelos del mundo: sirve como banco de pruebas para estudiar como la prediccion de flujo optico y profundidad mejora el control, gracias a sus objetivos auxiliares explicitos.
- Prototipado rapido en GPUs de consumo: con ~11-12 GB de VRAM por shard y 10,85 GiB en RTX 5090, permite iterar en estaciones de trabajo con una sola GPU consumer.
- Evaluacion reproducible de politicas: el soporte de evaluacion bit-exacta y el flag `--legacy_calvin_normalization` facilitan la comparacion controlada de variantes en pipelines de investigacion.
- Fine-tuning con LoRA sobre nuevos dominios: al ser adaptadores de rango 32/64 sobre un DiT congelado, se pueden reentrenar para nuevos entornos robotizados sin reentrenar los 5B parametros base.
- Despliegue en lazo cerrado de alta frecuencia: la tasa de ~88-123 Hz con texto en vivo o cacheado permite control reactivo en entornos simulados o bancos de pruebas fisicos.
- Educacion y divulgacion: los checkpoints autocontenidos y el codigo publico permiten reproducir resultados de un articulo de investigacion en robotica con hardware asequible.

## Benchmarks y rendimiento

| Modelo | CALVIN ABC→D (`avg_seq_len`, 1.000 cadenas) | Hardware | `execute_steps` |
|---|---|---|---|
| `motion_dreamer_calvin_lora.safetensors` (etapa 1) | No evaluado (modelo base de video) | — | — |
| `mwms_calvin.safetensors` (MWMs) | 4,625 | RTX A5000 | 12 |
| `mwms_plus_calvin.safetensors` (MWMs-Plus) | 4,743 | RTX A5000 | 12 |
| `mwms_plus_calvin.safetensors` (MWMs-Plus) | 4,721 | RTX 5090 | 12 |

Rendimiento de inferencia en RTX 5090 (chunk de 17 pasos, 12 acciones ejecutadas): 97,0 ms/plan (8,1 ms/accion, ~123 Hz) con embeddings de texto cacheados y 10,85 GiB de pico de VRAM; 136,5 ms/plan (11,4 ms/accion, ~88 Hz) con codificacion de texto en vivo y 21,43 GiB de pico. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~11-12 GB por shard en evaluacion CALVIN; 10,85 GiB de pico con embeddings cacheados y 21,43 GiB con codificacion de texto en vivo en RTX 5090.
- GPU recomendadas: NVIDIA RTX A5000 y RTX 5090 (validadas en la model card); GPUs con al menos 12 GB de VRAM para un shard.
- Cabe en GPU consumer: si, en RTX 5090 y A5000; probablemente tambien en RTX 4090 (24 GB) por encima del pico de 21,43 GiB, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: repositorio oficial MWMs (https://github.com/LostXine/MWMs) con el extra `[calvin]`; script `scripts/calvin/05_evaluate_policy.sh`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 97,0 ms/plan (~123 Hz) con cache de texto y 136,5 ms/plan (~88 Hz) en vivo, en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CALVIN ABC→D | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MWMs-Plus (este) | ~5B base + LoRA rango 64 | No disponible | 4,743 | MIT (checkpoints) / Apache 2.0 (base) | Hugging Face + GitHub |
| MWMs (este) | ~5B base + LoRA rango 32 | No disponible | 4,625 | MIT (checkpoints) / Apache 2.0 (base) | Hugging Face + GitHub |
| Alternativas de robotica tipo CALVIN | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos de modelos alternativos comparables (por ejemplo, otras politicas evaluadas en CALVIN ABC→D) para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente en CALVIN ABC→D; la generalizacion a otros entornos, robots o tareas no esta validada.
- Requiere el flag `--legacy_calvin_normalization` para reproducir los resultados reportados, ya que los checkpoints se entrenaron con el orden historico de normalizacion del VAE de CALVIN.
- El `avg_seq_len` puede variar ligeramente entre arquitecturas de GPU por diferencias de coma flotante (4,743 en A5000 frente a 4,721 en 5090), dentro del error estandar de 0,025.
- Depende de los pesos base Wan2.2-TI2V-5B (~5B parametros), que deben descargarse por separado; los adaptadores solos no son ejecutables.
- La model card no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma; al ser un modelo de robotica, estos conceptos no aplican de forma directa.
- Uso comercial permitido por la licencia MIT de los checkpoints, pero sujeto a la licencia Apache 2.0 del modelo base Wan2.2-TI2V-5B.
- No se especifican cuantizaciones soportadas; los checkpoints se distribuyen en float32 y el despliegue en precision reducida no esta documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/variante/MWMs-CALVIN
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Codigo: https://github.com/LostXine/MWMs
- Pagina del proyecto: https://lostxine.github.io/MWMs/
- Perfil de Xiang Li: https://xxli.me/
- Perfil de Yichi Zhang: https://scholar.google.com/citations?user=HOCyXzsAAAAJ&hl
- Perfil de Kanchana Ranasinghe: https://kahnchana.github.io/
- Perfil de Ryan Burgert: https://ryanndagreat.github.io/
- Perfil de Michael S. Ryoo: http://michaelryoo.com/
