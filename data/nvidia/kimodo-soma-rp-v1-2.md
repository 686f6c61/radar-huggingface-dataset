# nvidia/Kimodo-SOMA-RP-v1.2

## Resumen

Kimodo-SOMA-RP-v1.2 es un modelo de difusion para la generacion de movimiento cinematico humano en 3D, desarrollado por NVIDIA. A diferencia de los modelos de lenguaje, Kimodo (**Ki**nematic **Mo**tion **D**iffusi**o**n) no produce texto sino animaciones esqueleticas: dado un prompt de texto y, opcionalmente, restricciones de pose, posiciones de articulaciones, trayectorias y waypoints, genera movimiento corporal coherente sobre un esqueleto de 30 articulaciones (SOMA). Emplea una arquitectura de transformer de dos etapas con 282 millones de parametros.

Esta version v1.2 corrige los splits de entrenamiento de v1.1, en los que se habian filtrado secuencias de test del dataset BONES-SEED al conjunto de entrenamiento. La correccion elimina la fuga, reduce el foot skating y mantiene la precision de las restricciones, aunque las metricas de seguimiento de texto (R-precision/FID) bajan ligeramente, en parte por la eliminacion de la fuga. Es, por tanto, la version de referencia para comparar en el benchmark de generacion de movimiento.

El modelo esta entrenado sobre el dataset propietario Bones Rigplay (700 horas de captura de movimiento) y esta pensado para animacion de videojuegos y medios, simulacion de gemelos digitales, generacion de datos sinteticos y demostraciones para robots humanoides. Se distribuye bajo la NVIDIA Open Model License y NVIDIA lo declara listo para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion con transformer de dos etapas (novel two-stage transformer) |
| Parametros totales | 283.281.777 (~282 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; duracion maxima de 10 s (300 frames a 30 fps) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada de texto; idioma no especificado en la model card) |
| Licencia | NVIDIA Open Model License (uso comercial permitido) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Kimodo es un modelo de difusion cuya red es un transformer de dos etapas disenado especificamente para movimiento cinematico. La primera etapa modela la estructura global del movimiento y la segunda refina el detalle, condicionadas ambas por el prompt de texto, la duracion en frames y las restricciones de pose (posiciones 3D de articulaciones, matrices de rotacion 3x3, direccion de heading 2D y posicion de raiz 2D). La salida es traslacion de raiz (`num_frames` x 3) y rotaciones articulares (`num_frames` x 30 x 3 x 3) a 30 fps.

El entrenamiento usa el dataset propietario Bones Rigplay: 700 horas de captura de movimiento sobre el esqueleto SOMA de 30 articulaciones con descripciones textuales asociadas, divididas en 90 % entrenamiento y 10 % test, con aumentaciones para ampliar la variedad de texto y movimiento. El volumen de texto es inferior a mil millones de tokens. La model card no detalla si hubo RLHF, DPO u otras etapas de alineacion. La version v1.2 se entrena sobre splits corregidos que eliminan la fuga de secuencias de test presente en v1.1.

## Capacidades

