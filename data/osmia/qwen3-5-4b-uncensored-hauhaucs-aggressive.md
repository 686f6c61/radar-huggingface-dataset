# OSMIA/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive

## Resumen

Qwen3.5-4B-Uncensored-HauhauCS-Aggressive es un modelo de lenguaje de 4.205 millones de parametros (4B densos) publicado por el usuario OSMIA en Hugging Face, que constituye un re-upload del modelo original de HauhauCS, a su vez derivado de Qwen3.5-4B de Alibaba. Se trata de una variante "uncensored" en su version "Aggressive", en la que se ha eliminado el comportamiento de rechazo de peticiones (el autor declara 0/465 rechazos) sin modificar los datasets ni las capacidades del modelo base.

El modelo emplea una arquitectura hibrida que combina Gated DeltaNet (atencion lineal) con atencion softmax completa en una proporcion 3:1, con 32 capas y una ventana de contexto nativa de 262.000 tokens extensible a 1 millon mediante YaRN. Es nativamente multimodal (texto, imagen y video) y soporta prediccion multi-token (MTP).

Su relevancia actual radica en que ofrece un modelo de 4B con contexto muy largo, capacidades multimodales y soporte de 201 idiomas en formato GGUF, pensado para despliegue local en hardware de consumo, pero con la advertencia de que la eliminacion de rechazos implica riesgos de seguridad y cumplimiento que deben evaluarse antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Gated DeltaNet (atencion lineal) + atencion softmax completa, ratio 3:1 |
| Parametros totales | 4.205.751.296 (4B densos) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.000 tokens nativos; extensible a 1M con YaRN |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M (formato GGUF) |
| Idiomas soportados | 201 idiomas segun la model card; tags: en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (incluye mmproj BF16 de 645 MB para vision) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura hibrida de 32 capas que intercala capas de Gated DeltaNet (una forma de atencion lineal con estado recurrente) con capas de atencion softmax completa en proporcion 3:1. Esta combinacion permite manejar contextos de 262.000 tokens nativos con coste computacional reducido frente a un transformer de atencion completa pura, y puede extenderse a 1 millon de tokens mediante YaRN. El vocabulario es de 248.000 tokens y cubre 201 idiomas.

El modelo es nativamente multimodal, con un codificador de vision separado (archivo mmproj en BF16, 645 MB) que procesa imagenes y video. Tambien incorpora soporte de prediccion multi-token (MTP). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La variante de HauhauCS se describe como un ajuste de "uncensoring" sin cambios en los datasets ni en las capacidades del modelo original, orientado a eliminar los rechazos de peticiones; la version Aggressive aplica una eliminacion de rechazos mas agresiva que la variante Balanced (que el autor menciona como posible futura publicacion).

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto muy largo (262.000 tokens nativos).
- Razonamiento en modo "thinking" (por defecto) y modo no-thinking, con parametros de muestreo recomendados distintos para cada uno.
- Capacidades multimodales: entrada de imagen y video mediante el codificador de vision mmproj.
- Soporte multilingue declarado de 201 idiomas, con enfasis en ingles y chino.
- Prediccion multi-token (MTP) para acelerar la generacion.
- Comportamiento "uncensored" con 0/465 rechazos declarados por el autor.
- La model card no menciona explicitamente soporte de tool calling, function calling ni capacidades de agentes; no disponible.

## Casos de uso

- Asistente conversacional local con contexto largo: el modelo puede mantener conversaciones extensas o procesar documentos largos (hasta 262.000 tokens) en equipos de consumo gracias a las cuantizaciones Q4_K_M (2,6 GB) y Q6_K (3,3 GB).
- Analisis de imagenes y video en local: con el archivo mmproj BF16 (645 MB) cargado junto al GGUF principal en llama.cpp o LM Studio, el modelo puede describir imagenes o extraer informacion de fotogramas de video sin depender de APIs externas.
- Generacion de texto en ingles y chino: el vocabulario de 248.000 tokens y los 201 idiomas declarados lo hacen adecuado para tareas de traduccion, redaccion o resumen en entornos multilingues.
- Investigacion sobre alineacion y seguridad: la variante "uncensored" permite estudiar el comportamiento de modelos sin rechazos, comparar con el modelo base Qwen3.5-4B y analizar los efectos del ajuste de uncensoring.
- Prototipado de aplicaciones con razonamiento en modo thinking: los parametros recomendados (temperature=0.6, top_p=0.95, top_k=20) permiten obtener respuestas razonadas en tareas de matematicas o logica, siempre que se mantenga al menos 128K de contexto.
- Despliegue en entornos sin conexion: al distribuirse en GGUF y funcionar con llama.cpp, LM Studio, Jan o koboldcpp, es viable en estaciones de trabajo aisladas o con requisitos de privacidad estrictos.
- Evaluacion de arquitecturas hibridas: el modelo sirve como caso practico para medir el rendimiento de Gated DeltaNet frente a atencion completa en tareas de contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara "0/465 rechazos" como metrica de comportamiento, sin datos de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni overhead):
  - BF16 (7,9 GB): aproximadamente 8-10 GB de VRAM.
  - Q8_0 (4,2 GB): aproximadamente 5-6 GB de VRAM.
  - Q6_K (3,3 GB): aproximadamente 4-5 GB de VRAM.
  - Q4_K_M (2,6 GB): aproximadamente 3,5-4,5 GB de VRAM.
  - Vision: anadir 645 MB del mmproj BF16 si se usa entrada multimodal.
