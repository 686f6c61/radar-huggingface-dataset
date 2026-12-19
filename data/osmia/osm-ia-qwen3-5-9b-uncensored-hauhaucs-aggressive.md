# OSMIA/OSM-IA-Qwen3.5-9B-Uncensored-HauhauCS-Aggressive

## Resumen

OSM-IA-Qwen3.5-9B-Uncensored-HauhauCS-Aggressive es una re-subida (reupload) en formato GGUF del modelo Qwen3.5-9B-Uncensored-HauhauCS-Aggressive publicado por HauhauCS, a su vez una derivacion "sin censura" del modelo base Qwen/Qwen3.5-9B de Alibaba. El autor de esta ficha en Hugging Face es OSMIA, que redistribuye los pesos cuantizados sin cambios respecto al original de HauhauCS. El objetivo declarado es eliminar los rechazos (refusals) del modelo base manteniendo intactas sus capacidades, con una variante "aggressive" que aplica una eliminacion de rechazos mas agresiva que la variante balanced.

El modelo base Qwen3.5-9B es un transformer denso de 9B parametros (8.953.803.264 segun metadatos del Hub) con una arquitectura hibrida que combina Gated DeltaNet (atencion lineal) y atencion softmax completa en proporcion 3:1, 32 capas, contexto nativo de 262K tokens extensible a 1M con YaRN, soporte multimodal nativo (texto, imagen y video) y un vocabulario de 248K tokens. Es relevante para desarrolladores que necesitan un modelo local de ~9B con contexto muy largo, capacidades de vision y sin filtros de rechazo, desplegable en llama.cpp, LM Studio o vLLM.

La ficha se centra en los datos disponibles de la model card y los metadatos del Hub; muchos detalles tecnicos del proceso de "uncensoring" no estan documentados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido: Gated DeltaNet (atencion lineal) + atencion softmax completa, ratio 3:1, 32 capas |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262K tokens nativos; extensible a 1M con YaRN |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M (GGUF); encoder de vision mmproj en BF16 |
| Idiomas soportados | Ingles, chino y multilingue (la model card cita 201 idiomas en el modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, LM Studio, Jan, koboldcpp); tamano del repo 41.4 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-9B: un transformer denso de 32 capas con atencion hibrida que alterna Gated DeltaNet (una forma de atencion lineal con estado recurrente) y atencion softmax completa en proporcion 3:1. Esta combinacion reduce el coste computacional del contexto largo respecto a un transformer de atencion completa pura, manteniendo el contexto nativo de 262K tokens y la posibilidad de extenderlo a 1M mediante YaRN. El modelo es nativamente multimodal (texto, imagen y video) mediante un encoder de vision separado (archivo mmproj), y soporta multi-token prediction (MTP). El vocabulario es de 248K tokens y el modelo base cubre 201 idiomas segun la model card.

