# PravenJose/Kimodo-SOMA-RP-v1.2

## Resumen

Kimodo-SOMA-RP-v1.2 es un modelo de difusion para generacion de movimiento humano 3D sobre el esqueleto SOMA de 30 articulaciones, desarrollado por NVIDIA (laboratorio SIL) y distribuido a traves del Hub. Convierte un prompt de texto y/o restricciones cinematicas (poses de cuerpo completo, posiciones de extremidades, trayectorias y waypoints) en animaciones esqueleticas de hasta 10 segundos a 30 fps, con traslacion de raiz y matrices de rotacion por articulacion como salida.

El modelo tiene 283.281.777 parametros (~282 M) y emplea una arquitectura de difusion con transformer de dos etapas. Esta version v1.2 corrige la fuga de datos de v1.1 (secuencias de test de BONES-SEED presentes en el entrenamiento) y por ello es la referencia valida para comparar en el Motion Generation Benchmark del repositorio oficial.

Su relevancia actual radica en que cubre un nicho poco poblado: generacion de movimiento esqueletico controlable con restricciones geometricas explicitas, con licencia permisiva para uso comercial (NVIDIA Open Model License) y pensada para animacion de videojuegos, gemelos digitales, datos sinteticos y demostraciones para robots humanoides.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion con transformer de dos etapas (novel two-stage transformer) |
| Parametros totales | 283.281.777 (~282 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; duracion maxima de 10 s (300 frames a 30 fps) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (las entradas de texto son descripciones de movimiento; el model card no declara cobertura idiomatica) |
| Licencia | NVIDIA Open Model License (uso comercial permitido segun el model card) |
| Formato de pesos | safetensors |
| Libreria | kimodo |
| Entrada | Texto (string), duracion (entero, frames), restricciones de pose (matriz: indices de frame, posiciones 3D de joints, matrices de rotacion 3x3, heading 2D, posicion de raiz 2D) |
| Salida | Traslacion de raiz (`num_frames` x 3) y rotaciones de joint (`num_frames` x 30 x 3 x 3), a 30 fps |
| Esqueleto | SOMA de 30 articulaciones |
| Tamano del repo | 1,1 GB |
| Runtime | PyTorch |
| Plataformas | Linux, Windows; NVIDIA Ampere, Blackwell y Lovelace |

## Arquitectura y entrenamiento

Kimodo es un modelo de difusion cuya red es un transformer de dos etapas disenado especificamente para movimiento cinematico ("controllable kinematic motion diffusion"). La primera etapa modela la estructura global del movimiento y la segunda refina el detalle articular, permitiendo condicionar la difusion tanto por texto como por restricciones duras de pose, posicion de extremidades, trayectorias y waypoints. La salida se parametriza como traslacion de raiz mas rotaciones de cada una de las 30 articulaciones del esqueleto SOMA.

El entrenamiento de esta variante RP (Rigplay) se realizo sobre el dataset propietario Bones Rigplay: 700 horas de captura de movimiento humano sobre SOMA con descripciones textuales asociadas, dividido en 90 % train / 10 % test, con menos de mil millones de tokens de texto y etiquetado hibrido (automatico/sensores y humano). No se indica en la informacion disponible si se empleo RLHF o DPO; el pipeline es de difusion supervisada sobre pares texto-movimiento. Respecto a v1.1, v1.2 elimina las secuencias de test filtradas del conjunto de entrenamiento, reduce el foot skating y mantiene la precision en restricciones, a costa de puntuaciones de fidelidad al texto (R-precision/FID) ligeramente menores.

## Capacidades

- Generacion de animacion esqueletica 3D de cuerpo completo condicionada por texto.
- Control cinematico mediante restricciones: poses de cuerpo completo, posiciones de joints de extremidades (end-effectors), direccion (heading), posicion de raiz, trayectorias y waypoints.
- Generacion con duracion controlada por el usuario (hasta 300 frames / 10 s a 30 fps).
- Composicion texto + restricciones simultaneas para guiar el movimiento.
- Salida lista para retargeting: raiz y 30 matrices de rotacion 3x3 por frame.
- No dispone de vision, audio, tool calling ni razonamiento multi-paso; el modelo es exclusivamente texto/constraints a movimiento.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Animacion para videojuegos: generacion de clips de movimiento a partir de descripciones de texto y waypoints, integrables en el pipeline de animacion para reducir el trabajo de keyframing manual.
- Demostraciones para robots humanoides: el modelo de la familia retargeteado a esqueletos como Unitree G1 (34 joints) sirve para sintetizar demostraciones de locomocion y gestos previas a politicas de control.
- Datos sinteticos para entrenamiento de modelos: generacion masiva de pares texto-movimiento etiquetados para ampliar datasets de seguimiento de texto o control generativo.
- Gemelos digitales y simulacion industrial: animar avatares digitales en entornos simulados con trayectorias y poses impuestas, por ejemplo en ergonomia o analisis de flujos de trabajo.
- Prototipado rapido de animacion para medios: previsualizaciones de escenas a partir de guiones de texto antes de la produccion final de animacion.
- Blocking y previz de cinematica: fijar poses clave y waypoints exactos (por ejemplo, donde debe estar el pie en contacto o la direccion de la carrera) y dejar que la difusion rellene el movimiento intermedio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion proporcionada. El model card remite a la pagina de resultados de benchmark del repositorio (`nv-tlabs/kimodo`) para las tablas completas del Motion Generation Benchmark, en las que v1.2 es la version de referencia tras eliminar la fuga de datos de v1.1.

## Requisitos de hardware

- VRAM estimada para inferencia: por el tamano de 282 M parametros, la inferencia en fp32 ronda los ~1,1 GB de pesos (mas activaciones y buffers de difusion); no se han publicado cifras oficiales de VRAM pico.
- GPU recomendadas: NVIDIA Ampere, Lovelace o Blackwell (el model card declara compatibilidad explicita con esas microarquitecturas), por ejemplo A100, H100, RTX 30/40/50.
- GPU de consumo: con ~282 M parametros y repositorio de 1,1 GB, cabe con holgura en GPUs de consumo con 8-12 GB de VRAM.
- Opciones de despliegue: runtime PyTorch mediante la libreria `kimodo`; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de difusion de movimiento).
- Latencia y throughput: no disponibles.
- Sistemas operativos soportados: Linux y Windows.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Esqueleto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimodo-SOMA-RP-v1.2 | ~282 M | 10 s (300 frames a 30 fps) | SOMA, 30 joints | NVIDIA Open Model License | Hugging Face + GitHub (nv-tlabs/kimodo) |
| Kimodo-SOMA-SEED | no disponible | 10 s (familia Kimodo) | SOMA, 30 joints | NVIDIA Open Model License (segun familia) | Hugging Face |
| Kimodo-G1-RP | no disponible | 10 s (familia Kimodo) | Unitree G1, 34 joints | NVIDIA Open Model License (segun familia) | Hugging Face |
| Kimodo-SMPLX-RP | no disponible | 10 s (familia Kimodo) | SMPLX-body, 22 joints | NVIDIA Open Model License (segun familia) | Hugging Face |

