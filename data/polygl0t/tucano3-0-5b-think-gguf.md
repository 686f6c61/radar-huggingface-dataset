# Polygl0t/Tucano3-0.5B-Think-GGUF

## Resumen

Tucano3-0.5B-Think-GGUF es la distribucion en formato GGUF del checkpoint de razonamiento Tucano3-0.5B-Think, desarrollado por Polyglot (University of Bonn). Se trata de un transformer decoder-only de 493.142.016 parametros (arquitectura Qwen3ForCausalLM) afinado mediante SFT sobre aproximadamente 3,1 millones de conversaciones de razonamiento y posterior optimizacion de preferencias con APO sobre unas 339.000 parejas. El modelo genera una traza de razonamiento en portugues antes de la respuesta final, lo que lo convierte en una opcion orientada a un publico lusoparlante.

Su relevancia practica reside en tres factores: un tokenizador disenado especificamente para portugues, una ventana de contexto de 32.768 tokens y una licencia Apache 2.0 sin restricciones comerciales. Al estar publicado en GGUF (BF16, Q8_0 y Q4_K_M), puede ejecutarse en llama.cpp y aplicaciones compatibles, incluyendo equipos de consumo, con el archivo Q4_K_M ocupando solo 309 MB.

El repositorio contiene unicamente las conversiones GGUF; los pesos originales en BF16 residen en Tucano3-0.5B-Think y existe tambien una variante FP8 para vLLM en GPUs con soporte nativo de FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3ForCausalLM) |
| Parametros totales | 493.142.016 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (RoPE lineal, factor 4, rope_theta = 1.000.000) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M |
| Idiomas soportados | Portugues (principal), ingles, codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Detalles adicionales de arquitectura: 28 capas, hidden size de 1.024, MLP de 3.072, 16 cabezas de query y 8 de KV (GQA), dimension de cabeza 128, atencion completa en todas las capas, vocabulario de 51.440 tokens con embeddings de entrada y salida compartidos.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con atencion completa en las 28 capas y GQA (16 cabezas de query, 8 de KV). El tokenizador Tucano, de 51.440 tokens, esta disenado con foco en portugues para lograr una tokenizacion mas eficiente en ese idioma que tokenizadores genericos. La ventana de contexto de 32.768 tokens se consigue mediante escalado lineal de RoPE con factor 4 y rope_theta de 1.000.000.

El entrenamiento parte de Tucano3-0.5B-Base y se divide en dos fases: SFT sobre aproximadamente 3,1 millones de conversaciones de razonamiento (dataset Polygl0t/gigaverbo-v3-sft) y optimizacion de preferencias con APO sobre unas 339.000 parejas (dataset Polygl0t/gigaverbo-v3-preferences). El modelo emplea etiquetas think para delimitar la traza de razonamiento, que se genera en portugues antes de la respuesta. El razonamiento esta activado por defecto y no existe un interruptor para desactivarlo. La plantilla de chat es de estilo ChatML (`<|im_start|>role ... <|im_end|>`), y el prompt de generacion termina en `<|im_start|>assistant\n` seguido de la apertura de la etiqueta think, de modo que la traza se inicia automaticamente.

## Capacidades

