# TrNi/efficient-cube3d

## Resumen

Efficient-Cube3D es una versión cuantizada a INT4 del modelo Cube3D v0.5 de Roblox, un generador de mallas 3D a partir de texto (text-to-3D). Lo desarrolla el usuario independiente TrNi aplicando cuantización de posentrenamiento sobre los pesos del modelo base, sin reentrenamiento. El objetivo es reducir drásticamente los requisitos de memoria para que la generación de formas 3D sea viable en GPUs de gama media en lugar de exigir hardware de centro de datos.

La cuantización emplea RTN W4A16 con group_size=128 mediante torchao, aplicada a 279 de las 282 capas del transformer (se omiten `shape_proj`, `lm_head` y `bbox_proj`). El resultado es una reducción del tamaño del modelo de 7,17 GB a 1,26 GB (82 %) y del pico de VRAM de 25,4 GB a 11,3 GB (55 %), manteniendo una latencia de 14,2 s, prácticamente idéntica a la del modelo BF16 con el motor rápido (15,0 s).

La relevancia actual reside en que permite ejecutar generación text-to-3D en una única GPU de 15 GB, como una NVIDIA L4, A10 o A2, acercando esta capacidad a investigadores individuales y a hardware de usuario final. El modelo base Cube3D se describe en el artículo "Cube: A Roblox View of 3D Intelligence" (arXiv:2503.15475).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo de tokens de forma (shape GPT) con decodificador VQ-VAE |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 W4A16 (pesos INT4, activaciones BF16), RTN, group_size=128 |
| Idiomas soportados | no disponible (la entrada es texto; el modelo base no declara idiomas) |
| Licencia | openrail |
| Formato de pesos | torchao pickle (`.pt`) para el GPT cuantizado; safetensors (BF16) para el tokenizador VQ-VAE |

## Arquitectura y entrenamiento

El modelo base Cube3D v0.5 es un generador de mallas 3D que combina un transformer autorregresivo que predice tokens de forma con un decodificador VQ-VAE que convierte esos tokens en geometría de malla. Esta versión cuantizada no modifica la arquitectura ni reentrena: aplica cuantización de posentrenamiento round-to-nearest (RTN) sobre los pesos del transformer, manteniendo el tokenizador VQ-VAE en BF16 sin cambios.

Detalles de la cuantización: W4A16 con group_size de 128, implementada con `int4_weight_only` de torchao. Se cuantizan 279 de las 282 capas; se excluyen `shape_proj` (con in_features=16, inferior al tamaño de grupo), `lm_head` (cabeza de salida con 4099 dimensiones) y `bbox_proj`. No se dispone de información sobre el volumen de datos de entrenamiento del modelo base, su composición ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de mallas 3D a partir de descripciones textuales (pipeline text-to-3D).
- Producción de geometría con estructura topológica coherente, incluyendo simetrías y patrones superficiales.
- Generación de formas en categorías diversas: animales, vehículos, arquitectura, mobiliario, instrumentos musicales, primitivas geométricas y objetos abstractos.
- Control mediante prompts detallados que especifican número de elementos, formas y patrones (por ejemplo, "una piña con una corona de 8 hojas puntiagudas y superficie hexagonal").
- Salida en formato de malla 3D renderizable con iluminación esférica armónica, especular Blinn-Phong y oclusión ambiental.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido; es un modelo generativo específico de 3D.

## Casos de uso

- Prototipado rápido de assets 3D para videojuegos: un diseñador describe un objeto y obtiene una malla base en unos 14 segundos, que luego puede retocar en Blender o Maya. La reducción de VRAM permite ejecutarlo en la estación de trabajo del propio artista.
- Generación de mobiliario y decoración para entornos virtuales: la categoría `furniture` presenta una distancia de Chamfer mediana de 74,9 × 10⁻³, adecuada para bloques de entorno que se refinan después.
- Creación de vehículos terrestres y arquitectura para escenas de simulación: son las categorías con mejor fidelidad (`vehicle_land` 52,2 y `architecture` 54,0), útiles para poblar escenarios de entrenamiento de agentes.
- Docencia e investigación en generación 3D: al caber en una GPU de 15 GB, un laboratorio académico puede desplegar el modelo en una L4 o A10 para experimentar con prompts y evaluar geometrías sin acceso a clústeres.
- Generación de primitivas geométricas y formas matemáticas controladas: útil para crear datasets sintéticos de formas etiquetadas con parámetros explícitos en el prompt.
- Pruebas de concepto en hardware de consumo: investigadores individuales pueden validar pipelines text-to-3D en GPUs de gama media antes de escalar a versiones BF16 en producción.
- Evaluación comparativa de cuantización: sirve como referencia para estudiar la degradación de calidad geométrica al pasar de BF16 a INT4 en modelos generativos 3D.

## Benchmarks y rendimiento

El autor publica una comparativa de eficiencia entre el modelo BF16 con distintos motores y la versión INT4:

