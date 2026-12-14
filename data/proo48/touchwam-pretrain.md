# Proo48/TouchWAM-Pretrain

## Resumen

TouchWAM-Pretrain es un checkpoint fundacional de tipo World-Action Model (WAM) desarrollado por el equipo de Phanes AI (publicado en el Hub por el usuario Proo48), orientado a manipulacion robotica diestra con percepcion visuotactil. El modelo unifica en una sola arquitectura tres flujos: video (generacion/prediccion visual), accion (control motor en un espacio anatomico unificado de 80 dimensiones) y tactil (procesamiento de senales de sensores de contacto). Se presenta como el modelo base de la familia TouchWAM descrita en el paper arXiv:2612.09653.

Tecnicamente se construye sobre el backbone de video `Wan2.2-TI2V-5B` (un DiT de difusion para texto-imagen-a-video) al que se anaden un Action DiT de 1024 dimensiones basado en Mixture-of-Transformers y un flujo tactil regional de 6 capas, conectados mediante puentes residuales bidireccionales. El checkpoint completo pesa 23,26 GiB en safetensors y el repositorio ocupa 25,1 GB, con aproximadamente 12.460 millones de parametros segun los metadatos del Hub.

Su relevancia radica en que propone una interfaz tactil unificada (67 regiones anatomicas canonicas) que abstrae sensores heterogeneos (imagenes de gel optico, mapas de deformacion, matrices de presion, fuerzas de 3 ejes) y un espacio de accion comun para distintas morfologias (manos diestras bimanuales, pinzas paralelas). Esto lo convierte en un punto de partida para post-entrenamiento en simulacion o robot real, no en un modelo listo para despliegue directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-Action Model dual-system regional (`dual_system` / `touchwam_regions`): video DiT Wan2.2-TI2V-5B + Action DiT (Mixture-of-Transformers, 1024-d) + flujo tactil regional de 6 capas con puentes residuales bidireccionales |
| Parametros totales | 12.461.175.348 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en safetensors de precision completa; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el codificador de texto es UMT5-XXL, multilingue por construccion, pero no se declaran idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 23,26 GiB), bundle `touchwam-checkpoint-dir-v1` con `config.yaml`, `model_manifest.json`, tokenizer UMT5-XXL y encoder tactil congelado |

## Arquitectura y entrenamiento

El modelo sigue un diseno de sistema dual regional. El flujo visual emplea el DiT de difusion de `Wan2.2-TI2V-5B`, con su VAE y su codificador de texto UMT5-XXL incluidos en el bundle. Sobre esa base se acopla un Action DiT de 1024 dimensiones que opera en un espacio unificado de 80 dimensiones para accion y propiocepcion, y un flujo tactil de 6 capas que procesa senales de contacto mapeadas a 67 regiones anatomicas canonicas. Los tres flujos se comunican mediante puentes residuales bidireccionales, lo que permite que la informacion tactil y visual condicione la prediccion de acciones y viceversa.

La interfaz tactil se apoya en un encoder unificado congelado (`tactile_encoder/`) que proyecta imagenes de gel optico, mapas de deformacion, matrices de presion y puntos de fuerza de 3 ejes al mismo espacio latente, acompanado de estadisticas latentes calibradas (`touchwam_latent_statistics_phase2_delta_frames_v1.safetensors`). El preentrenamiento se realizo sobre un corpus multi-embodiment de demostraciones de manipulacion robotica y visuotactiles, estandarizado al espacio de accion de 80 dimensiones y a las 67 regiones tactiles. No se especifican en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Modelado de mundo visual-accion-tactil: predice la evolucion de escenas y estados de contacto junto con las acciones de control.
- Manipulacion robotica diestra: genera acciones en un espacio anatomico unificado apto para manos diestras bimanuales y pinzas paralelas.
- Percepcion visuotactil heterogenea: integra imagenes de gel optico, mapas de deformacion, matrices de presion y fuerzas de 3 ejes mediante el encoder tactil unificado.
- Transferencia entre morfologias: el espacio de accion de 80 dimensiones y las 67 regiones tactiles canonicas permiten compartir representacion entre distintos robots y sensores.
- Condicionamiento por lenguaje: el codificador UMT5-XXL permite guiar tareas mediante instrucciones textuales.
- Inicializacion para post-entrenamiento: disenado como punto de partida para fine-tuning en simulacion o robot real.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes multi-paso ni modo de razonamiento explicito.

