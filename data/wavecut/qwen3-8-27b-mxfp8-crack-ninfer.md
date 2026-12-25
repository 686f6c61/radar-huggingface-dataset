# WaveCut/Qwen3.8-27B-MXFP8-CRACK-NInfer

## Resumen

Qwen3.8-27B-MXFP8-CRACK-NInfer es un artefacto en formato NInfer v3 preparado por el usuario WaveCut a partir del fine-tune comunitario dealignai/Qwen3.8-27B-MXFP8-CRACK, a su vez derivado de la familia Qwen3.8-27B. No se trata de un modelo entrenado desde cero, sino de un empaquetado específico para el motor de inferencia NInfer (funciona únicamente sobre el fork NInfer-all), que agrupa en un contenedor único todos los componentes necesarios para ejecutar un modelo multimodal de 27.000 millones de parámetros en GPUs NVIDIA de escritorio.

El artefacto incluye los pesos de texto, el componente de visión, la capa MTP (multi-token prediction) y una cabeza de propuesta de 131.072 filas para decodificación especulativa, con un tamaño de fichero de 18.210.749.936 bytes (18,2 GB) y 1.118 tensores. Su relevancia actual radica en que permite ejecutar en una GPU de 24 GB (RTX 3090, RTX 4090 o RTX 5090) con una ventana de hasta 196.608 tokens y especulación MTP activada, algo que habitualmente exige hardware de datacenter.

La licencia declarada es Apache 2.0 y el pipeline es image-text-to-text. El modelo base es un derivado comunitario con cuantización MXFP8 y una nomenclatura ("CRACK") que apunta a un fine-tune de terceros sin documentación pública detallada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión) con capa MTP para decodificación especulativa; detalles internos no disponibles |
| Parametros totales | 27B (27.000 millones, segun la nomenclatura del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 196.608 tokens en GPU de 24 GB segun el autor; 32.768 y 16.384 en los ejemplos de lanzamiento |
| Tipos de cuantizacion | MXFP8 (FP8-E4M3 empaquetado en palabras U32, escala UE8M0 por grupo de 32 elementos) para texto y visión; int8 afín tipo MLX para la capa MTP; el artefacto se almacena como groupwise-int |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario `.ninfer` (versión v3), 1124 objetos (1118 tensores y 6 recursos de frontend), 1422 bindings |

## Arquitectura y entrenamiento

El artefacto empaqueta un modelo multimodal Qwen3.8-27B con 582 tensores destinados a texto y visión, más 8 tensores para la capa de predicción multi-token (MTP). La construcción partió del checkpoint fuente dealignai/Qwen3.8-27B-MXFP8-CRACK, cuyos pesos estaban almacenados en dos esquemas empaquetados de 8 bits: primero se de-cuantizaron a BF16 y se renombraron al layout oficial de Qwen3.8-27B, y después se aplicó el conversor estándar de NInfer para producir el contenedor v3. Específicamente, los tensores de texto y visión provienen de MXFP8 (4 valores FP8-E4M3 empaquetados por palabra U32, con una escala U8 UE8M0 por grupo de 32 elementos), mientras que la capa MTP usaba int8 afín de MLX con escala y sesgo F16 por grupo de 128 elementos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones arquitectónicas del modelo original. Lo que sí documenta el autor es el mecanismo de decodificación especulativa MTP, activado mediante los parámetros `--spec mtp --draft-tokens 3 --lm-head-draft`, que utiliza la cabeza de propuesta incluida en el contenedor. El artefacto no incluye adaptador DFlash2.

## Capacidades

- Generación de texto y conversación en formato compatible con las API de OpenAI y Anthropic mediante el servidor `ninfer-serve`.
- Comprensión de imágenes y texto (pipeline image-text-to-text); el autor verificó la descripción correcta de un gráfico con la opción `--vision`.
- Decodificación especulativa mediante MTP con 3 borradores, que acelera la generación greedy.
- Ventanas de contexto muy largas: hasta 196.608 tokens configurados en una GPU de 24 GB con `--kv-dtype rk8v4 --gdn-state-fp16`.
- Razónamiento, código y matemáticas: no disponible en la información proporcionada (no se documentan resultados).
- Tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes multi-paso: no disponible (no se documenta).
- Capacidades multilingües: no disponible (idiomas no especificados).
- Modo de pensamiento o etiquetas think: no disponible para este artefacto concreto.

## Casos de uso

- Descripción automática de gráficos e informes: el componente de visión, verificado con `--vision`, permite pasar una imagen de un gráfico y obtener una descripción textual; es adecuado para resúmenes de dashboards en entornos con GPU de 24 GB.
- Generación asistida de documentación técnica sobre contextos extensos: con hasta 196.608 tokens de ventana en una RTX 5090, se puede introducir un repositorio de código o un documento largo y pedir resúmenes o explicaciones sin trocear.
- Servidor local compatible con OpenAI/Anthropic: `ninfer-serve` expone `/v1`, de modo que se puede sustituir un endpoint en la nube por una inferencia local en una estación con RTX 3090, 4090 o 5090 para prototipado de agentes.
- Evaluación de modelos de 27B en investigación: el artefacto permite comparar la decodificación especulativa MTP frente a la generación sin especulación en el mismo hardware, útil para medir el impacto de 3 borradores en latencia.
- Inferencia en escritorio para desarrolladores individuales: el tamaño de 18,2 GB cabe en 24 GB de VRAM con espacio para caché KV en formato rk8v4; sirve para tareas de resumen, preguntas y respuestas y código en local sin coste de API.
- Experimentación con cuantización groupwise int8/int4 del KV cache: la configuración documentada (`--kv-capacity 196608 --kv-dtype rk8v4`) permite estudiar compensaciones entre contexto, memoria y calidad.
- Análisis histórico de hardware: al soportarse desde Pascal hasta Blackwell en NInfer-all, puede ejecutarse en tarjetas antiguas con `cuda12.9` para validar pipelines legados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta una prueba de humo greedy en NInfer-all `master` con RTX 5090: respuestas coherentes sin especulación y con MTP de 3 borradores, y descripción correcta de un gráfico con `--vision`. No hay cifras de MMLU, HumanEval, GSM8K ni comparativas numéricas.

## Requisitos de hardware

- VRAM: el fichero ocupa 18,2 GB; con caché KV en `rk8v4` y estado GDN en FP16, el autor indica que cabe en una tarjeta de 24 GB con ventana de 196.608 tokens.
- GPUs compatibles: NInfer-all compila desde Pascal y Volta hasta Blackwell. La v2 se construyó solo para RTX 5090; la v3 se verificó en NInfer-all con RTX 5090. Los tags mencionan RTX 3090 y RTX 4090 como objetivos.
- Consumer GPU: sí, cabe en GPUs de 24 GB como RTX 3090, RTX 4090 y RTX 5090.
- Despliegue: exclusivamente con el fork NInfer-all (rama `master`), no con el NInfer upstream. Opciones: binarios de releases para Linux y Windows, o imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para Pascal y Volta).
- Requisitos de driver: CUDA 13 (driver 580 o superior) con Docker y NVIDIA Container Toolkit; con los releases solo se necesita el driver.
- Latencia y throughput: no disponible de forma numérica; el autor indica que el modo MTP con 3 borradores produce respuestas coherentes, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disposicion |
|---|---|---|---|---|---|
| WaveCut/Qwen3.8-27B-MXFP8-CRACK-NInfer | 27B | Hasta 196.608 tokens en 24 GB (segun el autor) | Contenedor NInfer v3 | Apache 2.0 | 146 descargas, 1 like; solo NInfer-all |
| dealignai/Qwen3.8-27B-MXFP8-CRACK | 27B (mismo base) | no disponible | no disponible (checkpoint fuente) | no disponible | Modelo base del artefacto |
| Qwen3.8-27B (oficial) | 27B | no disponible en esta informacion | no disponible | no disponible | No disponible |
| Otras cuantizaciones GGUF de 27B | 27B | Limitado por VRAM | GGUF | Variable | Amplia disponibilidad en llama.cpp/Ollama |

