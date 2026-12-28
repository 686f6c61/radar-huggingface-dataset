# ToughItOut/brainproject-bmind-qwen3-4b

## Resumen

BrainProject Flagship 1.58-Bit `.bmind` Mind Zoo es una coleccion de nueve adaptadores LoRA especializados y ternarios (1.58-bit) publicados por ToughItOut sobre el modelo base Qwen/Qwen3-4B (revision `1cfa9a7208912126459214e8b04321603b3df60c`). Cada adaptador esta pensado como un "dial de esfuerzo" o especialista concreto (rapido, equilibrado, deliberado, matematicas, codigo, Blender, Godot/C#) y se distribuye en un formato propio llamado `.bmind`, con un peso combinado total de 24,261 MB.

El problema que aborda es el coste de almacenamiento y despliegue de adaptadores LoRA en precision completa: el autor afirma que los nueve especialistas juntos ocupan 61,8 veces menos que LoRAs FP32 de rango 16 equivalentes, con ficheros individuales de 2,038 MB (rango 4) o 7,958 MB (rango 16). La propuesta tecnica combina cuantizacion ternaria (1.58-bit, al estilo BitNet), cuantizacion consciente del entrenamiento (QAT) y ajuste por DPO, con la idea de que un mismo modelo base de 4.000 millones de parametros pueda alternar entre especialidades y niveles de esfuerzo mediante intercambio rapido de adaptadores.

Es relevante ahora porque explora una via practica para servir muchos comportamientos especializados sobre un unico modelo base en consumer GPU, con ficheros de apenas 2 MB que se pueden inspeccionar y desempaquetar a directorios PEFT convencionales. La documentacion disponible, sin embargo, procede unicamente de la model card del autor y no incluye metricas independientes ni detalles completos del pipeline de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/PEFT sobre transformer Qwen3-4B; cuantizacion ternaria 1.58-bit (BitNet-style) |
| Parametros totales | Modelo base Qwen3-4B (4.000 millones, segun el propio nombre del base); adaptadores: rango 4 (2,038 MB por fichero) y rango 16 (7,958 MB), 24,261 MB combinados |
| Parametros activos | No disponible (no parece ser MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria 1.58-bit (`.bmind`); desempaquetable a LoRA PEFT estandar; no se detallan formatos GGUF/AWQ/GPTQ |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | `.bmind` (formato propio); desempaquetable a directorio PEFT LoRA (safetensors estandar de PEFT) |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer denso de Qwen3-4B, sobre el que se aplican adaptadores de bajo rango (LoRA) cuantizados a representaciones ternarias de 1.58-bit. Segun la model card, la cuantizacion se realiza mediante entrenamiento consciente de la cuantizacion (QAT) en al menos uno de los especialistas (`bitlora_qat_r4_booking` y `bitlora_qat_r16_math`) y el pipeline incluye una etapa de DPO, tal como indica la etiqueta `dpo`. Los adaptadores de rango 4 usan la variante `proj1` con correccion de ganancia (`alpha_eff=1.000`), lo que permite ajustar un dial de esfuerzo mediante un parametro `alpha` (por ejemplo, 0.47 para el "quick peak").

Los datos concretos de entrenamiento (numero de tokens, composicion del dataset, hiperparametros de DPO, detalles de QAT, semillas) no estan disponibles en la informacion proporcionada. La model card menciona varias evaluaciones internas de naturaleza propia del autor: un conjunto "Blind-160 Lockbox", un test "Fresh Math" de 256 tareas, escenas "E27 Booking", verificadores headless de .NET 8 / Godot 4.6.3 y codigo Python. No se documenta una validacion cruzada independiente de estos resultados.

## Capacidades

- Generacion de texto general y razonamiento sobre el modelo base Qwen3-4B.
- Modos especializados conmutables: `quick`, `quick_baked_peak`, `balanced`, `deliberate`, `booking_qat`, `math_qat_r16`, `code`, `blender_bpy` y `godot_csharp`.
- Ajuste de esfuerzo de inferencia mediante el dial `alpha` (por ejemplo, 0,47 para `quick_peak`).
- Razonamiento matematico especializado (adaptador `math_qat_r16`).
- Generacion de codigo Python (adaptador `code`).
- Generacion y verificacion de scripts de Blender (`bpy.ops`, adaptador `blender_bpy`).
- Generacion de C# para Godot 4 (adaptador `godot_csharp`).
- Comportamiento orientado a escenas de reserva/decision (`booking_qat`).
- Soporte de tool calling / function calling: no documentado.
- Capacidades de agentes multi-paso: no documentadas.
- Capacidades multilingues: no documentadas.
- Capacidades de vision o audio: no documentadas.

## Casos de uso

- Asistencia de codigo en produccion: el adaptador `code` se puede servir sobre Qwen3-4B para autocompletar y generar modulos Python en un pipeline de CI. La model card reporta un 79,2% en un split de 96 tareas Python (E1.9), por lo que es adecuado como asistente de bajo coste en entornos donde no se quiere levantar un modelo de mayor tamaño.
- Generacion de scripts de Blender: el adaptador `blender_bpy` esta disenado para evitar `bpy.ops.scene.new` erroneos y aportar codigo valido para Blender. Encaja en herramientas de automatizacion de escenas y generacion de add-ons donde los errores de API son frecuentes.
- Scripting de Godot con C#: el adaptador `godot_csharp` reduce truncamientos y errores de sintaxis frente al base; se puede integrar en un IDE o asistente de editor de Godot 4.6 con verificacion headless de .NET 8.
- Resolucion rapida de problemas matematicos: para razonamiento aritmetico y algebraico de corta longitud se puede usar `quick_r4_peak` a `scale=1.00`, o `math_qat_r16` si se necesita un rango mayor.
- Tareas de decision y procedimientos de reserva: `bitlora_qat_r4_booking` sirve para dialogos o formularios estructurados donde se deben elegir acciones en una escena de reserva, con un 90,6% de decisiones reportado en 96 ejemplos.
- Alternancia de esfuerzo en un mismo servicio: el dial `alpha` permite servir una modalidad "rapida" y otra "deliberada" con el mismo modelo base, reduciendo el coste de mantener y cargar varios checkpoints.
- Investigacion sobre cuantizacion ternaria de adaptadores: el repositorio permite inspeccionar y desempaquetar `.bmind` a LoRA PEFT, lo que resulta util para reproducir el pipeline QAT/DPO sobre Qwen3-4B.

## Benchmarks y rendimiento

Los datos que figuran en la model card son evaluaciones internas del autor y no proceden de suites estandar. Se presentan tal cual, sin interpretacion independiente:

| Conjunto | Adaptador | Resultado | Comparativa indicada |
|---|---|---|---|
| Blind-160 Lockbox | `quick_r4_peak` | 81/160 | +28/-4 frente a base (p=1,9e-5); empata con LoRA BF16 de 66 MB (82/160) |
| Fresh Math (256) | `quick_r4_peak` | 144/256 | Medido a `scale=1.00` |
| 160 tareas @768 | `c26_balanced` | 86/160 | p=0,00017 |
| Igual evaluacion a @1536 | `c26_balanced` | iguala 95/160 del base | 43,4% menos tokens (85.256 vs 150.754) |
| Deliberate 256 | `gen1_r4_proj1` | 127/256 | vs 128/256 BF16 a 66,13 MB (p=1,0000) |
| E27 Booking | `bitlora_qat_r4_booking` | 23/32 escenas, 87/96 decisiones (90,6%) | p=0,0041 vs BF16 Gen 1 |
| Fresh Math (256) | `bitlora_qat_r16_math` | 127/256 | empata con BF16 de 66,13 MB (p=1,00) |
| E28 recall pasivo k=4 | `bitlora_qat_r16_math` | 46/48 | — |
| E1.9 Python (96 tareas) | `code_r4_proj1` | 79,2% | — |
| Blender bpy | `blender_bpy_v2_r4_proj1` | 0/48 crashes `bpy.ops.scene.new` (antes 36/48); 8/24 `infam_24` con fichas API vs 0/24 | p=0,0078 |
| Godot C# | `godot_csharp_r4_proj1` | truncamientos C# 20->8; errores de sintaxis 18->8 | Verificador headless .NET 8 / Godot 4.6.3 |

No se han publicado resultados en benchmarks estandar como MMLU, GSM8K o HumanEval en la informacion disponible.

## Requisitos de hardware

- Los `.bmind` individuales ocupan 2,038 MB (rango 4) o 7,958 MB (rango 16); cargados sobre Qwen3-4B en BF16 el modelo completo requiere aproximadamente 8-10 GB de VRAM para pesos, mas cache KV.
- GPU recomendadas: una RTX 4090 (24 GB) o RTX 4080 (16 GB) sirven para BF16 con contexto moderado; A100/H100 solo tendrian sentido si se requiere mayor longitud de contexto o concurrencia.
- Con cuantizacion del base (por ejemplo, GGUF Q4) el modelo deberia caber en GPUs consumer de 8-12 GB (RTX 3060 12 GB, RTX 4070); no hay datos oficiales de latencia para este combo.
- Opciones de despliegue: el autor menciona `bmind` CLI y `brainproject-studio --backend swappable` (script `start_swappable_chat.ps1`). Dado que los adaptadores se desempaquetan a PEFT estandar, es plausible usar vLLM con `--enable-lora`, aunque no esta documentado por el autor. llama.cpp/Ollama solo aplicarian si se cuantiza ademas el base.
- Latencia y throughput: no disponibles. La model card sugiere que `c26_balanced` ahorra un 43,4% de tokens respecto al base a @1536, lo que se traduce en menos tiempo de generacion, pero no da numeros absolutos.

## Comparativa con modelos similares

No hay una categoria directa equivalente publicada en la informacion disponible. Comparativa orientativa con familiares inmediatos:

| Alternativa | Categoria | Parametros | Licencia | Notas |
|---|---|---|---|---|
| Qwen/Qwen3-4B (base) | Modelo denso 4B | 4.000 M | Apache-2.0 | Referencia de partida; contexto oficial publicado por Alibaba (no facilitado en la informacion) |
| Qwen/Qwen3-4B + LoRA r16 BF16 (referencia del autor) | Adapter BF16 | 4.000 M + adapter 66,13 MB | Apache-2.0 | Baseline contra el que el autor compara; los adaptadores 1.58-bit empatan en varias pruebas |
| bitlora_qat_r16_math (`.bmind`) | Adapter ternario | 4.000 M + 7,958 MB | Apache-2.0 | Mismo modelo base, mayor rango y cuantizacion ternaria |
| Adaptadores BitNet/ternarios de terceros | No disponible | — | — | No se dispone de modelos comparables documentados |

La verdadera comparacion relevante es intra-repositorio: rango 4 (2 MB) frente a rango 16 (8 MB) frente a BF16 (66 MB). En la informacion disponible no hay terceros publicados que permitan una comparativa externa fiable.

## Limitaciones y advertencias

- Las evaluaciones son internas del autor; no se ha encontrado validacion independiente y varias cifras son sobre conjuntos propios ("Blind-160", "Fresh Math", "E27 Booking"), con tamanos de 160-256 ejemplos.
- Las metricas comparativas usan `p-value` internos; que un adaptador "empatice" con un BF16 de 66 MB en 256 tareas no implica equivalencia generalizada fuera de esas tareas.
- La cuantizacion ternaria 1.58-bit suele degradar la robustez fuera de dominio; no hay datos sobre comportamiento en generacion abierta, dialogos largos o idiomas distintos del ingles/codigo.
- La model card esta redactada en terminos muy optimistas ("flagship", "verified", "61,8x smaller"); conviene tratarla como material de marketing del propio autor hasta verificar disponibilidad y reproducibilidad de los scripts `bmind` y `brainproject-studio`.
- El formato `.bmind` es propietario; sin las herramientas del autor, los ficheros no son directamente consumibles por vLLM, llama.cpp u Ollama. Solo el paso `bmind unpack` produce un directorio PEFT estandar que pueda integrarse en pipelines habituales.
- El repositorio aparece con 0 descargas y 0 likes y 0,0 GB de tamano reportado, lo que puede indicar que el contenido no es accesible o se publico recientemente; verificar antes de integrar en produccion.
- Licencia Apache-2.0 en adaptadores, pero el modelo base Qwen3-4B tiene sus propios terminos que tambien aplican.
- No hay informacion sobre longitud de contexto soportada, sesgos conocidos, tasas de alucinacion ni capacidades multilingues.
- El tag `test-time-compute` sugiere busqueda o muestreo en inferencia; el coste real depende del presupuesto de tokens seleccionado, no del tamano de los adaptadores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ToughItOut/brainproject-bmind-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B (revision citada: `1cfa9a7208912126459214e8b04321603b3df60c`)
- Paper, blog o demo del proyecto BrainProject: no disponibles en la informacion proporcionada
- Repositorio del CLI `bmind` o de `brainproject-studio`: no disponibles en la informacion proporcionada
