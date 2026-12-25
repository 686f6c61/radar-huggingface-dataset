# PotatoForge/qwen3.5-9b-w3a8-textonly

## Resumen

PotatoForge/qwen3.5-9b-w3a8-textonly es una cuantizacion GPTQ en formato W3A8 (pesos de 3 bits, activaciones de 8 bits) de un codificador de texto de 9.000 millones de parametros derivado de Qwen3.5-9B y preparado para alimentar MOSS-Image, el modelo de generacion de imagen de Comfy-Org. Lo publica el usuario PotatoForge el 22 de diciembre de 2026 bajo licencia Apache-2.0 y ocupa 7,7 GB en el repositorio (3,78 GiB / 4,06 GB para el archivo principal de pesos en safetensors).

El problema que resuelve es de huella de memoria: el codificador INT8 de referencia ocupa 9,08 GiB y la variante W4A8 del mismo autor 4,59 GiB, mientras que esta version baja a 3,78 GiB eliminando la torre de vision, la cabeza LM (`lm_head`) y la cabeza MTP. Es un modelo estrictamente de codificacion de texto: no acepta imagenes ni genera texto, y se carga en ComfyUI con `CLIPLoader` de tipo `moss_image` en versiones que soporten `w3a8_int8` (probado en 0.49.0).

Su relevancia es acotada pero concreta: permite usar un codificador de texto de 9B en tarjetas de 6 GB (probado en una GTX 1660 Super) dentro de flujos de MOSS-Image, a costa de una fidelidad menor frente al INT8 (error L2 relativo 0,203 y coseno medio de token 0,979 en 64 prompts de validacion). Existe ademas una variante `latin` de 3,40 GiB que recorta el vocabulario de 248.320 a 145.496 filas eliminando scripts no latinos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B), usado unicamente como codificador de texto; sin torre de vision, sin `lm_head` y sin cabeza MTP |
| Parametros totales | No disponible en la informacion proporcionada (nombre comercial: 9B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GPTQ W3A8 con ConvRot en 200 capas lineales (pesos de 3 bits, activaciones de 8 bits); token embedding en INT8 sin cambiar respecto al origen |
| Idiomas soportados | No disponibles en la model card; la variante `latin` conserva solo scripts latinos y degrada chino, japones, coreano y otros |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`qwen3.5_9b_w3a8_gptq_textonly.safetensors`, 3,78 GiB / 4,06 GB; variante `_latin` de 3,40 GiB / 3,65 GB) |

## Arquitectura y entrenamiento

El modelo parte del codificador de texto de Comfy-Org/MOSS-Image, que a su vez emplea Qwen3.5-9B del equipo Qwen. El autor no aporta entrenamiento nuevo: realiza una cuantizacion GPTQ post-entrenamiento de 200 capas lineales con esquema W3A8 y rotacion ConvRot, dejando el token embedding en INT8 tal como estaba en el fichero origen. La calibracion se hizo con 512 prompts, mitad regulares y mitad para adultos. Se eliminaron del checkpoint la torre de vision, la cabeza LM y la cabeza MTP, de modo que los avisos de pesos faltantes (`visual...` y `model.lm_head`) que imprime ComfyUI al cargar son esperados.

