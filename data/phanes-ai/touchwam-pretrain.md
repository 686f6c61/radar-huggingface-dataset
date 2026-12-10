# PHANES-AI/TouchWAM-Pretrain

## Resumen

TouchWAM Pretrain es el checkpoint fundacional preentrenado del modelo World-Action Model (WAM) de tres flujos (visual, acción y táctil) desarrollado por PHANES-AI, presentado en el artículo *TouchWAM: Unification Unlocks Scale for Tactile Dexterous World Action Models*. No es un modelo de lenguaje: es un modelo de robótica que combina un backbone de vídeo DiT (Wan2.2-TI2V-5B), un Action DiT de 1024 dimensiones basado en Mixture-of-Transformers y un flujo táctil regional de 6 capas, conectados mediante puentes residuales bidireccionales.

El modelo resuelve el problema de unificar percepción visual, acción motora y retroalimentación táctil en un único espacio latente, algo crítico para manipulación diestra con manos robóticas. Para ello define un espacio de acción y propiocepción unificado de 80 dimensiones y una interfaz táctil canónica de 67 regiones anatómicas, lo que permite entrenar y desplegar sobre múltiples morfologías de robot (manos diestras bimanuales, pinzas paralelas y sensores táctiles heterogéneos).

Con 12.461.175.348 parámetros totales y un bundle de pesos de 23,26 GiB en safetensors, se distribuye como checkpoint base para inicialización y fine-tuning posterior, no como modelo listo para control directo. Su relevancia radica en ser uno de los primeros checkpoints abiertos que integra táctil de alta dimensionalidad en un world-action model a escala, bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Dual-system regional TouchWAM (`dual_system` / `touchwam_regions`): vídeo DiT Wan2.2-TI2V-5B + Action DiT 1024-d (Mixture-of-Transformers) + flujo táctil regional de 6 capas con puentes residuales bidireccionales |
| Parámetros totales | 12.461.175.348 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (solo se publican pesos en safetensors sin cuantizaciones alternativas) |
| Idiomas soportados | no disponible (el codificador de texto UMT5-XXL procesa instrucciones en lenguaje natural, pero no se declaran idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 23,26 GiB), bundle `touchwam-checkpoint-dir-v1` con `config.yaml`, `model_manifest.json`, tokenizer UMT5-XXL y encoder táctil congelado |

## Arquitectura y entrenamiento

TouchWAM emplea una arquitectura de doble sistema con tres flujos acoplados. El backbone visual es el DiT de vídeo Wan2.2-TI2V-5B, que aporta generación y modelado de dinámica visual; sobre él se acopla un Action DiT de 1024 dimensiones implementado como Mixture-of-Transformers que opera en un espacio unificado de acción y propiocepción de 80 dimensiones; y un tercer flujo táctil regional de 6 capas procesa la señal háptica. Los tres flujos se comunican mediante puentes residuales bidireccionales, de modo que la información táctil y la acción influyen en la predicción visual y viceversa.

La interfaz táctil se resuelve con un encoder unificado congelado (`tactile_encoder/`) que proyecta imágenes de gel óptico, mapas de deformación, matrices de presión y puntos de fuerza de 3 ejes sobre 67 regiones anatómicas canónicas. El preentrenamiento se realizó sobre un corpus multi-embodiment de demostraciones de manipulación robótica y visuotáctil, estandarizado al espacio de acción de 80 dimensiones y a las 67 regiones táctiles. La model card no detalla el número de tokens de entrenamiento ni si se aplicaron etapas de RLHF o DPO; el pipeline incluye estadísticas latentes calibradas (`touchwam_latent_statistics_phase2_delta_frames_v1.safetensors`) que sugieren un entrenamiento por fases.

## Capacidades

- Modelado de dinámica visual condicionada a acción: predice futuros visuales a partir de observaciones e instrucciones.
- Predicción de acciones en un espacio unificado de 80 dimensiones compatible con múltiples morfologías de robot.
- Percepción táctil multimodal: procesa imágenes de gel óptico, mapas de deformación, matrices de presión y fuerzas de 3 ejes.
- Mapeo a 67 regiones anatómicas canónicas para estandarizar sensores táctiles heterogéneos.
- Manipulación diestra: soporta manos diestras bimanuales y pinzas paralelas en el mismo espacio de acción.
- Condicionamiento por lenguaje natural mediante el codificador de texto UMT5-XXL incluido.
- Inicialización para fine-tuning downstream en simulación o robot real.
- Soporte de preentrenamiento continuado desde el propio checkpoint (`touchwam_regions`).
- No se declaran capacidades de tool calling, agentes multi-paso ni generación de código; el modelo está orientado exclusivamente a robótica.

