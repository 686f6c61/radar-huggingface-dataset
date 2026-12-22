# zjuJish/StateFlow

## Resumen

StateFlow es un modelo de generacion de video autoregresivo condicionado por camara, desarrollado por zjuJish (con codigo alojado en el repositorio de Adobe Research) y presentado en el paper arXiv:2612.31529. Se trata de un fine-tuning del modelo base tencent/HY-WorldPlay de 8B de parametros, orientado a modelar la evolucion del estado de aquellas regiones de la escena que quedan fuera del campo de vision de la camara, es decir, el "out-of-sight state evolution" de un world model de video.

El modelo resuelve un problema concreto de los world models de video: cuando la camara se mueve, la escena debe mantener coherencia aunque partes de ella salgan del encuadre y vuelvan a entrar. StateFlow aborda esto con un mecanismo de memoria espaciotemporal que selecciona fotogramas antiguos y latentes de contexto reciente, calibrado mediante pares de camara separados por un chunk de cuatro latentes. El paquete publicado contiene unicamente los pesos del transformer AR base en BF16 (8.557.933.856 parametros, 17,1 GB de repositorio); el VAE y los text encoders son dependencias separadas.

Es relevante ahora porque los world models de video autoregresivos con control de camara son una linea activa de investigacion, y StateFlow publica tanto el modelo como el codigo de entrenamiento e inferencia, ademas de un plan para liberar pesos DMD LoRA destilados para inferencia en pocos pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (AR) de video, arquitectura HY 8B, con memoria espaciotemporal |
| Parametros totales | 8.557.933.856 (8,56B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No es un LLM; contexto de memoria espaciotemporal: 8 fotogramas de banco antiguo + 12 latentes de contexto reciente, con `--context-timestep 14` |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; VAE en FP32 en el perfil por defecto) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-worldplay-community (Tencent HY-WorldPlay Community License Agreement) |
| Formato de pesos | safetensors (`diffusion_pytorch_model.safetensors`, BF16) + `config.json` + `inference_config.json` |

## Arquitectura y entrenamiento

StateFlow es un transformer autoregresivo de video derivado de tencent/HY-WorldPlay (arquitectura HY 8B), fine-tuneado para modelar la evolucion del estado fuera de encuadre. El nucleo tecnico es un selector de memoria espaciotemporal que combina ocho fotogramas del banco antiguo con doce latentes de contexto reciente, reteniendo sus posiciones temporales originales. La seleccion se calibra con pares de camara del banco antiguo separados por un chunk de cuatro latentes, con sembrado por tiempo mas temprano y desempate; los umbrales y suelos son `1e-6/1e-6` para posicion y `1e-3/1e-3` radianes para rotacion. El codigo de entrenamiento publico comparte este selector.

El paquete incluye parametros de camara/accion dentro del transformer. La inferencia por defecto usa 576 x 320 a 16 FPS, con modelo y text encoders residentes en GPU en BF16, VAE en FP32 y TF32 desactivado. El numero de pasos por defecto es 20, con guidance 3 y shift 3. Existe soporte de destilacion DMD (DMD LoRA) para inferencia en pocos pasos, aunque los pesos DMD LoRA preentrenados estan anunciados como "to be released". No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de video a partir de imagen (image-to-video) condicionada por trayectoria de camara, prompt y semilla.
- Control de camara explicito: cada manifiesto de entrada aporta su trayectoria de camara.
- Memoria espaciotemporal para mantener coherencia de escenas cuando la camara sale y vuelve a entrar en regiones previamente vistas.
- Generacion autoregresiva con longitud de salida configurable por manifiesto.
- Inferencia con negative prompt por defecto definido en el punto de entrada.
- Soporte de destilacion DMD LoRA para reducir pasos de inferencia (pesos preentrenados pendientes de publicacion).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues; es un modelo de video, no un LLM.

## Casos de uso