La innovacion principal es de eficiencia de memoria, no de arquitectura: la version `latin` reduce el vocabulario del token embedding de 248.320 a 145.496 filas borrando los tokens de scripts no latinos, con el resto de pesos sin tocar. El tokenizador correspondiente va embebido en el propio safetensors, por lo que no requiere nodos personalizados. Los datos de arquitectura interna de MOSS-Image (numero de capas, dimension oculta, contexto, datos de entrenamiento, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Codificacion de prompts de texto para MOSS-Image y concatenacion de sus caracteristicas textuales al generador de imagen.
- Soporte multilingue parcial en la version completa (incluye prompts en chino, japones y coreano, segun los ejemplos de la ficha); la variante `latin` rinde identica en latin y empeora en escrituras no latinas.
- Generacion de texto en imagenes (rotulos, pizarras, carteles en ingles y chino) via el codificador: 0 de 24 imagenes con errores en el texto solicitado en la prueba del autor.
- No incluye generacion de texto autoregresiva, ni tool calling, ni function calling, ni modo agente, ni vision de entrada, ni audio.
- Compatible con ComfyUI 0.49.0 (soporte `w3a8_int8`) mediante `CLIPLoader` con tipo `moss_image`, sin nodos externos.
- Reposicionamiento del archivo en `ComfyUI/models/text_encoders`.

## Casos de uso

- Flujos de MOSS-Image en GPU de 6 GB: permite cargar un codificador de texto de 9B junto al UNet y el VAE en una GTX 1660 Super, donde el INT8 de 9,08 GiB no cabe en solitario.
- Generacion de imagenes con texto legible en rotulos y carteles: el autor reporta 0 de 24 imagenes con fallos en el texto solicitado con prompts en ingles y chino a 4 pasos y 704x704.
- Integracion en pipelines de ComfyUI existentes: basta sustituir el fichero de text encoder y cargar con `CLIPLoader` tipo `moss_image`, sin cambios en el grafo de nodos.
- Despliegue de granja de inferencia con muchas instancias concurrentes: al ahorrar alrededor de 1,3 GiB frente a W4A8, permite servir mas instancias por tarjeta en entornos donde el cuello de botella es VRAM.
- Perfilado rapido de prompts en escrituras latinas con la variante `latin` (3,40 GiB): resultados identicos al fichero completo en 17 de 17 prompts de prueba, con menor consumo de VRAM.
- Prototipado de prompts en estaciones de trabajo sin GPU dedicada o con presupuesto de memoria ajustado, usando MOSS-Image con un codificador reducido a cambio de menor fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K, etc. no aparecen). La ficha del autor si incluye metricas de fidelidad y de calidad del texto en imagen frente al codificador INT8, que se recogen aqui:

| Metrica | W4A8 GPTQ | W3A8 GPTQ | Contexto |
|---|---:|---:|---|
| Error L2 relativo (menor mejor) | 0,131 | 0,203 | 64 prompts de validacion frente a INT8 |
| Coseno medio de token | 0,991 | 0,979 | Mismos 64 prompts |
| Imagenes con errores en el texto pedido | 0 de 24 | 0 de 24 | 6 prompts en ingles/chino, 4 semillas, 4 pasos, 704x704 |

| Metrica | W3A8 GPTQ (esta version) | W3A8 sin GPTQ | W4A8 GPTQ |
|---|---:|---:|---:|
| Imagenes con fallos en texto solicitado | 0 de 24 | 1 de 24 | 0 de 24 |

Latencia medida por el autor: unas 2,4 segundos por prompt (20 prompts largos, tras la carga) en una GTX 1660 Super de 6 GB, identico con W4A8 y con W3A8; el consumo de VRAM de ComfyUI fue practicamente el mismo con ambos ficheros en esa tarjeta.

## Requisitos de hardware

- VRAM estimada para solo el codificador: 3,78 GiB (4,06 GB) de pesos en el fichero W3A8; 3,40 GiB (3,65 GB) la variante `latin`. Hay que sumar a eso el resto del pipeline de MOSS-Image (UNet, VAE, LoRA) para saber el total.
- GPU probada por el autor: GTX 1660 Super de 6 GB, donde ComfyUI uso casi toda la VRAM con W4A8 y con W3A8, por lo que el ahorro real en tarjetas de ese tamano no se tradujo en una bajada apreciable del pico observado.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el fichero cabe en tarjetas de 8 GB o mas (RTX 3060 Ti, 4060 Ti, 4070, etc.) segun lo que ocupe el resto del pipeline; el autor no ha publicado pruebas en A100, H100, 4090 ni otras.
- Opciones de despliegue: ComfyUI con soporte de `w3a8_int8` (probado en 0.49.0), a traves de `CLIPLoader` tipo `moss_image`. No se ha documentado uso con vLLM, llama.cpp, Ollama ni TGI, y el formato GPTQ W3A8 con ConvRot no es compatible por defecto con ellos.
- Latencia: aproximadamente 2,4 s por prompt largo en GTX 1660 Super tras la carga (20 prompts medidos). No hay datos de throughput ni de tiempo de carga.
- Capacidad de ejecucion en consumer GPU: si, en una GTX 1660 Super de 6 GB, pero solo con el codificador; el pipeline completo debe caber junto a el.

