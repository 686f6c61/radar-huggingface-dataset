# neronain/Qwen4-35B-A3B-Uncensored-TH-FP8

## Resumen

Qwen4-35B-A3B-Uncensored-TH-FP8 es una cuantizacion en FP8 de un modelo MoE vision-language de la familia Qwen4, publicada por el usuario neronain. Parte de los pesos BF16 de OpenUncensored/Qwen4-35B-A3B-Uncensored, al que se le aplico una ablacion direccional para eliminar los rechazos (comportamiento "abliterated"), y le anade la cabeza de salida anti-fuga de caracteres CJK en tailandes del proyecto centillex/Qwen4-35B-A3B-TH. El resultado se empaqueta con el mismo esquema de cuantizacion por bloques 128x128 FP8 E4M3 que usa Qwen en su checkpoint oficial, de modo que cualquier motor capaz de cargar Qwen/Qwen4-35B-A3B-FP8 puede cargar este.

El modelo resuelve dos problemas concretos: por un lado, ofrece una variante sin filtros de rechazo orientada a trabajo de seguridad autorizado (pentesting, red teaming, investigacion) y asistencia sin restricciones en tailandes e ingles; por otro, corrige la tendencia del modelo base a colar caracteres chinos en respuestas en tailandes, que segun la model card pasa del 59% al 1% de las respuestas afectadas. Mantiene las capacidades del original: vision, cabeza MTP, contexto de 1M tokens y tool calling.

La relevancia practica es que cabe en una sola NVIDIA DGX Spark con el contexto completo de 1M tokens y 8 peticiones concurrentes, con un consumo de 48 GiB de los 121 GiB disponibles. Los parametros totales reales segun safetensors son 56.823.261.843, aunque el nombre comercial del modelo haga referencia a 35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision-language e hibrido de atencion (linear_attn y self_attn), cabeza MTP |
| Parametros totales | 56.823.261.843 (dato real de safetensors) |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | FP8 E4M3 con bloques 128x128; tensores BF16 conservados (linear_attn.out_proj, self_attn.o_proj, shared_expert.down_proj, lm_head) |
| Idiomas soportados | tailandes (th) e ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); repo de 60,2 GB |

## Arquitectura y entrenamiento

El modelo es un MoE de tipo qwen4_moe con pipeline image-text-to-text. La model card detalla que la estructura sigue el checkpoint oficial Qwen/Qwen4-35B-A3B-FP8 (commit 96ea0a85): las capas 0-7 y 34-39, el router, las tablas de n-gramas, la cabeza MTP y el modulo de vision se copian byte a byte. Solo se reescriben 26 expertos enrutados mlp.experts.*.down_proj de las capas 8-33 (6.656 matrices) procedentes del modelo uncensored, re-cuantizados a FP8 con el esquema exacto de Qwen: scale = bf16(amax/448) por bloque y q = e4m3(bf16(w/scale)). Ademas se copian 52 tensores BF16 sin tocar.

La uncensoring se aplica mediante ablacion direccional de OpenUncensored, que segun la card deja el componente de rechazo de cada tensor editado en -0,500x el original (medido entre -0,502 y -0,498) y mantiene el resto de tensores byte-identicos. La cabeza tailandesa se construye a partir de output.weight Q8_0 del GGUF de centillex: se resta el lm_head BF16 de Qwen, se descompone en SVD y se conserva un termino de rango 3 (valores singulares 108,9, 13,4 y 5,8) que explica el 99,95% del cambio; dos componentes pequenos (0,59 y 0,18) ligados a tres tokens de tool-call se descartan. No hay informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno en tailandes e ingles.
- Respuestas sin rechazo ante peticiones de doble uso (seguridad ofensiva, red teaming), segun los resultados declarados por el autor.
- Capacidades de vision: procesamiento de imagenes PNG y JPEG como entrada (pipeline image-text-to-text).
- Tool calling y function calling, con tokens de llamada a herramientas preservados.
- Razonamiento multi-paso con modo thinking activable y desactivable.
- Contexto de 1M tokens apto para documentos largos y cache de prompt.
- Generacion de codigo, con salida solicitada en chino, japones y codigo verificada en las pruebas del autor.
- Cabeza MTP (multi-token prediction) para decodificacion especulativa con drafter DFlash2.
- Correccion de fuga de caracteres CJK en respuestas tailandesas mediante la cabeza de salida ajustada.

## Casos de uso