- World models para simulacion robotica: el modelo puede generar rollouts de video condicionados por trayectorias de camara, manteniendo coherencia de la escena cuando el robot gira o retrocede y partes del entorno salen del encuadre, gracias a la memoria espaciotemporal de 8 fotogramas antiguos mas 12 latentes recientes.
- Generacion de video cinematografico con camara virtual: permite definir trayectorias de camara en el manifiesto y generar clips de 576 x 320 a 16 FPS con coherencia temporal, util para previsualizacion de planos.
- Aumento de datos para vision por computador: generar secuencias de video sinteticas con control de camara para entrenar modelos de percepcion o profundidad, aprovechando que el estado fuera de encuadre se modela de forma explicita.
- Investigacion en world models: el codigo de entrenamiento e inferencia publico y el selector de memoria compartido permiten reproducir y extender el metodo, por ejemplo variando los umbrales de calibracion de posicion y rotacion.
- Prototipado de entornos interactivos: generar transiciones de camara coherentes en escenas 3D simuladas para demos de navegacion o videojuegos, con longitud de salida configurable por manifiesto.
- Evaluacion de coherencia fuera de encuadre: usar el modelo como referencia para medir cuanto degradan otros generadores de video la consistencia de regiones que abandonan el campo de vision.
- Despliegue con inferencia acelerada: una vez publicados los pesos DMD LoRA, integrar el modelo en pipelines de generacion en pocos pasos para reducir el coste de 20 pasos por clip.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos del transformer en BF16 ocupan aproximadamente 17 GB; sumando text encoders en BF16 y VAE en FP32 residentes en GPU, el perfil por defecto requiere del orden de 20-24 GB o mas de VRAM (estimacion a partir del tamano de pesos; no se publica cifra oficial).
- GPU recomendadas: el ejemplo oficial usa `torchrun --nproc_per_node=1`, es decir, una sola GPU; por tamano de memoria encajan A100 40/80 GB, H100 y GPU consumer de 24 GB como RTX 4090 (con margen ajustado).
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) con el perfil por defecto; en GPUs de 16 GB requeriria cuantizacion o descarga de componentes, no documentada.
- Opciones de despliegue: el flujo oficial es el repositorio de codigo de StateFlow con `inference.py` y `torchrun`; el modelo esta etiquetado como libreria `diffusers`, pero no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de video).
- Latencia y throughput: no disponibles; la inferencia por defecto usa 20 pasos, guidance 3 y shift 3, con TF32 desactivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / memoria | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StateFlow | 8,56B | 8 fotogramas antiguos + 12 latentes recientes | Image-to-video con control de camara y memoria espaciotemporal | tencent-hy-worldplay-community | Pesos BF16 en HF; DMD LoRA pendiente |
| tencent/HY-WorldPlay (base) | 8B (arquitectura HY 8B) | no disponible | Image-to-video / world model | tencent-hy-worldplay-community | Disponible en HF |
| Otros world models de video | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, del que StateFlow es un fine-tuning; no se dispone de datos de benchmarks ni de especificaciones de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: se rige por la Tencent HY-WorldPlay Community License Agreement, no es una licencia open source estandar; revisar los terminos antes de cualquier uso comercial.
- El paquete solo contiene el transformer AR base; el VAE y los text encoders son dependencias separadas que hay que descargar aparte.
- Los pesos DMD LoRA preentrenados no estan publicados ("to be released"), por lo que la inferencia en pocos pasos requiere entrenar el adaptador.
- Resolucion y FPS del perfil por defecto son modestos (576 x 320 a 16 FPS); no se documentan modos de mayor resolucion.
- No hay datos publicados de benchmarks, sesgos, tasas de alucinacion ni evaluacion cualitativa en la informacion disponible.
- El modelo esta orientado a investigacion en world models; no se documenta robustez en produccion ni soporte multilingue.
- El repositorio tiene 0 likes y 849 descargas, lo que indica un modelo reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/zjuJish/StateFlow
- Paper: https://arxiv.org/pdf/2612.31529
- Project page: https://sihuiji.github.io/StateFlow.github.io
- Codigo (GitHub): https://github.com/adobe-research/StateFlow
- Demo (YouTube): https://youtu.be/epJq49fUj64
- Guia de pesos del modelo: https://github.com/adobe-research/StateFlow/blob/main/docs/model%20weights.md
- Documentacion DMD: https://github.com/adobe-research/StateFlow/blob/main/docs/dmd.md
- Modelo base: https://huggingface.co/tencent/HY-WorldPlay