El proceso de "uncensoring" aplicado por HauhauCS no esta documentado en detalle en la informacion disponible: la model card afirma "0/465 refusals" y "no changes to datasets or capabilities", es decir, que no se modificaron datasets ni capacidades, solo se eliminaron los rechazos. La variante "aggressive" aplica una eliminacion de rechazos mas agresiva que una hipotetica variante balanced. No se especifican datos de entrenamiento, numero de tokens, ni si hubo RLHF o DPO en el modelo base, ya que esa informacion no esta en la model card proporcionada. La model card advierte que el modelo puede anadir ocasionalmente un breve descargo de responsabilidad al final de una respuesta (por ejemplo, "esto es informacion general, no asesoria legal"), heredado del entrenamiento del modelo base, sin que ello constituya un rechazo.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Modo de razonamiento ("thinking mode") activado por defecto, con parametros de muestreo recomendados distintos al modo no-thinking.
- Capacidades de vision: entrada de imagenes y video mediante el encoder mmproj.
- Soporte multilingue (ingles, chino y, segun el modelo base, hasta 201 idiomas).
- Contexto largo de 262K tokens (extensible a 1M con YaRN), util para documentos extensos y conversaciones largas.
- Multi-token prediction (MTP) para acelerar la generacion.
- Sin rechazos (0/465 refusals segun el autor), con la advertencia de posibles descargos de responsabilidad al final de algunas respuestas.
- No se documenta explicitamente soporte de tool calling, function calling ni agentes en la informacion disponible; al derivar del Qwen3.5-9B base, es probable que herede las capacidades del original, pero no se confirma en la model card.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (262K tokens) gracias a su ventana extendida y su arquitectura hibrida de atencion lineal, que reduce el coste de mantener historiales extensos.
- Analisis de documentos extensos: con 262K tokens de contexto nativo (1M con YaRN), es adecuado para resumir, extraer informacion o responder preguntas sobre contratos, informes o libros completos en una sola pasada.
- Procesamiento de imagenes y video: el encoder mmproj permite describir imagenes, extraer texto de capturas o analizar fotogramas de video en pipelines locales con llama.cpp o LM Studio.
- Generacion de codigo en local: al ser un modelo de ~9B desplegable en GGUF, puede integrarse en editores o pipelines de CI/CD en entornos sin acceso a la nube, aunque el soporte de tool calling no esta confirmado en la informacion disponible.
- Investigacion sobre alineacion y censura: la variante "aggressive" con 0/465 rechazos es util para estudiar el comportamiento de modelos sin filtros de seguridad y comparar con el modelo base.
- Asistentes multilingues: el soporte de 201 idiomas del modelo base permite desplegar asistentes en ingles, chino y otros idiomas con un unico modelo local.
- Prototipado rapido en consumer GPU: las cuantizaciones Q4_K_M (5.3 GB) y Q6_K (6.9 GB) permiten ejecutar el modelo en GPUs de consumo con 8-12 GB de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo afirma "0/465 refusals" y "zero capability loss", sin cifras de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): BF16 ~17 GB; Q8_0 ~8.9 GB; Q6_K ~6.9 GB; Q4_K_M ~5.3 GB; el encoder de vision mmproj en BF16 ocupa ~880 MB adicionales si se usa vision.
- GPU recomendadas: para BF16, A100 40GB, H100 o RTX 4090 (24 GB); para Q8_0, RTX 4090 o RTX 3090 (24 GB); para Q6_K y Q4_K_M, GPUs de consumo con 8-12 GB de VRAM (RTX 4070, RTX 3060 12GB, etc.).
- Cabe en consumer GPU: si, en cuantizaciones Q6_K y Q4_K_M con GPUs de 8-12 GB; Q8_0 requiere ~10-12 GB efectivos contando overhead.
- Opciones de despliegue: llama.cpp, LM Studio, Jan, koboldcpp (segun la model card); para produccion y alto throughput, vLLM, SGLang o KTransformers (recomendacion de los autores de Qwen). La model card advierte que la arquitectura es nueva (liberada el 2026-03-02) y que el soporte en llama.cpp es reciente, por lo que se requiere una build actualizada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OSM-IA-Qwen3.5-9B-Uncensored-HauhauCS-Aggressive | ~9B denso | 262K (1M con YaRN) | Si (texto, imagen, video) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-9B (modelo base) | ~9B denso | 262K (1M con YaRN) | Si | Apache 2.0 | Hugging Face (pesos originales) |
| HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive (original) | ~9B denso | 262K (1M con YaRN) | Si | Apache 2.0 | GGUF en Hugging Face |
| HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive | ~4B denso | No disponible | No disponible | Apache 2.0 | GGUF en Hugging Face |

La diferencia principal entre esta ficha y el modelo base Qwen3.5-9B es la eliminacion de rechazos; respecto al original de HauhauCS, esta es una re-subida sin cambios declarados. No se dispone de datos de benchmarks para comparar el rendimiento numerico con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo "uncensored", es probable que reproduzca sesgos y contenido sensible sin filtros, lo que exige evaluacion propia antes de uso en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como cualquier modelo generativo de ~9B, puede alucinar hechos, citas o codigo.
- Limitaciones de contexto o idioma: la model card recomienda mantener al menos 128K de contexto para preservar las capacidades de razonamiento ("thinking"); el soporte multilingue de 201 idiomas proviene del modelo base y no esta verificado en esta variante.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y la variante uncensored pueden estar sujetos a las condiciones de uso de Qwen; la licencia Apache 2.0 no exime de responsabilidad por el contenido generado.
- Caveats para produccion: la arquitectura es nueva (2026-03-02) y el soporte en llama.cpp es reciente, por lo que se requiere una build actualizada; el modelo puede anadir descargos de responsabilidad al final de algunas respuestas; no se documenta soporte de tool calling ni de agentes; el repo ocupa 41.4 GB por incluir multiples cuantizaciones; la model card esta parcialmente en arabe y mezcla informacion del autor original con la re-subida.
- La variante "aggressive" aplica una eliminacion de rechazos mas agresiva que la "balanced", lo que puede aumentar el riesgo de generar contenido inapropiado en contextos sensibles.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/OSMIA/OSM-IA-Qwen3.5-9B-Uncensored-HauhauCS-Aggressive
- Modelo original de HauhauCS: https://huggingface.co/HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive
- Variante 4B de HauhauCS: https://huggingface.co/HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive
- Perfil de HauhauCS: https://huggingface.co/HauhauCS
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Discord del autor original: https://discord.gg/hKrYsatX9X