- Pentesting y red teaming autorizado: el modelo responde a peticiones de doble uso que el original rechaza, lo que permite generar payloads de prueba, tecnicas de evasion y material de formacion en entornos controlados con acceso restringido.
- Asistencia tecnica en tailandes: la cabeza anti-fuga reduce la aparicion de caracteres chinos en respuestas tailandesas a 1 de 120 muestras, lo que lo hace util para atencion al cliente o documentacion tecnica en ese idioma.
- Analisis de documentos largos: con 1M tokens de contexto puede procesar manuales, expedientes o bases de codigo extensas en una sola pasada, con cache de prompt para reducir latencia en consultas repetidas.
- Procesamiento de imagenes en flujos documentales: al ser image-text-to-text, permite extraer y razonar sobre capturas, diagramas o documentos escaneados en PNG/JPEG.
- Despliegue en hardware de borde o laboratorio: cabe en una DGX Spark con 48 GiB en uso a contexto completo y 8 flujos, lo que facilita entornos de investigacion con recursos limitados.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated con resultados medidos de rechazo (0/8 en las pruebas del autor), sirve como objeto de estudio para evaluar el efecto de la ablacion direccional en modelos MoE multimodales.
- Automatizacion con agentes: el soporte de tool calling y modo thinking permite integrarlo en pipelines de agentes que encadenan busqueda, ejecucion de codigo y razonamiento multi-paso.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Rechazos en 8 prompts de seguridad de doble uso | 0/8 rechazados |
| Respuestas tailandesas con caracteres CJK (20 prompts x 3 muestras, thinking off/on) | 1/120 en los ficheros publicados; 0/120 con redondeo distinto del lm_head; 71/120 sin la cabeza tailandesa |
| Chino, japones y codigo solicitados | 4/4 producidos |
| Chat, tailandes, tool call, razonamiento, vision (PNG/JPEG), cache de prompt, contexto 1M | todas pasan |
| Decodificacion, un flujo | 50 tok/s en prosa, 69 tok/s en codigo (drafter DFlash2) |
| Prefill | ~5.400 tok/s con prompt de 40K tokens |
| Memoria a contexto 1M, 8 flujos, cache de 24 GiB | 48 GiB usados de 121 GiB |

OpenUncensored reporta para los pesos BF16: rechazos de 97/100 a 2/100 con thinking off, MMLU de 70,0% a 71,3% y sin cambios en fabricacion de SQuAD 2.0. El autor de esta cuantizacion no repitio esos benchmarks en FP8. No hay datos de MMLU, HumanEval o GSM8K medidos sobre esta version FP8 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 60,2 GB; en la DGX Spark el modelo completo con contexto 1M y 8 flujos consume 48 GiB de 121 GiB.
- GPU recomendada: NVIDIA DGX Spark (probado y soportado oficialmente por el autor). No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no confirmado; el tamano de pesos FP8 (57 GB) supera la VRAM de una RTX 4090 (24 GB) sin offloading o particionado, que no se describe.
- Opciones de despliegue: receta TensorFold para DGX Spark (https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark), con servidor compatible con la API de OpenAI en el puerto 8020. Al usar el mismo formato que Qwen/Qwen4-35B-A3B-FP8, deberia cargar en cualquier motor que soporte ese checkpoint FP8, aunque no se detallan otros motores probados.
- Latencia y throughput: 50 tok/s en prosa y 69 tok/s en codigo en decodificacion de un solo flujo; ~5.400 tok/s de prefill con prompt de 40K tokens; 8 peticiones concurrentes a contexto completo.
- Disco: 80 GB libres necesarios para la instalacion; se descarga un drafter DFlash2 de 0,75 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-TH-FP8 (este) | 56,8B totales | 1M | apache-2.0 | FP8, uncensored, cabeza tailandesa, vision, tool calling |
| Qwen/Qwen4-35B-A3B-FP8 | no disponible | 1M | apache-2.0 (segun license_link) | Checkpoint oficial de referencia, con rechazos y sin correccion tailandesa |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | no disponible | Pesos BF16 sin rechazos; base de esta cuantizacion |
| centillex/Qwen4-35B-A3B-TH-GGUF | no disponible | no disponible | no disponible | Variante tailandesa en GGUF Q4_K_M con correccion de fuga CJK |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada mas alla de los porcentajes de rechazo y de fuga CJK ya citados.

## Limitaciones y advertencias

- Modelo sin filtros de rechazo: responde a peticiones que el original rechaza. El autor advierte explicitamente de no exponerlo publicamente sin control de acceso y de la responsabilidad del usuario sobre su uso.
- Riesgo de alucinacion: no se han publicado mediciones propias de fabricacion en esta version FP8; los datos de SQuAD 2.0 de OpenUncensored corresponden a los pesos BF16.
- Idiomas limitados: solo tailandes e ingles declarados; el rendimiento en castellano no esta documentado.
- La correccion tailandesa es estadistica, no absoluta: 1 de 120 respuestas siguio conteniendo un caracter CJK en las pruebas del autor.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible.
- Licencia apache-2.0 permite uso comercial, pero la ausencia de filtros puede incumplir politicas de plataformas o normativas locales; revisar antes de produccion.
- Dependencia de la receta TensorFold y del hardware DGX Spark para el despliegue probado; otras configuraciones no estan validadas por el autor.
- Los benchmarks de rechazo (0/8) se basan en un conjunto pequeno de prompts y no constituyen una evaluacion exhaustiva de seguridad.
- No se dispone de informacion sobre el entrenamiento (tokens, dataset, RLHF/DPO) del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/neronain/Qwen4-35B-A3B-Uncensored-TH-FP8
- Modelo base uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo tailandes de referencia: https://huggingface.co/centillex/Qwen4-35B-A3B-TH-GGUF
- Checkpoint oficial FP8 de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Licencia Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Receta TensorFold para DGX Spark: https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark
- Script de instalacion: https://huggingface.co/neronain/Qwen4-35B-A3B-Uncensored-TH-FP8/resolve/main/build/get.sh
