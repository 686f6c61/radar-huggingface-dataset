# summerAIO/Qwen3.8-27B-Longbook27-v2

## Resumen

Longbook 27 v2 (identificador `summerAIO/Qwen3.8-27B-Longbook27-v2`) es un modelo de lenguaje derivado de `Qwen/Qwen3.8-27B`, publicado por el usuario summerAIO, orientado a la comprensión y generación de documentos largos en inglés y japonés. Su característica principal es una arquitectura basada íntegramente en atención lineal del tipo Gated DeltaNet en las 64 capas del decodificador, mediante la clase personalizada `Qwen35GDN24ForCausalLM`.

El modelo cuenta con 27.072.285.696 parámetros en precisión BF16 (repositorio de 54,2 GB) y una longitud de contexto configurada de 262.144 tokens. Frente al modelo de origen, que combinaba 48 capas de atención lineal con 16 de atención completa, este checkpoint convierte las 16 capas de atención completa a lineal, de modo que las 64 capas son Gated DeltaNet. Esta conversión busca reducir el coste computacional y de memoria en secuencias muy largas.

La relevancia actual del modelo reside en su enfoque en contexto largo con una arquitectura de atención lineal pura y licencia Apache-2.0, lo que permite experimentación y despliegue comercial. No obstante, el autor no publica benchmarks de calidad ni de contexto largo, y advierte que la longitud configurada no equivale a una longitud efectiva verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con Gated DeltaNet (atención lineal) en las 64 capas; clase `Qwen35GDN24ForCausalLM` |
| Parametros totales | 27.072.285.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (valor de configuración, no verificado como contexto efectivo) |
| Tipos de cuantizacion | BF16 nativo; 4-bit NF4 con bitsandbytes (ejemplo oficial); otras cuantizaciones no documentadas |
| Idiomas soportados | inglés (en) y japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), con código personalizado (`custom_code`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 64 capas con dimensión oculta de 5.120 y dimensión FFN de 17.408. Todas las capas emplean Gated DeltaNet, una atención lineal con estado recurrente que sustituye la atención completa; la configuración declara 16 cabezas lineales de clave y 48 de valor, con dimensión de cabeza de 128 en ambos casos. El vocabulario es de 248.320 tokens. La arquitectura requiere `trust_remote_code=True` y admite kernels acelerados opcionales (`flash-linear-attention` y `causal-conv1d`).

El autor no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF, DPO o ajuste supervisado. La información disponible indica únicamente que el modelo deriva de `Qwen/Qwen3.8-27B` y que la modificación principal es la conversión de las 16 capas de atención completa a atención lineal, lo que da lugar al layout actual de 64 capas lineales y 0 de atención completa. La plantilla de chat acepta el parámetro `enable_thinking`, lo que sugiere la presencia de un modo de razonamiento heredado del modelo base, aunque no se detalla su funcionamiento.

## Capacidades

- Generación de texto y continuación de texto largo en inglés y japonés.
- Resumen de documentos extensos: libros, artículos y informes, según el uso previsto declarado.
- Respuesta a preguntas fundamentada en un documento proporcionado en el contexto.
- Contexto configurado de 262.144 tokens para entradas muy largas.
- Plantilla de chat conversacional con soporte del parámetro `enable_thinking` para activar o desactivar un modo de razonamiento (no documentado en detalle).
- Decodificación greedy documentada en el ejemplo oficial (resúmenes deterministas con `do_sample=False`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Resumen de libros y manuscritos largos: el modelo puede procesar documentos completos de hasta 262.144 tokens en una sola pasada y generar un resumen con `max_new_tokens` acotado, lo que evita pipelines de troceado y agregación.
- Question answering sobre documentación técnica: cargando un manual o una especificación en el contexto, el modelo responde preguntas concretas sin necesidad de un sistema RAG externo, aunque las respuestas deben validarse contra la fuente.
- Análisis de informes financieros o legales en japonés: el soporte nativo de japonés permite resumir y extraer cláusulas de documentos extensos en ese idioma.
- Generación de contenido largo en inglés: continuación coherente de textos narrativos o técnicos gracias a la ventana de contexto extendida.
- Procesamiento de actas y transcripciones: resumen de reuniones o entrevistas extensas en una sola inferencia, con decodificación greedy para resultados reproducibles.
- Despliegue en una única GPU de 24 GB: con cuantización 4-bit NF4 (unos 17 GB estimados) puede ejecutarse en tarjetas consumer de gama alta, lo que facilita prototipos y entornos de investigación con presupuesto limitado.
- Evaluación de arquitecturas de atención lineal: sirve como banco de pruebas para comparar Gated DeltaNet frente a atención completa en tareas de contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no incluye comparación cuantitativa de calidad entre v1 y v2 ni benchmarks de contexto largo.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 54 GB para los pesos; requiere además memoria para activaciones y buffers de ejecución.
- VRAM estimada en 4-bit NF4: aproximadamente 17 GB para los pesos, según la estimación del autor (no medida como pico real).
- GPU recomendadas: A100 80 GB o H100 para BF16; RTX 4090 (24 GB) o similares para 4-bit NF4.
- Cabe en GPU consumer: sí, en 4-bit NF4 dentro de 24 GB; en BF16 no cabe en tarjetas consumer habituales.
- El modelo debe mantenerse en una sola GPU: el autor documenta que el offloading a CPU no está soportado con la configuración actual de kernels personalizados.
- Opciones de despliegue: `transformers` con `accelerate` y `bitsandbytes`; kernels opcionales `flash-linear-attention` y `causal-conv1d`. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| Longbook 27 v2 (este modelo) | 27,1 B | 262.144 configurados | Gated DeltaNet en 64 capas | Apache-2.0 | Sin benchmarks publicados |
| Qwen/Qwen3.8-27B (modelo base) | no disponible en la información | no disponible | 48 capas lineales + 16 de atención completa | no disponible en la información | Fuente declarada del checkpoint |
| Alternativas de contexto largo de ~27B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría; los datos del modelo base no están detallados en la información proporcionada.

## Limitaciones y advertencias

- El autor no publica benchmarks de calidad ni de contexto largo; la ventana de 262.144 tokens es un valor de configuración y no una longitud efectiva verificada.
- Riesgo de alucinación: la model card advierte que las respuestas pueden incluir detalles no respaldados por el documento u omitir información relevante; es necesario validar contra la fuente.
- Requiere `trust_remote_code=True` para cargar la arquitectura personalizada; conviene revisar el código del repositorio y fijar una `revision` concreta para despliegues reproducibles.
- El offloading a CPU no está soportado según la documentación actual, lo que limita el despliegue a una única GPU con memoria suficiente.
- Idiomas limitados a inglés y japonés; no se declara soporte de castellano.
- Las estimaciones de memoria proceden de la model card anterior y no son garantías de VRAM pico medida.
- Licencia Apache-2.0 declarada en los metadatos, pero el autor remite a la licencia del modelo de origen y a sus términos aplicables; conviene verificar la compatibilidad para uso comercial.
- No hay información sobre sesgos, datos de entrenamiento ni procesos de alineación, lo que dificulta evaluar riesgos específicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/summerAIO/Qwen3.8-27B-Longbook27-v2
- Archivos del modelo: https://huggingface.co/summerAIO/Qwen3.8-27B-Longbook27-v2/tree/main
- Configuración: https://huggingface.co/summerAIO/Qwen3.8-27B-Longbook27-v2/blob/main/config.json
- Modelo base declarado: `Qwen/Qwen3.8-27B` (sin URL verificada en la información proporcionada)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
