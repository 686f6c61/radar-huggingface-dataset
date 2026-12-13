# Xylolabs/InternVL3.5-8B-Tenstorrent-Tensix

## Resumen

InternVL3.5-8B-Tenstorrent-Tensix es una cuantización del modelo de lenguaje InternVL3.5-8B de OpenGVLab, adaptada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent con arquitectura Tensix. El modelo base InternVL3.5-8B es un modelo multimodal (visión-lenguaje) de 8 mil millones de parámetros construido sobre el componente de lenguaje preentrenado Qwen3, presentado en el artículo arXiv:2508.18265. Esta variante concreta conserva únicamente la torre de texto: la torre de visión, el proyector y las entradas de imagen o vídeo no están incluidas, por lo que el pipeline declarado es text-generation.

La aportación de Xylolabs es una cuantización de punto flotante en bloque (block-floating-point, formato bfloat4_b) aplicada a las capas de atención y MLP, manteniendo el resto en bf16 y almacenando los pesos como tiles nativos de Tensix (TT-NN). El resultado es un checkpoint de 6,409 GB empaquetado que se carga con la herramienta tensix-runner y que puede descomprimirse a bf16 para su uso con Transformers.

Es relevante porque demuestra la viabilidad de ejecutar un modelo de 8B cuantizado a 4 bits en hardware Tenstorrent (Blackhole, TT-QuietBox 2), un ecosistema alternativo a GPU que gana interés para despliegues de inferencia de bajo consumo. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3) con torre de visión en el modelo base; esta variante solo incluye texto |
| Parametros totales | 8B (modelo base InternVL3.5-8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en atención y MLP, resto bf16; también disponible GGUF Q4_K_M en repo separado |
| Idiomas soportados | multilingüe (evaluación KL sobre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (tensix_pack.json, quant4.json); descomprimible a bf16 |

## Arquitectura y entrenamiento

El modelo base InternVL3.5-8B emplea una arquitectura transformer multimodal: una torre de visión acoplada mediante un proyector a un modelo de lenguaje preentrenado (Qwen3), siguiendo la línea de la familia InternVL. Esta variante de Xylolabs elimina la parte visual y conserva exclusivamente el decodificador de texto, cuantizado con una técnica de block-floating-point (bfloat4_b) que agrupa pesos en bloques con exponente compartido, reduciendo el error respecto a una cuantización uniforme de 4 bits.

La cuantización se realizó con la herramienta tensix-bfp-gptq, que aplica GPTQ sobre el formato BFP4. La métrica de fidelidad publicada es una divergencia KL media de 0,04864 frente al modelo en BF16, calculada sobre 15.976 posiciones de texto en inglés y coreano, en formato plano y de chat. Para comparar, la variante GGUF Q4_K_M del mismo autor reporta una KL de 0,05391, ligeramente superior. No se dispone de información sobre el proceso de entrenamiento original (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto multilingüe (el modelo base soporta múltiples idiomas; la evaluación de esta variante cubre inglés y coreano).
- Razonamiento y respuesta conversacional multi-turno, heredados del modelo base InternVL3.5.
- Capacidades de código y matemáticas del modelo base (no verificadas específicamente en esta variante cuantizada).
- Ejecución nativa en hardware Tenstorrent Tensix mediante tensix-runner (versión e4361257 o posterior).
- Descompresión a bf16 para su uso con Transformers y ecosistema Hugging Face estándar.
- No incluye capacidades de visión: la torre visual, el proyector e inputs de imagen/vídeo han sido eliminados.
- Soporte de tool calling y agentes: no confirmado en la información proporcionada para esta variante.

## Casos de uso

- Inferencia de texto en aceleradores Tenstorrent: despliegue de un modelo de 8B cuantizado a BFP4 sobre Blackhole o TT-QuietBox 2, aprovechando el formato de tiles nativo para minimizar overhead de conversión.
- Evaluación de hardware alternativo: comparación de latencia y throughput de Tenstorrent frente a GPU usando un modelo de referencia conocido y con métricas de fidelidad publicadas (KL 0,04864).
- Generación de texto multilingüe en inglés y coreano: el modelo fue evaluado en ambos idiomas, lo que lo hace adecuado para aplicaciones bilingües en esos mercados.
- Prototipado de asistentes conversacionales: al derivar de un modelo de chat con contexto multi-turno, sirve para construir demos de atención al cliente o asistentes internos sobre hardware de bajo consumo.
- Investigación en cuantización: la disponibilidad de la herramienta tensix-bfp-gptq y del checkpoint empaquetado permite reproducir y extender experimentos de BFP4 frente a GGUF Q4_K_M.
- Despliegue en entornos con restricciones de memoria: los 6,4 GB empaquetados permiten cargar el modelo en dispositivos con menos VRAM que un checkpoint bf16 de 8B (que rondaría los 16 GB).
- Conversión a bf16 para pipelines estándar: el comando de descompresión permite integrar el modelo en flujos de Transformers cuando no se dispone de hardware Tenstorrent.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL media a BF16 (BFP4 empaquetado) | 0,04864 |
| KL media a BF16 (GGUF Q4_K_M) | 0,05391 |
| Posiciones evaluadas para KL | 15.976 (inglés y coreano, plano y chat) |
| Tamano empaquetado BFP4 | 6,409 GB |
| Tamano GGUF Q4_K_M | 5,03 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor remite a BENCHMARKS.md del repositorio para la comparación completa, pero su contenido no se incluye en los datos proporcionados. Tampoco hay resultados de referencia en Blackhole (TT-QuietBox 2).

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent con arquitectura Tensix (Blackhole, TT-QuietBox 2). No está pensado para GPU convencionales en su formato empaquetado.
- Memoria: el checkpoint empaquetado ocupa 6,409 GB; la versión bf16 descomprimida requeriría aproximadamente 16 GB (8B parámetros a 2 bytes), estimación no confirmada en la información disponible.
- GPU consumer: no aplicable en formato Tensix; la variante GGUF Q4_K_M del mismo autor (5,03 GB) sí podría ejecutarse en GPU consumer con llama.cpp, aunque no se detalla en la información proporcionada.
- Despliegue: tensix-runner (versión e4361257 o posterior) para el formato nativo; tensix-bfp-gptq para descomprimir a bf16 y usar con Transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| InternVL3.5-8B-Tenstorrent-Tensix (este) | 8B | no disponible | BFP4 (bfloat4_b) | Apache 2.0 | Tenstorrent Tensix |
| InternVL3.5-8B-GGUF (Xylolabs) | 8B | no disponible | Q4_K_M | Apache 2.0 | CPU/GPU con llama.cpp |
| OpenGVLab/InternVL3_5-8B (base) | 8B | no disponible | bf16 | Apache 2.0 | GPU convencional |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de rendimiento frente a otros modelos de 8B en la información proporcionada.

## Limitaciones y advertencias

- Solo texto: la torre de visión, el proyector y las entradas de imagen o vídeo han sido eliminados; no puede procesar imágenes ni vídeo.
- Cuantización lossy: la KL media de 0,04864 frente a BF16 implica una degradación medible en la distribución de salida, que puede traducirse en errores en tareas sensibles a la precisión.
- Dependencia de hardware específico: el formato empaquetado requiere tensix-runner e4361257 o posterior y hardware Tensix; no es portable a GPU sin descompresión previa.
- Sin resultados en Blackhole: el autor indica que ningún folder del repo tiene resultados destacados en Blackhole todavía.
- Idiomas evaluados limitados: la métrica de fidelidad solo cubre inglés y coreano; el comportamiento en castellano no está verificado.
- Riesgo de alucinación: inherente al modelo base; la cuantización puede agravarlo en contextos largos o dominios especializados.
- Licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso NOTICE con los cambios realizados y respetar las condiciones del modelo base (Qwen3, también Apache 2.0).
- Sesgos: no se documentan sesgos específicos en la información proporcionada; se heredan los del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/InternVL3.5-8B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-8B
- Variante GGUF Q4_K_M: https://huggingface.co/Xylolabs/InternVL3.5-8B-GGUF
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Artículo InternVL3.5: https://arxiv.org/abs/2508.18265
- Benchmarks del autor: https://huggingface.co/Xylolabs/InternVL3.5-8B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/InternVL3.5-8B-Tenstorrent-Tensix/blob/main/LICENSE