- GPU recomendadas: para BF16, GPUs de 12 GB o mas (RTX 3060 12GB, RTX 4070, RTX 4080, RTX 4090, A100, H100). Para Q4_K_M, cabe en GPUs de 6-8 GB (RTX 3060 6GB, RTX 4060, RTX 2070).
- Cabe en GPU de consumo: si, en cuantizaciones Q4_K_M y Q6_K en GPUs de 6-8 GB; en BF16 requiere al menos 12 GB.
- Opciones de despliegue: llama.cpp, LM Studio, Jan, koboldcpp (soporte reciente segun la model card); para produccion y alto throughput, el autor recomienda vLLM, SGLang o KTransformers.
- Latencia y throughput: no disponibles. La model card advierte que la arquitectura es nueva (publicada el 2026-03-02) y que el soporte en llama.cpp es muy reciente, por lo que conviene usar builds actualizadas.
- Nota sobre contexto: para preservar las capacidades de thinking se recomienda mantener al menos 128K de contexto, lo que incrementa el consumo de KV cache respecto a ventanas mas cortas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Uncensored-HauhauCS-Aggressive (este) | 4B densos | 262K (1M con YaRN) | Si (texto, imagen, video) | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-4B (base, Alibaba) | 4B densos | 262K (1M con YaRN) | Si | Apache 2.0 | Hugging Face |
| Qwen3.5-9B-Uncensored-HauhauCS-Aggressive | 9B densos | no disponible en la informacion | no disponible | no disponible | GGUF en Hugging Face (HauhauCS) |

La comparativa con modelos de otros fabricantes de tamano similar (por ejemplo, familias de 4B de Meta o Mistral) no esta disponible en la informacion proporcionada. Frente al modelo base Qwen3.5-4B, la diferencia principal es la eliminacion de rechazos; frente a la variante de 9B del mismo autor, el modelo de 4B requiere menos VRAM pero ofrece menos parametros.

## Limitaciones y advertencias

- Alucinacion: como cualquier modelo de 4B, tiene riesgo de generar informacion incorrecta, especialmente en tareas de conocimiento factual o contexto muy largo.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible; al derivar de Qwen3.5-4B, hereda los sesgos del modelo base y del dataset de entrenamiento, no detallado.
- Comportamiento "uncensored": la eliminacion de rechazos implica que el modelo puede generar contenido danino, ilegal o inseguro. No es apto para aplicaciones orientadas al publico sin filtros adicionales.
- Descargos residuales: el autor advierte que el modelo puede anadir ocasionalmente un descargo breve al final de una respuesta (por ejemplo, "esto es informacion general, no asesoramiento legal"), heredado del entrenamiento del modelo base; no es un rechazo, pero puede aparecer en produccion.
- Licencia: Apache 2.0 permite uso comercial, pero el uso comercial de una variante uncensored conlleva responsabilidad legal y de cumplimiento que debe evaluarse (especialmente en la UE).
- Soporte de runtime: la arquitectura es nueva (2026-03-02) y el soporte en llama.cpp es reciente; pueden aparecer incompatibilidades o errores en builds antiguas.
- Contexto: mantener menos de 128K tokens de contexto puede degradar las capacidades de thinking segun la model card.
- Idiomas: aunque se declaran 201 idiomas, la model card solo detalla ingles y chino; el rendimiento en castellano no esta verificado.
- Tool calling y agentes: no se documenta soporte; no asumir su disponibilidad sin pruebas.
- Reputacion del re-upload: el modelo es un re-upload de OSMIA de un modelo de HauhauCS; conviene verificar la integridad de los archivos y la procedencia antes de usarlo en produccion.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/OSMIA/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive
- Modelo original de HauhauCS: https://huggingface.co/HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive
- Variante de 9B: https://huggingface.co/HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive
- Repositorio de HauhauCS: https://huggingface.co/HauhauCS
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Discord del autor: https://discord.gg/hKrYsatX9X
