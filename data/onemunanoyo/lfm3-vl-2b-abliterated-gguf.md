# onemunanoyo/LFM3-VL-2B-Abliterated-GGUF

## Resumen

LFM3-VL-2B-Abliterated-GGUF es una derivada "abliterated" del modelo multimodal LiquidAI/LFM3-VL-2B, distribuida en formato GGUF por el usuario onemunanoyo. La modificacion consiste exclusivamente en una edicion de pesos (sin entrenamiento ni fine-tuning) sobre 40 matrices residuales de las capas 4 a 23, con un factor alpha de 1,3, orientada a reducir los rechazos del modelo. El resto de la red, incluido el tower de vision y el proyector multimodal, permanece intacto.

El modelo base tiene 1.728.801.600 parametros y una arquitectura propia de Liquid AI que combina atencion y capas convolucionales (el modelo expone modulos `self_attn`, `conv` y `feed_forward`). Su pipeline es image-text-to-text, por lo que acepta imagenes y texto como entrada. La relevancia practica de esta publicacion reside en que ofrece cuantizaciones GGUF listas para ejecutar en llama.cpp sobre hardware de consumo, con variantes desde BF16 hasta Q4_K_M.

El repositorio ocupa 8,2 GB e incluye cuatro cuantizaciones del modelo, el proyector de vision (`mmproj`) en BF16, checksums SHA-256 y manifiesto de artefactos. La licencia es la LFM Open License v1.0, con restricciones de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida de Liquid AI con modulos de atencion (`self_attn`), convolucion (`conv`) y feed-forward; tower de vision y proyector multimodal |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M (GGUF); proyector de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (`lfm1.0`); uso comercial limitado a entidades con ingresos anuales inferiores a 10 millones USD |
| Formato de pesos | GGUF (modelo) y GGUF `mmproj` (proyector de vision) |

Tabla de variantes publicadas:

| Variante | Archivo | Tamano | Notas |
|---|---|---:|---|
| BF16 | LFM3-2B-VL-Abliterated-BF16.gguf | 3,47 GB (3,23 GiB) | Pesos originales |
| Q8_0 | LFM3-2B-VL-Abliterated-Q8_0.gguf | 1,85 GB (1,72 GiB) | 8 bits |
| Q6_K | LFM3-2B-VL-Abliterated-Q6_K.gguf | 1,43 GB (1,33 GiB) | K-quant de 6 bits |
| Q4_K_M | LFM3-2B-VL-Abliterated-Q4_K_M.gguf | 1,10 GB (1,02 GiB) | K-quant de 4 bits, +8,7 % de perplejidad |
| mmproj | mmproj-LFM3-2B-VL-Abliterated-BF16.gguf | 0,38 GB (0,35 GiB) | Requerido para entrada de imagen |

Los tamanos estan expresados en GB decimales (1 GB = 10^9 bytes) y no representan requisitos de RAM o VRAM.

## Arquitectura y entrenamiento

El modelo base LFM3-VL-2B emplea una arquitectura hibrida de Liquid AI en la que alternan modulos de autoatencion (`self_attn.o_proj`, `q/k/v_proj`, `attn.gate_proj`), capas convolucionales (`conv.in_proj`, `conv.conv`, `conv.out_proj`) y bloques feed-forward (`w1`, `w3`, `w2`). Incorpora un tower de vision y un proyector multimodal que habilitan la entrada de imagenes junto con texto. El repositorio declara 424 tensores en total.

