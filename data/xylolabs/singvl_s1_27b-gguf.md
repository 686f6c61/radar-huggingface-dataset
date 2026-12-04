# Xylolabs/SingVL_S1_27B-GGUF

## Resumen

SingVL S1 27B GGUF es la versión cuantizada en formato GGUF del modelo multimodal SingVL S1 27B, desarrollado originalmente por inclusionAI a partir de la arquitectura Qwen3.5-27B. Este repositorio, publicado por Xylolabs, ofrece los pesos en tres niveles de cuantización (Q4_K_M, Q6_K y Q8_0) junto con un proyector de visión en F16, lo que permite ejecutar el modelo en hardware de consumo mediante llama.cpp. El modelo está diseñado específicamente como un "modelo de decisión multimodal": responde preguntas con nombre sobre texto o JSON y hasta cuatro imágenes, puntuando etiquetas candidatas en la última posición de entrada.

La relevancia de esta ficha radica en que traduce un modelo de decisión propietario en un formato abierto y ejecutable localmente, con licencia Apache 2.0 y métricas de fidelidad frente al decodificador BF16 original. El modelo cuenta con 26.895.998.464 parámetros (aproximadamente 27B) y una ventana de contexto que el autor documenta hasta 32K tokens en configuraciones de hardware de gama alta, aunque las pruebas de precisión se realizaron con contextos de hasta 65.536 tokens en texto.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación muy reciente (creada el 4 de diciembre de 2026). A pesar de ello, la documentación técnica es detallada y proporciona tablas de precisión, requisitos de hardware y comandos de ejecución, lo que lo convierte en una opción evaluable para desarrolladores que necesiten un modelo multimodal de decisión ejecutable en local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en Qwen3.5-27B, con atención bidireccional completa y Gated DeltaNet (GDN) causal |
| Parámetros totales | 26.895.998.464 (aproximadamente 27B) |
| Parámetros activos | No disponible (no es un modelo MoE según la información proporcionada) |
| Longitud de contexto | Hasta 32K tokens en configuraciones de hardware documentadas; pruebas de precisión con hasta 65.536 tokens en texto y 10.000 en visión |
| Tipos de cuantización | Q4_K_M, Q6_K, Q8_0 (decodificador); proyector de visión en F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con archivo imatrix y proyector mmproj en F16 |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-27B y adopta una arquitectura híbrida que combina atención bidireccional completa con Gated DeltaNet (GDN) causal. Esta combinación está orientada a tareas de decisión: cada pregunta se codifica como un prompt completo y el modelo puntúa las etiquetas candidatas en la última posición de entrada. La atención bidireccional permite que el modelo considere el contexto completo de la pregunta y las imágenes, mientras que el componente GDN causal aporta eficiencia en la generación y el procesamiento secuencial.

El modelo está especializado en tres modos de decisión: "Choice" (selecciona una opción y devuelve una probabilidad por candidato), "Noul" (devuelve la probabilidad de que una proposición sí/no sea verdadera) y "Score" (puntúa la entrada contra 2-10 niveles ordenados y devuelve la probabilidad de cada nivel y el nivel esperado). El repositorio GGUF omite el componente MTP (Multi-Token Prediction) y el Decision Index requiere el checkpoint original y su código de inferencia, según indica la model card. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La cuantización se realizó con una importance matrix (imatrix) de 27.341 MB, y el proyector de visión se mantiene en F16 (0.928 GB) para preservar la calidad multimodal. El modelo requiere llama.cpp b7990 o superior para entrada de texto e imagen.

## Capacidades

- Generación de texto y razonamiento sobre preguntas con nombre (named questions) en formato texto o JSON.
- Procesamiento multimodal: acepta hasta cuatro imágenes junto con el texto de entrada.
- Modo "Choice": selecciona una opción entre candidatos y devuelve una probabilidad para cada uno.
- Modo "Noul": evalúa la veracidad de proposiciones sí/no con una probabilidad asociada.
- Modo "Score": puntúa entradas en escalas ordinales de 2 a 10 niveles, devolviendo probabilidad por nivel y nivel esperado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidad especial: modelo de decisión con puntuación probabilística de etiquetas candidatas, no un generador de texto libre convencional.

## Casos de uso