En la informacion proporcionada no se detallan otros modelos de generacion de movimiento comparables fuera de la familia Kimodo; los datos de parametros y duracion de las variantes hermanas no estan publicados en el material disponible.

## Limitaciones y advertencias

- Entrenado unicamente sobre el dataset propietario Bones Rigplay: el comportamiento fuera de la distribucion de ese corpus (vestimenta, multiples personas, interacciones) no esta documentado.
- Duracion limitada a 10 segundos (300 frames) por generacion; no hay soporte declarado para secuencias de mayor longitud sin encadenamiento externo.
- Salida restringida al esqueleto SOMA de 30 articulaciones; otros esqueletos requieren variantes de la familia o retargeting.
- Riesgo de alucinacion cinematica: aunque la difusion busca respetar las restricciones, no se garantiza satisfaccion perfecta ni realismo fisico en todos los casos; el foot skating se reduce en v1.2 pero no se declara eliminado.
- Las puntuaciones de fidelidad al texto medidas con R-precision/FID son ligeramente inferiores a las de v1.1, en parte por la eliminacion de datos filtrados; hay que usar las tablas del benchmark de la version correcta, no comparar directamente contra v1.1.
- Licencia NVIDIA Open Model License: permite uso comercial segun el model card, pero conviene revisar los terminos completos del acuerdo (atribucion, restricciones adicionales y responsabilidades) antes de produccion.
- Especificamente optimizado para sistemas NVIDIA con CUDA; no se documenta rendimiento en CPU u otras aceleradoras.
- El model card recomienda pruebas adicionales con datos especificos del caso de uso siguiendo la metodologia V-model antes de desplegar en sistemas de IA.
- No se declaran sesgos ni idiomas soportados para las descripciones textuales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PravenJose/Kimodo-SOMA-RP-v1.2
- Modelo original de NVIDIA en Hugging Face: https://huggingface.co/nvidia/Kimodo-SOMA-RP-v1.2
- Repositorio GitHub: https://github.com/nv-tlabs/kimodo
- Pagina del proyecto: https://research.nvidia.com/labs/sil/projects/kimodo/
- Informe tecnico (PDF): https://research.nvidia.com/labs/sil/projects/kimodo/assets/kimodo_tech_report.pdf
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license
