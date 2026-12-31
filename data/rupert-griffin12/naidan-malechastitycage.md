# Rupert-Griffin12/Naidan-Malechastitycage

## Resumen
Naidan-Malechastitycage es un LoRA de concepto para generación de imágenes por difusión, etiquetado como `diffusion-single-file` y entrenado sobre el modelo base Krea 2. Lo publica el autor Rupert-Griffin12 (portafolio "Naidan") y aprende a representar hombres adultos ficticios con un dispositivo de castidad metálico o de plástico colocado, diferenciando forma, material y color del accesorio ("real body wearing the cage, not an empty product shot").

No es un modelo de lenguaje ni un transformer de texto: es un adaptador de bajo rango de ~228,6 MB (pesos en `safetensors`) pensado para cargarse junto al checkpoint Krea 2 en ComfyUI. Su relevancia es acotada y de nicho: contenido etiquetado `not-for-all-audiences`, con 14 descargas y 1 like en el momento de la consulta, y publicado el 29 de diciembre de 2026.

El entrenamiento se documenta a nivel de dataset: 139 pares imagen-texto, 10 epochs. La licencia es MITNC-1.0, una variante de MIT que excluye explícitamente en su sección 2 a Anthropic y a las partes relacionadas que define; el contenido de terceros y las licencias aguas arriba (Krea 2) siguen aplicando.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) para modelo de difusion Krea 2; libreria `diffusion-single-file` |
| Parametros totales | no disponible (el repo pesa 0,2 GB; el fichero de pesos, 228,6 MB) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto de tokens; depende del codificador de texto de Krea 2) |
| Tipos de cuantizacion | no disponible (pesos safetensors de precision no especificada; el autor recomienda ejecutarlo en checkpoints FP8 como `darkbeast3_krea2_fp8`) |
| Idiomas soportados | chino (zh) e ingles (en) en los prompts |
| Licencia | MITNC-1.0 (variante de MIT; seccion 2 excluye a Anthropic y partes relacionadas definidas) |
| Formato de pesos | safetensors (`CagedDickV1--v3243903.safetensors`), un unico fichero con checksums en `SHA256SUMS.txt` |

## Arquitectura y entrenamiento
Es un LoRA de concepto de bajo rango, no un modelo base. El autor indica que se ha entrenado sobre Krea 2 durante 10 epochs con 139 pares imagen-caption, y que aprende la representacion de un cuerpo adulto ficticio que lleva el dispositivo de castidad colocado (en sus palabras, "no una foto de producto de jaula vacia"). No se documentan detalles del rango, alpha, resolucion de entrenamiento, esquema de captions completo, ni uso de RLHF/DPO (no aplica en este tipo de adaptador).

El autor publica una configuracion de ejemplo verificada: checkpoint `darkbeast3_krea2_fp8`, LoRA a intensidad 0,92, 22 pasos, CFG 1,25, sampler Euler con schedule simple (esa muestra llevaba ademas otros LoRA cargados). Recomienda intensidades de peso entre 0,70 y 0,90, colocar en el "short head" solo los disparadores y despues una unica frase `Caption:` con material, color y forma; ademas advierte de desactivar otros LoRA de penis para que la representacion no compita. El disparador es `malechastitycage`, reforzado con `chastity cage`. Formas documentadas: short, long, birdcage, flat, inverted, mesh, cobra, honeycomb, dome y ring. Colores/materiales: metal plateado y plastico negro, blanco, rosa, transparente o azul.

## Capacidades
- Generacion de imagenes text-to-image dentro de un pipeline de difusion Krea 2, siempre cargando el LoRA junto al checkpoint base.
- Control de forma del accesorio (short, long, birdcage, flat, inverted, mesh, cobra, honeycomb, dome, ring).
- Control de material y color del accesorio (metal plateado; plastico negro, blanco, rosa, transparente o azul).
- Composicion persona-c-objeto: el LoRA modela el cuerpo llevando el dispositivo, no solo el objeto aislado.
- Prompts en chino e ingles.
- Compatible con ComfyUI (`comfyui` figura en los tags) y con el formato `diffusion-single-file`.
- No dispone de tool calling, function calling, agentes, multimodalidad, razonamiento simbolico, matemáticas, codigo ni modos "thinking": no es un modelo de lenguaje.

## Casos de uso
- Render de personajes validados por edad en ilustracion comercial: usar `malechastitycage, chastity cage` con peso 0,70-0,90 en ComfyUI, con `legal adult, aged up` en el prompt y una frase `Caption:` describiendo forma y material, para encargos de ilustracion erotica con adultos ficticios.
- Direccion de arte para proyectos editoriales 18+: variar unicamente el token de forma (birdcage, cobra, mesh...) y el de color/material en el short head para generar hojas de variacion del accesorio sobre el mismo personaje.
- Produccion de series ilustradas consistentes: combinar el LoRA con un LoRA de identidad fijo y mantener versiones de checkpoint y semilla, ya que el autor documenta 10 epochs y 139 pares, lo que hace que la variacion de prompt tenga mucho peso.
- Prototipado de escenas en un flujo de trabajo mixto: integrar el LoRA en un pipeline ComfyUI donde otros LoRA de accesorios o de identidad se activen o desactiven segun la escena (el autor indica explicitamente desactivar otros LoRA de penis cuando se use este).
- Ilustracion de escenas de ficcion con accesorios de materiales concretos: el autor distingue metal plateado frente a plastico (negro, blanco, rosa, transparente, azul), util para briefs que exigen coherencia de material con la iluminacion.
- Referencia interna para escritores y comisarios que necesitan ver visualmente variantes de accesorio sobre un personaje antes de aprobar un encargo, con la ventaja de que el repositorio ofrece样样图 y ajustes reales registrados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Las unicas metricas aportadas por el autor son de entrenamiento (10 epochs, 139 pares imagen-caption) y una configuracion de inferencia de ejemplo (22 pasos, CFG 1,25, Euler/simple, peso 0,92).

