# shitijgovil/FloMo

## Resumen

FloMo es un conjunto de tres checkpoints base de midtraining para aprendizaje de robots a partir de vídeo, desarrollado por el autor shitijgovil (repositorio de código del grupo PAIR Lab). No es un modelo de lenguaje: es un adaptador LoRA sobre el modelo de difusión Wan2.2-TI2V-5B (DiT, 5B parámetros) que realiza "forward-dynamics any-to-any cotraining", es decir, aprende a predecir la evolución futura de una escena robótica en distintas modalidades (vídeo, tokens de movimiento o acción motora) condicionada por observaciones visuales e instrucciones de tarea.

El modelo resuelve un problema concreto de robótica: la escasez de datos de acción etiquetados frente a la abundancia de vídeo sin anotar. Al cotrenar simultáneamente sobre vídeo, flujo de escena 3D y acción, FloMo aprovecha grandes corpus de vídeo para mejorar la predicción de trayectorias de efector final en robots bimanuales. Los tres checkpoints (`ma`, `va`, `vma`) difieren en las salidas que generan: solo movimiento y acción, vídeo y acción, o vídeo, movimiento y acción.

La relevancia actual radica en que se publican pesos intermedios (epoch 28) junto con el código de inferencia y fine-tuning, lo que permite reproducir y adaptar el enfoque a nuevas tareas robóticas (por ejemplo, tareas de RoboTwin 2.0) con un coste computacional contenido, ya que solo se entrenan los adaptadores LoRA y las cabezas específicas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) Wan2.2-TI2V-5B con adaptadores LoRA y cabezas FloMo |
| Parámetros totales | 5B (modelo base Wan2.2-TI2V-5B); adaptadores LoRA y cabezas FloMo entrenables (tamaño de checkpoint 646 MB por variante) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (condicionamiento textual vía codificador umT5 de Wan) |
| Licencia | MIT (código y pesos FloMo); modelo base Wan2.2-TI2V-5B bajo Apache-2.0 |
| Formato de pesos | `.pt` (dict de `torch.save` con pesos LoRA/cabezas, `lora_enabled`, `normalizer_stats` y `config`) |

## Arquitectura y entrenamiento

FloMo se construye sobre el transformer de difusión Wan2.2-TI2V-5B. El VAE de Wan y el codificador de texto umT5 permanecen congelados; solo se entrenan los adaptadores LoRA y las cabezas de FloMo. Los tokens de movimiento son flujo de escena 3D denso codificado por el VAE congelado de Wan. El modelo realiza cotraining "any-to-any": según la variante, predice tokens de movimiento y acción (`ma`), vídeo y acción (`va`), o vídeo, tokens de movimiento y acción (`vma`).

Los tres checkpoints provienen de la epoch 28 de entrenamiento sobre la mezcla del paper: EgoVerse 0.65, MolmoAct2 0.15, RealYAM 0.15 y vídeo humano RealYAM 0.05. La supervisión de acción usa únicamente los datos de robot de MolmoAct2 y RealYAM. Los pasos de entrenamiento son 13.750 (`ma`), 14.000 (`va`) y 13.500 (`vma`). Los archivos incluyen estadísticas de normalización de acciones para `realyam` y `molmoact2`, y en las variantes `ma` y `vma` también estadísticas de escala de tokens de movimiento por dataset, necesarias para `decode_positions`. No se incluye estado de optimizador, scheduler ni scaler.

## Capacidades

- Predicción de forward-dynamics: genera la evolución futura de una escena robótica a partir de imágenes de observación y una instrucción de tarea en lenguaje natural.
- Predicción de acción: produce un chunk de acción de forma `(T, 14)` con pose YPR (x, y, z, yaw, pitch, roll, grip) para robots bimanuales.
- Generación de vídeo predictivo (variantes `va` y `vma`): sintetiza el vídeo futuro de la escena.
- Predicción de tokens de movimiento (variantes `ma` y `vma`): flujo de escena 3D denso codificado por el VAE de Wan.
- Condicionamiento multimodal: acepta múltiples vistas de cámara (imagen primaria, izquierda y derecha) y una descripción textual de la tarea.
- Fine-tuning sobre nuevas tareas robóticas (por ejemplo, tareas de RoboTwin 2.0) reutilizando los pesos como inicialización.
- No dispone de tool calling, function calling ni capacidades de agente multi-paso documentadas.
- Soporte multilingüe: no disponible; el condicionamiento textual depende del codificador umT5 de Wan.

