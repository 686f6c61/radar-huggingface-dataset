# SummonGovernance/Muse-Glimmer-1.5-30B-abliterated-short-thinking-Basalt

## Resumen

Muse-Glimmer-1.5-30B-abliterated-short-thinking-Basalt es una variante modificada del modelo multimodal Muse-Glimmer 1.5 30B en formato NVFP4, publicada por SummonGovernance. Se trata de un modelo de tipo imagen-texto-a-texto (image-text-to-text) de 30 000 millones de parametros, derivado de `meta-models/Muse-Glimmer-1.5-30B-NVFP4`, pasado por un proceso de abliteracion (eliminacion de mecanismos de rechazo) en `Bzzimmy/Muse-Glimmer-1.5-30B-NVFP4-Uncensored` y empaquetado en formato Basalt por `pfrdn`.

La modificacion principal de esta ficha consiste en dos ediciones sobre la matriz de salida (`output.weight`) que reducen aproximadamente un 65 % la longitud del razonamiento en el nivel `reasoning_effort: xhigh`, sin necesidad de cambiar parametros de muestreo, logit bias ni prompts. La segunda edicion penaliza un conjunto de 17 filas de tokens asociados a palabras de duda ("Perhaps", "Maybe", "Wait", "Actually", etc.).

El modelo es relevante porque demuestra una tecnica de control del razonamiento a nivel de pesos (no de prompt), aplicable a despliegues de agentes donde la verbosidad del razonamiento incrementa coste y latencia. El repositorio ocupa 38,6 GB y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 30B (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 262 144 tokens (valor usado en el comando de ejemplo con `--max-context 262144`) |
| Tipos de cuantizacion | NVFP4 (formato principal del pack); existe una version GGUF UD-Q4_K_XL en otro repositorio |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con ficheros `LICENSE` y `USAGE_POLICY.md` de Meta) |
| Formato de pesos | Basalt (libreria `basalt`); matriz `output.weight` en NVFP4 de 202 048 x 6 656 sin termino de bias |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de atencion, capas, mecanismo multimodal). Lo que si se especifica es la estructura de la cabeza de salida: `output.weight` es una matriz NVFP4 de 202 048 x 6 656 sin bias, y el logit de cada token se calcula como `20 * tanh(m * (w . h) / 20)` con `m = 0.1961`, es decir, una capa de salida con saturacion tipo tanh y un factor de escala fijo.

El entrenamiento original no esta documentado en la informacion proporcionada. Las modificaciones de esta variante son dos ediciones sobre filas de `output.weight`, con todos los demas tensores byte-identicos al pack fuente:

1. **Fila de cierre de razonamiento (`<|eom|`, token 200007):** se suma un vector `v` obtenido mediante regresion ridge sobre 136 124 posiciones registradas de sesiones reales de agentes, con llamadas a herramientas de hasta 3 135 tokens. Los objetivos son -20 dentro de llamadas a herramientas, -6 dentro de respuestas, 0 en finales reales de mensaje y una rampa log-lineal sobre el razonamiento desde -6 en los primeros 150 tokens hasta +24 en 800. Sobre datos retenidos, el desplazamiento medio dentro de llamadas a herramientas es -16,3 y ninguna llamada se corta.
2. **Filas de palabras de duda:** 17 filas de tokens ("Perhaps", "Maybe", "possibly", "Alternatively", "But" a inicio de frase, "Wait", "Actually", con variantes de mayuscula y espacio, y el "mm" de "Hmm") reciben un desplazamiento constante de -17 mediante una direccion `d` ajustada con `m * (h . d) = 1,00 +/- 0,03`; tras el redondeo a NVFP4 las filas entregan -16,5 +/- 0,55.

