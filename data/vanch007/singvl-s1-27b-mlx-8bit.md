# vanch007/SingVL-S1-27B-MLX-8bit

## Resumen

SingVL-S1-27B-MLX-8bit es una conversion cuantizada a 8 bits en formato MLX del modelo multimodal SingVL S1 27B, desarrollado por inclusionAI. No es un modelo conversacional generalista, sino un modelo de decisiones tipadas (*typed decision model*): responde preguntas con nombre sobre texto o JSON y hasta cuatro imagenes, y devuelve distribuciones de probabilidad en tres formatos: eleccion entre opciones candidatas (`choice`), probabilidad de que una proposicion booleana sea cierta (`noul`) y probabilidad sobre niveles ordenados de 2 a 10 (`score`), junto al nivel esperado.

Con 27.781.427.952 parametros en BF16 en su version original, el modelo combina una torre de vision con un backbone de texto Qwen3.5 que emplea atencion bidireccional completa sobre la entrada y Gated DeltaNet (GDN) causal, sin cache KV. Esta conversion, publicada por vanch007 el 5 de diciembre de 2026, cuantiza los pesos de lenguaje a 8 bits con cuantizacion afin por grupos de 64 (RTN, sin calibracion) y deja la torre de vision en BF16, reduciendo el repositorio a 29,5 GB en 6 shards safetensors.

Su relevancia es practica: permite ejecutar en Apple Silicon un modelo de 27B especializado en decisiones estructuradas y evaluacion probabilistica de imagenes y texto, algo que normalmente requiere GPUs de datacenter. La ficha documenta un parche critico de configuracion de RoPE (rope_theta de 100.000 a 10.000.000) sin el cual mlx-vlm cargaria el modelo con valores erroneos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal imagen-texto sobre Qwen3.5 (atencion bidireccional completa + Gated DeltaNet causal), con torre de vision |
| Parametros totales | 27.781.427.952 (BF16 en el modelo original) |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, MLX-VLM RTN afin, group size 64, sin calibracion; 8,627 bits/peso efectivos; existe variante 4 bits del mismo autor |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 (heredada del modelo original) |
| Formato de pesos | safetensors (6 shards, 29.501.218.479 bytes / 27,48 GiB), libreria MLX |

Datos adicionales de los pesos:

| Parametro | Valor |
|---|---|
| Pesos de lenguaje | 8 bits |
| Torre de vision | BF16 (excluida por el predicado por defecto de MLX-VLM) |
| Cabeza MTP | eliminada por el saneador de qwen3_5; no se usa en inferencia de decisiones |
| Revision del modelo base | `31cb3c0661f88addd272a686583411ab62bcac1d` |
| Herramientas de conversion | mlx-vlm 0.8.3, mlx 0.32.5, transformers 5.25.0, en Apple M3 Max 128 GB |
| Tiempo de conversion | 160,6 s |

## Arquitectura y entrenamiento

El modelo es multimodal de tipo imagen-texto con un backbone de texto Qwen3.5 (etiqueta `qwen3_5`). Su contrato de inferencia exige atencion bidireccional completa sobre la entrada completa, Gated DeltaNet (GDN) causal, ausencia de cache KV, prompts exactos y los token IDs entrenados para cada candidato. Es decir, el modelo no funciona como un generador autoregresivo convencional de chat: la salida se obtiene como distribuciones sobre opciones predefinidas.

Un detalle tecnico importante de esta conversion es el parche de configuracion. El `config.json` original almacena el escalado de RoPE en `text_config.rope_scaling` junto a un `rope_theta: 10000000`. La clase `TextConfig` de mlx-vlm 0.8.3 lee solo `rope_parameters`, por lo que sin parche se cargaria con el valor por defecto `rope_theta: 100000` (100 veces menor). El repositorio mueve los mismos valores a `text_config.rope_parameters`: `type`/`rope_type` `default`, `rope_theta` 10000000, `mrope_section` [11, 11, 10], `partial_rotary_factor` 0.25 y `mrope_interleaved` true. Tras el parche, `TextConfig` reporta `rope_theta=10000000`.

