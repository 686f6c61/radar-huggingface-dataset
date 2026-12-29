# rariruluis/Qwen4-35B-A3B-Abliterated-JP-UD-Q4_K_XL

## Resumen
Qwen4-35B-A3B-Abliterated-JP-UD-Q4_K_XL es una cuantizacion GGUF preparada por el usuario rariruluis sobre el modelo Qwen4-35B-A3B de Qwen, en su variante "abliterated" (parche de Huihui) y con ajuste adicional en japones. Se distribuye como dos shards GGUF en formato Unsloth Dynamic v3.5 UD-Q4_K_XL mas un proyector de vision F16, con un total de 37,52 GB. El modelo conserva la licencia Apache 2.0 del original y esta pensado para su uso con llama.cpp en modo servidor.

Se trata de un modelo de tipo MoE (etiquetado qwen4_moe) de 35B parametros nominales, de los cuales 3B estarian activos, segun la nomenclatura A3B. Su pipeline es image-text-to-text, por lo que acepta imagenes y texto, y sus idiomas declarados son japones e ingles. El autor indica un contexto operativo de 81.920 tokens en el ejemplo de llama-server y un rendimiento medido en una unica NVIDIA CMP 170HX.

La relevancia practica es doble: por un lado, es una opcion de cuantizacion lista para inferencia local de un modelo de 35B con vision en hardware de gama alta de consumo o antiguo profesional; por otro, incluye un ajuste en japones documentado con metricas de perplejidad (reduccion del 39,14% en japones) y una correccion explicita para suprimir caracteres chinos simplificados en salidas en japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con expertos compartidos y enrutados, atencion/SSM por bloques y mecanismo NextN; etiquetado qwen4_moe |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | 3B (segun la nomenclatura A3B del nombre del modelo) |
| Longitud de contexto | 81.920 tokens en el ejemplo de llama-server; no se declara contexto nativo maximo |
| Tipos de cuantizacion | UD-Q4_K_XL (Unsloth Dynamic v3.5) con tabla de embeddings en IQ4_NL; proyector de vision en F16 |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards) + mmproj-F16.gguf para vision |

## Arquitectura y entrenamiento
El modelo parte de Unsloth Dynamic v3.5 UD-Q4_K_XL y aplica el parche de abliteracion de Huihui, sustituyendo 87 tensores en los bloques 3 a 31 emparejados por nombre, forma y tipo GGML. El parche cubre salidas de atencion o SSM y salidas tanto de expertos compartidos como de expertos enrutados. Las modificaciones de la abliteracion se documentan en un manifiesto (`huihui.json`).

El ajuste en japones es una implementacion independiente del metodo de Aikimi, con ejemplos de entrenamiento, lista de vocabulario e hiperparametros propios. Se capturaron activaciones del GGUF parcheado en llama.cpp y se actualizaron nueve tensores: el experto compartido y la compuerta del bloque 39, las cuatro filas de inyeccion de su matriz HC fusionada, el mezclador HC final y 27.660 filas del vocabulario de la cabeza de salida. Se mantuvieron los tipos de cuantizacion originales. El entrenamiento uso 2.492 ejemplos y 102.625 tokens supervisados por epoca, de los cuales 77.438 eran tokens en japones, procedentes de los datasets Aya, OASST1, JaQuAD y databricks-dolly-15k-ja. Una penalizacion y una correccion aprendida de la salida actuan sobre 21.869 tokens que contienen alguno de 1.477 caracteres chinos simplificados seleccionados. De 18 candidatos evaluados tras redondear a los tipos de almacenamiento GGUF, la epoca 3 con fuerza de correccion 8 obtuvo la menor perplejidad de desarrollo en japones cumpliendo las restricciones de ingles y de probabilidad de caracteres. Se preservan sin cambios los 815 tensores restantes del shard 1, todo el shard 2, el proyector de vision F16, el tokenizador, la plantilla de chat, las filas de tokens especiales y los pesos NextN.