## Comparativa con modelos similares

| Modelo | Parametros (codificador) | Contexto | Tamano en disco | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| `qwen3.5-9b-w3a8-textonly` (este) | Qwen3.5-9B (sin vision, `lm_head`, MTP) | No disponible | 3,78 GiB / 4,06 GB | Apache-2.0 | safetensors, GPTQ W3A8 + ConvRot | Menor tamano, 200 capas en W3A8 |
| `qwen3.5-9b-w4a8-textonly` (mismo autor) | Identicos | No disponible | 4,59 GiB / 4,93 GB | Apache-2.0 | safetensors, GPTQ W4A8 | Mas fiel al INT8 (L2 0,131 vs 0,203) |
| `qwen3.5_9b_int8_convrot.safetensors` (Comfy-Org) | Identicos | No disponible | 9,08 GiB / 9,75 GB | Apache-2.0 | safetensors, INT8 | Referencia de calidad |
| `qwen3.5_9b_w3a8_gptq_textonly_latin` | Identicos, vocabulario reducido a 145.496 filas | No disponible | 3,40 GiB / 3,65 GB | Apache-2.0 | safetensors, GPTQ W3A8 | Solo scripts latinos; pierde CJK |

No se han documentado comparaciones con otros codificadores de texto para MOSS-Image distintos de la familia MOSS-Image; no disponible.

## Limitaciones y advertencias

- Solo codificacion de texto: no acepta imagenes ni genera texto; no es un modelo de chat ni de razonamiento.
- Fidelidad inferior al INT8: error L2 relativo 0,203 frente a 0,131 de W4A8; detalles que el prompt deja abiertos (fondo, ropa, postura) pueden diferir mas respecto al INT8 con la misma semilla. El autor recomienda W4A8 si hay memoria suficiente.
- La calidad de la imagen depende fuertemente de la semilla: el autor indica que cambiar la semilla puede alterar mas la imagen que cambiar el codificador, y que un error en una semilla puede no aparecer en otra; ante una imagen que no cumple, probar semilla nueva antes de culpabilizar al codificador.
- Las pruebas son limitadas: comparacion solo frente al INT8 (no frente a los pesos BF16 originales), evaluacion visual manual de un numero reducido de prompts, un unico checkpoint de MOSS-Image y dos LoRA de pocos pasos; no se ha medido el tiempo de carga y memoria/velocidad solo en una GPU.
- Variante `latin`: los prompts en chino, japones, coreano y otras escrituras no latinas se trocean en piezas mas pequenas y empeoran; en una prueba un cartel "拉麺" salio con dos caracteres erroneos. Solo funciona bien para scripts latinos (17 de 17 prompts de prueba identicos al fichero completo).
- Textos de cuerpo pequeno (por ejemplo, letras diminutas de periodico) salieron ilegibles con todas las variantes evaluas, incluido este modelo; no se contabilizaron en las cifras.
- Requiere una version de ComfyUI con soporte de `w3a8_int8` (probado en 0.49.0); versiones anteriores no cargaran el fichero correctamente.
- Licencia Apache-2.0, sin restricciones conocidas de uso comercial; no obstante, es obligatorio conservar los avisos de copyright y licencia aplicables.
- Sesgos intrinsecos del modelo base (Qwen3.5-9B) y alucinacion propia del generador de imagen: no evaluados en la informacion proporcionada.
- No se han documentado idiomas soportados oficiales ni longitud de contexto; cualquier integracion que dependa de esos datos requiere verificacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/PotatoForge/qwen3.5-9b-w3a8-textonly
- Variante W4A8 del mismo autor: https://huggingface.co/PotatoForge/qwen3.5-9b-w4a8-textonly
- Modelo base (Comfy-Org/MOSS-Image): https://huggingface.co/Comfy-Org/MOSS-Image
- Repositorio Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Codificador INT8 de referencia (Comfy-Org): https://huggingface.co/Comfy-Org/MOSS-Image
- Imagenes de ejemplo y comparativas: `qwen35-9b-w3a8-images/` dentro del repositorio de Hugging Face