## Casos de uso

- Aprendizaje de políticas robóticas a partir de vídeo: usar el checkpoint `vma` como inicialización para fine-tuning en una tarea concreta, aprovechando el cotraining previo sobre EgoVerse y RealYAM para reducir la cantidad de demostraciones necesarias.
- Predicción de trayectorias bimanuales: el modelo genera chunks de acción de 14 dimensiones (dos brazos con pinza) que pueden alimentar un controlador de bajo nivel en un robot real o simulado.
- Planificación por simulación predictiva: la variante `va` permite generar el vídeo futuro de una escena para evaluar el resultado esperado de una acción antes de ejecutarla.
- Adaptación a tareas de RoboTwin 2.0: el README documenta el fine-tuning de una tarea concreta (`open_laptop`) usando `train.py` y el checkpoint `vma`, lo que sirve como plantilla para nuevos entornos simulados.
- Preentrenamiento de representaciones de flujo de escena: los tokens de movimiento generados por la variante `ma` pueden usarse como señal auxiliar para otros modelos robóticos que necesiten entender la dinámica 3D de la escena.
- Investigación en cotraining multimodal: permite estudiar cómo afecta la inclusión de vídeo, movimiento y acción a la calidad de la predicción de acciones, comparando los tres checkpoints bajo la misma mezcla de datos.
- Generación de datos sintéticos de vídeo robótico: la variante `vma` puede producir secuencias de vídeo condicionadas por acción para aumentar datasets de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El modelo base Wan2.2-TI2V-5B tiene 5B parámetros; los checkpoints FloMo añaden 646 MB de adaptadores LoRA y cabezas por variante.
- Inferencia del modelo base en precisión completa (fp16/bf16) requiere del orden de 10-12 GB de VRAM solo para pesos, más memoria para activaciones del VAE y del DiT; no se dispone de cifras oficiales de VRAM.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño del modelo base, cabría esperar GPUs de 24 GB o más (RTX 4090, A100, H100), pero no está confirmado por el autor.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI; el flujo previsto es el código de FloMo (`infer_example.py`, `train.py`) con PyTorch y los pesos de Wan descargados aparte.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FloMo (este modelo) | 5B base + LoRA | no disponible | Forward-dynamics robótico multimodal | MIT (base Apache-2.0) | Pesos en Hugging Face y código en GitHub |
| Wan2.2-TI2V-5B | 5B | no disponible | Generación de vídeo texto-imagen-vídeo | Apache-2.0 | Hugging Face |
| MolmoAct2 | no disponible | no disponible | Acción robótica | no disponible | Usado como fuente de datos en FloMo |
| RealYAM | no disponible | no disponible | Datos de robot y vídeo humano | no disponible | Usado como fuente de datos en FloMo |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Los checkpoints son estados intermedios de midtraining (epoch 28), no modelos finales afinados para una tarea; su rendimiento en producción sin fine-tuning no está documentado.
- Requieren el código de FloMo posterior al 2026-11-19 para cargar las estadísticas de tokens de movimiento; versiones anteriores fallarán al cargar los archivos `ma` y `vma`.
- Al hacer fine-tuning de `va` o `vma` en configuraciones sin salida de vídeo aparece el aviso `Unexpected keys: modalities.video_primary.{mask_token,view_pe}`, que el autor indica como esperado.
- La supervisión de acción solo cubre los datasets MolmoAct2 y RealYAM; el sesgo hacia esos dominios puede limitar la generalización a otros robots o entornos.
- No hay datos publicados sobre sesgos, tasas de alucinación ni evaluación en idiomas distintos del inglés (el condicionamiento textual usa umT5).
- La licencia MIT se aplica al código y pesos de FloMo, pero el modelo base Wan2.2-TI2V-5B es Apache-2.0; conviene revisar ambas al uso comercial.
- El tamaño del repositorio (3,2 GB) incluye los tres checkpoints; la descarga selectiva de una sola variante es posible con `hf download`.
- No se documentan límites de contexto ni de resolución de imagen en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/shitijgovil/FloMo
- Modelo base Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Código de FloMo: https://github.com/pairlab/flomo
- Issue sobre estadísticas de tokens de movimiento: https://github.com/pairlab/flomo/issues/1