## Capacidades
- Generacion de texto conversacional en japones e ingles, con soporte de historial multi-turno.
- Entrada de imagenes (image-text-to-text) mediante el proyector `mmproj-F16.gguf`; sin `--mmproj` funciona en modo solo texto.
- Razonamiento en modo thinking, con control de esfuerzo (`--reasoning on --reasoning-effort xhigh`) y formato de razonamiento compatible con el estilo deepseek (etiquetas think).
- Soporte de plantilla Jinja y la estructura de mensajes de `/v1/chat/completions`, incluidos mensajes con partes `image_url` y `text`.
- Capacidad de servidor con API compatible y alias configurable para distinguir instancias en despliegues.
- Generacion de texto en japones con correccion dirigida para evitar caracteres chinos simplificados.
- Arquitectura MoE con expertos compartidos y enrutados, orientada a una relacion calidad/coste alta para el tamano activo de 3B.
- No se documentan en la informacion disponible capacidades de tool calling, audio, codigo o matematicas verificadas.

## Casos de uso
- Atencion al cliente en japones: el modelo gestiona conversaciones multi-turno con un contexto operativo de hasta 81.920 tokens, lo que permite arrastrar historial extenso y documentacion de producto sin recortes.
- Procesamiento de documentos con imagenes en japones: mediante el proyector F16 se pueden enviar capturas, formularios o facturas como `image_url` junto a instrucciones de texto, con salida conversacional en japones.
- Asistente de escritura en japones: la correccion entrenada sobre 1.477 caracteres chinos simplificados reduce la mezcla de kanji simplificados en salidas, util en contexto de localizacion para mercado japones.
- Despliegue local en GPU profesional antigua: los datos medidos en una CMP 170HX (64 GB, 180 W) dan 112,22 tokens/s de decodificacion a 4.096 tokens de entrada, lo que lo hace viable para servidores privados de un solo equipo.
- Servicio multiusuario con llama-server: el ejemplo usa `--parallel 4`, `--cache-ram 512` y cuantizacion de KV en F16, con un rendimiento de extremo a extremo de 41,06 tokens/s en lotes de 8 peticiones a 4.096 tokens de entrada.
- Investigacion sobre abliteracion y ajuste selectivo: al mantener byte a byte 815 tensores y todo el shard 2, sirve como banco de pruebas reproducible para medir el efecto de cambios en un numero reducido de tensores.
- Integracion en endpoints compatibles: las etiquetas del Hub incluyen `endpoints_compatible`, lo que facilita conectar el servidor a clientes que hablan la API de chat completions.

## Benchmarks y rendimiento
Mediciones de velocidad con los mismos shards GGUF y proyector empaquetados con el arreglo Qwen4 PLE / NextN en 1CatRT. Un unico NVIDIA CMP 170HX (64 GB, 180 W), TP1, KV en FP16, MTP desactivado, temperatura 0 y `reasoning_effort=xhigh`. Ocho prompts de escritura en japones por longitud de entrada, 256 tokens generados cada uno y sin aciertos de cache de prompt.

| Tokens de entrada | PP por peticion | TG por peticion | TTFT mediano | 8 concurrentes, salida extremo a extremo |
|---:|---:|---:|---:|---:|
| 512 | 796,53 tok/s | 115,69 tok/s | 0,643 s | 176,93 tok/s |
| 4.096 | 790,33 tok/s | 112,22 tok/s | 5,183 s | 41,06 tok/s |

De los 8.192 tokens generados en la prueba de velocidad, 8.177 fueron tokens de razonamiento; la calidad de respuesta se evaluo por separado.

Perplejidad sobre texto reservado, cargando ambos modelos desde disco en llama.cpp. La linea base es el mismo GGUF con el parche de Huihui antes del ajuste en japones. El subconjunto JSQuAD combina 64 extracciones de respuesta con 64 continuaciones de pasaje.