- Generacion de animacion esqueletica 3D a partir de texto y/o restricciones de movimiento.
- Control por restricciones: poses de cuerpo completo, posiciones de end-effectors, trayectorias y waypoints.
- Control de duracion: hasta 10 segundos (300 frames a 30 fps).
- Salida de traslacion de raiz y rotaciones articulares sobre esqueleto de 30 articulaciones (SOMA).
- Generacion de movimiento para demostraciones de robots humanoides (variantes G1 retargetizadas al esqueleto Unitree G1 de 34 articulaciones).
- Generacion de datos sinteticos de movimiento para entrenamiento y simulacion.
- No es un modelo de lenguaje: no soporta tool calling, function calling, agentes ni razonamiento multi-step.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Animacion para videojuegos: generar clips de movimiento de hasta 10 s a partir de descripciones textuales, reduciendo el trabajo de captura y keyframing para animadores de cualquier nivel de experiencia.
- Simulacion de gemelos digitales e industria: producir movimiento humano sintetico controlado por trayectorias y waypoints para escenarios de simulacion de plantas y procesos.
- Demostraciones para robots humanoides: usar las variantes Kimodo-G1 (esqueleto Unitree G1 de 34 articulaciones) para generar referencias de movimiento destinadas a politicas de control de robots.
- Generacion de datos sinteticos: crear grandes volumenes de movimiento etiquetado con texto para aumentar datasets de entrenamiento de otros modelos de movimiento o de vision.
- Previsualizacion y prototipado en produccion audiovisual: iterar rapidamente sobre bloqueos de animacion antes de pasar a captura de movimiento real.
- Investigacion en generacion de movimiento: servir como baseline reproducible en el Motion Generation Benchmark del repositorio oficial, al estar entrenado sobre los splits recomendados.
- Control de personajes en tiempo de desarrollo: fijar end-effectors y waypoints para que el personaje interactue con el entorno (agarrar objetos, seguir caminos) sin animacion manual.

## Benchmarks y rendimiento

La model card remite al repositorio oficial (https://github.com/nv-tlabs/kimodo) para las tablas completas de resultados del Motion Generation Benchmark. No se han publicado cifras concretas de benchmarks en la informacion disponible. La model card indica cualitativamente que v1.2 reduce el foot skating y mantiene la precision de restricciones respecto a v1.1, con puntuaciones de seguimiento de texto (R-precision/FID) ligeramente inferiores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 282 M parametros el modelo es ligero y cabe con holgura en GPUs de consumo, aunque no se publican cifras exactas.
- GPUs compatibles segun la model card: microarquitecturas NVIDIA Ampere, Blackwell y Lovelace.
- Cabe en GPU de consumo: si, por el tamano del modelo (282 M parametros), aunque no se especifican modelos concretos.
- Opciones de despliegue: PyTorch como runtime; libreria `kimodo`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Sistemas operativos soportados: Linux y Windows.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/duracion | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimodo-SOMA-RP-v1.2 | 282 M | 10 s (300 frames) | Texto + restricciones de pose | NVIDIA Open Model License | Hugging Face, GitHub |
| Kimodo-SOMA-SEED | no disponible | no disponible | Texto + restricciones | no disponible | Hugging Face (familia Kimodo) |
| Kimodo-SMPLX-RP | no disponible | no disponible | Texto + restricciones | no disponible | Hugging Face (familia Kimodo) |

Las alternativas mas directas son las otras variantes de la propia familia Kimodo (SOMA-SEED, G1-RP, G1-SEED, SMPLX-RP), que comparten arquitectura pero difieren en esqueleto y dataset. No se dispone de datos de benchmarks comparativos con modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Duracion maxima de 10 segundos por generacion; no apto para secuencias largas sin composicion externa.
- Entrenado exclusivamente sobre el dataset propietario Bones Rigplay; puede generalizar mal a dominios de movimiento no representados.
- Las metricas de seguimiento de texto de v1.2 son ligeramente inferiores a v1.1, en parte por la eliminacion de la fuga de datos; no deben compararse directamente con resultados de v1.1.
- Riesgo de foot skating residual, aunque reducido respecto a v1.1.
- El idioma de los prompts de texto no se especifica en la model card; el rendimiento multilingue es desconocido.
- Licencia NVIDIA Open Model License: permite uso comercial, pero conviene revisar sus terminos completos antes de desplegar en produccion.
- Requiere validacion adicional con datos especificos del caso de uso (metodologia V-model) antes de integrarlo en sistemas criticos.
- Optimizado para GPUs NVIDIA; el rendimiento en CPU u otros aceleradores no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/Kimodo-SOMA-RP-v1.2
- Repositorio GitHub: https://github.com/nv-tlabs/kimodo
- Pagina del proyecto: https://research.nvidia.com/labs/sil/projects/kimodo/
- Informe tecnico (PDF): https://research.nvidia.com/labs/sil/projects/kimodo/assets/kimodo_tech_report.pdf
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license