## Casos de uso

- Inicialización de políticas de manipulación diestra: usar el checkpoint como `training.finetune_ckpt_path` en `scripts/train.py` para adaptar el modelo a una mano diestra concreta con datos propios, aprovechando que el espacio de acción de 80 dimensiones ya está alineado entre morfologías.
- Manipulación con retroalimentación táctil en tareas de contacto rico: el flujo táctil regional de 6 capas permite afinar tareas como inserción de piezas, agarre de objetos frágiles o ensamblaje donde la señal visual es insuficiente.
- Preentrenamiento continuado multi-embodiment: partir de TouchWAM-Pretrain con `training.initialize_touch_from_base=false` y la config `experiment/pretrain/touchwam` para ampliar el corpus con nuevos robots o sensores táctiles.
- Investigación en world models visuotáctiles: utilizar el modelo para estudiar cómo la unificación de modalidades escala el aprendizaje de dinámicas físicas, comparando contra variantes sin flujo táctil.
- Simulación a real (sim2real): preentrenar o ajustar en simulación con las recetas `posttrain_sim` incluidas y validar después bajo límites de seguridad de hardware antes del despliegue real.
- Estandarización de sensores táctiles heterogéneos: emplear el encoder táctil congelado y las 67 regiones canónicas para normalizar datos de distintos sensores en un pipeline común de entrenamiento.
- Generación de datos sintéticos de manipulación: el backbone de vídeo Wan2.2-TI2V-5B permite modelar trayectorias visuales condicionadas a acción para aumentar datasets de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el bundle de pesos ocupa 23,26 GiB en safetensors; en FP16/BF16 se requiere al menos ~25 GB de VRAM solo para pesos, más memoria para activaciones y el encoder táctil.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o GPUs con 48 GB o más para inferencia cómoda; para fine-tuning se recomienda multi-GPU (la receta oficial usa `torchrun --nproc_per_node=8`).
- GPU de consumo: no cabe en RTX 4090 (24 GB) en precisión completa; requeriría cuantización, que no se distribuye oficialmente en este checkpoint.
- Opciones de despliegue: el repositorio oficial (`github.com/PhanesAI/TouchWAM`) con `touchwam.serving.model_loader.load_from_checkpoint_dir` para inferencia directa; `scripts/train.py` para fine-tuning. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TouchWAM Pretrain | 12,46 B | no disponible | Visual, acción, táctil, lenguaje | Apache 2.0 | Hugging Face, código en GitHub |
| Wan2.2-TI2V-5B (base) | ~5 B (backbone vídeo) | no disponible | Visual, texto | no disponible en esta ficha | Hugging Face |
| Alternativas de world-action models táctiles | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables de la misma categoría (world-action models con integración táctil) en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint es una base de preentrenamiento no calibrada para el contrato de normalización de ningún robot concreto; el control downstream exige fine-tuning específico de tarea o embodiment y estadísticas de normalización propias.
- No debe ejecutarse en robot real sin validación exhaustiva previa en simulación y respeto de los límites de seguridad del hardware.
- No se declaran idiomas soportados, sesgos conocidos ni tasas de alucinación; al ser un modelo de robótica, el riesgo principal es la predicción de acciones inseguras o imprecisas, no la generación de texto.
- La longitud de contexto no está documentada, lo que dificulta planificar tareas de horizonte largo.
- No se distribuyen cuantizaciones (GGUF, AWQ, etc.), lo que limita el despliegue en hardware de consumo.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad de validación y seguridad recae en el integrador.
- El modelo base Wan2.2-TI2V-5B está empaquetado dentro del checkpoint; conviene verificar la licencia de dicho backbone para usos comerciales específicos.

## Enlaces

- Hugging Face: https://huggingface.co/PHANES-AI/TouchWAM-Pretrain
- Colección TouchWAM Models: https://huggingface.co/collections/PHANES-AI/touchwam-models-6b14d2541caa2fabe363554b
- Colección TouchWAM Datasets: https://huggingface.co/collections/PHANES-AI/touchwam-datasets-6b14d259033bd05fdde3c6ca
- Código: https://github.com/PhanesAI/TouchWAM
- Página del proyecto: https://touchwam.phanes-ai.com/
- Artículo: https://arxiv.org/abs/2612.09653
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