La comparación con otros modelos de la misma categoría se limita a las referencias encontradas en la ficha; no se dispone de datos de los modelos oficiales Qwen3.8-27B ni de alternativas GGUF de 27B para contrastar rendimiento.

## Limitaciones y advertencias

- Dependencia total de NInfer-all: el artefacto no funciona con NInfer upstream, lo que restringe el ecosistema de despliegue y la portabilidad.
- Formato propietario `.ninfer` v3: no es convertible directamente a GGUF ni a safetensors sin perder el empaquetado groupwise-int.
- Modelo base comunitario con nombre "CRACK": no hay documentación pública sobre el proceso de fine-tune ni garantías de comportamiento; el riesgo de alucinación y de sesgos no está evaluado.
- Idiomas no especificados: no se puede garantizar calidad en castellano ni en otros idiomas distintos del inglés.
- Licencia Apache 2.0 declarada, pero conviene verificar que el modelo base dealignai/Qwen3.8-27B-MXFP8-CRACK y el Qwen3.8-27B original permiten uso comercial, ya que la información disponible no documenta su licencia.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en razonamiento, código o matemáticas.
- Requisitos de driver CUDA 13 (580 o superior) para Docker; los binarios Pascal/Volta usan CUDA 12.9.
- El autor solicita patrocinio para mantener los alquileres de GPU con los que verifica el artefacto; el mantenimiento del fork NInfer-all no está garantizado a largo plazo.
- La prueba de humo se realizó con una sola GPU (RTX 5090) en modo greedy; el comportamiento con decodificación muestreada o en otros modelos de GPU no se documenta.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-27B-MXFP8-CRACK-NInfer
- Modelo base: https://huggingface.co/dealignai/Qwen3.8-27B-MXFP8-CRACK
- NInfer (upstream): https://github.com/Neroued/ninfer
- NInfer-all (fork del autor): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all:cuda13.4
- Fichero de configuración de lanzamiento: https://github.com/iamwavecut/ninfer-all/blob/master/configs/qwen3.8-27b-crack.ini
- Contacto del autor (patrocinio): https://selit.ski/#contact