| Metrica | BF16 + Engine | BF16 + EngineFast | INT4 + EngineFast |
|---|---:|---:|---:|
| Tamano del modelo | 7,17 GB | 7,17 GB | 1,26 GB (82 % menos) |
| Pico de VRAM | 21,7 GB | 25,4 GB | 11,3 GB (55 % menos) |
| Tiempo de setup | 19,4 s | 206,9 s | 6,9 s (97 % menos) |
| Latencia | 90,9 s | 15,0 s | 14,2 s |

Calidad geométrica medida con distancia de Chamfer (CD × 10⁻³) sobre un dataset propio de 15 categorías y 310 prompts. Mediana global: 67,7.

| Categoria | Mediana | Media | Desv. tip. | n |
|---|---:|---:|---:|---:|
| animal_domestic | 55,0 | 60,4 | 25,5 | 20 |
| vehicle_land | 52,2 | 61,1 | 39,0 | 20 |
| architecture | 54,0 | 61,7 | 29,9 | 20 |
| musical_instrument | 43,1 | 79,0 | 86,3 | 20 |
| animal_wild | 65,2 | 80,4 | 45,2 | 20 |
| geometric_primitive | 40,8 | 81,0 | 90,2 | 20 |
| furniture | 74,9 | 82,5 | 39,8 | 20 |
| fine_detail | 57,7 | 83,3 | 72,8 | 20 |
| original_visuals | 71,6 | 79,5 | 47,3 | 30 |
| vehicle_air_water | 77,8 | 97,5 | 78,9 | 20 |
| electronics | 97,4 | 126,4 | 79,3 | 20 |
| nature_plant | 111,3 | 132,0 | 69,9 | 20 |
| tool_hardware | 63,7 | 139,5 | 193,7 | 20 |
| abstract_mathematical | 107,2 | 147,4 | 124,2 | 20 |
| symmetry_topology | 113,6 | 176,5 | 169,5 | 20 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo text-to-3D.

## Requisitos de hardware

- VRAM estimada para inferencia: 11,3 GB de pico en la configuración INT4 + EngineFast; el modelo BF16 original requiere 25,4 GB en la misma configuración.
- GPU recomendadas: NVIDIA L4, A10 o A2 de 15 GB; también cabe en GPUs de consumo con 12 GB o más de VRAM, como la RTX 3060 de 12 GB o la RTX 4070.
- Cabe en GPU de consumo: sí, en modelos con al menos 12 GB de VRAM efectiva.
- Dependencias de software: torch 2.10.0+cu128, torchvision 0.25.0+cu128, torchaudio 2.10.0 y torchao 0.10.0. El archivo `.pt` es un pickle de torchao que requiere kernels compatibles para la inferencia INT4.
- Opciones de despliegue: el flujo documentado es la inferencia directa con torch y torchao; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: 14,2 s por generación en la configuración de referencia; el tiempo de setup se reduce a 6,9 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM pico | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Efficient-Cube3D (este) | no disponible | no disponible | 11,3 GB | 1,26 GB | openrail | Hugging Face (TrNi) |
| Cube3D v0.5 (BF16) | no disponible | no disponible | 25,4 GB | 7,17 GB | openrail | Hugging Face (Roblox) |

No se dispone de información sobre otros modelos text-to-3D comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización INT4 degrada la fidelidad geométrica en casos de detalle fino: el propio autor documenta el fallo del patrón de encaje en el prompt "lace doily", donde se pierde la trama.
- Alta varianza en categorías complejas: `symmetry_topology` (media 176,5, desviación 169,5) y `tool_hardware` (media 139,5, desviación 193,7) muestran resultados muy inconsistentes.
- El modelo genera geometría en gris, sin color; los renders de ejemplo usan iluminación de grises únicamente.
- No se declaran idiomas soportados; el comportamiento multilingüe de los prompts es desconocido.
- Riesgo de alucinación geométrica: el modelo puede producir formas que no corresponden a la descripción, especialmente en objetos abstractos o matemáticos.
- Licencia openrail: conviene revisar sus términos antes de uso comercial, ya que impone condiciones sobre el uso y la redistribución.
- Dependencia de versiones muy específicas de torch y torchao; incompatibilidades de versión pueden romper la inferencia INT4.
- El repositorio tiene 0 descargas y 10 likes en el momento de la consulta, por lo que la validación comunitaria es escasa.
- No se dispone de información sobre sesgos del modelo base ni sobre su comportamiento en prompts ambiguos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TrNi/efficient-cube3d
- Modelo base Cube3D v0.5: https://huggingface.co/Roblox/cube3d-v0.5
- Repositorio GitHub del autor: https://github.com/TrNi/efficient-cube3d
- Tutorial en Google Colab: https://drive.google.com/file/d/1-mWdiDHJIozQnKC-bP9TmaWR0fQLRo2X/view?usp=sharing
- torchao: https://github.com/pytorch/ao
- Articulo "Cube: A Roblox View of 3D Intelligence": https://arxiv.org/abs/2503.15475
