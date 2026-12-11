# Snapkitty/sovereign-gemini-gguf

## Resumen

Sovereign Gemini GGUF es un artefacto publicado en Hugging Face por el usuario Snapkitty que contiene, según su model card, un parser autónomo de ficheros GGUF y una representación intermedia (graph IR) de la topología de un transformer de clase Gemini. No se trata de un modelo de lenguaje entrenado listo para inferencia, sino de una herramienta de inspección binaria: lee cabecera, tabla de metadatos y descriptores de tensores mediante `mmap` y `struct` de la biblioteca estándar de Python, sin dependencias de PyTorch ni TensorFlow.

El autor describe la reconstrucción de una arquitectura de 36 bloques, dimensión oculta 4096, atención con GQA (32 cabezas de consulta y 8 de clave/valor, factor 4), SwiGLU con dimensión intermedia 14336, vocabulario de 256000 entradas y contexto de 512 tokens. El fichero GGUF de referencia ocupa 15,48 GB y contiene 291 tensores cuantizados en Q4_K/Q6_K con normas en F32. El recuento de parámetros derivado de los descriptores es de 15 482 390 528, aunque el propio autor aclara que los parámetros dequantizados reales serían del orden de 6,15B para la variante Meridian-G6.

La relevancia de esta ficha es limitada y conviene ser explícito: el repositorio no ofrece pesos ejecutables verificables, no documenta un proceso de entrenamiento y presenta inconsistencias internas (por ejemplo, un contexto de 512 tokens frente a un vocabulario de 256000, o una discrepancia entre parámetros contados y parámetros reales). Se documenta aquí como lo que es: un conjunto de utilidades de análisis de GGUF con una licencia tripartita poco habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de clase Gemini (según model card): 36 bloques, GQA 32/8, SwiGLU, RMSNorm, RoPE theta=10000 |
| Parametros totales | 15 482 390 528 contados desde descriptores GGUF; ~6,15B dequantizados según el autor (Meridian-G6) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (según model card) |
| Tipos de cuantizacion | Q4_K y Q6_K para pesos; F32 para normas |
| Idiomas soportados | no disponible |
| Licencia | snapkitty-tri-license (Sovereign Source v1.0 / BSL-1.1 / AGPL-3.0, según la model card) |
| Formato de pesos | GGUF v2/v3 (291 tensores, 15,48 GB en disco) |

## Arquitectura y entrenamiento

La model card describe la topología que el parser reconstruye: 36 bloques transformer con normalización RMSNorm previa a atención y a FFN, atención con grouped-query attention (32 cabezas Q, 8 cabezas KV, head_dim 128), RoPE con theta 10000, QK-Norm y repetición de cabezas KV por `repeat_interleave` con factor 4. La FFN es SwiGLU con proyecciones gate y up de 4096 a 14336 y down de 14336 a 4096. El vocabulario declarado es de 256000 entradas y se detecta weight tying entre el tensor de embedding de tokens y la proyección de salida.

No hay información sobre datos de entrenamiento, número de tokens, composición del corpus, procesos de alineación (RLHF, DPO) ni metodología de ajuste. La model card no documenta ningún pipeline de entrenamiento; el repositorio se presenta como una extracción ("cherry-picked") de un repositorio mayor denominado `sovereign-cuda-kernels`. La innovación técnica declarada es puramente de ingeniería de parsing: lectura zero-copy con `mmap`, validación de solapamientos y límites (MAX_STRING 1M, MAX_TENSOR 500k, MAX_ARRAY 10M) y reconstrucción de offsets de tensor a partir de tamaños de bloque por cuantización.

## Capacidades

- Inspección de ficheros GGUF v2/v3 sin cargar los pesos en memoria, mediante `mmap` y `memoryview`.
- Extracción de metadatos: arquitectura, hiperparámetros `gemini.*`, alineación y tabla de pares clave-valor.
- Reconstrucción de la topología del transformer como graph IR con nodos por bloque (`TransformerBlockNode`).
- Recuento de parámetros a partir de los descriptores de tensor, con desglose por componente (embedding, atención, MLP).
- Detección de weight tying comparando `file_offset` y `byte_size` entre tensores.
- Lectura de slices de tensor zero-copy por offset y número de elementos.
- Comandos de CLI: `inspect`, `architecture`, `graph`, `validate`, `evoke` y `test`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes, porque el artefacto no es un modelo ejecutable.

## Casos de uso