| Evaluacion | Ejemplos | Tokens puntuados | Parche Huihui | JP | Cambio |
|---|---:|---:|---:|---:|---:|
| Japones | 84 | 2.644 | 15,8190 | 9,6273 | −39,14% |
| Ingles | 20 | 1.987 | 6,8401 | no disponible en la informacion | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- Almacenamiento: 37,52 GB en disco para los dos shards GGUF del UD-Q4_K_XL mas el `mmproj-F16.gguf`.
- VRAM estimada: no declarada de forma explicita; el caso probado carga todo en una GPU de 64 GB (`-ngl 999`), con contexto de 81.920 tokens y KV en F16.
- GPU recomendadas: NVIDIA CMP 170HX (64 GB) es la plataforma validada. No se documentan pruebas en A100, H100, RTX 4090 ni otras.
- Ajuste en GPU de consumo: no confirmado en la informacion disponible; con 37,52 GB de pesos en Q4 y un KV en F16 para contexto largo, cabe dudar de que entre sin offload en tarjetas de 24 GB o menos.
- Despliegue: llama.cpp (probado con el build b13759) y 1CatRT con el PR 2413. No se mencionan vLLM, TGI ni Ollama.
- Rendimiento y latencia: PP de 790,33 tok/s y TG de 112,22 tok/s por peticion a 4.096 tokens de entrada; TTFT mediano de 0,643 s a 512 tokens y 5,183 s a 4.096; 176,93 tok/s y 41,06 tok/s de salida agregada con 8 peticiones concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-JP-UD-Q4_K_XL (este) | 56.376.690.560 totales, 3B activos | 81.920 tokens en el ejemplo | Perplejidad JP 9,6273; 112,22 tok/s TG en CMP 170HX | Apache 2.0 | GGUF en Hugging Face |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF | mismos pesos base | no disponible | Perplejidad JP 15,8190 (linea base con parche) | Apache 2.0 (heredada) | GGUF en Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | mismos pesos base | no disponible | no disponible | Apache 2.0 (heredada) | GGUF en Hugging Face |
| Modelos Qwen4 de 35B y 3B activos sin cuantizar | no disponible | no disponible | no disponible | Apache 2.0 | safetensors, no disponible en el detalle |

## Limitaciones y advertencias
- El modelo es una version "abliterated", es decir, con la capa de rechazo reducida mediante sustitucion de 87 tensores; puede producir contenido que el modelo base rechazaria. Los responsables del despliegue deben aplicar sus propias politicas de moderacion.
- Riesgo de alucinacion: la evaluacion publicada se limita a perplejidad sobre texto reservado, no a exactitud factual ni a tasas de alucinacion.
- Rendimiento en ingles: solo hay linea base publicada (6,8401 de perplejidad); el valor tras el ajuste no aparece en la informacion disponible y las restricciones solo se describen de forma cualitativa.
- Multiples cambios superpuestos: cuantizacion dynamic de Unsloth, abliteracion de Huihui y ajuste selectivo en japones; la perplejidad de una metrica no garantiza calidad en tareas.
- Idiomas: solo se declaran japones e ingles; el resto no tiene soporte documentado.
- Contexto: 81.920 tokens es el valor configurado en el ejemplo de servidor, no una especificacion de longitud nativa maxima.
- El nombre embebido `general.name` sigue siendo `Qwen4-35B-A3B`, por lo que conviene usar un alias para no confundir instancias en produccion.
- No hay evidencia publicada de tool calling, codigo, matematicas, ni de calibracion de seguridad; el repositorio no registra descargas ni likes en el momento de la consulta, lo que reduce la senal de uso comunitario.
- Licencia Apache 2.0 heredada, sin clausulas adicionales declaradas por el autor de la cuantizacion.

## Enlaces
- Hugging Face: https://huggingface.co/rariruluis/Qwen4-35B-A3B-Abliterated-JP-UD-Q4_K_XL
- Shards GGUF: https://huggingface.co/rariruluis/Qwen4-35B-A3B-Abliterated-JP-UD-Q4_K_XL/tree/main/UD-Q4_K_XL
- Proyector de vision F16: https://huggingface.co/rariruluis/Qwen4-35B-A3B-Abliterated-JP-UD-Q4_K_XL/resolve/main/mmproj-F16.gguf
- Checksums: https://huggingface.co/rariruluis/Qwen4-35B-A3B-Abliterated-JP-UD-Q4_K_XL/blob/main/SHA256SUMS
- Relative model card en japones: ./README_ja.md (referenciada desde la model card)
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/b068eeccbecff93347583944ec4d42bca763b8ce/UD-Q4_K_XL
- Parche de Huihui: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF/tree/cd4a6a66a2fa23be677e1fca1a415361aa894ecb/patch-unsloth
- Metodo de Aikimi: https://note.com/aikimi/n/n41d67a9760a5
- llama.cpp build b13759: https://github.com/ggml-org/llama.cpp/releases/tag/b13759
- 1CatRT PR con el arreglo Qwen4 PLE / NextN: https://github.com/1CatAI/1CatRT/pull/2413
- Artefactos de la model card: ./SHA256SUMS, ./runtime.json, ./huihui.json, ./export.json, ./training.json, ./recipe/README.md, ./1catrt/speed.csv, ./1catrt/speed.json
