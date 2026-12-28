# UnimeType/Transliteration-3.5-zh-4B-Safetensors

## Resumen

UnimeType Transliteration 3.5 `zh-en` 4B es un modelo especializado en transliteracion de pinyin chino a caracteres han y en la preservacion de terminos en ingles dentro del mismo borrador, desarrollado por UnimeType. Se trata de un fine-tuning de ajuste completo (SFT) sobre el modelo base no cuantizado Qwen/Qwen3.5-4B (arquitectura `qwen3_5_text` de tipo transformer, 4.205.751.296 parametros), orientado a funcionar como motor de metodo de entrada (IME) en dispositivo, es decir, en local y con baja latencia, sin depender de servicios en la nube.

El problema que resuelve es concreto: permitir que un usuario escriba en ASCII limpio (pinyin, atajos, comandos LaTeX, controles WASD, identificadores de codigo) y convierta el borrador en caracteres chinos en el mismo sitio, sin cambiar de teclado ni de aplicacion, y sin alterar URLs, rutas, numeros, menciones `@handle` ni terminos tecnicos en ingles. Frente a un modelo generalista de 4B, este checkpoint dedica toda su capacidad a esa tarea, con un protocolo determinista (`unimetype-convert-short-v3`) de cero tokens de prompt de sistema.

Su relevancia actual radica en que demuestra que un modelo de 4B puede ejecutarse en portatiles con Apple Silicon (MLX 6-bit, P50 de 197 ms en M5 Pro) y en GPUs de consumo, con una cuantizacion entrenada mediante QAT de 6 bits sobre las 248 capas lineales, de modo que los formatos cuantizados conservan la fidelidad del BF16 (delta de NLL <= 0,0007). El repo distribuido aqui contiene los pesos en safetensors BF16 (8,4 GB), complementarios a las variantes MLX y GGUF del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (`qwen3_5_text`), fine-tuning de Qwen/Qwen3.5-4B |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (este repo), MLX 6-bit (`g=64`), GGUF Q4_K_M y Q8_0; QAT de 6 bits entrenado sobre 248 capas lineales |
| Idiomas soportados | Chino simplificado (`zh`) e ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (BF16); variantes adicionales en MLX y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B en BF16 sin cuantizar y aplica un ajuste supervisado (SFT) de parametros completos, sin indicacion de etapas de RLHF o DPO en la informacion disponible. La arquitectura subyacente es la familia `qwen3_5_text`, un transformer denso de ~4,2B parametros; la model card no detalla numero de capas, dimensiones de atencion ni longitud de contexto.

Las innovaciones tecnicas documentadas son tres. Primero, una cuantizacion con conciencia de cuantizacion (QAT) de 6 bits con tamano de grupo `g=64` y destilacion KL, aplicada a las 248 capas lineales, que segun el autor mantiene un delta de NLL <= 0,0007 respecto a BF16. Segundo, el entrenamiento incorpora ~31-34 % de dropout de reticula (lattice) para que el modelo funcione tanto con pistas de segmentacion (`seg` y reticula de palabras `v4`) como sin ellas, lo que habilita clientes moviles o personalizados. Tercero, el protocolo `unimetype-convert-short-v3` define una tarea determinista con cero tokens de prompt de sistema, soporte de `reconvert` con lista `rejected_outputs` (devolviendo `UNIMETYPE_NO_ALTERNATIVE` cuando se agota) y respeto de un `lexicon` personal por usuario. El modelo tambien protege intervalos marcados como `[[UNIMETYPE_PROTECTED_*]]` y aplica espaciado Pangu entre CJK y ASCII.

## Capacidades

