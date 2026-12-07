# Panda512/rokae1115-act-dp-checkpoints

## Resumen

Rokae1115 Cross-Architecture Checkpoints es un repositorio de pesos entrenados para robótica de manipulación bimanual, publicado por el usuario Panda512 bajo el ecosistema LeRobot. No se trata de un modelo de lenguaje, sino de un conjunto de políticas de control motor (policy checkpoints) que combinan dos arquitecturas distintas —Action Chunking Transformer (ACT) y Diffusion Policy (DP)— sobre un mismo robot de doble brazo Rokae. El objetivo es permitir la comparación controlada entre ambas arquitecturas y entre dos variantes de acondicionamiento (una propietaria denominada `source_s` con etiquetas estructuradas de 54 dimensiones, y una línea base `source_o` con codificación one-hot de 8 dimensiones).

El repositorio incluye tres checkpoints por carpeta (épocas 12, 16 y 20), lo que suma 12 archivos de pesos en total, más los ficheros `config.json` y `train_log.jsonl` de cada variante. Los pesos ACT ocupan 198 MB cada uno (51,8 M de parámetros) y los de Diffusion Policy 401 MB cada uno (104,9 M de parámetros con media móvil exponencial). El tamaño total del repositorio es de 2,9 GB.

Su relevancia es acotada y experimental: no es un modelo listo para producción ni un modelo fundacional, sino un artefacto de investigación que documenta un experimento de ablación sobre acondicionamiento y enmascaramiento de cámaras en tareas bimanuales. Resulta útil para investigadores que trabajen con LeRobot y quieran reproducir o comparar políticas ACT frente a Diffusion Policy en un setup de dos brazos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) y Diffusion Policy (DP) |
| Parametros totales | ACT: 51,8 M; DP: 104,9 M (con EMA) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; `chunk_size=40` (horizonte de acción) |
| Tipos de cuantizacion | no disponible (pesos en `bf16` durante entrenamiento; checkpoints `.pt`) |
| Idiomas soportados | no aplica (modelo de robótica, sin entrada de texto) |
| Licencia | no disponible |
| Formato de pesos | PyTorch `.pt` (no safetensors, no GGUF) |

## Arquitectura y entrenamiento

El repositorio contiene dos familias de políticas. ACT es un transformer con un codificador CVAE que predice secuencias de acciones (chunks) a partir de observaciones visuales y propioceptivas; en esta variante usa un backbone ResNet18 preentrenado en ImageNet-1K. Diffusion Policy modela la distribución de acciones mediante un proceso de difusión condicionado, aquí con un MLP que proyecta las etiquetas estructuradas a un `global_cond` aplicado mediante modulación FiLM, y mantiene una copia EMA de los pesos.

El entrenamiento se realizó sobre un robot Rokae de doble brazo durante 20 épocas, con `batch_size=32`, precisión `bf16` y `chunk_size=40`. La innovación declarada es el esquema de acondicionamiento `source_s`: 54 dimensiones de etiquetas estructuradas inyectadas como token de condición en el CVAE y el encoder del transformer (ACT) o como `global_cond` vía FiLM (DP), frente al esquema `source_o` de 8 dimensiones one-hot. Además, `source_s` aplica enmascaramiento de cámaras con probabilidad `p=0.8` en entrenamiento y ocultación total en inferencia, usando `key_padding_mask` en la atención; `source_o` solo oculta la muñeca del brazo inactivo. En DP, `source_s` emplea codificación BN-clean solo de vistas visibles.

## Capacidades

- Generación de trayectorias de acción bimanual a partir de observaciones visuales y de estado proprioceptivo.
- Predicción por chunks de 40 pasos de acción.
- Acondicionamiento mediante etiquetas estructuradas de 54 dimensiones (`source_s`) o one-hot de 8 dimensiones (`source_o`).
- Robustez a oclusión de cámaras: `source_s` entrena con enmascaramiento aleatorio (`p=0.8`) y soporta inferencia con todas las cámaras ocultas.
- Dos arquitecturas intercambiables sobre el mismo dataset para comparación controlada.
- No soporta tool calling, agentes, texto, visión general ni multilingüismo; es una política de control motor específica.

