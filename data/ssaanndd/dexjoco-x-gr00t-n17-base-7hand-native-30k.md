# ssaanndd/dexjoco-x-gr00t-n17-base-7hand-native-30k

## Resumen

`dexjoco-x-gr00t-n17-base-7hand-native-30k` es un ajuste fino completo de NVIDIA GR00T-N1.7-3B, un modelo de vision-lenguaje-accion (VLA) para robotica, publicado por el usuario ssaanndd del Hub de Hugging Face. El modelo se especializa en manipulacion diestra con siete manos roboticas distintas y tres tareas, emitidas como acciones de 32 dimensiones. Pertenece a la coleccion experimental DexJoCo-X y sirve como baseline "base" (ajuste fino plano de GR00T-N1.7 sin la modificacion SaND) para comparar variantes del mismo conjunto.

El checkpoint corresponde al paso 30.000 de su propia ejecucion, con batch global de 128 y semilla 42, y contiene el modelo completo: backbone y cabeza de accion en safetensors. Su valor practico radica en proporcionar un punto de referencia reproducible para evaluar politicas VLA en escenarios de manipulacion diestra multi-mano, un nicho donde escasean checkpoints publicos y recetas de ajuste documentadas.

No es un modelo de proposito general: es un checkpoint de investigacion con 8 descargas y sin evaluaciones publicadas hasta la fecha. Antes de usarlo en robotica real conviene validarlo frente a los baselines emparejados de la misma coleccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA Gr00tN1d7 (GR00T-N1.7) derivada de nvidia/GR00T-N1.7-3B: backbone + cabeza de accion |
| Parametros totales | 3.144.016.000 (~3,14 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizacion publicada) |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license (license: other) |
| Formato de pesos | safetensors (repositorio de 12,6 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de NVIDIA GR00T-N1.7-3B en su variante `Gr00tN1d7`, orientada a politicas de vision-lenguaje-accion: un backbone que codifica observaciones visuales e instrucciones y una cabeza de accion que predice comandos motores. En este checkpoint la salida se define como un vector de accion de 32 dimensiones que respeta el orden articular nativo "por mano" del conjunto DexJoCo-X, con siete manos diestras y tres tareas.

El entrenamiento consistio en un ajuste fino completo (backbone y cabeza) durante 30.000 pasos con batch global de 128 y semilla 42. Se trata de la variante `base`, es decir, ajuste fino plano de GR00T-N1.7 sin SaND; la model card indica que las variantes con SaND requieren el codigo de cabeza de accion de SaND, pendiente de publicacion con el articulo correspondiente. El repositorio incluye `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadisticas de normalizacion empleadas durante el entrenamiento, con rutas locales sustituidas por relativas. No se detalla el numero de tokens ni la composicion exacta del dataset en la informacion disponible.

## Capacidades

- Generacion de acciones de control robotico de 32 dimensiones para manipulacion diestra, con orden articular nativo por mano.
- Manipulacion multi-mano: el checkpoint cubre siete manos roboticas distintas y tres tareas de manipulacion dentro de DexJoCo-X.
- Politica condicionada por observaciones e instrucciones, segun el paradigma VLA de GR00T-N1.7.
- Compatibilidad con los procesadores y configuraciones de normalizacion de GR00T suministrados en el repositorio (`processor/`, `experiment_cfg/`).
- No se describe soporte de tool calling, agentes, vision general, audio ni generacion de texto autonomo; no disponible.
- Capacidades multilingues: no disponible (modelo sin idiomas declarados).

## Casos de uso

- Baseline de investigacion en manipulacion diestra: usar este checkpoint como referencia "base" frente a las variantes SaND y a los demas checkpoints de la coleccion DexJoCo-X, con la misma receta y semilla, para aislar el efecto de cada cambio.
- Reproduccion de experimentos: el repositorio conserva estadisticas de normalizacion y configuraciones relativas, lo que permite reconstruir el entorno de evaluacion con la misma politica y comparar curvas de exito frente a otros pasos de entrenamiento.
- Simulacion de tareas con siete manos: integrarlo en un simulador de robotica que acepte acciones de 32 dimensiones con orden articular por mano, como entorno de referencia para validar politicas antes de pasar a hardware.
- Evaluacion de generalizacion entre morfologias: compararlo con checkpoints de otras manos o benchmarks para medir cuanto transfiere el ajuste fino entre configuraciones de mano diestra.
- Punto de partida para nuevo ajuste fino: cargar el checkpoint y continuar entrenando sobre un subconjunto de tareas o manos especifico, aprovechando las 30.000 iteraciones ya realizadas.
- Estudio de efectos de la inicializacion: compararlo con GR00T-N1.7-3B sin ajustar o con otros checkpoints para analizar el beneficio del ajuste fino completo en dominio robotico.
- Documentacion de comparativas academicas: citar el checkpoint como resultado reproducible (paso 30.000, batch 128, semilla 42) en articulos que utilicen DexJoCo-X.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 3,14 mil millones de parametros, en precision bf16 los pesos ocupan aproximadamente 6,3 GB; para inferencia completa conviene contar con al menos 8-12 GB de VRAM considerando activaciones y buffers.
- GPU recomendadas para investigacion y simulacion: NVIDIA A100 (40/80 GB) o H100 para evaluacion por lotes y despliegue en simulador; RTX 4090 (24 GB) es suficiente para inferencia bf16 del checkpoint.
- GPU consumer: el checkpoint de ~6,3 GB cabe con holgura en RTX 3090, RTX 4090 y RTX 4080 (16 GB); en tarjetas de 8 GB seria necesario cuantizar o ejecutar en precision reducida, opcion no documentada en la model card.
- Despliegue: no se detallan motores compatibles (vLLM, llama.cpp, Ollama o TGI); al tratarse de un modelo VLA con cabeza de accion, el despliegue tipico seria mediante el codigo de GR00T-N1.7 integrado en un entorno de simulacion o control robotico.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio ocupa 12,6 GB, que incluye pesos, estadisticas de normalizacion y configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dexjoco-x-gr00t-n17-base-7hand-native-30k | 3,14 mil millones | no disponible | sin benchmarks publicados | nvidia-open-model-license | 8 descargas, 0 likes |
| nvidia/GR00T-N1.7-3B (modelo base) | 3 mil millones | no disponible | no disponible en la informacion | nvidia-open-model-license | publico en Hub |
| Variantes SaND de DexJoCo-X | no disponible | no disponible | no disponible en la informacion | nvidia-open-model-license | requieren codigo de cabeza SaND no publicado |
| Otros VLA de manipulacion (p. ej. OpenVLA) | no disponible | no disponible | no disponible en la informacion | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al estar ajustado en tres tareas y siete manos concretas de DexJoCo-X, su comportamiento fuera de ese dominio no esta caracterizado.
- Riesgo de alucinacion y errores de politica: no hay evaluaciones publicadas de exito en tareas, por lo que no puede garantizarse un rendimiento minimo en robotica real.
- Caja negra experimental: el checkpoint tiene 8 descargas y 0 likes, es de reciente publicacion (25 de diciembre de 2026) y carece de documentacion de evaluacion.
- Limitaciones de idioma y contexto: sin datos declarados; no se especifica longitud de contexto ni idiomas.
- Licencia: nvidia-open-model-license (license: other); el uso comercial y la redistribucion estan sujetos a los terminos del acuerdo de licencia, que deben revisarse antes de produccion.
- Dependencias tecnicas: las variantes SaND exigen codigo de cabeza de accion no publicado; este checkpoint "base" no lo requiere, pero la evaluacion comparativa con SaND no es viable hasta su liberacion.
- Rutas y configuraciones: `experiment_cfg/` y `processor/` usan rutas relativas; es necesario reconstruir el pipeline de GR00T para la carga correcta.
- No inventado: no hay datos de latencia, throughput, cuantizaciones ni benchmarks; cualquier cifra de rendimiento debe obtenerse mediante evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-7hand-native-30k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Paper, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