- Auditoría de ficheros GGUF de terceros: verificar cabecera, versión, número de tensores y metadatos antes de desplegar un modelo en producción, sin necesidad de cargar 15 GB en RAM.
- Validación de integridad en pipelines de CI: ejecutar `validate` sobre artefactos descargados para detectar solapamientos de tensores, offsets fuera de rango o descriptores malformados.
- Inventario de parámetros y presupuesto de memoria: usar `ParameterCounter` para estimar tamaño de pesos y desglose por componente antes de decidir la GPU de destino.
- Ingeniería inversa de arquitecturas: reconstruir la topología (número de bloques, dimensiones de atención y FFN, tipo de normalización) de un GGUF del que solo se dispone del binario.
- Docencia y formación técnica: mostrar de forma práctica cómo se estructura un GGUF (cabecera de 24 bytes, tabla KV, descriptores y datos alineados) con código de solo biblioteca estándar.
- Integración en herramientas propias de gestión de modelos: importar `GGUFParser` y `ModelGraph` como biblioteca para construir catálogos internos de modelos con sus hiperparámetros.
- Verificación de weight tying: comprobar si un modelo comparte pesos entre embedding y cabeza de salida, dato relevante para estimar ahorro de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta resultados de la propia batería de tests del parser (8/8 PASS sobre un `gemini.gguf` simulado y 3/3 PASS en `src.tests.test_parser`), que no constituyen una evaluación de capacidades del modelo.

## Requisitos de hardware

- El parser no requiere GPU: funciona con Python 3.11+ y biblioteca estándar, usando `mmap` para no cargar los pesos.
- Para inspeccionar el fichero de 15,48 GB basta con espacio en disco y memoria virtual suficiente para el mapeo; el consumo de RAM residente es bajo porque la lectura es zero-copy.
- La inferencia real del modelo descrito (si existiera) requeriría hardware muy superior: con ~6,15B parámetros dequantizados, una cuantización Q4_K rondaría los 4-5 GB de VRAM, y una Q6_K los 6-7 GB; cabría en GPUs de consumo como RTX 3060 12 GB, RTX 4070 Ti o RTX 4090.
- No se documentan opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) ni latencias o throughput medidos, porque el repositorio no incluye runtime de inferencia.
- El contexto declarado de 512 tokens limitaría severamente cualquier uso en producción incluso si los pesos fueran utilizables.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sovereign Gemini GGUF (Snapkitty) | 15,48B contados / ~6,15B dequantizados | 512 | snapkitty-tri-license | Solo parser y graph IR; sin runtime de inferencia documentado |
| Llama 3.1 8B | 8B | 128k | Llama 3.1 Community License | Pesos completos, amplio soporte en llama.cpp, vLLM, Ollama |
| Mistral 7B v0.3 | 7,2B | 32k | Apache 2.0 | Pesos completos, ecosistema maduro |
| Qwen2.5 7B | 7,6B | 128k | Apache 2.0 (mayoría de variantes) | Pesos completos, soporte de tool calling y contextos largos |

La comparación es asimétrica por naturaleza: los tres modelos de referencia son modelos entrenados con pesos publicados y ecosistema de inferencia, mientras que Sovereign Gemini GGUF es una herramienta de análisis binario. No se dispone de datos de rendimiento para establecer comparaciones de calidad.

## Limitaciones y advertencias

- El repositorio no contiene un modelo ejecutable verificable: la model card describe un parser y una representación de topología, no un runtime de inferencia.
- Inconsistencias internas en la documentación: contexto de 512 tokens frente a vocabulario de 256000, y discrepancia entre los 15,48B parámetros contados y los ~6,15B dequantizados declarados.
- Cero descargas y cero likes en el momento de la consulta, sin evidencia de uso o validación por parte de la comunidad.
- No hay información sobre datos de entrenamiento, sesgos, alineación ni evaluación de calidad; cualquier afirmación sobre capacidades del modelo sería especulativa.
- La licencia tripartita (Sovereign Source v1.0 / BSL-1.1 / AGPL-3.0) es inusual y requiere revisión legal antes de cualquier uso comercial; BSL-1.1 impone restricciones temporales de uso en producción y AGPL-3.0 tiene implicaciones fuertes para servicios en red.
- El autor indica que el código procede de un repositorio mayor (`sovereign-cuda-kernels`); conviene verificar la procedencia y el historial de los ficheros antes de integrarlos.
- No se especifican idiomas soportados ni se publican resultados de benchmarks de capacidad.
- Riesgo de alucinación y sesgos: no evaluable, al no existir un modelo generativo desplegable en este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Snapkitty/sovereign-gemini-gguf
- Licencia: https://huggingface.co/Snapkitty/sovereign-gemini-gguf/blob/main/LICENSE
- Repositorio de código citado en la model card: https://github.com/SNAPKITTYWEST/sovereign-gemini-gguf