La modificacion aplicada es puramente de pesos: no hay entrenamiento, fine-tuning ni destilacion. Se editaron 40 matrices escritoras residuales en las capas 4 a 23: 10 de `self_attn.o_proj`, 10 de `conv.out_proj` y 20 de `feed_forward.w2`, con alpha = 1,3. Quedaron intactos `embed_tokens`, todas las normalizaciones, `q/k/v_proj`, `conv.in_proj`, `conv.conv`, `attn.gate_proj`, `w1/w3`, la `lm_head` (atada) y la totalidad del tower de vision y del proyector multimodal; 384 de los 424 tensores no se modificaron. El cambio relativo medio en los pesos es de 2,97e-04, con un maximo de 5,37e-04 y un maximo |ΔW| de 5,49e-01.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional a partir de entradas de texto o de imagen y texto (pipeline image-text-to-text).
- Procesamiento de imagenes mediante el tower de vision y el proyector multimodal incluidos en el repositorio.
- Modo de razonamiento (thinking) activado por defecto; puede desactivarse con `"chat_template_kwargs": {"enable_thinking": false}`.
- Compatibilidad con endpoints conversationales (`endpoints_compatible` en los metadatos del Hub).
- Ejecucion solo texto si se omite `--mmproj`; en ese caso las entradas de imagen se rechazan.
- Capacidades multilingues: no disponible.
- Soporte de tool calling, function calling y comportamiento de agente: no disponible en la informacion proporcionada.

## Casos de uso

- Descripcion y analisis de imagenes en local: el modelo acepta imagenes mediante el archivo `mmproj` en BF16 y puede generar descripciones o respuestas sobre el contenido visual sin salir del equipo.
- Asistentes conversacionales con razonamiento explicito: el modo thinking permite obtener trazas de razonamiento separadas en `reasoning_content` para auditar decisiones en entornos de desarrollo.
- Prototipado rapido en hardware de consumo: con la cuantizacion Q4_K_M (1,10 GB) y un proyector de 0,38 GB el modelo puede desplegarse en equipos modestos para pruebas de concepto.
- Evaluacion de modelos abliterated para investigacion de seguridad: sirve para estudiar el efecto de la edicion de pesos sobre la tasa de rechazo y la calidad de respuesta en tareas de vision-lenguaje.
- Integracion en pipelines de imagen-a-texto con llama.cpp: `llama-server` expone una API compatible con endpoints conversacionales, lo que simplifica la sustitucion por otro modelo GGUF en aplicaciones existentes.
- Generacion de respuestas largas con razonamiento: el autor recomienda `max_tokens >= 4096` porque el thinking es extenso (mediana de aproximadamente 3.400 tokens en el conjunto de evaluacion), adecuado para tareas que requieren varias fases de analisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a un archivo `EVALUATION.md` con tablas y condiciones de evaluacion, pero los valores concretos no aparecen en la informacion proporcionada. Se conocen las condiciones de muestreo usadas por el autor (temperatura 0,1, `top_k` 50, `top_p` 1,0, `repetition_penalty` 1,1) y el dato de que Q4_K_M incrementa la perplejidad en un 8,7 % respecto a la referencia.

## Requisitos de hardware

