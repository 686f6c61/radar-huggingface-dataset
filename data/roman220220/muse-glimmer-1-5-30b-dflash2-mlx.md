# roman220220/Muse-Glimmer-1.5-30B-DFlash2-mlx

## Resumen

Muse Glimmer 1.5 30B DFlash2 MLX es un modelo borrador (*drafter*) de decodificación especulativa, no un modelo generativo autónomo. Lo publica el usuario roman220220 como conversión a formato MLX del borrador DFlash 2 de Meta, entrenado específicamente contra el modelo principal Muse Glimmer 1.5 30B en su versión cuantizada a 4 bits (INT4 *quantization-aware*). Su función es proponer hasta 15 tokens por pasada y que el modelo principal los valide en un único *forward*, reduciendo el coste de decodificación sin alterar la distribución del modelo grande.

El repositorio pesa 1,8 GB (1,79 GB según la model card) y se distribuye en *safetensors* para la librería MLX, orientado a Apple Silicon y a la aplicación local LLMTray de IPSupport. Ya existe una medición en MLX sobre un NVIDIA A100: entre el 59 % y el 66 % de los tokens emitidos en modo *greedy* provienen del borrador, incluido un caso con un *prompt* de 3.224 tokens. Es relevante ahora porque la decodificación especulativa es la vía práctica más extendida para acelerar inferencia local de modelos de 30B en hardware de consumo, y este es un ejemplo de un borrador especializado y acoplado a un modelo concreto.

