# PHANES-AI/TouchWAM-DexJoCo-VA

## Resumen

TouchWAM DexJoCo VA es un checkpoint de un modelo de accion-mundo (world-action model) para manipulacion robotica diestra, desarrollado por PHANES-AI y publicado bajo el identificador `PHANES-AI/TouchWAM-DexJoCo-VA`. Se trata de un ajuste fino (post-entrenamiento) del modelo base `PHANES-AI/TouchWAM-Pretrain` sobre el conjunto de tareas de simulacion DexJoCo, orientado a la prediccion de trayectorias de efector final relativo a partir de observaciones visuales y tactiles. El checkpoint ocupa 25,1 GB y contiene 12.461.175.348 parametros segun los metadatos del Hub.

El modelo sigue una arquitectura dual-system regional denominada TouchWAM, que combina un DiT de video `Wan2.2-TI2V-5B` para la parte visual, un Action DiT de 1024 dimensiones y una arquitectura tactil de flujo de 6 capas, todo operando en un espacio unificado de accion y propiocepcion de 80 dimensiones. El contrato de accion emite chunks de 32 pasos en un espacio de accion bruto de 50 dimensiones, mapeado a los 80 slots unificados mediante normalizacion cuantil por paso.

Su relevancia actual radica en que unifica modalidades (video, accion y tacto) en un unico modelo escalable para manipulacion diestra, un area donde los enfoques previos solian tratar vision, accion y tacto por separado. La licencia CC BY-NC 4.0 restringe el uso comercial sin permiso adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TouchWAM dual-system regional: DiT de video Wan2.2-TI2V-5B + Action DiT (1024-d) + arquitectura tactil de flujo de 6 capas en espacio unificado de 80-d |
| Parametros totales | 12.461.175.348 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | safetensors (bundle `touchwam-checkpoint-dir-v1`) |

## Arquitectura y entrenamiento

TouchWAM DexJoCo VA emplea una arquitectura dual-system regional. Por un lado, un DiT de video basado en `Wan2.2-TI2V-5B` procesa las observaciones visuales; por otro, un Action DiT de 1024 dimensiones genera las acciones, apoyado por una arquitectura tactil de flujo de 6 capas. Todo el sistema opera en un espacio unificado de accion y propiocepcion de 80 dimensiones. El checkpoint es autocontenido: incluye los pesos del DiT de video, el VAE, el codificador de texto UMT5-XXL, el Action DiT, los bloques tactiles y los puentes entre componentes en un unico `model.safetensors` de 23,26 GiB.

El modelo parte del modelo fundacional `PHANES-AI/TouchWAM-Pretrain` y se ajusta sobre demostraciones de simulacion de DexJoCo Fase 2 que cubren 11 tareas de manipulacion diestra (`bimanual_assembly`, `bimanual_hanoi`, `bimanual_microwave_cook`, `bimanual_photograph`, `bimanual_unlock_ipad`, `click_mouse`, `fold_glasses`, `hammer_nail`, `pick_bucket`, `pinch_tongs` y `water_plant`), con observaciones visuales y trayectorias de accion de efector final relativo en la modalidad `video_action`. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Prediccion de acciones de manipulacion diestra en simulacion: genera chunks de accion de efector final relativo con horizonte de 32 pasos en un espacio de accion bruto de 50 dimensiones mapeado a 80 slots unificados.
- Procesamiento multimodal de observaciones visuales y tactiles: integra un codificador tactil congelado (encoder_target.safetensors) y un DiT de video para la parte visual.
- Normalizacion cuantil por paso para acciones y estados (`eef` y `eef_state`) mediante `normalization_stats.json`.
- Contrato de accion y estado explicito (`action_contract.json`) con metadatos de desnormalizacion para el serving.
- Soporte de codificacion de texto mediante el tokenizador UMT5-XXL incluido en el bundle.
- Capacidad de ejecucion multi-tarea sobre las 11 tareas de DexJoCo.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento general ni generacion de texto libre en la informacion disponible.

## Casos de uso

