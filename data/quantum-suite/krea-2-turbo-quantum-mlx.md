# quantum-suite/Krea-2-Turbo-Quantum-MLX

## Resumen

Krea 2 Turbo — Quantum MLX es una conversión cuantizada del modelo de difusión texto-a-imagen Krea 2 Turbo, publicada por el colectivo quantum-suite para su ejecución sobre Apple Silicon mediante el framework MLX. Se trata de un modelo de generación de imágenes por difusión que transforma un prompt de texto en una imagen; su variante "Turbo" es una versión destilada que requiere únicamente 8 pasos de inferencia, lo que reduce de forma drástica el coste computacional frente a modelos de difusión convencionales que necesitan decenas de pasos.

El repositorio contiene tres variantes cuantizadas (8, 6 y 4 bits) del transformador de imagen de 12.900 millones de parámetros y del codificador de texto de 4.000 millones de parámetros, junto con un VAE compartido de 0,51 GB en fp32 sin modificar. Los pesos proceden del modelo original `krea/Krea-2-Turbo` y han sido convertidos con el conversor de Quantum Image Studio; no es una publicación oficial de Krea.

La relevancia de esta ficha radica en que permite ejecutar un modelo de imagen de gran tamaño en memoria unificada de Apple Silicon (24 GB recomendados) mediante cuantización, algo imposible con los pesos originales en precisión completa. El repositorio completo ocupa 45,5 GB, pero cada variante descarga entre 11,47 GB (q4) y 19,57 GB (q8) incluyendo VAE y tokenizer compartidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen; transformador de imagen de 12,9B + codificador de texto con arquitectura Qwen3-VL-4B (Qwen3VLModel, hidden size 2560, 36 capas) + VAE Qwen-Image (AutoencoderKLQwenImage) |
| Parametros totales | 12,9B (transformador de imagen) + 4B (codificador de texto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, 6 bits y 4 bits (variantes q8, q6, q4); VAE en fp32 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Krea 2 Community License v.1 (licencia de otro tipo, no open source); codificador de texto y VAE bajo Apache-2.0 |
| Formato de pesos | MLX safetensors (repositorio con manifiesto `quantum-model.json` por variante) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de difusion texto-a-imagen con tres componentes: un transformador de imagen de 12.900 millones de parametros que actua como backbone de difusion, un codificador de texto basado en la arquitectura Qwen3-VL-4B (36 capas, hidden size 2560) y un VAE de la familia Qwen-Image (`AutoencoderKLQwenImage`) que comprime y reconstruye las imagenes en el espacio latente. La variante Turbo es un modelo destilado que reduce el numero de pasos de inferencia a 8, lo que implica un proceso de destilacion por pasos (step distillation) sobre el modelo base.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se aplicaron tecnicas de RLHF o DPO, ya que la model card no detalla el proceso de entrenamiento del modelo original. La innovacion tecnica principal de esta publicacion concreta es la conversion a MLX con cuantizacion por grupos (group size por defecto, segun el conversor), que permite cargar el modelo en memoria unificada de Apple Silicon. Los pesos se derivan del checkpoint original fijado en el commit `98e0fe118d17c9e3547fbb2e25acdbae2cadf7c7` mediante el conversor de Quantum Image Studio (commit `2371f06`).

## Capacidades

- Generacion de imagenes a partir de prompts de texto en resolucion 1024x1024 (ejemplo documentado en la model card).
- Inferencia rapida en 8 pasos gracias a la destilacion de la variante Turbo.
- Ejecucion nativa en Apple Silicon mediante MLX, con tres niveles de cuantizacion para ajustar el uso de memoria.
- El codificador de texto Qwen3-VL-4B aporta comprension de prompts textuales; no se documenta si conserva capacidades multimodales mas alla del texto en este pipeline.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No se documenta soporte multilingue explicito; los idiomas soportados figuran como no disponibles.
- No se documentan capacidades de vision, audio ni otras modalidades de entrada.

## Casos de uso

- Generacion de ilustraciones para prototipado de producto: con 8 pasos y 1024x1024, el modelo permite iterar rapidamente sobre bocetos visuales en un Mac con 24 GB de memoria unificada, sin depender de GPU dedicada.
- Creacion de assets para videojuegos o apps: la variante q4 (11,47 GB de descarga) permite generar texturas, fondos o iconos en un equipo de sobremesa Apple, integrado en el flujo de Quantum Image Studio.
- Pruebas de concepto de pipelines texto-a-imagen en local: util para desarrolladores que quieran evaluar la calidad de Krea 2 Turbo antes de adoptar la version oficial en PyTorch/diffusers.
- Generacion de imagenes para contenido editorial o marketing: el modelo produce imagenes fotograficas a partir de prompts descriptivos (ejemplo documentado: "a red fox sitting in a snowy forest, photograph").
- Investigacion sobre cuantizacion de modelos de difusion: las tres variantes (q8, q6, q4) permiten comparar el impacto de la precision en la calidad de salida sobre el mismo checkpoint.
- Despliegue en entornos con requisitos de memoria estrictos: la variante q4 reduce el transformador a 8,13 GB y el codificador a 2,82 GB, lo que facilita su ejecucion en portatiles Apple con memoria unificada limitada.
- Generacion de imagenes en flujos con filtrado de contenido obligatorio: la licencia exige content filtering (§4.2), por lo que encaja en aplicaciones que ya incorporan moderacion de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria unificada recomendada: 24 GB para las tres variantes (q8, q6, q4), segun la model card.
- Descarga total por variante (incluyendo VAE y tokenizer compartidos): q8 = 19,57 GB; q6 = 15,52 GB; q4 = 11,47 GB.
- Tamano del transformador de imagen: q8 = 14,41 GB; q6 = 11,27 GB; q4 = 8,13 GB.
- Tamano del codificador de texto: q8 = 4,64 GB; q6 = 3,73 GB; q4 = 2,82 GB.
- VAE compartido: 0,51 GB en fp32, identico en las tres variantes.
- Hardware objetivo: Apple Silicon (MLX); no se documenta soporte para GPU NVIDIA, AMD ni CPU x86 en esta publicacion.
- No cabe en GPUs de consumo tipo RTX 4090 mediante esta publicacion, ya que los pesos estan en formato MLX y no son compatibles con PyTorch/diffusers; para esas plataformas debe usarse el modelo original `krea/Krea-2-Turbo`.
- Opciones de despliegue: Quantum Image Studio (parte de Quantum Suite) a traves de su almacen de modelos compartido; no es un reemplazo directo para PyTorch ni diffusers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / pasos | Licencia | Disponibilidad |
|---|---|---|---|---|
| Krea 2 Turbo — Quantum MLX (este) | 12,9B + 4B | 8 pasos de inferencia; contexto no disponible | Krea 2 Community License v.1 | MLX, Apple Silicon, via Quantum Suite |
| krea/Krea-2-Turbo (original) | 12,9B + 4B | 8 pasos de inferencia; contexto no disponible | Krea 2 Community License v.1 | PyTorch/diffusers, safetensors |
| Modelos de difusion texto-a-imagen de proposito general | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada que permitan una comparacion cuantitativa rigurosa. La comparacion directa mas relevante es con el checkpoint original del que deriva, del que solo se diferencia por la cuantizacion y el formato MLX.

## Limitaciones y advertencias

- No es una publicacion oficial de Krea y no esta respaldada por Krea; el nombre "Krea" se usa porque la licencia lo exige (§3.1(b)).
- Licencia restrictiva: uso comercial solo permitido si los ingresos anuales de la empresa son inferiores a 1 millon de USD; por encima se requiere licencia enterprise de Krea.
- Uso sujeto a la Krea Acceptable Use Policy.
- Prohibido eliminar o eludir los mecanismos de procedencia o marca de agua del modelo.
- La licencia exige content filtering (§4.2): toda imagen producida en una app debe pasar un filtro de contenido; el manifiesto marca `contentFilter: required`.
- Obligacion de divulgar que las salidas son generadas por IA cuando la ley lo requiera.
- Riesgo de alucinacion visual y de sesgos: no se documentan evaluaciones de sesgo ni de fidelidad al prompt en la informacion disponible.
- Limitaciones de idioma y contexto: no disponibles.
- Restricciones tecnicas: los pesos estan en MLX y no son compatibles con PyTorch ni diffusers; para esos entornos debe usarse el modelo original.
- El VAE y el tokenizer se distribuyen sin modificar desde los upstreams Apache-2.0, pero la licencia Krea gobierna el conjunto del bundle.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/quantum-suite/Krea-2-Turbo-Quantum-MLX
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Commit del modelo base: https://huggingface.co/krea/Krea-2-Turbo/tree/98e0fe118d17c9e3547fbb2e25acdbae2cadf7c7
- Licencia (PDF): https://huggingface.co/quantum-suite/Krea-2-Turbo-Quantum-MLX/blob/main/LICENSE.pdf
- Politica de uso aceptable de Krea: https://www.krea.ai/krea-2-use-policy
- Conversor Quantum Image Studio: https://github.com/exalandru/Quantum-Image-Studio