La licencia es Apache 2.0, igual que el modelo original, y se incluye el USAGE_POLICY.md de Meta. No está pensado para usarse solo: requiere el modelo principal emparejado y una versión concreta del *fork* de mlx-lm que soporta ventanas deslizantes en su implementación de DFlash.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador de decodificacion especulativa (DFlash 2, z-lab, arXiv 2602.06036); 5 capas borrador con ventanas deslizantes de 2048 tokens |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | Ventanas deslizantes de 2048 tokens por capa borrador; el modelo principal lee estados ocultos de las capas 1, 13, 25, 37 y 49 |
| Tipos de cuantizacion | 4 bits (INT4, conversión a formato 4-bit de MLX; códigos sin cambios, escalas reagrupadas y guardadas en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (incluye USAGE_POLICY.md de Meta) |
| Formato de pesos | safetensors (quirks MLX), biblioteca mlx |

## Arquitectura y entrenamiento

Se trata de un borrador DFlash 2 de cinco capas con ventanas deslizantes de 2048 tokens. En lugar de generar tokens de forma autorregresiva, lee los estados ocultos del modelo principal Muse Glimmer 1.5 30B en cinco de sus capas (salidas de las capas 1, 13, 25, 37 y 49) y propone hasta 15 tokens en una sola pasada; el modelo principal verifica esas propuestas en un único *forward* y conserva únicamente las que coinciden con sus propias selecciones. El *embedding* y la cabeza de salida son los del modelo principal, por lo que el borrador no duplica esos pesos.

El borrador se entrenó contra el modelo INT4 de Meta (`meta-models/Muse-Glimmer-1.5-30B-INT4-assistant`) con cuantización *aware* de 4 bits. En este repositorio, los pesos empaquetados INT4 se han convertido al formato 4-bit de MLX: los códigos se mantienen y las escalas se reagrupan en bf16. El modelo principal usa ventanas deslizantes de 2048 tokens en 39 de sus 52 capas, lo que obliga a utilizar el *fork* `ipsupport-llc/mlx-lm` con el PR #78, ya que la implementación DFlash original no podía revertir esas ventanas una vez llenas.

## Capacidades

- Propuesta de hasta 15 tokens por pasada para decodificación especulativa con Muse Glimmer 1.5 30B.
- Aceleración de decodificación en modo *greedy* con coincidencia verificada: cada token emitido es siempre del modelo principal.
- Lectura de estados ocultos de las capas 1, 13, 25, 37 y 49 del modelo principal.
- Funciona con *prompts* que exceden la ventana de 2048 tokens del borrador (medido con un *prompt* de 3.224 tokens).
- Compatible con respuestas de *tool calling* a través de `mlx_lm.server` (91 de 149 tokens generados por el borrador en la medición disponible).
- Generación de texto, razonamiento y código heredados del modelo principal durante la verificación.
- No procesa entradas de imagen ni vídeo: las peticiones multimodales se decodifican sin borrador.
- No tiene capacidades propias de chat, *tool calling* ni razonamiento: esas funciones pertenecen al modelo principal.

## Casos de uso

- **Decodificación local acelerada en Apple Silicon:** usar el borrador emparejado con `roman220220/Muse-Glimmer-1.5-30B-qad-mlx-jang` dentro de LLMTray o de `mlx_lm.server` para reducir latencia en Mac con memoria unificada. Es adecuado porque el borrador está entrenado y cuantizado específicamente para ese modelo principal en formato MLX.
- **Generación de código asistida en local:** en peticiones de tipo "escribe una función de Python con tests" la medición sobre A100 reporta un 66 % de tokens aceptados del borrador, lo que se traduce en menos pasadas del modelo principal durante la escritura de código.
- **Explicaciones técnicas en chat:** con un 59 % de tokens aceptados en la pregunta de ejemplo sobre colisiones de *hash-map*, el borrador reduce el coste por token en respuestas explicativas de longitud media.
- **Contextos largos en inferencia local:** con un *prompt* de 3.224 tokens (más allá de la ventana del borrador) se mantiene un 60 % de aceptación, por lo que sirve para tareas con historial de conversación o documentos extensos siempre que el modelo principal gestione el contexto real.
- **Flujos de agentes y *tool calling*:** en la medición a través de `mlx_lm.server`, 91 de 149 tokens de una respuesta de *tool calling* procedieron del borrador, lo que reduce la latencia en bucles de agentes con múltiples llamadas encadenadas.
- **Despliegue en aplicaciones de escritorio macOS:** LLMTray incorpora el borrador en su perfil de Muse Glimmer 1.5 30B para ofrecer un servidor compatible con OpenAI sin salir del Mac, manteniendo privacidad y capacidad de procesamiento local.
- **Investigación sobre decodificación especulativa:** el par de repositorios y las mediciones publicadas permiten reproducir experimentos de aceptación de borradores DFlash 2 y comparar tasas de aceptación en distintas tareas y longitudes de *prompt*.

## Benchmarks y rendimiento

La model card publica tasas de aceptación del borrador (tokens emitidos procedentes del borrador) en modo *greedy*, 400 tokens, inferencia MLX sobre NVIDIA A100 (no medido todavía en Mac):

| Prompt | Tokens del borrador |
|---|---|
| Escribir una función de Python con tests | 66 % |
| Explicar colisiones de hash-map | 59 % |
| Prompt de 3.224 tokens (fuera de la ventana) | 60 % |
| Respuesta de *tool calling* mediante `mlx_lm.server` | 91 de 149 tokens (61 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. La salida *greedy* con borrador coincidió con la salida *greedy* sin borrador salvo en un empate casi exacto en bf16 (dos candidatos del modelo principal separados por 0,25–0,375 en logits), donde un *forward* por lotes y otro de un solo token redondearon de forma distinta.

## Requisitos de hardware

- El repositorio pesa 1,8 GB en disco; no se deben inferir tamaños de VRAM ni de modelo a partir del recuento de parámetros, que no está verificado en la información disponible.
- El borrador añade solo 1,79 GB de memoria frente al modelo principal de 30B, por lo que los requisitos dominantes son los del modelo principal (no disponibles en esta ficha).
- Medido en MLX sobre NVIDIA A100; el diseño está orientado a Apple Silicon con memoria unificada (Mac con Apple Silicon). No hay mediciones en Mac publicadas todavía.
- Despliegue mediante `mlx_lm.server` con las opciones `--model` (modelo principal) y `--draft-model` (este borrador), usando el fork `ipsupport-llc/mlx-lm` con el PR #78.
- Latencia y *throughput* absolutos: no disponibles; solo se publican tasas de aceptación del borrador.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Cuantizacion | Plataforma | Licencia |
|---|---|---|---|---|---|
| roman220220/Muse-Glimmer-1.5-30B-DFlash2-mlx | Borrador DFlash 2 | 1,79 GB en disco | 4-bit MLX | MLX / Apple Silicon | Apache 2.0 |
| meta-models/Muse-Glimmer-1.5-30B-INT4-assistant | Borrador original de Meta, INT4 | Repositorio de 30B (parámetros no verificados) | INT4 | Bloques HF, sin MLX | Apache 2.0 + USAGE_POLICY de Meta |
| roman220220/Muse-Glimmer-1.5-30B-qad-mlx-jang | Modelo principal emparejado | No disponible | 4-bit MLX | MLX / Apple Silicon | Apache 2.0 |

No se dispone de información sobre borradores alternativos de decodificación especulativa para este modelo principal ni sobre su rendimiento comparado.

## Limitaciones y advertencias

- No es un modelo independiente: sin el modelo principal Muse Glimmer 1.5 30B y el *fork* de mlx-lm con el PR #78 no produce resultados correctos.
- Los códigos de cuantización INT4 provienen del modelo de Meta; el borrador ha de usarse con el modelo principal cuantizado de la misma procedencia para mantener la alineación de estados ocultos.
- Rendimiento medido solo en NVIDIA A100 con MLX; no hay datos en Mac, plataforma para la que está diseñado, y la model card reconoce que la velocidad en Mac no está medida.
- Las peticiones con imagen o vídeo se decodifican sin borrador, porque el *fork* de DFlash no acepta *embeddings* de imagen; no hay aceleración en tareas multimodales.
- La decodificación *greedy* con borrador puede diferir de la salida sin borrador en empates casi exactos de bf16 entre los dos candidatos más probables del modelo principal.
- Los idiomas soportados no están indicados en la información disponible; las capacidades multilingües dependen del modelo principal.
- Licencia Apache 2.0 con USAGE_POLICY.md de Meta incluido; debe verificarse el cumplimiento de ambas antes de uso comercial o despliegue en producción.
- La conversión se ofrece "tal cual", sin garantías, y el autor declara no ser responsable del comportamiento del modelo ni de daños derivados de su uso.
- No se han publicado benchmarks estandar ni mediciones de latencia o *throughput*; el número de descargas (381) es bajo y no indica madurez de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/roman220220/Muse-Glimmer-1.5-30B-DFlash2-mlx
- Modelo principal emparejado: https://huggingface.co/roman220220/Muse-Glimmer-1.5-30B-qad-mlx-jang
- Modelo base de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Paper DFlash 2 (z-lab): https://arxiv.org/abs/2602.06036
- Fork de mlx-lm (PR #78): https://github.com/ipsupport-llc/mlx-lm
- LLMTray: https://www.ipsupport.us/llmtray/
- Descarga de LLMTray para Mac: https://github.com/ipsupport-llc/llmtray/releases/latest/download/LLMTray-Full.dmg
- Compleción de LLMTray en GitHub: https://github.com/ipsupport-llc/llmtray
- IPSupport Code: https://ipsupport-llc.github.io/ipsupport-code/
- IPSupport: https://www.ipsupport.us
