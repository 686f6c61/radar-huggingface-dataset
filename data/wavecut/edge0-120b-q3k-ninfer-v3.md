# WaveCut/Edge0-120B-q3k-NInfer-v3

## Resumen

Edge0-120B-q3k-NInfer-v3 es un artefacto de inferencia del modelo Edge0-120B-q3k, desarrollado por Edge0 y empaquetado por el usuario WaveCut para el motor NInfer (rama `ninfer-all`). El modelo subyacente parte del esqueleto de Qwen3.8-Flash-Next (Gated DeltaNet, atención dispersa, hyper-connections, embedding n-gram, router, experto compartido y bloque MTP) y sustituye los 512 expertos enrutados de cada capa de texto por expertos latentes: cada experto pertenece a uno de 8 grupos y computa en la anchura latente de su grupo (1280), que un codificador y decodificador de grupo proyectan desde y hacia los 2560 del modelo. Es, por tanto, un modelo MoE latente de aproximadamente 120 000 millones de parámetros orientado a tareas de imagen-texto-a-texto.

El artefacto en sí no es un modelo nuevo: es una conversión cuantizada del release Edge0-120B-q3k a un único fichero `.ninfer` de 37 151 739 136 bytes (34,60 GiB), que incluye el bloque MTP y la torre de visión de Qwen3.8-Flash-Next (27 bloques de anchura 1152, en BF16, 0,9 GB). La tabla n-gram no forma parte del fichero: el modelo la referencia por el SHA-256 de sus filas y debe descargarse por separado.

Su relevancia es doble: por un lado, demuestra una ruta de despliegue de un MoE de 120B con visión en un solo fichero de menos de 35 GiB; por otro, exige un motor específico (NInfer-all desde el commit `72d1d8e04`), ya que las compilaciones estándar de NInfer rechazan el fichero porque los expertos latentes y los formatos `gguf_*` solo existen en esa rama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE latente sobre esqueleto Qwen3.8-Flash-Next (Gated DeltaNet, atencion dispersa, hyper-connections, router, experto compartido, bloque MTP); 48 capas x 512 expertos enrutados en 8 grupos |
| Parametros totales | 120B (denominacion del release; no se detalla el desglose exacto) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K (gate y up de expertos), IQ4_NL (down de expertos), Q4_0 (codificadores/decodificadores latentes), Q2_0 (expertos del bloque MTP), Q8_0 (matrices MTP), BF16 (torre de vision) |
| Idiomas soportados | no disponible |
| Licencia | edge0-community-model-license-1.0 (etiquetada como `other`) |
| Formato de pesos | `.ninfer` (formato propietario del motor NInfer); pesos internos en bloques ggml/GGUF |

## Arquitectura y entrenamiento

El modelo conserva el esqueleto de Qwen3.8-Flash-Next: Gated DeltaNet como mecanismo de estado lineal, atención dispersa, hyper-connections, una tabla de embedding n-gram, un router de mezcla de expertos, un experto compartido y un bloque MTP (multi-token prediction). La modificación clave de Edge0 es la sustitución de los 512 expertos enrutados de cada una de las 48 capas de texto por expertos latentes agrupados en 8 grupos: cada experto computa en la anchura latente de su grupo (1280) y un codificador y decodificador de grupo proyectan entre esa anchura y los 2560 del modelo. Esto reduce el coste de cómputo por experto a cambio de una proyección adicional.