No se proporcionan datos de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion disponible. Si se confirma que el proceso de inferencia debe ejecutarse con el adaptador incluido `singvl_mlx.py` y no con `mlx_vlm.generate`, ya que este ultimo no implementa el contrato de decisiones tipadas. Para imagenes, el adaptador usa `image_max_pixels=1806336` para coincidir con el valor por defecto del publicador de 27B.

## Capacidades

- Decisiones tipadas sobre texto o JSON: devuelve `choice` (opcion y probabilidad por candidato), `noul` (probabilidad de proposicion si/no) y `score` (probabilidades sobre 2 a 10 niveles ordenados y nivel esperado base cero).
- Entrada multimodal: hasta cuatro imagenes junto con texto, con marcadores `<image>` implicitos o explicitos.
- Entrada estructurada JSON como fuente de pregunta y candidatos.
- Idiomas: ingles y chino.
- Inferencia probabilistica calibrada como distribucion, no como texto libre.
- No es un modelo de chat general: no genera texto libre conversacional ni razonamiento abierto.

## Casos de uso

- Clasificacion de imagenes con probabilidad: el modelo devuelve `choice` con probabilidades sobre opciones candidatas, util para enrutar o moderar contenido donde interesa el margen de confianza y no solo la etiqueta.
- VQA con proposiciones booleanas: usar `noul` para responder preguntas del tipo "es este documento un contrato?" con una probabilidad calibrada frente a un umbral de negocio.
- Scoring ordenado de calidad o sentimiento: usando `score` con niveles de 2 a 10 y nivel esperado, se obtiene una puntuacion continua y una distribucion completa, apropiada para ranking o priorizacion.
- Comparacion entre imagenes: con hasta cuatro imagenes en la misma entrada, el modelo puede resolver preguntas como "que imagen es roja?" devolviendo `choice` con probabilidad por posicion (verificado en la tarjeta: P(second)=0.99830).
- Evaluacion estructurada sobre JSON: clasificar o puntuar registros de negocio usando el esquema JSON como entrada y opciones de salida tipadas.
- Pipelines de control de calidad multilingues (en/zh): comprobar condiciones sobre documentacion o capturas en ingles o chino con salida probabilistica facil de calibrar.
- Deteccion de incertidumbre en produccion: aprovechar las probabilidades de salida para rechazar decisiones por debajo de un umbral, en lugar de forzar una etiqueta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni Decision Index). Los datos disponibles son de validacion funcional y tiempos de ejecucion en Apple M3 Max 128 GB:

| Metrica | 8 bits |
|---|---|
| Carga del modelo | 37,7 s, pico 27,48 GiB |
| Ejemplo texto de tarjeta oficial (182 tokens) | 5,32 s |
| Ejemplo dos imagenes, marcadores implicitos (189 tokens) | 5,76 s |
| Ejemplo dos imagenes, marcadores explicitos (189 tokens) | 3,23 s |
| Pico de memoria MLX (peticion con vision) | 27,90 GiB |
| Peticiones de texto tras carga (56-69 tokens) | 1,44-2,01 s |
| Suite conductual de 13 casos | resultado esperado en los 13 casos |

La suite conductual cubre colores en texto, si/no, aritmetica, estado de envio en chino, puntuacion de sentimiento, JSON, unicode `café`, orden de imagenes y puntuacion de rojez de imagen. El autor advierte explicitamente de que no comparo contra la version GGUF Q8_0/Q4_K_M oficial ni contra la referencia BF16 de PyTorch, y de que estas cifras no deben leerse como una correspondencia con el Decision Index del publicador.

## Requisitos de hardware