- Transliteracion de pinyin a chino simplificado, incluida pinyin aproximada (confusiones nasal `n/ng`, retrofleja `z/zh`, erratas por tecleo rapido y transposiciones).
- Preservacion de terminos en ingles dentro del borrador: identificadores de codigo, rutas, URLs, numeros, menciones `@handle`, comandos LaTeX y patrones Markdown.
- Soporte de `reconvert`: rechazo de una salida anterior mediante `rejected_outputs` para obtener alternativas.
- Aplicacion de un lexicografo personal (`lexicon`) por usuario.
- Espaciado Pangu automatico entre caracteres CJK y ASCII/digitos, y proteccion de listas ordenadas Markdown.
- Funcionamiento con y sin pistas de reticula del cliente (`seg` y reticula de palabras `v4`).
- Generacion de texto conversacional bilingue chino-ingles como capacidad secundaria derivada del modelo base.
- Trazabilidad determinista: evaluado con `temperature = 0` y cero tokens de prompt de sistema.
- No incluye vision, audio, tool calling ni modo de razonamiento extendido segun la informacion disponible.

## Casos de uso

- Entrada de texto en escritorio y movil sin cambio de teclado: el modelo convierte borradores en pinyin dentro de cualquier aplicacion (Slack, Mail, WhatsApp, WeChat) manteniendo intactos los terminos en ingles y las URLs; su P50 de 197 ms en M5 Pro lo hace viable para interaccion en tiempo real.
- Edicion tecnica en herramientas de diseno y 3D: el usuario mantiene atajos en ASCII en Figma, Blender o Photoshop y luego convierte la nota en chino sin que el modelo altere nombres de capas, rutas ni comandos.
- Escritura cientifica en LaTeX: el modelo preserva comandos y entornos LaTeX mientras translitera el texto en pinyin que los rodea, lo que permite redactar articulos bilingues en Overleaf sin salir del teclado ASCII.
- Gaming y control por teclado: los borradores que contienen secuencias WASD o keybinds se mantienen intactos y solo se convierte el texto conversacional, lo que evita corrupcion de la entrada durante la partida.
- Desarrollo en IDE y terminales: identificadores, rutas y numeros pasan sin cambios gracias a la proteccion de intervalos `[[UNIMETYPE_PROTECTED_*]]`, mientras los comentarios y mensajes de commit en pinyin se convierten a han.
- Atencion al cliente por chat en WeChat: la evaluacion del autor reporta 10/10 en el conjunto de trazos coloquiales de WeChat, lo que respalda su uso en respuestas conversacionales multi-turno con jerga informal y pinyin rapido.
- Moto de IME embebido en aplicaciones: el protocolo `unimetype-convert-short-v3` sin prompt de sistema y el soporte de `reconvert` y `lexicon` permiten integrarlo como capa de conversion determinista en clientes propios sin ingenieria de prompts.
- Despliegue en movil sin pistas de reticula: el dropout de reticula del 31-34 % durante el entrenamiento permite usar el modelo en clientes Android con `--no-hints`.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa parcial; los datos disponibles y verificables son los del propio modelo:

| Metrica | Valor reportado |
|---|---|
| P50 de latencia (MLX 6-bit, M5 Pro) | 197 ms |
| Suite ciega de estres de tecleo real (`zh_real_stress_60`) | 85,0 % (51/60) |
| Subconjunto coloquial WeChat | 10/10 |
| Subconjunto mixto dev/trabajo | 10/10 |
| Subconjunto de erratas por tecleo rapido | 9/10 |
| Trazas crudas de uso interno (`trace_15`) | 7/15 |
| Delta de NLL de cuantizacion (6-bit frente a BF16) | <= 0,0007 |
| Suites `product-v2/zh`, `pv2 real`, `keep`, `blind_268`, `reconvert`, `lexicon`, `jianpin_72` | Resultados no disponibles en el fragmento de model card proporcionado |