- Generacion de texto conversacional en portugues e ingles, con foco en portugues.
- Razonamiento multi-paso mediante traza explicita en portugues delimitada por etiquetas think, activada por defecto.
- Seguimiento de instrucciones tras SFT y ajuste de preferencias con APO.
- Generacion de codigo (el modelo declara codigo entre sus dominios, aunque el enfasis es el portugues).
- Tokenizacion eficiente para portugues gracias al tokenizador Tucano.
- Contexto largo de hasta 32.768 tokens para conversaciones y documentos extensos.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Chat en portugues de bajo coste: el modelo puede atender conversaciones multi-turno en portugues con hasta 32.768 tokens de contexto, ejecutandose en CPU o GPU de consumo gracias a los 309 MB del archivo Q4_K_M.
- Asistentes educativos en portugues: la traza de razonamiento en portugues permite mostrar al usuario el paso a paso de una explicacion, util en tutoria de matematicas o logica elemental.
- Clasificacion y extraccion de informacion en documentos largos en portugues: la ventana de 32.768 tokens permite procesar contratos, articulos o informes completos sin fragmentacion agresiva.
- Prototipado rapido en llama.cpp: al ser un GGUF de 309-989 MB, sirve para validar pipelines de inferencia local antes de escalar a modelos mayores.
- Generacion de codigo asistida en entornos con recursos limitados: el modelo puede producir fragmentos de codigo y explicaciones en portugues para desarrolladores lusoparlantes.
- Resumen y reescritura de texto en portugues: con la tokenizacion eficiente del tokenizador Tucano, el coste por token en portugues es menor que con tokenizadores genericos.
- Evaluacion de tecnicas de razonamiento: al publicar logs de entrenamiento por paso y usar etiquetas think, es util como banco de pruebas academico para estudiar SFT y APO en modelos pequenos.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluacion en BF16 sobre nueve benchmarks en portugues para la familia Tucano3 think (columnas 0.5B, 1.5B y siguientes). En la informacion proporcionada solo se dispone de las cabeceras de columna y la nota de que la media es la media aritmetica de los nueve benchmarks; los valores numericos por benchmark no estan disponibles en el extracto. Los archivos GGUF de este repositorio no fueron reevaluados por separado.

No se han publicado resultados de benchmarks completos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB con Q4_K_M (309 MB), 0,5 GB con Q8_0 (527 MB) y 1,0 GB con BF16 (989 MB), mas overhead de contexto KV.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien cabe en GPUs de gama baja e incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 1-2 GB de VRAM libre, y en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp y aplicaciones compatibles con GGUF (Ollama, LM Studio, kobold.cpp, entre otras). Para la variante BF16 original, Transformers y vLLM; para la variante FP8, vLLM en GPUs con soporte nativo de FP8.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tucano3-0.5B-Think-GGUF | 493 M | 32.768 | Apache 2.0 | GGUF (BF16, Q8_0, Q4_K_M) | Razonamiento en portugues, tokenizador para portugues |
| Tucano3-0.5B-Think | 493 M | 32.768 | Apache 2.0 | BF16 | Checkpoint original, para Transformers y vLLM |
| Tucano3-0.5B-Think-FP8 | 493 M | 32.768 | Apache 2.0 | FP8 | Para vLLM en GPUs con FP8 nativo |
| Tucano3-1.5B-Think | no disponible | no disponible | no disponible | no disponible | Version mayor de la misma familia, aparece en la tabla de evaluacion |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El razonamiento esta activado por defecto y no puede desactivarse; esto incrementa el numero de tokens generados por respuesta y el coste de inferencia.
- La traza de razonamiento se genera en portugues, lo que puede resultar menos adecuado para tareas puramente en ingles.
- Modelo de 493 millones de parametros: la capacidad de razonamiento y de conocimiento factual es limitada en comparacion con modelos de mayor tamano; riesgo de alucinacion elevado en preguntas factuales.
- El enfasis en portugues implica un rendimiento potencialmente inferior en otros idiomas distintos del portugues y el ingles.
- Los benchmarks publicados corresponden al checkpoint BF16 original; las conversiones GGUF no se reevaluaron, por lo que puede haber pequenas diferencias de calidad en Q8_0 y Q4_K_M.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero no se documentan clausulas especificas de uso responsable en la informacion disponible.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines que requieran llamadas a funciones.
- El modelo se creo y actualizo en diciembre de 2026 segun los metadatos del Hub; con 0 descargas y 0 likes, no hay evidencia publica de adopcion ni de incidencias reportadas por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Polygl0t/Tucano3-0.5B-Think-GGUF
- Checkpoint BF16 original: https://huggingface.co/Polygl0t/Tucano3-0.5B-Think
- Variante FP8: https://huggingface.co/Polygl0t/Tucano3-0.5B-Think-FP8
- Modelo base: https://huggingface.co/Polygl0t/Tucano3-0.5B-Base
- Logs de entrenamiento: https://huggingface.co/Polygl0t/Tucano3-0.5B-Think/tree/main/logs
- Dataset SFT: https://huggingface.co/datasets/Polygl0t/gigaverbo-v3-sft
- Dataset de preferencias: https://huggingface.co/datasets/Polygl0t/gigaverbo-v3-preferences
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper (arXiv 2603.03543): https://arxiv.org/abs/2603.03543
