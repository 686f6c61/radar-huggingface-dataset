# zjuJish/StateFlow

## Resumen

StateFlow es un modelo de generacion de video autorregresivo con control de camara, desarrollado por zjuJish como un ajuste fino (fine-tuning) sobre el modelo base tencent/HY-WorldPlay (8B). Su propuesta central es modelar la evolucion del estado fuera de campo (out-of-sight state evolution) en un world model de video, es decir, mantener coherencia espacio-temporal de aquello que no aparece en el encuadre pero condiciona la generacion futura. La arquitectura es un transformer autorregresivo de 8.557.933.856 parametros con mecanica de memoria espacio-temporal.

El modelo se distribuye como pesos BF16 en safetensors para la libreria diffusers y se enmarca en la tarea image-to-video: parte de frames de condicionamiento, un prompt de texto y una trayectoria de camara para generar secuencias de video de forma autorregresiva. Incorpora un selector de memoria espacio-temporal que combina ocho frames de memoria antigua con doce latentes de contexto reciente, conservando sus posiciones temporales originales, y calibra la seleccion con umbrales sobre posicion (1e-6) y rotacion (1e-3 radianes).

Es relevante ahora porque propone una alternativa a la generacion de video efimera: un modelo que recuerda el estado del mundo y lo propaga a traves de la trayectoria de camara, lo que habilita aplicaciones de simulacion, previsualizacion cinematografica y agentes visuales. El paquete publicado es solo el transformer base: VAE y codificadores de texto son dependencias separadas, y los pesos DMD LoRA para inferencia en pocos pasos aun no se han publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo de video con memoria espacio-temporal (base tencent/HY-WorldPlay 8B) |
| Parametros totales | 8.557.933.856 (8,56B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como indice de tokens; la memoria operativa combina 8 frames de memoria antigua mas 12 latentes de contexto reciente |
| Tipos de cuantizacion | No disponible; pesos publicados en BF16 |
| Idiomas soportados | No disponible (prompts de texto; idiomas no declarados) |
| Licencia | Tencent HY-WorldPlay Community License Agreement (license: other) |
| Formato de pesos | safetensors (diffusion_pytorch_model.safetensors, BF16) con config.json e inference_config.json |

## Arquitectura y entrenamiento

StateFlow es un transformer autorregresivo de video derivado de tencent/HY-WorldPlay mediante fine-tuning. El config.json corresponde a la arquitectura del transformer autorregresivo HY 8B, y los pesos incluyen los parametros de camara y accion (camera/action). El mecanismo diferenciador es un selector de memoria espacio-temporal basado en los FPS: retiene ocho frames del banco de memoria antigua y doce latentes de contexto reciente, conservando las posiciones temporales originales de cada elemento. La calibracion se realiza con pares de camara del banco antiguo separados por un chunk de cuatro latentes, con sembrado por tiempo mas temprano y desempate determinista; los umbrales de posicion son 1e-6 y los de rotacion 1e-3 radianes. El codigo publico de entrenamiento comparte este selector.

El paquete publicado contiene unicamente el transformer autoregresivo base en BF16; el VAE y los codificadores de texto se distribuyen aparte (carpeta de componentes). El perfil de inferencia por defecto usa resolucion 576x320 a 16 FPS, con el modelo y los codificadores de texto residentes en GPU en BF16, VAE en FP32 y TF32 desactivado. El repositorio incluye codigo de entrenamiento y de inferencia de destilacion DMD (DMD LoRA) para generacion en pocos pasos, aunque los pesos LoRA preentrenados estan pendientes de publicacion. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de video image-to-video autorregresiva condicionada por prompt de texto y frames iniciales.
- Control de camara explicito mediante trayectorias (parametros de camara/accion incluidos en los pesos).
- Modelado de estado fuera de campo: mantiene coherencia de elementos no visibles en el encuadre a traves de la memoria espacio-temporal.
- Memoria espacio-temporal de largo alcance: 8 frames de memoria antigua mas 12 latentes de contexto reciente con posiciones temporales preservadas.
- Inferencia step-based configurable: por defecto 20 pasos, guia (guidance) 3, shift 3 y context-timestep 14.
- Salida por defecto a 576x320 y 16 FPS, con ajuste de FPS calibrado.
- Soporte de prompt negativo (definido en el punto de entrada de inferencia).
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, vision general ni audio.

## Casos de uso

- Previsualizacion de planos con camara virtual: dado un frame inicial y una trayectoria de camara, el modelo genera el video resultante manteniendo coherencia de los objetos que salen y entran del encuadre gracias al estado fuera de campo modelado.
- Simulacion de entornos para agentes visuales: puede generar transiciones de mundo consistentes para entrenar o evaluar politicas de navegacion en entornos sinteticos donde la camara explora y vuelve sobre zonas ya vistas.
- Prototipado de videojuegos y escenas 3D: generar vistas de exploracion de una escena a partir de una imagen, con control de camara, para validar diseno de niveles antes de produccion.
- Generacion de datos sinteticos de video para entrenamiento: producir clips con trayectorias de camara variadas y controladas a fin de aumentar datasets de vision por computador con diversidad angular y temporal.
- Efectos y fondos para produccion audiovisual: extension de planos o generacion de tomas con movimiento de camara controlado a partir de un still, con prompt negativo para evitar artefactos.
- Investigacion en world models: base reproducible para estudiar memoria espacio-temporal y evolucion de estado oculto, con codigo de entrenamiento y selector de memoria publicados.
- Demo e iteracion con destilacion DMD: el soporte de DMD LoRA permite, una vez entrenado el adaptador, reducir pasos de inferencia para prototipado rapido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repo ocupa 17,1 GB; los pesos del transformer en BF16 suman 8,56B parametros (aprox. 17 GB de pesos solo del transformer).
- Inferencia por defecto segun la model card: modelo y codificadores de texto residentes en GPU en BF16, VAE en FP32, TF32 desactivado. Esto implica una GPU con VRAM holgada (por encima de 24 GB incluyendo componentes; el texto de la card no fija un minimo concreto).
- No cabe en GPU de consumo de 8-16 GB con los componentes por defecto; requeriria cuantizacion, no documentada para este modelo.
- GPU recomendadas: no disponible de forma explicita en la informacion; por tamano, tarjetas de clase 24 GB en adelante (RTX 4090/A6000) o centro de datos (A100/H100) son el perfil razonable.
- Opciones de despliegue: inferencia oficial via `torchrun` con `inference.py` del repositorio de StateFlow y los componentes en `checkpoints/components`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un diffusion transformer).
- Latencia y throughput: no disponibles. Se conoce el coste por defecto de 20 pasos, guidance 3, shift 3 y context-timestep 14, con soporte de DMD LoRA para reducir pasos.
- La generacion en paralelo con `--nproc_per_node` es configurable en el script oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / memoria | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StateFlow (zjuJish) | 8,56B | 8 frames de memoria antigua + 12 latentes recientes | Image-to-video con control de camara y memoria espacio-temporal | Tencent HY-WorldPlay Community | Hugging Face, safetensors BF16 |
| tencent/HY-WorldPlay (base) | 8B | No disponible | World model de video autorregresivo | Tencent HY-WorldPlay Community | Hugging Face |
| Otros modelos image-to-video de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