## Casos de uso

- Post-entrenamiento en simulacion para manipulacion diestra: usar el checkpoint como inicializacion (`training.finetune_ckpt_path`) con `scripts/train.py` y una receta como `experiment/posttrain_sim/dexjoco_phase2`, aprovechando que ya contiene representaciones visuales, tactiles y de accion alineadas.
- Investigacion en world models tactiles: el modelo permite estudiar como la prediccion de contacto y deformacion condiciona la planificacion de acciones, gracias a sus tres flujos acoplados por puentes residuales.
- Adaptacion a un robot real con sensor tactil propio: congelar el encoder tactil y ajustar solo las cabezas de accion para una morfologia concreta, reduciendo el coste de recoleccion de datos frente a entrenar desde cero.
- Benchmarking de politicas visuotactiles: servir como referencia fundacional contra la que comparar metodos downstream en tareas de manipulacion con contacto.
- Generacion de datos sinteticos de manipulacion: el flujo de video DiT heredado de Wan2.2-TI2V-5B puede emplearse para aumentar demostraciones con condiciones tactiles.
- Estudio de transferencia entre embodimentes: evaluar hasta que punto el espacio de accion unificado y las regiones tactiles canonicas generalizan entre pinzas paralelas y manos diestras.
- Docencia e investigacion en robotica: inspeccion directa del modelo con `load_from_checkpoint_dir` para analizar representaciones internas sin necesidad de hardware robotico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 23,26 GiB en safetensors; en precision completa (FP16/BF16) se requiere del orden de 25-30 GB solo para pesos, mas activaciones y cache del VAE y del codificador de texto, por lo que se recomienda un minimo de 40-48 GB de VRAM.
- GPU recomendadas: A100 80 GB, H100 80 GB o A6000 48 GB para inferencia comoda; multiples GPU para entrenamiento (el ejemplo oficial usa `torchrun --nproc_per_node=8`).
- Cabe en GPU de consumo: no de forma directa en FP16; seria necesario cuantizar o descargar componentes, algo no documentado en la informacion disponible.
- Opciones de despliegue: el paquete oficial `touchwam.serving.model_loader.load_from_checkpoint_dir` para inferencia e inspeccion; `scripts/train.py` con `torchrun` para fine-tuning. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TouchWAM-Pretrain | 12,46 B | no disponible | video, accion, tactil, texto | apache-2.0 | Hugging Face (Proo48/TouchWAM-Pretrain) |
| Wan2.2-TI2V-5B (base) | ~5 B (backbone) | no disponible | video, texto | no disponible en esta ficha | Hugging Face (Wan-AI) |
| Alternativas de robotica visuotactil | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos competidores en la informacion proporcionada para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- El checkpoint no esta calibrado para el contrato de normalizacion de ningun robot objetivo concreto; el control downstream exige fine-tuning especifico de tarea o embodiment y estadisticas de normalizacion propias.
- No debe ejecutarse en hardware real sin validacion previa en simulacion y sin respetar los limites de seguridad fisica del robot.
- Riesgo de alucinacion en la prediccion visual y de contacto: al ser un modelo generativo de mundo, puede producir trayectorias o estados tactiles plausibles pero incorrectos.
- Sesgos de los datos de preentrenamiento: el corpus multi-embodiment puede sobrerrepresentar ciertas morfologias o sensores, con degradacion en configuraciones poco frecuentes.
- Idiomas soportados no declarados; el rendimiento multilingue de las instrucciones de texto no esta documentado.
- Longitud de contexto no disponible, lo que impide estimar el horizonte temporal maximo de planificacion.
- Licencia apache-2.0 permite uso comercial, pero la responsabilidad sobre el comportamiento fisico del robot recae en el integrador; conviene revisar tambien las condiciones del modelo base Wan2.2-TI2V-5B.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria publica.

## Enlaces

- Hugging Face: https://huggingface.co/Proo48/TouchWAM-Pretrain
- Paper: https://arxiv.org/abs/2612.09653
- Codigo: https://github.com/PhanesAI/TouchWAM
- Pagina del proyecto: https://touchwam.phanes-ai.com/
- Coleccion de modelos TouchWAM: https://huggingface.co/collections/PHANES-AI/touchwam-models-6b14d2541caa2fabe363554b
- Coleccion de datasets TouchWAM: https://huggingface.co/collections/PHANES-AI/touchwam-datasets-6b14d259033bd05fdde3c6ca
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
