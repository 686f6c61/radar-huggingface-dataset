# PHANES-AI/TouchWAM-DexJoCo-VA

## Resumen

TouchWAM DexJoCo VA es un checkpoint de modelo mundo-acción (world-action model) para manipulacion robotica diestra, desarrollado por PHANES-AI y publicado en Hugging Face. Se trata de un ajuste fino del modelo fundacional TouchWAM-Pretrain sobre el conjunto de tareas de simulacion DexJoCo, orientado a la evaluacion en investigacion de manipulacion visomotora con efector final relativo. El checkpoint integra en un unico bundle de pesos el backbone de video, el VAE, el codificador de texto, el modulo de accion y los bloques tactiles.

La arquitectura es un sistema dual regional TouchWAM: un DiT de video basado en Wan2.2-TI2V-5B, un Action DiT de 1024 dimensiones y una arquitectura de flujo tactil de 6 capas, todo operando en un espacio unificado de accion/propiocepcion de 80 dimensiones. El modelo suma 12.461.175.348 parametros (aproximadamente 12,46 mil millones) y se distribuye en safetensors con un peso total de 23,26 GiB dentro de un repositorio de 25,1 GB.

Su relevancia es acotada pero especifica: proporciona un checkpoint autocontenido listo para evaluacion en el benchmark DexJoCo, cubriendo 11 tareas de manipulacion diestra bimanual y unimanual, con un contrato de accion explicito y estadisticas de normalizacion incluidas para reproducibilidad. No esta pensado para despliegue zero-shot en robot real sin adaptacion y validacion de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual-system regional TouchWAM (video DiT Wan2.2-TI2V-5B + Action DiT 1024-d + flujo tactil de 6 capas) |
| Parametros totales | 12.461.175.348 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bundle `touchwam-checkpoint-dir-v1`) |
| Espacio de accion | 80-D unificado (50-D accion bruta + propiocepcion) |
| Horizonte de accion | 32 pasos (chunks relativos de efector final) |
| Resolucion de camara | 384x320 |
| Tamano del repo | 25,1 GB (pesos: 23,26 GiB) |
| Modelo base | PHANES-AI/TouchWAM-Pretrain |

## Arquitectura y entrenamiento

El modelo sigue un diseno de sistema dual con especializacion regional. El componente de video emplea un DiT derivado de Wan2.2-TI2V-5B, acompanado de su VAE y de un codificador de texto UMT5-XXL incluido en el bundle. La rama de accion es un Action DiT de 1024 dimensiones que opera sobre un espacio unificado de 80 dimensiones, en el que se mapean las acciones brutas de 50 dimensiones mediante normalizacion por cuantiles paso a paso. Se anade una arquitectura de flujo tactil de 6 capas con un codificador tactil unificado preentrenado y congelado, cuyas estadisticas latentes se incluyen en el checkpoint.

El ajuste fino se realizo desde TouchWAM-Pretrain sobre demostraciones de simulacion de la fase 2 de DexJoCo, cubriendo 11 tareas de manipulacion diestra: `bimanual_assembly`, `bimanual_hanoi`, `bimanual_microwave_cook`, `bimanual_photograph`, `bimanual_unlock_ipad`, `click_mouse`, `fold_glasses`, `hammer_nail`, `pick_bucket`, `pinch_tongs` y `water_plant`. La modalidad de entrenamiento es `video_action`, con observaciones visuales y trayectorias de accion de efector final relativo. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO. El checkpoint es autocontenido: el DiT de video, el VAE y el codificador UMT5 estan empaquetados en `model.safetensors`, y el tokenizador y el codificador tactil se incluyen en subdirectorios, por lo que no requiere descargar Wan2.2-TI2V-5B por separado para inferencia.

## Capacidades

- Generacion de acciones de manipulacion diestra en espacio de efector final relativo, con chunks de 32 pasos.
- Modelado mundo-accion: prediccion conjunta de dinamica visual y accion en la modalidad `video_action`.
- Percepcion visual a resolucion 384x320 con backbone de video DiT.
- Integracion de senal tactil mediante codificador unificado congelado y flujo tactil de 6 capas.
- Manipulacion bimanual y unimanual (ensamblaje, cocina simulada, fotografia, desbloqueo de dispositivos, plegado, martilleo, vertido).
- Soporte multilingue: no disponible.
- Tool calling / function calling: no disponible (no es un modelo de lenguaje de proposito general).
- Capacidades de agente y razonamiento multi-paso en el sentido de LLM: no disponible; su "razonamiento" se limita a la planificacion implicita de la politica visomotora.
- Modo thinking: no disponible.