La comparativa de la model card menciona a Kimi K3.1 Pro y a DeepSeek V4.1 Flash, pero las cifras correspondientes se han truncado en la informacion recibida, por lo que no se reproducen.

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 8,4 GB de pesos mas overhead de activaciones y KV cache, coherente con el tamano del repo (8,4 GB). Requiere GPU con 10-12 GB de VRAM como minimo practico.
- Variante MLX 6-bit: el autor indica ~2,7-3,4 GB, ejecutable integramente en Apple Silicon (medido en M5 Pro con P50 de 197 ms).
- Variante GGUF Q4_K_M: aproximadamente 2,5-2,8 GB, apta para GPUs de consumo con 4-6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090 con holgura).
- GPU recomendadas: H100, A100 o L40S para BF16 con vLLM y concurrencia; RTX 4090 para BF16 en un solo usuario; cualquier GPU de 8 GB en adelante para GGUF Q4_K_M o Q8_0.
- Opciones de despliegue: vLLM y PyTorch con los safetensors de este repo; `llama.cpp`, LM Studio y Ollama con la variante GGUF; MLX en Apple Silicon; el author publica modelfiles de Ollama y un kit de inferencia local en GitHub.
- Latencia y throughput: P50 de 197 ms en M5 Pro con MLX 6-bit; el autor indica que es 2x mas rapido que la variante de 9B (P50 de 401 ms). No hay datos de throughput en tokens por segundo ni de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Interfaz de despliegue | Latencia P50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration 3.5 zh 4B (este) | ~4,2B | Safetensors, MLX 6-bit, GGUF | 197 ms (M5 Pro, MLX 6-bit) | Apache 2.0 | Hugging Face (3 formatos) |
| UnimeType Transliteration 3.5 zh 9B | No disponible | Safetensors, MLX 6-bit, GGUF | 401 ms (M5 Pro, MLX 6-bit) | Apache 2.0 | Hugging Face (3 formatos) |
| UnimeType Transliteration 3.0 4B (12 idiomas) | No disponible | Safetensors, MLX 6-bit, GGUF | No disponible | Apache 2.0 | Hugging Face (3 formatos) |
| Qwen/Qwen3.5-4B (modelo base) | ~4,2B (segun el derivado) | Safetensors, GGUF | No disponible | No disponible | Hugging Face |

La model card cita como referencia externa a DeepSeek V4.1 Flash (servicio en la nube) y a Kimi K3.1 Pro, pero no se dispone de sus cifras en la informacion proporcionada. No se dispone de datos de otros motores de IME de codigo abierto comparables en este conjunto de informacion.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente para chino simplificado e ingles; el autor indica que dedica capacidad a evitar deriva hacia caracteres tradicionales u otros alfabetos, pero no hay evaluacion de otros idiomas.
- Es un especialista de tarea: su uso fuera del protocolo `unimetype-convert-short-v3` (por ejemplo, como chat generalista) puede degradar la calidad, ya que el ajuste completo se ha enfocado en transliteracion determinista con cero tokens de prompt de sistema.
- La evaluacion se ha realizado con `temperature = 0`; el comportamiento creativo o estocastico no esta caracterizado.
- Los resultados reportados provienen de conjuntos de evaluacion del propio autor con separacion estricta de solapamiento (`eval_blacklist_hashes_v6.json`), pero no han sido replicados de forma independiente.
- Riesgo de alucinacion en conversion de pinyin ambiguo: el resultado depende de la reticula de palabras y del lexicografo del cliente; sin esas pistas (cliente movil `--no-hints`) la precision puede variar.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B debe cumplir su propia licencia, que no figura en la informacion disponible.
- La longitud de contexto no esta publicada, lo que impide garantizar comportamiento en documentos largos.
- La cuantizacion QAT de 6 bits se ha entrenado para MLX y GGUF; usar otras cuantizaciones no verificadas (por ejemplo, Q2, Q3 o formatos no lineales) no esta respaldado por el autor.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B-Safetensors
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante MLX 6-bit: https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B
- Variante GGUF: https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B-GGUF
- Version 9B del 3.5: https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B
- Familia 3.0 (12 idiomas): https://huggingface.co/UnimeType/Transliteration-3.0-4B
- Repositorio de inferencia local y especificacion v3: https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Sitio del fabricante: https://unimetype.com/
- Descargas de la aplicacion: https://unimetype.com/download
