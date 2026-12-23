# oneiron-dev/gemma-4-26B-A4B-it-DFlash2-GGUF

## Resumen

DFlash2 es un modelo borrador (drafter) para decodificacion especulativa en llama.cpp, disenado especificamente para acelerar la inferencia de Gemma 4 26B A4B IT de Google. Lo publica el usuario oneiron-dev en Hugging Face bajo licencia Apache 2.0 y en formato GGUF. Su funcion es proponer hasta 6 tokens candidatos que el modelo principal verifica en un solo paso, lo que permite multiplicar el throughput de generacion sin cambiar la calidad del modelo base.

Segun la model card del autor, el borrador aporta una aceleracion de 1,60x sobre Gemma 4 26B A4B en una RTX 4090 con un solo usuario, pasando de 157,51 a 252,30 tokens/s en una prueba con 80 prompts de MT-Bench y decodificacion greedy. El modelo ocupa unos 861 millones de parametros de pesos completos y el repositorio pesa 5,2 GB. Requiere aproximadamente 1,5 GB adicionales de VRAM sobre lo que consume Gemma 4 26B A4B.

Es relevante ahora porque la decodificacion especulativa se ha consolidado como la tecnica estandar para reducir la latencia en inferencia local de modelos grandes, y este borrador demuestra el soporte de llama.cpp para el metodo DFlash2. No obstante, el propio autor lo marca como superseded: existe una version posterior (MTP-GGUF) que mide 1,72x y consume menos memoria, por lo que este repositorio solo tiene sentido si se necesita DFlash2 de forma especifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador para decodificacion especulativa DFlash2 sobre Gemma 4 26B A4B (arquitectura interna no detallada) |
| Parametros totales | 861.487.360 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible para el borrador; el ejemplo de ejecucion usa 4096 tokens en llama-server |
| Tipos de cuantizacion | Q4_0 (archivo `gemma-4-26B-A4B-it-dflash2-Q4_0_D2-d2t98k-Q4_0.gguf`) |
| Idiomas soportados | en, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa que se ejecuta en paralelo al modelo principal Gemma 4 26B A4B IT. Propone hasta 6 tokens candidatos por paso, que Gemma verifica simultaneamente y conserva solo cuando coincide con su propia prediccion. El autor no detalla la arquitectura interna del borrador ni los datos de entrenamiento empleados para producirlo.

La innovacion tecnica destacable es el metodo DFlash2 integrado en llama.cpp mediante la opcion `--spec-type draft-dflash2`. La model card advierte de un efecto secundario: verificar varios tokens a la vez puede alterar empates cercanos entre tokens y tambien la eleccion de expertos del modelo MoE, lo que produjo 9 cambios mayores en los 80 prompts de prueba incluso con decodificacion greedy. El autor indica que esos cambios provienen del mecanismo de verificacion y no del borrador en si, y que el borrador MTP de Unsloth mostro los mismos 9 cambios.

## Capacidades

- Aceleracion de inferencia de Gemma 4 26B A4B IT mediante decodificacion especulativa (1,60x medido en RTX 4090 con un usuario).
- Propuesta de hasta 6 tokens candidatos por paso de decodificacion (`--spec-draft-n-max 6`).
- Compatibilidad con decodificacion greedy y, con `--spec-draft-sampling probabilistic`, con muestreo no greedy.
- Integracion con llama-server y llama.cpp mediante las opciones `-md`, `-hfd` y `--spec-type draft-dflash2`.
- Soporte de los idiomas declarados por el modelo base y por la model card: ingles y japones.
- No es un modelo de proposito general: no genera texto por si mismo ni soporta tool calling, agentes o vision de forma independiente.

## Casos de uso

- Acelerar la inferencia local de Gemma 4 26B A4B IT en una unica GPU: el borrador se carga junto al modelo principal en llama-server y reduce la latencia por token en un 60% aproximado, lo que mejora la experiencia en asistentes conversacionales de un solo usuario.
- Servidores de desarrollo y pruebas de prompt: al necesitar solo 1,5 GB extra de VRAM, permite iterar sobre prompts de Gemma 4 con mayor throughput sin cambiar de hardware.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el repositorio incluye comandos y resultados de referencia que sirven para reproducir y comparar DFlash2 frente a MTP en llama.cpp.
- Generacion de texto en japones o ingles con baja latencia: al heredar los idiomas del modelo base, es util en aplicaciones conversacionales en esos dos idiomas donde la velocidad de decodificacion es el cuello de botella.
- Pipelines de generacion por lotes pequenos con un solo usuario activo: es el escenario donde el autor confirma que el borrador aporta ganancia; para multiples usuarios recomienda valorar batch decoding en su lugar.
- Integracion en entornos con llama.cpp ya compilado con soporte DFlash2: permite activar la aceleracion mediante flags de linea de comandos sin modificar el codigo de la aplicacion.

## Benchmarks y rendimiento

