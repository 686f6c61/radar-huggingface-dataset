# Xylolabs/KORMo-Web-11B-MLX-4bit

## Resumen

KORMo-Web-11B-MLX-4bit es una cuantización de 4 bits del modelo de lenguaje KORMo-Web-11B, publicada por Xylolabs y convertida al formato MLX para su uso con la librería `mlx-lm` en hardware Apple Silicon. El modelo original es un decoder de estilo Llama con 10,76 mil millones de parámetros, orientado a generación de texto conversacional en coreano e inglés, y forma parte del proyecto KORMo-VL (que incluye una torre de visión que esta conversión deja fuera deliberadamente). La relevancia de esta ficha radica en que permite ejecutar un modelo de casi 11B parámetros en equipos Mac con memoria unificada, a cambio de una pérdida de precisión controlada y documentada.

El modelo base, KORMo-VL/KORMo-Web-11B, no está descrito en detalle en la información disponible más allá de su arquitectura de decoder estilo Llama y su tamaño. Esta conversión concreta es relevante para desarrolladores que trabajan en el ecosistema Apple y necesitan desplegar un modelo conversacional multilingüe (coreano e inglés) localmente, sin depender de GPU NVIDIA ni de servicios en la nube.

La versión 4-bit ocupa 6,56 GB en disco, frente a los 11,43 GB de la variante 8-bit del mismo autor, y el autor publica métricas de divergencia KL y acuerdo top-1 frente al modelo en BF16 para justificar la elección de cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama (transformer) |
| Parámetros totales | 10,76 mil millones |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 128K según la tabla de hardware del autor; 64K en configuraciones de 36 GB |
| Tipos de cuantización | 4-bit (esta versión); existe variante 8-bit del mismo autor |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`, no GGUF) |

## Arquitectura y entrenamiento

El modelo base es un decoder transformer de estilo Llama con 10,76 mil millones de parámetros. La conversión a MLX 4-bit conserva únicamente los pesos del modelo de lenguaje y elimina la torre de visión y el proyector de imágenes del modelo original KORMo-VL, por lo que esta variante es exclusivamente de texto. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación.

La innovación técnica de esta publicación no reside en la arquitectura, sino en el proceso de cuantización: el autor documenta métricas de fidelidad frente al modelo en BF16 mediante divergencia KL y acuerdo top-1 en tres conjuntos de evaluación (WikiText-2, chat y texto largo). Además, la model card indica que el 2 de diciembre de 2026 se reemplazaron los pesos de 4 bits, mejorando la KL en WikiText-2 de 0,0907 a 0,0482 y en chat de 0,1341 a 0,1016.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Razonamiento y respuesta multi-turno (pipeline `text-generation`, tag `conversational`).
- Ejecución local en Apple Silicon mediante `mlx-lm` (versión 0.32.2 indicada por el autor).
- Modo chat interactivo mediante `mlx_lm.chat`.
- Generación por línea de comandos mediante `mlx_lm.generate`.
- No incluye visión: la torre de visión y el proyector fueron eliminados en esta conversión.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar diálogos multi-turno en coreano e inglés directamente en un Mac Studio o MacBook con memoria unificada suficiente, sin conexión a internet ni GPU dedicada, usando `mlx_lm.chat`.
- Prototipado rápido de aplicaciones NLP en el ecosistema Apple: un desarrollador puede integrar el modelo en una app macOS o iOS (vía MLX) para tareas de generación de texto sin depender de APIs externas, aprovechando el formato nativo de `mlx-lm`.
- Procesamiento de documentos largos en coreano: con contexto de hasta 128K tokens en configuraciones de 48 GB o más, el modelo puede resumir o extraer información de documentos extensos en coreano, un idioma con menos cobertura en modelos occidentales.
- Traducción y asistencia bilingüe coreano-inglés: el modelo puede emplearse para tareas de traducción, reescritura o atención al cliente en ambos idiomas, aprovechando que son los dos idiomas declarados.
- Evaluación comparativa de cuantizaciones: investigadores pueden usar esta versión 4-bit junto con la 8-bit del mismo autor para medir el impacto de la cuantización en tareas reales, apoyándose en las métricas KL y top-1 publicadas.
- Generación de contenido en entornos con restricciones de privacidad: al ejecutarse localmente y bajo licencia Apache 2.0, es adecuado para procesar texto sensible sin enviarlo a servicios en la nube.
- Educación e investigación en hardware de consumo: sirve como banco de pruebas para estudiar el rendimiento de modelos de ~11B en memoria unificada de Apple, con cifras de tamaño (6,56 GB) y contexto documentadas.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente al modelo en BF16, no benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.). Se reproducen a continuación:

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Texto largo KL | Texto largo top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit (esta) | 6,56 GB | 0,048169 | 90,309 % | 0,101587 | 90,059 % | 0,037632 | 91,113 % |
| MLX 8-bit | 11,43 GB | 0,000651 | 98,740 % | 0,001227 | 98,804 % | 0,000587 | 98,900 % |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 6,56 GB de pesos en 4-bit; el autor recomienda configuraciones de memoria unificada de 36 GB a 512 GB según el contexto deseado.
- Hardware objetivo: Apple Silicon (Mac Studio M5 Max, M5 Ultra, etc.). No es compatible con GPU NVIDIA de forma nativa, al estar en formato MLX.
- Contexto según memoria (tabla del autor): 36 GB unificada permite 64K; 48 GB o más permite 128K.
- Cabe en equipos de consumo Apple con memoria unificada suficiente; el autor no documenta compatibilidad con MacBook de gama baja.
- Despliegue: `mlx-lm` versión 0.32.2 (instalación vía `pip install mlx-lm==0.32.2`), con comandos `mlx_lm.generate` y `mlx_lm.chat`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KORMo-Web-11B-MLX-4bit (esta) | 10,76B | Hasta 128K | 4-bit MLX | Apache 2.0 | Hugging Face, 345 descargas |
| KORMo-Web-11B-MLX-8bit (mismo autor) | 10,76B | Hasta 128K | 8-bit MLX | Apache 2.0 | Hugging Face |
| KORMo-VL/KORMo-Web-11B (base) | 10,76B | No disponible | BF16 | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de benchmarks de capacidad que permitan comparar el rendimiento con modelos de otros autores. Las alternativas documentadas se limitan a las variantes del mismo modelo.

## Limitaciones y advertencias

- Solo texto: la torre de visión y el proyector fueron eliminados, por lo que no puede procesar imágenes.
- Idiomas limitados a coreano e inglés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- Pérdida de precisión por cuantización: el acuerdo top-1 frente a BF16 es del ~90 % en 4-bit, frente al ~98,8 % en 8-bit; para tareas sensibles a la fidelidad, la variante 8-bit es preferible.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan medidas de mitigación específicas.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el modelo base ni sobre la conversión.
- Dependencia del ecosistema Apple: el formato MLX no es portable a GPU NVIDIA sin reconversión.
- El recuento de parámetros figura como no verificado en los metadatos de Hugging Face.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su uso en pipelines agénticos.

## Enlaces

- Hugging Face (esta versión): https://huggingface.co/Xylolabs/KORMo-Web-11B-MLX-4bit
- Modelo base: https://huggingface.co/KORMo-VL/KORMo-Web-11B
- Versión 8-bit del mismo autor: https://huggingface.co/Xylolabs/KORMo-Web-11B-MLX-8bit
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Librería MLX: https://github.com/ml-explore/mlx
- BENCHMARKS.md (referenciado en la model card, dentro del repo): https://huggingface.co/Xylolabs/KORMo-Web-11B-MLX-4bit/blob/main/BENCHMARKS.md