StateFlow es, respecto a su base HY-WorldPlay, una modificacion mediante fine-tuning y seleccion de memoria; conserva la licencia comunitaria del base y la atribucion en NOTICE. No se dispone de datos de benchmarks que permitan comparar rendimiento cuantitativo con alternativas.

## Limitaciones y advertencias

- Licencia: Tencent HY-WorldPlay Community License Agreement; es una licencia "other" con terminos comunitarios, no una licencia open source estandar. Verificar restricciones de uso comercial antes de produccion.
- El paquete publicado contiene solo el transformer base: sin VAE ni codificadores de texto (dependencias separadas) el modelo no es ejecutable por si solo.
- Los pesos DMD LoRA preentrenados para inferencia en pocos pasos no estan publicados; la generacion rapida requiere entrenar el adaptador.
- No hay benchmarks publicados en la informacion disponible, por lo que no es posible validar calidad frente a alternativas.
- Riesgo de alucinacion visual y de artefactos temporales inherente a la generacion autorregresiva de video; el prompt negativo es parte del perfil por defecto.
- El rendimiento depende fuertemente de la calibracion de FPS y de los umbrales de memoria (posicion 1e-6, rotacion 1e-3 rad); configuraciones distintas pueden degradar la coherencia.
- No se declaran idiomas soportados en los prompts ni evaluaciones multilingues.
- Perfil de inferencia por defecto limitado a 576x320 y 16 FPS; resoluciones y tasas superiores no estan documentadas.
- Requiere VRAM considerable (pesos BF16 de 8,56B mas componentes); no apto para equipos de consumo sin cuantizacion no documentada.

## Enlaces

- Hugging Face: https://huggingface.co/zjuJish/StateFlow
- Paper (arXiv): https://arxiv.org/pdf/2612.31529
- Pagina del proyecto: https://sihuiji.github.io/StateFlow.github.io
- Codigo (GitHub): https://github.com/SihuiJi/StateFlow
- Guia de pesos: https://github.com/SihuiJi/StateFlow/blob/main/docs/model%20weights.md
- Documentacion DMD: https://github.com/SihuiJi/StateFlow/blob/main/docs/dmd.md
- Demo en video: https://youtu.be/epJq49fUj64
- Modelo base: https://huggingface.co/tencent/HY-WorldPlay