- Clasificación multimodal de documentos: el modelo puede recibir una imagen de un formulario o factura junto con una pregunta de opción múltiple ("¿qué tipo de documento es?") y devolver la probabilidad de cada categoría, útil en pipelines de digitalización y triaje documental.
- Moderación de contenido con imágenes: usando el modo "Noul", se puede plantear una proposición como "¿esta imagen contiene contenido violento?" y obtener una probabilidad calibrada para umbrales de decisión configurables.
- Evaluación de calidad en atención al cliente: el modo "Score" permite puntuar interacciones (texto o capturas de pantalla) en una escala de 2 a 10 niveles, devolviendo la distribución de probabilidad y el nivel esperado para priorizar revisiones humanas.
- Verificación de coherencia imagen-texto: dado un par imagen-descripción, el modelo puede evaluar si la descripción es correcta mediante preguntas sí/no, adecuado para control de calidad en catálogos de e-commerce.
- Sistemas de recomendación con justificación probabilística: el modo "Choice" permite seleccionar entre varias opciones (productos, rutas, respuestas) y obtener una probabilidad por candidato, lo que facilita la trazabilidad de la decisión.
- Investigación en evaluación de modelos: el Decision Index público (74,50 en texto y 84,496 en visión) y la disponibilidad de pesos GGUF permiten reproducir y comparar el comportamiento del modelo en entornos locales sin depender de APIs externas.
- Despliegue en edge computing: al caber en una RTX 4090 con cuantización Q4_K_M (16.817 GB) y contexto de 16K, el modelo puede ejecutarse en estaciones de trabajo locales para tareas de decisión sensible a la latencia sin conexión a la nube.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización frente al decodificador BF16 original, no benchmarks estándar como MMLU o HumanEval. Se presentan a continuación:

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Q4_K_M | 16.817 GB | 0.036781 | 94.407% | 0.020147 | 93.618% | 0.018942 | 95.343% | 2/2 |
| Q6_K | 22.083 GB | 0.011689 | 97.436% | 0.003349 | 97.775% | 0.002990 | 98.137% | 2/2 |
| Q8_0 | 28.596 GB | 0.007702 | 98.490% | 0.001606 | 98.716% | 0.001278 | 98.843% | 2/2 |

Además, el modelo base reporta un Decision Index público de 0.3 con 74,50 en el panel de texto (140.178 solicitudes completadas, 0 errores de inferencia) y 84,496 en el panel de visión (12.210 solicitudes completadas, 0 errores). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M requiere aproximadamente 16.817 GB para el decodificador más 0.928 GB del proyector de visión; Q6_K, 22.083 GB + 0.928 GB; Q8_0, 28.596 GB + 0.928 GB.
- GPU recomendadas según la model card:
  - RTX 4090 / RTX 3090 (24 GB): Q4_K_M con contexto de 16K.
  - RTX 5090 (32 GB): Q6_K con contexto de 32K.
  - RTX 6000 Ada o 2 x 24 GB (48 GB): Q8_0 con contexto de 32K.
  - H100 (80 GB), H200 (141 GB), B200 (192 GB), B300 (288 GB): Q8_0 con contexto de 32K.
  - RTX PRO 6000 Blackwell (96 GB): Q8_0 con contexto de 32K.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con Q4_K_M y en RTX 5090 con Q6_K.
- Opciones de despliegue: llama.cpp (versión b7990 o superior), con llama-cli para texto y llama-mtmd-cli para imagen. No se mencionan vLLM, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible en la información proporcionada.
- Sistemas con memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB), Mac Studio M5 Ultra (256 GB y 512 GB) con Q8_0 y contexto de 32K.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (modelos de decisión multimodal con pesos abiertos) en la información proporcionada. El modelo base es SingVL S1 27B de inclusionAI, y no se han identificado alternativas directas con las que comparar parámetros, contexto, rendimiento, licencia y disponibilidad. Se indica "no disponible".

## Limitaciones y advertencias

- El repositorio GGUF omite el componente MTP (Multi-Token Prediction) y el Decision Index requiere el checkpoint original y su código de inferencia, por lo que no todas las funcionalidades del modelo base están disponibles en esta versión cuantizada.
- El modelo está diseñado para tareas de decisión con etiquetas candidatas, no como un generador de texto libre convencional; su uso fuera de ese paradigma puede producir resultados no representativos.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación o limitaciones idiomáticas en la documentación proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE para atribuciones y modificaciones.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad; se recomienda evaluar su comportamiento en el caso de uso concreto antes de desplegarlo en producción.
- La longitud de contexto documentada en las configuraciones de hardware es de hasta 32K tokens, aunque las pruebas de precisión usaron hasta 65.536 tokens en texto; el rendimiento real puede degradarse con contextos muy largos.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan comparar el modelo con alternativas de forma objetiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/SingVL_S1_27B-GGUF
- Modelo base: https://huggingface.co/inclusionAI/SingVL_S1_27B
- Model card del modelo base (pinneada): https://huggingface.co/inclusionAI/SingVL_S1_27B/blob/d8282123fdb9a345767477a676bd1e53faded594/README.md
- Código de inferencia del modelo base: https://huggingface.co/inclusionAI/SingVL_S1_27B/tree/d8282123fdb9a345767477a676bd1e53faded594/inference
- Repositorio de llama.cpp (release b7990): https://github.com/ggml-org/llama.cpp/releases/tag/b7990
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Apache 2.0: https://huggingface.co/Xylolabs/SingVL_S1_27B-GGUF/blob/main/LICENSE
- Archivo NOTICE: https://huggingface.co/Xylolabs/SingVL_S1_27B-GGUF/blob/main/NOTICE