## Requisitos de hardware
- Memoria: el fichero de pesos ocupa 228,6 MB; la VRAM real depende casi por completo del checkpoint base Krea 2, no del LoRA.
- GPU recomendadas: al ser Krea 2 el modelo de difusion subyacente, el requisito sera el de Krea 2; el autor ejecuta su muestra con `darkbeast3_krea2_fp8`, un checkpoint en FP8 pensado para reducir huella de memoria.
- GPU de consumo: no disponible (no se especifica la VRAM minima; el uso de un checkpoint FP8 sugiere que el autor contempla GPUs de gama alta de consumo, pero no se da una cifra).
- Opciones de despliegue: ComfyUI (etiqueta explicita `comfyui`) y cargadores en formato `diffusion-single-file`; otros entornos no estan documentados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Naidan-Malechastitycage | LoRA sobre Krea 2 | 228,6 MB (repo 0,2 GB) | no disponible | zh, en | MITNC-1.0 | Hugging Face + Civitai (14 descargas, 1 like) |
| Naidan-MalePierce | LoRA (obra relacionada del mismo autor) | no disponible | no disponible | no disponible | no disponible | Hugging Face (repo relacionado) |
| Naidan-MaleBulge | LoRA (obra relacionada del mismo autor) | no disponible | no disponible | no disponible | no disponible | Hugging Face (repo relacionado) |
| Krea 2 | Modelo base de difusion | no disponible | no disponible | no disponible | no disponible | Disponible como checkpoint base (autor usa `darkbeast3_krea2_fp8`) |

La comparativa con alternativas de terceros no esta disponible en la informacion proporcionada; no se han publicado metricas que permitan ordenar estos modelos por rendimiento.

## Limitaciones y advertencias
- Contenido explicito: etiquetado `not-for-all-audiences`; el autor restringe el uso a adultos ficticios 18+ y prohibe explicitamente menores.
- No es un modelo general: solo funciona como LoRA cargado sobre Krea 2 con un checkpoint compatible; no se documenta el comportamiento con otros modelos base.
- Sesgo de datos: el dataset tiene 139 pares y 10 epochs, lo que implica una cobertura estrecha de poses, etnias, iluminacion y tipos de cuerpo; el autor anade `legal adult, aged up` en los prompts, lo que sugiere que la propia distribucion puede inclinar resultados hacia apariencias juveniles, un riesgo a controlar.
- Riesgo de contaminacion por conceptos cercanos: el autor advierte de desactivar otros LoRA de penis durante el uso; en caso contrario el concepto puede interferir.
- Restricciones de licencia: MITNC-1.0 excluye en su seccion 2 a Anthropic y a las partes relacionadas que define; los derechos de terceros y las licencias aguas arriba (incluido Krea 2) siguen vigentes, por lo que el uso comercial del resultado puede exigir revisar tambien la licencia del checkpoint base.
- Popularidad muy baja (14 descargas, 1 like): no hay validacion externa ni tests de calidad reproducibles.
- Alucinaciones tipicas de los modelos de difusion (anatomia incorrecta, cables enganchados, simetria rota) aplican igualmente; no hay evaluacion publicada.
- Dependencia de la ortografia exacta de los disparadores (`malechastitycage`, `chastity cage`) y de la sintaxis `Caption:` del autor; pequeñas diferencias pueden degradar el resultado.
- Licencia y contenido tienen matices legales distintos segun jurisdiccion para material sexual explicito; no se documenta nada al respecto.

## Enlaces
- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Malechastitycage
- Fichero de pesos: https://huggingface.co/Rupert-Griffin12/Naidan-Malechastitycage/resolve/main/CagedDickV1--v3243903.safetensors?download=true
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Malechastitycage/blob/main/LICENSE
- Checksums SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Malechastitycage/blob/main/SHA256SUMS.txt
- Pagina original en Civitai: https://civitai.com/models/2871082
- Version en Civitai: https://civitai.com/models/2871082?modelVersionId=3243903
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Serie adulta: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/mature
- Categoria de ropa y accesorios: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/mature/mature-adultwear
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadisticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=2871082
- Obra relacionada MalePierce: https://huggingface.co/Rupert-Griffin12/Naidan-MalePierce
- Obra relacionada MaleBulge: https://huggingface.co/Rupert-Griffin12/Naidan-MaleBulge
- Coleccion HF del autor: https://huggingface.co/collections/Rupert-Griffin12/naidan-12-mature-6b339e2043183f8dc7ae89bb