- Memoria unificada recomendada: la conversion se midio con pico de 27,48 GiB en carga y 27,90 GiB en peticion con vision; un equipo Apple Silicon con 32 GB o mas es el minimo practico, y 128 GB es la configuracion de referencia del autor.
- Modelo base: 27.781.427.952 parametros BF16, con 8 bits de cuantizacion en el 8,627 bits/peso efectivos reportados.
- GPU recomendadas: Apple Silicon (M3 Max 128 GB fue la maquina de conversion y validacion). El repositorio esta en formato MLX, no ejecuta en CUDA de forma directa.
- Cabe en GPU de consumo: si en Apple Silicon de gama alta con memoria unificada; la version oficial en GGUF (no incluida en este repo) permitiria otros entornos, aunque su rendimiento no se ha verificado aqui.
- Opciones de despliegue: adaptador `singvl_mlx.py` con `mlx-vlm==0.8.3`, `mlx==0.32.5`, `transformers==5.25.0`, `torch==2.10.0` y `torchvision==0.25.0`; PyTorch solo se usa para el procesador de imagenes de Hugging Face, no como motor.
- No usar `mlx_vlm.generate`. El directorio `inference/` del repositorio contiene el adaptador PyTorch de referencia upstream y no es el runtime para estos pesos cuantizados.
- Latencia: 3,23-5,76 s por peticion corta (182-189 tokens) con imagenes; 1,44-2,01 s para peticiones de texto de 56-69 tokens tras la carga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| vanch007/SingVL-S1-27B-MLX-8bit | 27.781.427.952 (BF16 original) | no disponible | Apache-2.0 | safetensors MLX 8 bits | Decisiones tipadas, Apple Silicon |
| vanch007/SingVL-S1-27B-MLX-4bit | mismo modelo base | no disponible | Apache-2.0 | safetensors MLX 4 bits | Conversion hermana del mismo autor; 54 descargas en la version 8 bits |
| lutrafs/SingVL-S1-4B-MLX-8bit | derivada del 4B | no disponible | Apache-2.0 (heredada) | safetensors MLX 8 bits | Variante 4B; el adaptador de decisiones de este repo se tomo de ella; usa `image_max_pixels` 1.638.400 |
| inclusionAI/SingVL_S1_27B | 27.781.427.952 BF16 | no disponible | Apache-2.0 | PyTorch upstream | Modelo base original; GGUF oficial Q8_0/Q4_K_M mencionado, sin comparativa de rendimiento |

No se dispone de comparaciones de benchmarks entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat general: no genera texto libre; su contrato exige prompts exactos, token IDs entrenados de candidatos y el adaptador `singvl_mlx.py`.
- Ejecutar con `mlx_vlm.generate` o con el directorio `inference/` de PyTorch no implementa el contrato de decisiones y produce resultados no validos.
- La cuantizacion es RTN afin sin calibracion; no se comparo contra la referencia BF16 ni contra GGUF oficial, por lo que el impacto de la cuantizacion en las probabilidades no esta cuantificado.
- El parche de `rope_theta` es imprescindible: sin el, el modelo carga con un valor 100 veces menor y la atencion posicional es incorrecta.
- La eliminacion de la cabeza MTP se hizo con el saneador de qwen3_5; la cabeza no se usa en inferencia de decisiones.
- La torre de vision permanece en BF16, lo que consume mas memoria de la que sugiere el 8 bits de los pesos de lenguaje.
- Idiomas limitados a ingles y chino.
- Riesgo de sobreconfianza: las probabilidades del 8 bits tienen poca validacion (13 casos), por lo que conviene calibrar con datos propios antes de usarlas como umbrales.
- Uso comercial permitido por Apache-2.0, pero se recomienda revisar los terminos del modelo base inclusionAI/SingVL_S1_27B.
- Lenguaje y formato de salida: la eleccion `choice`, `noul` y `score` son estructuras especificas del modelo, no texto natural; integraciones deben adaptarse a esa salida.

## Enlaces

- Repositorio de esta conversion: https://huggingface.co/vanch007/SingVL-S1-27B-MLX-8bit
- Modelo base: https://huggingface.co/inclusionAI/SingVL_S1_27B
- Variante 4 bits: https://huggingface.co/vanch007/SingVL-S1-27B-MLX-4bit
- Tarjeta del adaptador de decisiones (origen del adaptador): https://huggingface.co/lutrafs/SingVL-S1-4B-MLX-8bit
- Runtime mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Perfil del autor: https://huggingface.co/vanch007
- X (Twitter) del autor: https://x.com/vanchYe
