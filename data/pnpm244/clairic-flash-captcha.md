# PNPM244/clairic-flash-captcha

## Resumen

Clairic Flash Captcha es un fine-tune de Cloudflare/clairic-flash (9B, multimodal) especializado en la lectura de CAPTCHA de texto: letras, digitos y expresiones matematicas simples, sin necesidad de modelos por sitio ni pistas especificas. Lo publica PNPM244 en Hugging Face bajo licencia Apache-2.0 y mantiene el runtime y el formato de peticion del modelo base, por lo que puede sustituir a `clairic-flash` en cualquier pipeline existente.

El modelo tiene 9.653.104.368 parametros (segun metadatos del Hub), se distribuye en safetensors con un tamano de repositorio de 19,6 GB y usa la arquitectura `qwen3_5` (heredada de Qwen/Qwen3.5-9B a traves del modelo base). La tarea es image-text-to-text, con soporte de salida estructurada mediante el campo `fields` del runtime de referencia.

Es relevante porque los CAPTCHA tradicionales siguen siendo un cuello de botella en tareas de automatizacion legitima (pruebas de accesibilidad, monitorizacion, QA) y, sobre todo, porque demuestra una mejora medible sobre el modelo base sin reentrenar el backbone completo: 92,9% frente a 88,6% en un conjunto mixto de 211 CAPTCHA reales de 44 sitios, y 82,9% frente a 67,2% en un conjunto dificil de 1.202 imagenes de 9 sitios. Con 38 descargas y 0 likes a fecha de actualizacion, es un modelo muy reciente y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 multimodal (`qwen3_5`), heredada de Cloudflare/clairic-flash |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se listan GGUF ni otras) |
| Idiomas soportados | no disponible (la tarea es reconocimiento de caracteres, no generacion multilingue libre) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repositorio de 19,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de Cloudflare/clairic-flash, que a su vez deriva de Qwen/Qwen3.5-9B, y se entrena mediante LoRA seguido de fusion de pesos (merge), segun indica la model card. El pipeline completo —generacion de datos sinteticos, fine-tuning con LoRA, evaluacion y scripts de merge— esta publicado en el repositorio companion `Hert4/clairic-captcha-train`. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; esa informacion no esta disponible.

La innovacion practica del modelo no es arquitectonica sino de especializacion: mantiene intacto el runtime y el formato de peticion de `clairic-flash` y anade la instruccion de campo exacta con la que fue ajustado ("The exact characters shown in the CAPTCHA image, keeping letter case. If it is a math expression, the computed answer."). La salida es estructurada, con `value` y `confidence` por campo, lo que permite politicas de reintento o fallback por umbral. Existe una advertencia operativa relevante: los PNG con fondo transparente deben aplanarse sobre blanco antes de la inferencia, ya que de lo contrario el modelo ve una imagen negra.

## Capacidades

- Reconocimiento de texto en imagenes CAPTCHA: letras mayusculas y minusculas, digitos y cadenas alfanumericas.
- Resolucion de expresiones matematicas simples presentes en el CAPTCHA (por ejemplo, una suma que devuelve la respuesta numerica).
- Preservacion del case de las letras en la salida (ejemplo documentado: `JeFTR` con confianza 0,91).
- Salida estructurada con campo `fields` y valor de confianza por respuesta.
- Uso mediante el runtime de referencia (`load_release_model` y `systemone`) o como checkpoint estandar `Qwen3_5ForConditionalGeneration` en SGLang para servicio batcheado.
- Modo conversacional y soporte de `image-text-to-text` con multiples imagenes por peticion.
- No se documentan capacidades de tool calling, agentes, audio ni vision fuera del reconocimiento de texto en CAPTCHA.

## Casos de uso

- Automatizacion de pruebas de QA y monitorizacion sobre aplicaciones propias: el modelo lee el CAPTCHA de texto de los flujos de registro o acceso interno y devuelve el valor con confianza, evitando mantener un modelo distinto por entorno.
- Accesibilidad: transcripcion asistida de CAPTCHA de texto para usuarios con baja vision en aplicaciones autorizadas, usando la confianza como indicador para pedir repeticion o un canal alternativo.
- Pipelines de scraping en dominios con autorizacion expresa: al soportar 44 sitios distintos en el conjunto de evaluacion sin modelos por sitio, reduce el mantenimiento de clasificadores especializados.
- Clasificacion y depuracion de capturas en un pipeline de datos: extraer el texto de un CAPTCHA para etiquetar imagenes recogidas legalmente en datasets internos.
- Servicio batcheado con SGLang: cargar los pesos como `Qwen3_5ForConditionalGeneration` y procesar lotes de imagenes en una unica peticion, con una latencia mediana reportada de unos 170 ms por imagen en una H200 con el runtime de referencia.
- Deteccion de regresiones de accesibilidad tras un rediseno: comparar la salida del modelo base y del fine-tune sobre el mismo conjunto de CAPTCHA de staging para decidir si el cambio de fuente o de filtro degrada la legibilidad.
- Filtrado de contenido en foros: identificar CAPTCHA de texto en imagenes subidas por usuarios para clasificarlas o redirigirlas a revision humana.