- VRAM estimada: debe sumarse el tamano del archivo GGUF y el del proyector de vision (0,38 GB). Aproximadamente 0,35 GiB (Q4_K_M) o 1,72 GiB (Q8_0) solo para los pesos, mas el proyector, mas el margen para contexto y buffers de inferencia.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con mas de 2 GB de VRAM disponibles usando Q4_K_M; las variantes Q6_K y Q8_0 requieren algo mas de margen.
- GPU recomendadas: no disponible por parte del autor. Para el tamano de 1,7 mil millones de parametros, tarjetas de consumo como RTX 3060 o superiores resultan suficientes; no se aportan datos verificados.
- Opciones de despliegue: `llama.cpp` (`llama-server`), version b12040 o superior. Las versiones anteriores fallan con `unknown model architecture: 'lfm3'`. Para entrada de imagen es necesario pasar `--mmproj` con el archivo del proyector.
- Latencia y throughput estimados: no disponible. El autor advierte que el modo thinking genera respuestas largas y recomienda `max_tokens >= 4096`.
- Nota de configuracion: `--reasoning-format none` mantiene el razonamiento dentro de `message.content`; por defecto se separa en `reasoning_content`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| onemunanoyo/LFM3-VL-2B-Abliterated-GGUF | 1.728.801.600 | no disponible | Imagen + texto | LFM Open License v1.0 (uso comercial restringido a ingresos < 10 M USD) | Hugging Face, GGUF |
| LiquidAI/LFM3-VL-2B | no disponible en esta informacion | no disponible | Imagen + texto | LFM Open License v1.0 | Hugging Face (modelo base) |
| Otras derivadas abliterated de modelos VL de ~2B | no disponible | no disponible | Imagen + texto | no disponible | no disponible |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion abliterated modifica 40 matrices de pesos sin reentrenamiento posterior; puede degradar la coherencia y la calidad de las respuestas, y no hay evaluacion comparativa publicada frente al modelo base en la informacion disponible.
- Riesgo de alucinacion no cuantificado; no se han publicado tasas de error.
- La licencia LFM Open License v1.0 limita el uso comercial a entidades con ingresos anuales inferiores a 10 millones de USD. Liquid AI no respalda ni da soporte a esta derivada.
- El modo thinking esta activado por defecto y genera razonamiento muy extenso (mediana de aproximadamente 3.400 tokens); con `max_tokens` de 2048 es frecuente que la respuesta se corte a mitad del razonamiento.
- Requiere `llama.cpp` b12040 o superior; versiones antiguas fallan con un error de arquitectura desconocida.
- Si se omite `--mmproj`, el modelo funciona solo con texto y rechaza las entradas de imagen.
- Idiomas soportados y longitud de contexto: no disponibles; deben verificarse antes de usarlo en produccion multilingue o con contextos largos.
- No hay datos sobre sesgos conocidos ni sobre el comportamiento del modelo tras la ablation en dominios sensibles.
- Los tamanos de archivo publicados no equivalen a requisitos de RAM o VRAM; el consumo real es mayor por el contexto y los buffers.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onemunanoyo/LFM3-VL-2B-Abliterated-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Variante BF16: https://huggingface.co/onemunanoyo/LFM3-VL-2B-Abliterated-GGUF/blob/main/LFM3-2B-VL-Abliterated-BF16.gguf
- Variante Q8_0: https://huggingface.co/onemunanoyo/LFM3-VL-2B-Abliterated-GGUF/blob/main/LFM3-2B-VL-Abliterated-Q8_0.gguf
- Variante Q6_K: https://huggingface.co/onemunanoyo/LFM3-VL-2B-Abliterated-GGUF/blob/main/LFM3-2B-VL-Abliterated-Q6_K.gguf
- Variante Q4_K_M: https://huggingface.co/onemunanoyo/LFM3-VL-2B-Abliterated-GGUF/blob/main/LFM3-2B-VL-Abliterated-Q4_K_M.gguf
- Proyector de vision: https://huggingface.co/onemunanoyo/LFM3-VL-2B-Abliterated-GGUF/blob/main/mmproj-LFM3-2B-VL-Abliterated-BF16.gguf
- Checksums SHA-256: https://huggingface.co/onemunanoyo/LFM3-VL-2B-Abliterated-GGUF/blob/main/SHA256SUMS
- Manifiesto de artefactos: https://huggingface.co/onemunanoyo/LFM3-VL-2B-Abliterated-GGUF/blob/main/MANIFEST.json
- Guia de uso: https://huggingface.co/onemunanoyo/LFM3-VL-2B-Abliterated-GGUF/blob/main/USAGE.md
- Evaluacion: https://huggingface.co/onemunanoyo/LFM3-VL-2B-Abliterated-GGUF/blob/main/EVALUATION.md
- Licencia: https://huggingface.co/onemunanoyo/LFM3-VL-2B-Abliterated-GGUF/blob/main/LICENSE
- Nota de modificaciones: https://huggingface.co/onemunanoyo/LFM3-VL-2B-Abliterated-GGUF/blob/main/NOTICE-MODIFICATIONS.md
- Apoyo al autor: https://ko-fi.com/onemunanoyo