Una rampa que empezaba antes (60 a 400 tokens de razonamiento) recortaba el 84 % del razonamiento pero producia una respuesta incorrecta en un prompt de conteo en ambas semillas de la prueba en vivo; la rampa de este pack empieza en 150 tokens.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (el razonamiento se emite como mensaje dirigido a `to=self`, cerrado por `<|eom|>`; la respuesta es un mensaje `to=user`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`).
- Soporte de llamadas a herramientas (tool calling) con llamadas largas, de hasta 3 135 tokens, sin truncamiento en esta version.
- Comportamiento de agente en sesiones multi-turno, segun las sesiones registradas usadas para calibrar la edicion.
- Razonamiento acortado: aproximadamente un 65 % menos de tokens de razonamiento en `reasoning_effort: xhigh` respecto al pack sin editar.
- Modelo abliterado (sin mecanismos de rechazo), orientado a uso sin censura.
- Capacidades multilingues: no disponible.

## Casos de uso

- **Agentes con tool calling en produccion:** el modelo mantiene llamadas a herramientas de hasta 3 135 tokens sin cortes (0 % de truncamiento en la version actual, frente al 18,8 % de la primera version), lo que lo hace adecuado para pipelines de agentes donde las llamadas largas son frecuentes.
- **Reduccion de coste en razonamiento extendido:** con la edicion de la fila `<|eom|>`, el razonamiento en mensajes largos baja de 2 222 a 291 tokens de media (mensajes de mas de 1 500 tokens), lo que reduce latencia y coste por consulta en despliegues con `reasoning_effort: xhigh`.
- **Asistentes multimodales:** al ser un modelo image-text-to-text, puede integrarse en aplicaciones que reciben imagenes y texto, como analisis de documentos o asistencia visual, aunque no se detallan capacidades visuales concretas.
- **Generacion de codigo con identificadores estables:** la penalizacion de palabras de duda no afecta a tokens con alta confianza, de modo que los identificadores en codigo no se ven alterados, segun la model card.
- **Despliegue en GPU de consumo:** con cuantizacion NVFP4 y 30B de parametros, el modelo cabe en una RTX 5090 de 32 GB y alcanza unos 420 tok/s en ejecuciones largas con el drafter DFlash 2 del pack.
- **Inferencia con contexto muy largo:** el comando de ejemplo usa `--max-context 262144` con KV en int8, adecuado para tareas que requieren ventanas de contexto extensas.
- **Investigacion sobre control de razonamiento:** el modelo sirve como caso de estudio de edicion de pesos para controlar la verbosidad del razonamiento sin modificar prompts ni muestreo.

## Benchmarks y rendimiento

La model card incluye una tabla calculada a partir de estados ocultos registrados (no es una ejecucion en vivo), con temperatura 1,0, top-k 64 y top-p 0,95:

| Metrica (sesiones de agente registradas) | Pack sin editar | Primera version | Esta version |
|---|---|---|---|
| Probabilidad de corte en llamadas de 690 a 3 135 tokens (media de 13) | 0 % | 18,8 % | 0 % |
| Longitud de razonamiento, mensajes < 50 tokens (27) | 16 | 16 | 16 |
| 50 a 150 tokens (26) | 87 | 83 | 82 |
| 150 a 500 tokens (31) | 207 | 189 | 177 |
| 500 a 1 500 tokens (24) | 721 | 373 | 308 |
| Mas de 1 500 tokens (13) | 2 222 | 375 | 291 |

Prueba en vivo de la primera version: 12 prompts x 2 semillas, 24 302 tokens de razonamiento reducidos a 7 132, con 13 de 14 respuestas verificables correctas (12 de 14 sin editar).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada:** el repositorio ocupa 38,6 GB en NVFP4; con KV en int8 y contexto de 262 144 tokens el requisito crece por encima de los pesos.
- **GPU recomendadas:** RTX 5090 de 32 GB (medicion reportada por el autor); se desconoce el rendimiento en A100, H100 u otras GPU.
- **GPU de consumo:** cabe en una RTX 5090 de 32 GB segun la medicion del autor; no se indica si cabe en GPU de 24 GB.
- **Opciones de despliegue:** `basalt serve` (libreria Basalt) con `--kv int8 --max-context 262144 --spec 16`; existe una version GGUF para llama.cpp en `SummonGovernance/Muse-Glimmer-1.5-30B-abliterated-short-thinking-GGUF`.
- **Latencia y throughput:** aproximadamente 420 tok/s en ejecuciones largas sobre una RTX 5090 con el drafter DFlash 2 del pack.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-abliterated-short-thinking-Basalt | 30B | 262 144 | Acortado (~65 % menos en xhigh) | Apache-2.0 | Hugging Face (0 descargas, 1 like) |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B | no disponible | Sin edicion | Apache-2.0 (segun el pack) | Hugging Face |
| Bzzimmy/Muse-Glimmer-1.5-30B-NVFP4-Uncensored | 30B | no disponible | Sin edicion | Apache-2.0 (segun el pack) | Hugging Face |
| pfrdn/Muse-Glimmer-1.5-30B-NVFP4-Uncensored-Basalt | 30B | no disponible | Sin edicion | Apache-2.0 (segun el pack) | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparados en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- **Modelo abliterado:** se han eliminado los mecanismos de rechazo, por lo que puede generar contenido que otros modelos rechazarian; requiere politicas de uso y filtrado propios en produccion.
- **Edicion de pesos no estandar:** las modificaciones sobre `output.weight` alteran el comportamiento del razonamiento y de las palabras de duda; no hay garantia de que el comportamiento se mantenga fuera del regimen de muestreo usado en la calibracion (temperatura 1,0, top-k 64, top-p 0,95).
- **Riesgo de alucinacion:** no se han publicado metricas de fidelidad o alucinacion; la reduccion del razonamiento puede afectar a tareas que requieren cadenas de pensamiento largas (la rampa mas agresiva ya produjo un error en un prompt de conteo).
- **Idiomas:** no se especifican los idiomas soportados.
- **Licencia:** Apache-2.0, pero el pack incluye `LICENSE` y `USAGE_POLICY.md` de Meta, que pueden imponer condiciones adicionales de uso; conviene revisarlos antes de un despliegue comercial.
- **Version corregida:** la primera version del fichero (sha256 que empieza por `d03ab513`) cortaba llamadas a herramientas largas; debe usarse la version con sha256 que empieza por `47eb12cb`.
- **Adopcion muy baja:** 0 descargas y 1 like en el momento de la consulta; el modelo no ha sido validado por la comunidad.
- **Arquitectura y entrenamiento no documentados:** faltan datos sobre composicion del dataset, RLHF/DPO y detalles de la arquitectura, lo que limita la evaluacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/SummonGovernance/Muse-Glimmer-1.5-30B-abliterated-short-thinking-Basalt
- Version GGUF para llama.cpp: https://huggingface.co/SummonGovernance/Muse-Glimmer-1.5-30B-abliterated-short-thinking-GGUF
- Pack Basalt fuente: https://huggingface.co/pfrdn/Muse-Glimmer-1.5-30B-NVFP4-Uncensored-Basalt
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Version abliterada: https://huggingface.co/Bzzimmy/Muse-Glimmer-1.5-30B-NVFP4-Uncensored