## Benchmarks y rendimiento

La model card publica exact-match accuracy (espacios ignorados, insensible a mayusculas):

| Modelo | Conjunto mixto: 211 CAPTCHA reales, 44 sitios | Conjunto dificil: 1.202 CAPTCHA reales, 9 sitios |
|---|---|---|
| Clairic Flash Captcha | 92,9% | 82,9% |
| Cloudflare/clairic-flash | 88,6% | 67,2% |

Latencia mediana reportada: aproximadamente 170 ms por imagen con el runtime de referencia en una H200. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales; no disponibles en la informacion proporcionada.

## Requisitos de hardware

- Inferencia en precision nativa (safetensors, ~9,65B parametros): el repositorio ocupa 19,6 GB y una carga en bf16 en GPU requiere aproximadamente 20-24 GB de VRAM incluyendo overhead de activaciones y del procesador de vision; una cuantizacion en 8 bits o 4 bits (no publicada como GGUF) reduciria el requisito a unos 10-12 GB y 5-6 GB respectivamente.
- GPU recomendadas: H100 o H200 para servicio de referencia (la latencia de 170 ms por imagen se midio en una H200); A100 40 GB o 80 GB para despliegues con margen; RTX 4090 (24 GB) para inferencia en bf16 single-GPU.
- Consumidoras: cabe en RTX 4090 y tarjetas de 24 GB en precision nativa; en GPUs de 16 GB seria necesario cuantizar, algo no soportado de forma documentada por el autor.
- Despliegue: runtime de referencia del propio repositorio (`clairic_model.py`, un request a la vez), SGLang cargando el checkpoint como `Qwen3_5ForConditionalGeneration` para servicio batcheado, y transformers estandar. No se documenta soporte de llama.cpp, Ollama, vLLM ni TGI.
- Concurrencia: el runtime de referencia sirve una peticion cada vez; para throughput real conviene SGLang. El throughput en tokens/s o imagenes/s no esta publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy CAPTCHA (mixto / dificil) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PNPM244/clairic-flash-captcha | 9,65B | no disponible | 92,9% / 82,9% | Apache-2.0 | Hugging Face, 38 descargas |
| Cloudflare/clairic-flash | ~9B (familia Qwen3.5-9B) | no disponible | 88,6% / 67,2% | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B | 9B | no disponible | no disponible | no disponible | Hugging Face |

En la informacion proporcionada no constan otros modelos especializados en CAPTCHA de texto comparables con cifras publicadas.

## Limitaciones y advertencias

- Solo CAPTCHA de texto: no reconoce slider, seleccion de imagenes ni CAPTCHA de audio.
- Principal fuente de error: caracteres visualmente similares en una fuente concreta (`0/O`, `1/l/I`, `S/5`, `W/N`). Debe usarse el campo `confidence` para reintentar o aplicar un umbral de fallback.
- En estilos nunca vistos puede ocasionalmente anadir o repetir un caracter.
- Advertencia operativa: si la imagen PNG tiene fondo transparente con color oculto negro y no se aplana sobre blanco, el modelo recibe una imagen negra y fallara.
- La instruccion del campo `fields` debe ser exactamente la usada en el ajuste; una redaccion distinta puede degradar el resultado.
- No se ha documentado la longitud de contexto ni el comportamiento en peticiones con muchas imagenes.
- Licencia Apache-2.0 (igual que el modelo base), permisiva para uso comercial; aun asi, el autor exige un uso etico: solo en sistemas para los que se tenga autorizacion de acceso.
- Riesgo de alucinacion: por su naturaleza OCR, el modelo puede devolver una cadena plausible pero incorrecta; no debe usarse como unica verificacion en flujos criticos sin umbral de confianza.
- Modelo muy reciente (creado el 16 de diciembre de 2026, actualizado el 29 de diciembre de 2026) y con poca adopcion publica (38 descargas, 0 likes); requiere validacion propia antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/PNPM244/clairic-flash-captcha
- Repositorio de entrenamiento: https://github.com/Hert4/clairic-captcha-train
- Modelo base: https://huggingface.co/Cloudflare/clairic-flash
- Modelo original subyacente: https://huggingface.co/Qwen/Qwen3.5-9B
- Otro repositorio citado en el ejemplo de uso (autor distinto al del Hub): https://huggingface.co/beyoru/clairic-flash-captcha