El artefacto mantiene los bloques del release byte a byte y el motor los multiplica en su sitio. La torre de visión no procede del release original, sino de `mmproj-Qwen3.8-Flash-Next-BF16.gguf` de ISTA-DASLab: 27 bloques de anchura 1152 que fusionan parches 2x2 sobre los 2560 del modelo de texto, con los preprocesadores de imagen y vídeo de Qwen3.8-Flash-Next. El tokenizador y la plantilla de chat son también los de Qwen3.8-Flash-Next; el conversor rechaza releases cuya vocabulario o merges difieran. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento sobre un modelo MoE de 120B con esqueleto de última generación (Gated DeltaNet y atención dispersa).
- Procesamiento de imagen y vídeo: pipeline `image-text-to-text` con torre de visión BF16 de 27 bloques y preprocesadores de imagen y vídeo de Qwen3.8-Flash-Next.
- Predicción multi-token (bloque MTP incluido en el artefacto), orientada a decodificación especulativa y mayor throughput.
- Embedding n-gram como componente del modelo, referenciado por hash SHA-256 y servido desde un fichero externo.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un MoE de 120B con visión en un solo fichero de 34,60 GiB: adecuado para entornos donde el espacio en disco es la restricción principal y se dispone de un motor NInfer-all actualizado; el artefacto evita gestionar decenas de shards.
- Inferencia de imagen-texto-a-texto en producción: la torre de visión BF16 y los preprocesadores de imagen y vídeo permiten tareas de descripción, VQA y análisis de vídeo con un único artefacto servido mediante NInfer.
- Decodificación especulativa con MTP: el bloque MTP incluido en el fichero permite acelerar la generación token a token en el motor, útil en cargas interactivas de baja latencia.
- Sustitución de la tabla n-gram según restricciones de disco: con la tabla FP8 (48,38 GiB) se obtiene perplejidad 4,964565; con la tabla IQ4_NL de Flash-Next (26,92 GiB) sube a 5,017691 (+1,07%), lo que permite elegir el compromiso entre calidad y espacio en disco.
- Investigación sobre MoE latente: el artefacto y el informe de conversión adjunto permiten estudiar el comportamiento de expertos agrupados en 8 grupos con anchura latente 1280 frente a expertos densos convencionales.
- Reproducción de mediciones: el guide de Edge0 documenta la conversión, las colocaciones y las mediciones, lo que facilita replicar experimentos de perplejidad y calidad con distintas tablas n-gram.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad con tabla n-gram FP8 (48,38 GiB) | 4,964565 |
| Perplejidad con tabla n-gram IQ4_NL de Flash-Next (26,92 GiB) | 5,017691 (+1,07%) |
| Condiciones de la medición | Primeros 40 KB de WikiText, KV en INT8 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto ocupa 34,60 GiB en disco y la tabla n-gram FP8 recomendada 48,38 GiB, pero el motor lee 16 filas por token desde el fichero, por lo que el tamaño de la tabla consume disco y no memoria de GPU.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? no disponible; el tamaño del modelo (120B en cuantización Q3_K/IQ4_NL) hace improbable su ajuste completo en una única GPU de consumo, pero no se aportan cifras.
- Opciones de despliegue: exclusivamente el motor NInfer-all (rama `master` de `iamwavecut/ninfer-all`) desde el commit `72d1d8e04`; las compilaciones estándar de NInfer rechazan el fichero.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Edge0-120B-q3k-NInfer-v3 | 120B | no disponible | Si (Qwen3.8-Flash-Next) | edge0-community-model-license-1.0 | `.ninfer` |
| Qwen3.8-Flash-Next | no disponible | no disponible | Si (torre propia) | no disponible | GGUF, safetensors |
| Edge0/Edge0-120B-q3k (release original) | 120B | no disponible | No incluida en el release | edge0-community-model-license-1.0 | no disponible |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Dependencia estricta del motor: solo funciona con NInfer-all desde el commit `72d1d8e04`; las compilaciones estándar de NInfer rechazan el fichero.
- La tabla n-gram no está incluida: debe descargarse por separado (`WaveCut/Edge0-ngram-table-FP8-NInfer-v3` o la IQ4_NL de Flash-Next), y usar la tabla pequeña degrada la perplejidad un 1,07%.
- Licencia `edge0-community-model-license-1.0` (etiquetada como `other`): es necesario revisar el fichero LICENSE antes de cualquier uso comercial; no se detallan aquí sus restricciones.
- Idiomas soportados no documentados: no es posible garantizar cobertura multilingüe.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo sin verificación previa.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- El artefacto es una conversión de terceros (WaveCut) del release de Edge0; la responsabilidad sobre la calidad de la cuantización recae en el conversor y en el motor, no en el autor original.
- El repositorio no incluye la tabla n-gram, por lo que un despliegue completo requiere descargar al menos dos artefactos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Edge0-120B-q3k-NInfer-v3
- Modelo base: https://huggingface.co/Edge0/Edge0-120B-q3k
- Tabla n-gram FP8: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-v3
- Tabla n-gram IQ4_NL de Flash-Next: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3
- Repositorio del motor NInfer: https://github.com/Neroued/ninfer
- Rama NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit mínimo del motor: https://github.com/iamwavecut/ninfer-all/commit/72d1d8e0439974779201f8537a2915de0b52f155
- Commit de soporte de tablas n-gram alternativas: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- Guía de Edge0: https://github.com/iamwavecut/ninfer-all/blob/master/docs/edge0.md
- Modelo Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- GGUF de referencia de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
