# PHANES-AI/TouchWAM-Pretrain

## Resumen

TouchWAM-Pretrain es un checkpoint fundacional de un World-Action Model (WAM) multimodal desarrollado por PHANES-AI que unifica tres flujos de informacion: vision, accion y tacto. El modelo parte del backbone de video DiT Wan2.2-TI2V-5B y le acopla un Action DiT de 1024 dimensiones con arquitectura Mixture-of-Transformers y un flujo tacil regional de 6 capas, conectados mediante puentes residuales bidireccionales. El objetivo es resolver la manipulacion robotica diestra con retroalimentacion visuotactil, un problema donde los modelos puramente visuales carecen de senal de contacto.

El modelo emplea una interfaz tacil unificada: un encoder congelado que proyecta imagenes de gel optico, mapas de deformacion, matrices de presion y puntos de fuerza de 3 ejes sobre 67 regiones anatomicas canonicas. Las acciones y la propiocepcion se estandarizan en un espacio unificado de 80 dimensiones, lo que permite entrenar sobre un corpus multi-embodiment con manos diestras bimanuales, pinzas paralelas y sensores tactiles heterogeneos.

Con 12.461.175.348 parametros totales y un repositorio de 25,1 GB, se distribuye como bundle autocontenido (`touchwam-checkpoint-dir-v1`) que incluye pesos del video DiT, VAE, encoder de texto UMT5, Action DiT, bloques de flujo tacil, tokenizer y encoder tacil congelado. La licencia CC BY-NC 4.0 restringe el uso comercial sin permiso expreso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual-system regional TouchWAM (`dual_system` / `touchwam_regions`): video DiT Wan2.2-TI2V-5B + Action DiT Mixture-of-Transformers (1024-d) + flujo tacil regional de 6 capas con puentes residuales bidireccionales |
| Parametros totales | 12.461.175.348 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC BY-NC 4.0 (componentes de terceros bajo sus licencias originales) |
| Formato de pesos | safetensors (`model.safetensors`, 23,26 GiB) dentro de bundle `touchwam-checkpoint-dir-v1` |

## Arquitectura y entrenamiento

TouchWAM combina un sistema dual: por un lado, el backbone de generacion de video Wan2.2-TI2V-5B (DiT con VAE y encoder de texto UMT5-XXL) que modela la dinamica visual; por otro, un Action DiT de 1024 dimensiones con Mixture-of-Transformers que opera sobre un espacio unificado de 80 dimensiones para accion y propiocepcion. A esto se suma un flujo tacil regional de 6 capas que procesa la senal de contacto a traves de 67 regiones anatomicas canonicas, comunicandose con los otros dos flujos mediante puentes residuales bidireccionales.

El encoder tacil unificado (`tactile_encoder/`) esta congelado durante el entrenamiento y mapea imagenes de gel optico, mapas de deformacion, matrices de presion y puntos de fuerza de 3 ejes a las 67 regiones. El pretraining se realizo sobre un corpus multi-embodiment de demostraciones de manipulacion robotica y visuotactiles que abarca manos diestras bimanuales, pinzas paralelas y sensores tactiles heterogeneos, estandarizados al espacio de accion anatomico de 80 dimensiones y a las 67 regiones tactiles. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Modelado de mundo visual-accion-tactil para manipulacion robotica diestra.
- Generacion de acciones en espacio anatomico unificado de 80 dimensiones (accion y propiocepcion).
- Procesamiento de senal tactil multimodal: imagenes de gel optico, mapas de deformacion, matrices de presion y puntos de fuerza de 3 ejes.
- Interfaz tacil unificada sobre 67 regiones anatomicas canonicas.
- Soporte de multiples embodiments: manos diestras bimanuales, pinzas paralelas y sensores tactiles heterogeneos.
- Condicionamiento por texto mediante el encoder UMT5-XXL incluido en el bundle.
- Punto de partida para fine-tuning downstream en simulacion o robot real.
- No se documentan en la informacion disponible capacidades de tool calling, agentes multi-paso ni generacion de codigo.

## Casos de uso