- Evaluacion en el benchmark DexJoCo: el modelo puede ejecutarse directamente sobre las 11 tareas de manipulacion diestra de DexJoCo Fase 2 para medir tasas de exito y comparar con otros metodos, ya que el checkpoint esta ajustado especificamente sobre esas tareas y ese entorno.
- Investigacion en manipulacion visuomotora diestra: sirve como punto de partida para estudiar como la fusion de vision, tacto y accion en un espacio unificado afecta al rendimiento en tareas bimanuales como `bimanual_assembly` o `bimanual_hanoi`.
- Transferencia a nuevos dominios de simulacion: al ser un modelo fundacional ajustado, puede emplearse como base para fine-tuning en otros entornos simulados con contrato de accion compatible, siempre que se adapten las estadisticas de normalizacion.
- Estudio de representaciones tactiles: el codificador tactil congelado y las estadisticas latentes incluidas permiten analizar como el modelo integra senales tactiles en la prediccion de acciones.
- Generacion de datos sinteticos de accion: las trayectorias de efector final generadas pueden usarse para aumentar datasets de manipulacion en simulacion antes de entrenar politicas.
- Prototipado de pipelines de serving robotico: el bundle autocontenido y el contrato de accion explicito facilitan integrar el modelo en un stack de inferencia con `touchwam.serving.model_loader.load_from_checkpoint_dir` sobre GPU CUDA.
- Referencia para el desarrollo de world-action models: el checkpoint y su configuracion sirven como ejemplo reproducible de una arquitectura dual-system con espacio de accion unificado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el `model.safetensors` pesa 23,26 GiB; en precision completa se requiere al menos ~24 GB de VRAM solo para los pesos, mas memoria para activaciones, VAE y buffers del DiT de video. No se dispone de cifras oficiales de VRAM total recomendada.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano de pesos, serian necesarias GPUs de 24 GB o superiores (por ejemplo, A100, H100 o RTX 4090 en configuraciones con cuantizacion o descarga parcial).
- Cabe en consumer GPU: previsiblemente en RTX 4090 (24 GB) solo con cuantizacion o tecnicas de offload; no confirmado en la informacion disponible.
- Opciones de despliegue: el modelo se carga mediante la libreria `touchwam` con `load_from_checkpoint_dir(..., device="cuda")`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Los unicos modelos relacionados citados son el modelo base `PHANES-AI/TouchWAM-Pretrain` (del que este checkpoint es un fine-tuning) y los componentes upstream `Wan2.2-TI2V-5B` y `UMT5-XXL`, pero no se ofrecen metricas comparativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TouchWAM-DexJoCo-VA | 12.461.175.348 | no disponible | no disponible | cc-by-nc-4.0 | Hugging Face |
| TouchWAM-Pretrain | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado especificamente para el entorno de simulacion DexJoCo, con resolucion de camara `384x320` y el contrato de accion de efector final relativo definido en `action_contract.json` y `normalization_stats.json`.
- No esta pensado para despliegue zero-shot en robots reales sin adaptacion y validacion de seguridad.
- Licencia CC BY-NC 4.0: el uso comercial requiere permiso separado de los titulares de derechos. Los componentes de terceros (Wan2.2-TI2V-5B y UMT5-XXL) conservan sus licencias originales.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; al ser un modelo de accion, el riesgo relevante es la generacion de trayectorias inseguras o fuera de distribucion en entornos no vistos.
- Limitaciones de contexto e idioma: no disponibles.
- El checkpoint depende de la libreria `touchwam` para la carga; no se documenta compatibilidad con otros runtimes.
- Caveat de produccion: la normalizacion cuantil por paso y el contrato de accion deben respetarse exactamente para evitar degradacion del rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PHANES-AI/TouchWAM-DexJoCo-VA
- Modelo base: https://huggingface.co/PHANES-AI/TouchWAM-Pretrain
- Coleccion TouchWAM Models: https://huggingface.co/collections/PHANES-AI/touchwam-models-6b14d2541caa2fabe363554b
- Coleccion TouchWAM Datasets: https://huggingface.co/collections/PHANES-AI/touchwam-datasets-6b14d259033bd05fdde3c6ca
- Codigo: https://github.com/PhanesAI/TouchWAM
- Pagina del proyecto: https://touchwam.phanes-ai.com/
- Paper: https://arxiv.org/abs/2612.09653
- Licencia: https://huggingface.co/PHANES-AI/TouchWAM-DexJoCo-VA/blob/main/LICENSE
- Licencias de terceros: https://huggingface.co/PHANES-AI/TouchWAM-DexJoCo-VA/blob/main/THIRD_PARTY_LICENSE.txt
- Componente upstream Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Componente upstream UMT5-XXL: https://huggingface.co/google/umt5-xxl