## Casos de uso

- Investigación en aprendizaje por imitación bimanual: usar los checkpoints para reproducir el experimento de ablación entre ACT y Diffusion Policy sobre el mismo robot Rokae y comparar curvas de entrenamiento con los `train_log.jsonl` incluidos.
- Estudio de esquemas de acondicionamiento: comparar `source_s` (54-dim estructuradas) frente a `source_o` (8-dim one-hot) para medir el impacto del diseño de la señal de condición en políticas de manipulación.
- Evaluación de robustez a oclusión: emplear la variante `source_s` para probar políticas que deben operar cuando una o varias cámaras no están disponibles, gracias al enmascaramiento `p=0.8`.
- Punto de partida para fine-tuning en un robot Rokae propio: los checkpoints de época 12, 16 y 20 permiten elegir el punto de partida según el equilibrio entre ajuste y sobreajuste.
- Benchmark interno de LeRobot: servir como referencia reproducible para comparar nuevas políticas contra ACT y DP en tareas de doble brazo.
- Docencia y divulgación: ilustrar las diferencias prácticas entre action chunking y diffusion policy con pesos reales y ligeros (198 MB y 401 MB) que caben en cualquier GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error de trayectoria ni comparaciones numéricas entre variantes.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. ACT (51,8 M parámetros) ocupa aproximadamente 0,1 GB en `bf16`; DP (104,9 M) en torno a 0,2 GB. Con overhead de activaciones y backbone ResNet18, cabe holgadamente en 2-4 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobradas. Para entrenamiento, una RTX 3090 o superior acelera las 20 épocas.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU modernas, incluidas portátiles.
- Opciones de despliegue: LeRobot (librería nativa del repo), PyTorch directo. No hay soporte GGUF ni llama.cpp, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del robot y del bucle de control.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rokae1115 ACT (`source_s`/`source_o`) | ACT + CVAE | 51,8 M | chunk 40 | no disponible | Hugging Face (este repo) |
| Rokae1115 DP (`source_s`/`source_o`) | Diffusion Policy + EMA | 104,9 M | chunk 40 | no disponible | Hugging Face (este repo) |
| ACT original (Zhao et al., 2023) | ACT | ~80 M (referencia) | variable | MIT (código) | Repo oficial ALOHA |
| Diffusion Policy original (Chi et al., 2023) | DP | variable | variable | MIT (código) | Repo oficial |

La comparación con las implementaciones originales es cualitativa: este repositorio no publica métricas que permitan contrastar rendimiento frente a ellas.

## Limitaciones y advertencias

- Específico de un robot Rokae de doble brazo concreto; no es transferible sin fine-tuning a otras morfologías.
- Sin licencia declarada: no se puede asumir permiso para uso comercial. Conviene contactar con el autor antes de cualquier despliegue productivo.
- Solo se publican checkpoints de épocas 12, 16 y 20; no hay modelo final ni métricas de éxito que validen la calidad.
- El repositorio tiene 0 descargas y 1 like: no hay evidencia de validación por la comunidad.
- El esquema `source_s` depende de etiquetas estructuradas de 54 dimensiones cuyo significado no se documenta en la model card; reproducirlo exige inferir el formato.
- Riesgo de sobreajuste al dataset de entrenamiento; la selección de época debe hacerse con un conjunto de validación propio.
- Sin soporte de texto, visión general ni razonamiento: cualquier caso de uso fuera del control motor bimanual queda descartado.
- Fechas de creación y actualización en 2026: verificar la integridad del repositorio antes de confiar en él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Panda512/rokae1115-act-dp-checkpoints
- LeRobot (librería): https://github.com/huggingface/lerobot
- ACT original (paper): https://arxiv.org/abs/2304.13705
- Diffusion Policy original (paper): https://arxiv.org/abs/2303.04137