- Fine-tuning para manipulacion diestra en robot real: el checkpoint sirve como inicializacion (`training.finetune_ckpt_path`) para post-entrenamiento con estadisticas de normalizacion especificas del embodiment objetivo, aprovechando el espacio de accion unificado de 80 dimensiones.
- Manipulacion con retroalimentacion tactil en simulacion: permite entrenar politicas en entornos como DexJoCo (receta `experiment/posttrain_sim/dexjoco_phase2`) usando las 67 regiones tactiles para tareas de agarre y contacto que requieren senal de fuerza.
- Investigacion en world-action models: el modelo expone la arquitectura completa (video DiT, Action DiT, flujo tacil y puentes) para estudiar como la unificacion de modalidades escala el modelado de mundo en robotica.
- Pretraining continuado: al ser ya un checkpoint `touchwam_regions`, permite continuar el pretraining con `training.initialize_touch_from_base=false` sobre nuevos corpus multi-embodiment.
- Transferencia entre sensores tactiles: gracias al encoder tacil congelado que mapea sensores heterogeneos a 67 regiones canonicas, se pueden adaptar politicas entre plataformas con hardware tactil distinto.
- Evaluacion de politicas visuotactiles: el bundle autocontenido permite cargar el modelo con `load_from_checkpoint_dir` y evaluar generacion de acciones condicionada por texto y observaciones visuales-tactiles sin descargar componentes externos.
- Prototipado de tareas bimanuales: el soporte de manos diestras bimanuales y pinzas paralelas facilita experimentos de coordinacion de dos brazos en laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso `model.safetensors` ocupa 23,26 GiB; en precision completa se requiere aproximadamente 24-26 GB de VRAM solo para pesos, mas overhead de activaciones y del encoder tacil congelado.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o GPU con al menos 24 GB para carga en precision reducida (no se documentan cuantizaciones oficiales).
- Cabe en consumer GPU: en RTX 4090 (24 GB) es ajustado en precision completa; no hay cuantizaciones documentadas que permitan reducir huella en GPUs menores.
- Opciones de despliegue: carga directa via `touchwam.serving.model_loader.load_from_checkpoint_dir(..., device="cuda")`; el entrenamiento usa `torchrun` con `scripts/train.py` (la receta de ejemplo emplea 8 procesos). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base es Wan2.2-TI2V-5B (DiT de video), pero TouchWAM anade el Action DiT y el flujo tacil que no existen en el modelo base, por lo que no son directamente comparables en tarea.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TouchWAM-Pretrain | 12,46 B | no disponible | World-Action Model visuotactil | CC BY-NC 4.0 | Hugging Face (PHANES-AI) |
| Wan2.2-TI2V-5B | no disponible | no disponible | Generacion de video texto-imagen | licencia upstream | Hugging Face (Wan-AI) |
| Alternativas de robotica visuotactil | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El checkpoint pretrained no esta calibrado al contrato de normalizacion de despliegue de ningun robot concreto; el control downstream exige fine-tuning especifico de tarea o embodiment y estadisticas de normalizacion.
- Es obligatorio validar en simulacion y bajo limites de seguridad de hardware antes de ejecutar en robot real.
- Licencia CC BY-NC 4.0: el uso comercial requiere permiso separado de los titulares de derechos; los componentes de terceros (Wan2.2-TI2V-5B, UMT5-XXL) mantienen sus licencias originales.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible.
- Limitaciones de contexto o idioma: no disponible; el modelo esta orientado a robotica y no se documentan capacidades multilingues generales.
- El bundle es autocontenido para inferencia, pero las recetas de entrenamiento pueden requerir configurar `model.video_backbone.model_path` a un directorio local de Wan2.2-TI2V-5B segun la configuracion del experimento.
- No se documentan cuantizaciones oficiales, lo que limita el despliegue en GPUs de gama consumer.

## Enlaces

- Hugging Face: https://huggingface.co/PHANES-AI/TouchWAM-Pretrain
- Coleccion TouchWAM Models: https://huggingface.co/collections/PHANES-AI/touchwam-models-6b14d2541caa2fabe363554b
- Coleccion TouchWAM Datasets: https://huggingface.co/collections/PHANES-AI/touchwam-datasets-6b14d259033bd05fdde3c6ca
- Codigo: https://github.com/PhanesAI/TouchWAM
- Project Page: https://touchwam.phanes-ai.com/
- Paper: https://arxiv.org/abs/2612.09653
- Modelo base Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- UMT5-XXL: https://huggingface.co/google/umt5-xxl
- Licencia: https://huggingface.co/PHANES-AI/TouchWAM-Pretrain/blob/main/LICENSE
- Licencia de terceros: https://huggingface.co/PHANES-AI/TouchWAM-Pretrain/blob/main/THIRD_PARTY_LICENSE.txt
