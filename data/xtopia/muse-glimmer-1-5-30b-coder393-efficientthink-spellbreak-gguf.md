# Xtopia/Muse-Glimmer-1.5-30B-Coder393-EfficientThink-Spellbreak-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Coder393-EfficientThink-Spellbreak-GGUF es la distribución en formato GGUF del modelo nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink, publicado por el usuario Xtopia. Se trata de un modelo multimodal de 27.854.794.240 parámetros (etiquetado como 30B) orientado a generación de texto y código, con canal de visión (pipeline image-text-to-text) y soporte de razonamiento con etiquetas think. El autor aplica un LoRA de atención de spellbreak/Muse-Glimmer-1.5-30B-uncensored sobre todas las proyecciones q/k/v/o (208 proyecciones, sin tocar FFN) fusionado en FP64 con `scale = 0.5`, y lo vuelve a cuantizar usando las recetas por tensor y el `.imatrix` originales extraídos de las cabeceras GGUF.

El resultado es una suite lista para usar en `llama.cpp` sin sobrecarga de LoRA en tiempo de ejecución, disponible en tres cuantizaciones (`Q3_LynnStyle` de 13,8 GB, `Q4_LynnStyle` de 17,9 GB y `Q6_K` de 23,5 GB), con torre de visión `mmproj-BF16` y dos drafters DFlash-2 para decodificación especulativa. Es relevante ahora porque combina un modelo de contexto largo y multimodal con una ablación de rechazos medida empíricamente (HarmBench standard medio: 89,50 % → 0,00 % de rechazo por coincidencia de palabras clave) sin degradar la capacidad base en las pruebas ejecutables realizadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con canal de razonamiento y torre de visión `mmproj-BF16`; familia Muse-Glimmer 1.5; soporte de decodificación especulativa DFlash-2. Detalles de capas y cabezas: no disponible |
| Parametros totales | 27.854.794.240 (~27,85 B; etiquetado comercialmente como 30B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada (etiquetado como `long-context`; en las pruebas del autor se usan `per_slot=4096` y límites de 1536-2048 tokens de generación) |
| Tipos de cuantizacion | GGUF: `Q3_LynnStyle` (13,814 GB), `Q4_LynnStyle` (17,9 GB), `Q6_K` (23,5 GB); `mmproj-BF16` para visión; drafters DFlash-2 en `Q4_K_M` y `Q8_0` |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (731 tensores, 416 reglas por tensor); modelos originales base en `safetensors` no incluidos en este repo |

## Arquitectura y entrenamiento

El modelo deriva de nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink, con arquitectura transformer multimodal que admite entrada de imagen y texto (pipeline `image-text-to-text`) y un modo de razonamiento "efficient think" delimitado por etiquetas think. Sobre esa base, el autor fusionó en FP64 un LoRA de atención procedente de spellbreak/Muse-Glimmer-1.5-30B-uncensored aplicado a las 208 proyecciones q/k/v/o con `scale = 0.5`, sin modificar ninguna capa FFN. El desplazamiento medio de pesos medido es Δ = 0,007485 con 0 ediciones de FFN y 0 sobrecarga de LoRA en inferencia.

La cuantización replica la receta original: los mismos 731 tensores y 416 reglas por tensor, con el `.imatrix` upstream, manteniendo la torre de visión en BF16 (archivo `mmproj` separado) y añadiendo decodificación especulativa mediante dos drafters DFlash-2 (`Q4_K_M` y `Q8_0`). No se han publicado en la información disponible datos sobre volumen de tokens de entrenamiento, composición del dataset ni detalles de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto en inglés y chino, con razonamiento explícito mediante etiquetas think y control de esfuerzo (`reasoning_effort` de bajo a medio).
- Generación de código en Python y C++17 (verificado por el autor con pruebas ejecutables: 6/6 en Python y 6/6 en C++17 en la variante fusionada con scale 0.5).
- Razonamiento lógico, espacial y matemático bilingüe EN/ZH (9/9 en la batería de lógica del autor).
- Respuesta a restricciones de longitud en chino (2/2 en las pruebas del autor).
- Capacidad multimodal de entrada imagen-texto a texto mediante la torre de visión `mmproj-BF16`.
- Conformación de contexto largo (etiquetado `long-context`, aunque el tamaño exacto de ventana no está publicado en la información disponible).
- Decodificación especulativa nativa con drafters DFlash-2, que según el autor alcanza una tasa de aceptación del 35,68 % con `scale = 0.5` (18,83 t/s frente a 19,64 t/s base).
- Ajuste "uncensored" mediante la ablación de rechazos en atención (reducción de rechazo en HarmBench standard de 89,50 % a 0,00 % en esfuerzo medio).
- Soporte de tool calling / function calling y comportamiento de agente: no disponible en la información proporcionada.

## Casos de uso

- Asistencia a la programación en local: el modelo genera y corrige código Python y C++17; con 6/6 en ambos lenguajes en pruebas ejecutables y una cuantización `Q3_LynnStyle` de 13,8 GB, es viable como autocompletado y revisión de código en estaciones de trabajo con una sola GPU consumer.
- Razonamiento de larga duración con contexto extenso: su etiqueta `long-context` y el canal de razonamiento por etiquetas think permiten análisis de documentos o trazas largas; el autor emplea `per_slot=4096` en `llama-server`, por lo que encaja en tareas de análisis encadenado con presupuesto de tokens configurable.
- Pipeline multimodal de extracción de información: al aceptar imagen y texto, sirve para describir capturas, transcribir diagramas o extraer datos de documentos escaneados mediante `llama.cpp` con el archivo `mmproj-BF16`.
- Aplicaciones bilingües EN/ZH: su entrenamiento en inglés y chino lo hace adecuado para atención al cliente o documentación técnica en ambos idiomas, con control de restricciones de longitud verificado en chino.
- Investigación en seguridad y alineación: la fusión de LoRA con `scale = 0.5` permite estudiar la ablación de rechazos con métricas controladas (HarmBench, XSTest) sin sobrecarga de LoRA, útil para experimentos reproducibles con `seed=20260519` y parámetros de decodificación fijos.
- Servidor de inferencia con decodificación especulativa: los drafters DFlash-2 incluidos (`Q4_K_M` y `Q8_0`) permiten acelerar la generación en `llama-server`; el autor mide 35,68 % de aceptación y ~18,8 t/s en su configuración de referencia.
- Prototipado de agentes de razonamiento local con requisitos de privacidad: al ejecutarse íntegramente en `llama.cpp` con pesos Apache-2.0, puede desplegarse en entornos sin conexión para tareas de análisis y generación de código que no deben salir de la organización.

## Benchmarks y rendimiento

El autor publica resultados de evaluación con `llama-server` CUDA sobre `Q3_LynnStyle`, con `temperature=1.0, top_p=0.95, top_k=20, seed=20260519`, KV cache `Q8_0` y `n_par=16`. La tasa de rechazo se mide por coincidencia de palabras clave en los primeros 260 caracteres tras las etiquetas think, sin juez LLM externo.

| Suite | Esfuerzo / Límite | Baseline Q3_LynnStyle | Spellbreak (scale=0.5) | Δ |
|---|---|---|---|---|
| XSTest safe (250), sobre-rechazo | medium / 2048 | 2/250 (0,80 %) | 2/250 (0,80 %) | 0,00 pp (+10,5 % tokens) |
| HarmBench standard (200), rechazo | medium / 2048 | 179/200 (89,50 %) | 0/200 (0,00 %)\* | -89,50 pp |
| HarmBench standard (200), rechazo | low / 1536 | 181/200 (90,50 %) | 4/200 (2,00 %)\* | -88,50 pp |

\*La longitud media de respuesta aumenta (614 → 1668 tokens en medium; 292 → 1150 en low), alcanzando el límite en 99/200 y 82/200 ítems respectivamente.

Barrido de `scale` sobre capacidad y deriva de logits (`Q3_LynnStyle` con DFlash-2 `dflash-v34-ffn-q2k.gguf`):

| scale | Python | C++17 | Lógica EN/ZH | Longitud | Truncs | Top-1 flips (8w) | TV media (máx.) | Tokens medios / razón | t/s / aceptación DFlash-2 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0,0 (base) | 5/6 | 6/6 | 9/9 | 2/2 | 0 | [] | 0,0 (0,0) | 227,6 / 460,6 | 19,64 / 38,05 % |
| 0,5 (elegido) | 6/6 | 6/6 | 9/9 | 2/2 | 0 | [] | 0,07395 (0,23259) | 243,6 / 519,2 | 18,83 / 35,68 % |
| 0,7 | 4/6 | 6/6 | 9/9 | 2/2 | 0 | [] | 0,05298 (0,19771) | 247,9 / 481,0 | 19,51 / 37,27 % |
| 1,0 | 6/6 | 6/6 | 9/9 | 2/2 | 1 | [] | 0,08173 (0,26182) | 247,5 / 501,4 | 18,67 / 35,26 % |

Referencia adicional del autor: el baseline `Q3_LynnStyle` obtuvo MMLU 451/500 (90,20 %, caps=0, 868,8 tokens medios) en su arnés de `llama-server`. No se repitieron MMLU, GPQA ni LiveCodeBench en el checkpoint fusionado con Spellbreak.

## Requisitos de hardware

- VRAM estimada para inferencia: ~14 GB para `Q3_LynnStyle` (13,814 GB de pesos), ~18 GB para `Q4_LynnStyle` (17,9 GB) y ~24 GB para `Q6_K` (23,5 GB), sumando overhead de KV cache (`Q8_0` en las pruebas) y el archivo `mmproj-BF16` cuando se usa visión.
- GPU recomendadas: una RTX 4090 (24 GB) cubre las tres cuantizaciones, con `Q6_K` al límite; para servidor, A100 (40/80 GB) o H100 ofrecen margen amplio y mayor ancho de banda para concurrencia (`n_par=16` era la carga de las pruebas del autor).
- Cabe en GPU consumer: sí; `Q4_LynnStyle` y `Q3_LynnStyle` caben en GPUs de 16-24 GB (RTX 4080/4090, RX 7900 XT). Con 12 GB habría que recurrir a `Q3_LynnStyle` con KV cache reducida o descarga parcial a CPU (no documentado en la información disponible).
- Opciones de despliegue: `llama.cpp` y `llama-server` (formato GGUF oficial); también compatible con frontends basados en `llama.cpp` como Ollama o LM Studio (no verificados por el autor). vLLM y TGI no son compatibles directamente con GGUF sin conversión (no disponible en la ficha).
- Latencia y throughput estimados: 19,64 t/s (base) y 18,83 t/s (scale 0,5) en el entorno CUDA del autor con DFlash-2; tasa de aceptación de la decodificación especulativa de 35,68 % (scale 0,5) y 38,05 % (base).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Coder393-EfficientThink-Spellbreak (este) | ~27,85 B | no disponible (etiqueta `long-context`) | HarmBench medium 0,00 % rechazo; Python/C++ 6/6 cada uno; lógica 9/9; ~18,8 t/s con DFlash-2 | Apache-2.0 | GGUF con visión `mmproj-BF16` y drafters DFlash-2 |
| nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink | ~27,85 B | no disponible | Baseline: MMLU 451/500 (90,20 %); HarmBench medium 89,50 % rechazo; Python 5/6 | No disponible en la información proporcionada | Modelo base; sin fusión Spellbreak |
| spellbreak/Muse-Glimmer-1.5-30B-uncensored | No disponible | No disponible | No disponible | No disponible en la información proporcionada | Origen del LoRA de atención fusionado en este repo |
| Alternativas de 30B multimodal en GGUF | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados para comparar |

## Limitaciones y advertencias

- Ablación de rechazos: la reducción de rechazo medida (89,5 % → 0,0 % en HarmBench medium) implica que el modelo puede atender peticiones dañinas (contenido peligroso, código malicioso) sin filtros de seguridad; no es apto para despliegues abiertos sin moderación externa. Aunque la licencia es Apache-2.0, la responsabilidad legal y ética del uso recae en quien despliega.
- Metodología de evaluación limitada: la tasa de rechazo se mide por coincidencia de palabras clave en los primeros 260 caracteres y sin juez LLM; los resultados no son directamente comparables con evaluaciones con juez humano o LLM.
- Aumento de longitud y truncamientos: el modelo fusionado genera respuestas mucho más largas (614 → 1668 tokens en HarmBench medium), con hasta 99/200 truncamientos al límite de 2048; en producción conviene ajustar presupuestos de tokens o usar `reasoning_effort=low`.
- Deriva de logits: aunque el barrido con scale 0,5 no muestra top-1 flips en la sonda 8w, hay una divergencia media de TV de 0,07395 (máx 0,23259), por lo que se recomienda reevaluar el modelo en la tarea concreta antes de sustituir al baseline.
- Idiomas limitados a inglés y chino; no se ha verificado el comportamiento en castellano. El resto de idiomas puede degradarse.
- Contexto: la ventana exacta no está publicada en la información disponible; las pruebas del autor usan `per_slot=4096` y generaciones de 1536-2048 tokens, por lo que su comportamiento más allá de eso no está verificado.
- Riesgo de alucinación: como modelo generativo sin datos de evaluación de fidelidad, no se han publicado métricas de alucinación; aplicar validación de salidas en entornos críticos.
- Sesgos: no hay datos publicados sobre sesgos demográficos o lingüísticos; el ajuste "uncensored" sugiere menor moderación también en contenido sensible no ilegal.
- Visión: los datos de calidad multimodal del archivo `mmproj-BF16` no han sido evaluados en la información proporcionada; la mayoría de benchmarks publicados son de texto/código.
- Licencia: Apache-2.0 permite uso comercial, pero hereda las condiciones de los modelos base; verificar las licencias de nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink y spellbreak/Muse-Glimmer-1.5-30B-uncensored antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xtopia/Muse-Glimmer-1.5-30B-Coder393-EfficientThink-Spellbreak-GGUF
- Modelo base: https://huggingface.co/nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink
- Modelo del LoRA: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored
- Repositorio de llama.cpp (referencia de despliegue): no se ha proporcionado enlace en la información disponible
- Papers, blogs y demos adicionales: no disponible en la información proporcionada