| Metrica | Gemma 4 26B A4B solo | Con DFlash2 | Contexto de la medicion |
|---|---|---|---|
| Throughput de decodificacion (tokens/s) | 157,51 | 252,30 | RTX 4090, un usuario, 80 prompts MT-Bench, greedy, tasas ponderadas con ajustes de benchmark |
| Aceleracion | 1,00x | 1,60x | Mismas condiciones |
| Comparativa con MTP de Unsloth | no disponible | 1,65x (MTP) | Mismo test segun el autor; el MTP fue ligeramente mas rapido |

El autor indica que la version posterior MTP-GGUF midio 1,72x, pero advierte que los numeros provienen de prompts de prueba distintos y no deben compararse como una diferencia exacta. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el borrador no se evalua como modelo independiente.

## Requisitos de hardware

- VRAM adicional estimada para el borrador: aproximadamente 1,5 GB sobre lo que consume Gemma 4 26B A4B IT.
- GPU de referencia en las mediciones: una RTX 4090 con un solo usuario.
- Caben en GPU de consumo: si, siempre que quede margen de 1,5 GB tras cargar Gemma 4 26B A4B (por ejemplo, en RTX 4090 o GPUs con VRAM suficiente para el modelo principal en Q4_K_M).
- Opciones de despliegue: llama.cpp y llama-server con soporte para `--spec-type draft-dflash2`; se descarga el borrador con `-hfd` o con `hf download`.
- Ajustes recomendados en el ejemplo del autor: `-ngl 99 -ngld 99 -c 4096 -np 1 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --jinja --spec-draft-n-max 6 --spec-draft-p-min 0`.
- Latencia y throughput: 252,30 tokens/s con DFlash2 frente a 157,51 tokens/s sin el, en las condiciones de benchmark indicadas.
- Advertencia de despliegue: el autor senala que la decodificacion especulativa suele beneficiar a un solo usuario; con multiples usuarios puede ser mas rapido usar batch decoding.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Aceleracion medida | Licencia | Estado |
|---|---|---|---|---|---|
| oneiron-dev/gemma-4-26B-A4B-it-DFlash2-GGUF | Borrador DFlash2 para Gemma 4 26B A4B | 861.487.360 | 1,60x | Apache 2.0 | Superseded |
| oneiron-dev/gemma-4-26B-A4B-it-MTP-GGUF | Borrador MTP para Gemma 4 26B A4B | no disponible | 1,72x (prompts distintos) | no disponible | Version recomendada por el autor |
| Borrador MTP de Unsloth para Gemma 4 26B A4B | Borrador MTP | no disponible | 1,65x | no disponible | Alternativa en el mismo test |

El autor indica que el borrador MTP de Unsloth fue ligeramente mas rapido que DFlash2 (1,65x frente a 1,60x) en el mismo test, y que la version MTP de oneiron-dev es mas rapida y consume menos VRAM. No hay datos disponibles sobre otros borradores comparables.

## Limitaciones y advertencias

- Modelo marcado como superseded: el autor recomienda usar gemma-4-26B-A4B-it-MTP-GGUF, mas rapido y con menor consumo de memoria.
- Solo funciona con Gemma 4 26B A4B; no es compatible con otros modelos.
- La verificacion de varios tokens puede alterar empates entre tokens y la eleccion de expertos del modelo MoE, produciendo diferencias de texto respecto a la generacion sin borrador (9 cambios mayores en 80 prompts con greedy). Si se necesita exactamente el texto de Gemma sin borrador, hay que prescindir de la decodificacion especulativa.
- Requiere una build de llama.cpp con soporte para `--spec-type draft-dflash2`; no funciona con versiones sin esa opcion.
- Necesita aproximadamente 1,5 GB extra de VRAM, lo que puede impedir su uso en configuraciones donde Gemma ya ocupa casi toda la memoria disponible.
- La ganancia de velocidad se mide con un solo usuario; en serving multiusuario el batch decoding puede ser preferible.
- No se dispone de informacion sobre sesgos, tasas de alucinacion propias del borrador ni evaluaciones de calidad independientes; los riesgos de alucinacion y sesgo son los del modelo base Gemma 4 26B A4B.
- Los idiomas declarados (ingles y japones) son los del modelo base; no hay evidencia de soporte para otros idiomas en la informacion disponible.
- La licencia Apache 2.0 del repositorio aplica al borrador; el uso del modelo base Gemma 4 26B A4B se rige por su propia licencia, que no se detalla en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/gemma-4-26B-A4B-it-DFlash2-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Version recomendada (MTP): https://huggingface.co/oneiron-dev/gemma-4-26B-A4B-it-MTP-GGUF
- GGUF de Gemma 4 26B A4B usado en los ejemplos: https://huggingface.co/unsloth/gemma-4-26B-A4B-it-GGUF
- Metadatos de la release en JSON: https://huggingface.co/oneiron-dev/gemma-4-26B-A4B-it-DFlash2-GGUF/resolve/main/oneiron-release.json
