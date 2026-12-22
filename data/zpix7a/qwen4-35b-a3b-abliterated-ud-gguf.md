# ZPix7A/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

ZPix7A/Qwen4-35B-A3B-abliterated-UD-GGUF es un repositorio de cuantizaciones GGUF del modelo Qwen4-35B-A3B en su variante "abliterated" (sin censura), publicado por el usuario ZPix7A a partir del modelo base cuantizado unsloth/Qwen4-35B-A3B-GGUF. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, orientado a generación de texto, razonamiento, código y tareas de imagen-texto (pipeline image-text-to-text).

La relevancia de esta ficha radica en que combina dos factores prácticos: por un lado, el formato GGUF permite ejecutar un MoE de 35B con solo unos 3B activos en hardware de consumo mediante llama.cpp; por otro lado, la variante abliterated elimina los mecanismos de rechazo del modelo original, lo que la hace útil para red-teaming y evaluación de sesgos, pero problemática para despliegues comerciales sin filtros adicionales.

El repositorio ocupa 272,4 GB y contiene múltiples niveles de cuantización dinámica (UD, Unsloth Dynamic) más una LoRA etiquetada como "P3 LORA LIVE". La licencia declarada es Apache-2.0 y los idiomas soportados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer (según tags del repo: moe, mixture-of-experts) |
| Parametros totales | 35B (según nomenclatura del modelo; recuento no verificado por el autor) |
| Parametros activos | ~3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible (el tag "long-context" indica soporte de contexto largo, sin cifra concreta) |
| Tipos de cuantizacion | GGUF con cuantización dinámica Unsloth (UD), 9 niveles/tiers según la model card |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería gguf, compatible con llama-cpp) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) con 35B parámetros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. El pipeline declarado es image-text-to-text, lo que indica capacidad multimodal de entrada (imagen y texto), aunque la model card no detalla el codificador visual ni el esquema de fusión.

El entrenamiento original corresponde al modelo Qwen4-35B-A3B de la familia Qwen, del que este repositorio es una derivación cuantizada. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La variante "abliterated" implica una modificación de los pesos (ablación de direcciones de rechazo) realizada por el autor de la cadena de derivación (SC117 según los enlaces de la model card), no un reentrenamiento completo. El repositorio incluye además una LoRA ("P3 LORA LIVE") y técnicas de "tensor-transplant" mencionadas en los tags, sin documentación técnica detallada en la información disponible.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y modo de pensamiento (el tag "reasoning" y la referencia a etiquetas think en la model card indican soporte de cadenas de razonamiento).
- Generación de código y matemáticas (inferido de los tags "reasoning" y del uso típico de la familia Qwen; no hay confirmación explícita en la información disponible).
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Soporte de contexto largo (tag "long-context", sin cifra concreta).
- Comportamiento sin censura (abliterated/uncensored): el modelo no aplica los rechazos estándar del modelo base.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo, al estar abliterated, permite generar respuestas que el modelo base rechazaría, lo que lo hace adecuado para probar filtros, clasificadores de contenido y políticas de moderación en pipelines de evaluación.
- Investigación sobre sesgos y alineación: sirve para comparar el comportamiento del modelo con y sin ablación de rechazo, midiendo cómo cambian las tasas de respuesta a prompts sensibles.
- Inferencia local en hardware de consumo: al ser un MoE con ~3B activos y estar en GGUF, puede ejecutarse con llama.cpp en GPUs de gama alta de consumo (por ejemplo, RTX 4090) usando cuantizaciones de 4-5 bits, lo que facilita experimentación sin infraestructura de datacenter.
- Generación de código en entornos aislados: con soporte de contexto largo y razonamiento, puede usarse en asistentes de programación locales donde no se requiere conexión a la nube, siempre que se añada una capa de moderación propia.
- Procesamiento de documentos con imágenes: el pipeline image-text-to-text permite extraer información de capturas, diagramas o documentos escaneados en flujos de automatización internos.
- Experimentación con cuantización dinámica: el repositorio ofrece 9 niveles UD, lo que permite estudiar el compromiso entre tamaño, calidad y latencia en un mismo modelo MoE.
- Chat multilingüe inglés-chino: para aplicaciones bilingües en esos dos idiomas, con la advertencia de que no hay soporte declarado de español.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada en el tamaño del modelo (35B totales, ~3B activos), una cuantización de 4 bits rondaría los 18-20 GB de pesos, y una de 5-6 bits los 22-26 GB; estas cifras son estimaciones y no datos del autor.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, encajaría en A100 40/80 GB, H100 y, en cuantizaciones bajas, en RTX 4090 (24 GB) o RTX 3090.
- Cabe en GPU de consumo: probablemente sí en RTX 4090/3090 con cuantizaciones de 4 bits o inferiores, sujeto a verificación empírica.
- Opciones de despliegue: llama.cpp (formato GGUF y tag llama-cpp), y por extensión servidores compatibles con GGUF como Ollama o llama-cpp-python; vLLM y TGI no están confirmados para este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ZPix7A/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / ~3B activos (MoE) | no disponible (long-context) | Apache-2.0 | GGUF en HF | Variante abliterated, 9 tiers UD, LoRA P3 |
| unsloth/Qwen4-35B-A3B-GGUF (modelo base) | 35B totales / ~3B activos (MoE) | no disponible | Apache-2.0 | GGUF en HF | Modelo base cuantizado sin ablación |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / ~3B activos (MoE) | no disponible | Apache-2.0 | GGUF en HF | Repositorio de referencia enlazado en la model card |
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B totales / ~3B activos (MoE) | no disponible | Apache-2.0 | GGUF en HF | Variante de cuantización GSQ-RCO |

## Limitaciones y advertencias

- La variante abliterated elimina los rechazos del modelo base, por lo que puede producir contenido dañino, ilegal o sesgado sin advertencia; requiere filtros externos en cualquier despliegue expuesto a usuarios.
- Riesgo de alucinación: no hay datos de evaluación publicados en la información disponible; los modelos MoE de este tamaño suelen alucinar en tareas factuales sin verificación.
- Idiomas limitados a inglés y chino; no hay soporte declarado de español, lo que reduce su utilidad en productos en castellano.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la modificación abliterated puede entrar en conflicto con políticas de uso responsable de la familia Qwen original; conviene revisar los términos del modelo base.
- El recuento de parámetros no está verificado por el autor y el tamaño del repositorio (272,4 GB) incluye múltiples cuantizaciones, no un único peso.
- La documentación técnica es escasa: no hay detalles de entrenamiento, benchmarks ni requisitos de hardware oficiales.
- El pipeline image-text-to-text sugiere multimodalidad, pero no se documenta el codificador visual ni el rendimiento en tareas de visión.
- El repositorio tiene 0 likes y 2.433 descargas en la fecha de consulta, lo que indica una validación comunitaria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ZPix7A/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio de referencia SC117 (UD-GGUF): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Variante Swift: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