## Casos de uso

- Evaluacion en el benchmark DexJoCo: cargar el checkpoint con `load_from_checkpoint_dir` y ejecutar las 11 tareas de la fase 2 para obtener metricas reproducibles de exito en manipulacion diestra.
- Investigacion en world-action models: usar la prediccion conjunta de video y accion para estudiar como la dinamica visual condiciona la politica de accion en tareas de contacto.
- Estudio de manipulacion bimanual: las tareas `bimanual_assembly`, `bimanual_hanoi` o `bimanual_microwave_cook` permiten analizar coordinacion entre dos efectores en simulacion.
- Investigacion en percepcion tactil: los bloques tactiles y el codificador congelado permiten evaluar el impacto de la senal tactil en tareas de agarre fino como `pinch_tongs` o `fold_glasses`.
- Baseline para ajuste fino: al partir de TouchWAM-Pretrain y estar empaquetado de forma autocontenida, sirve como punto de partida para post-entrenamiento en nuevos conjuntos de tareas con el mismo contrato de accion.
- Reproduccion de pipelines de serving: el `action_contract.json` y `normalization_stats.json` permiten reconstruir la desnormalizacion y validar la integracion en un servidor de inferencia robotica.
- Docencia y prototipado en simulacion: su licencia Apache 2.0 y su bundle unico facilitan desplegar experimentos en laboratorio sin dependencias externas de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors suman 23,26 GiB; en precision nativa se requiere al menos 24 GB de VRAM solo para pesos, mas memoria para activaciones y el VAE, por lo que se recomienda 40-80 GB.
- Cuantizacion: no se declaran tipos de cuantizacion soportados; no hay pesos GGUF publicados.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para inferencia comoda en precision nativa; A100 40 GB o L40S 48 GB podrian ser ajustadas segun el grafo de inferencia.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en precision nativa sin tecnicas de offload o cuantizacion no documentadas.
- Opciones de despliegue: el autor proporciona `touchwam.serving.model_loader.load_from_checkpoint_dir` para carga en CUDA; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TouchWAM DexJoCo VA | 12,46 B | no disponible | video + accion + tactil | Apache 2.0 | Hugging Face |
| TouchWAM-Pretrain | no disponible | no disponible | video + accion + tactil | no disponible | Hugging Face (modelo base) |
| Alternativas de world-action models para manipulacion diestra | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado especificamente para el entorno de simulacion DexJoCo; no debe usarse en robot real zero-shot sin adaptacion y validacion de seguridad.
- La resolucion de camara esta fijada en 384x320; entradas con otra resolucion pueden degradar el rendimiento.
- El contrato de accion (chunks relativos de efector final de 32 pasos, espacio unificado de 80-D) es rigido y esta definido en `action_contract.json`; desviarse de el invalida la inferencia.
- La normalizacion por cuantiles paso a paso debe aplicarse exactamente como en `normalization_stats.json`.
- Riesgo de alucinacion: no aplica en el sentido de LLM, pero la politica puede generar trayectorias fisicamente inconsistentes fuera de la distribucion de entrenamiento.
- Sesgos conocidos: no documentados; al entrenarse solo en simulacion, puede presentar brecha sim-a-real.
- Idiomas: no disponible; el modelo no es linguistico de proposito general.
- Licencia Apache 2.0 permite uso comercial, pero el autor restringe el uso previsto a evaluacion e investigacion en DexJoCo.
- El checkpoint depende del codigo `touchwam` para su carga; no hay formato alternativo documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PHANES-AI/TouchWAM-DexJoCo-VA
- Modelo base: https://huggingface.co/PHANES-AI/TouchWAM-Pretrain
- Coleccion TouchWAM Models: https://huggingface.co/collections/PHANES-AI/touchwam-models-6b14d2541caa2fabe363554b
- Coleccion TouchWAM Datasets: https://huggingface.co/collections/PHANES-AI/touchwam-datasets-6b14d259033bd05fdde3c6ca
- Codigo: https://github.com/PhanesAI/TouchWAM
- Pagina del proyecto: https://touchwam.phanes-ai.com/
- Paper (referencia en la model card): Zhou et al., 2026, "TouchWAM: Unification Unlocks Scale for Tactile Dexterous World Action Models" (sin URL directa en la informacion disponible)
