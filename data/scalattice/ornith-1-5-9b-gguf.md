# Scalattice/Ornith-1.5-9B-GGUF

## Resumen

Ornith-1.5-9B es un modelo multimodal de tipo image-text-to-text desarrollado por ornith-ai, distribuido bajo licencia MIT. Esta ficha corresponde a la version cuantizada en formato GGUF publicada por Scalattice (con cuantizaciones generadas por bartowski usando llama.cpp b10472), que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo cuenta con 8.953.803.264 parametros (aproximadamente 9B) y acepta entradas de texto e imagen cuando se utiliza junto con el fichero mmproj correspondiente.

La relevancia de esta publicacion radica en que ofrece el modelo original en una amplia gama de cuantizaciones (desde bf16 a Q2_K), lo que facilita su despliegue local en GPUs de consumo y en CPU. El modelo incorpora un modo de razonamiento explicito, activado mediante etiquetas think en el formato de prompt ChatML, y no utiliza decodificacion especulativa segun la model card. Las cuantizaciones se han generado con imatrix, lo que mejora la calidad respecto a cuantizaciones tradicionales en rangos bajos.

No se dispone de informacion sobre la longitud de contexto, los idiomas soportados ni los detalles del entrenamiento en la informacion proporcionada. El repositorio tiene un tamano de 153.5 GB, lo que refleja la suma de todos los ficheros de cuantizacion disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; detalles del transformer no especificados) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q5_K_L, Q5_K_M, Q5_K_S, Q4_K_L, Q4_K_M, Q4_K_S, Q4_1, Q4_0, IQ4_NL, IQ4_XS, Q3_K_XL, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_XS, IQ3_XXS, Q2_K_L, Q2_K |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones); modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (ornith-ai/Ornith-1.5-9B). Se trata de un modelo multimodal que procesa texto e imagen, con pipeline image-text-to-text, y que emplea un formato de prompt basado en ChatML con etiquetas think para el razonamiento explicito. La model card de la cuantizacion indica explicitamente que no se utiliza decodificacion especulativa. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

Las cuantizaciones GGUF se han generado con llama.cpp release b10472 empleando imatrix, una tecnica que calibra los pesos cuantizados con estadisticas de activaciones para preservar mejor la calidad en rangos bajos. Las variantes con sufijo _L (Q6_K_L, Q5_K_L, Q4_K_L, Q3_K_XL, Q2_K_L) utilizan Q8_0 para los pesos de embedding y salida, lo que mejora la fidelidad en esas capas criticas. El modelo soporta entrada de imagen siempre que se acompañe del fichero mmproj correspondiente.

## Capacidades

- Generacion de texto conversacional multi-turno con formato ChatML.
- Razonamiento explicito mediante etiquetas think en la respuesta del asistente.
- Procesamiento de imagenes (image-text-to-text) cuando se usa junto con el fichero mmproj.
- Capacidades multilingues: no especificadas en la informacion disponible.
- Soporte de tool calling / function calling: no especificado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no especificado en la informacion disponible.
- Capacidades especiales (vision, audio, thinking mode): vision confirmada; thinking mode confirmado mediante etiquetas think.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar dialogos multi-turno en formato ChatML ejecutandose en llama.cpp u Ollama, adecuado para prototipos y aplicaciones de escritorio sin dependencia de la nube.
- Analisis de imagenes con descripcion textual: gracias a su soporte image-text-to-text con el fichero mmproj, puede emplearse para generar descripciones, responder preguntas sobre imagenes o extraer informacion visual en pipelines locales.
- Razonamiento asistido con traza explicita: el modo think permite obtener cadenas de razonamiento visibles, util para depuracion de logicas, tareas educativas o generacion de explicaciones paso a paso.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (5.91 GB) e IQ4_XS (5.24 GB) permiten ejecutar el modelo en GPUs con 8 GB de VRAM o en CPU con RAM suficiente, ideal para entornos de desarrollo sin acceso a GPUs de datacenter.
- Prototipado rapido de aplicaciones multimodales: al estar en GGUF y ser compatible con endpoints, se puede integrar en servidores locales tipo llama.cpp server para probar interfaces de chat con imagen antes de escalar a infraestructura mayor.
- Evaluacion comparativa de cuantizaciones: la amplia gama de ficheros (desde bf16 hasta Q2_K) permite medir el impacto de la cuantizacion en calidad y latencia sobre el mismo modelo, util para investigacion de eficiencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun tamano de fichero GGUF):
  - bf16: aproximadamente 18 GB.
  - Q8_0: aproximadamente 9.6 GB.
  - Q6_K: aproximadamente 7.7 GB.
  - Q5_K_M: aproximadamente 6.9 GB.
  - Q4_K_M: aproximadamente 5.9 GB (opcion recomendada por el autor de la cuantizacion).
  - IQ4_XS: aproximadamente 5.2 GB.
  - Q3_K_M: aproximadamente 4.9 GB.
  - Q2_K: aproximadamente 4.1 GB.
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090 con cuantizaciones Q4 y superiores; las variantes Q2 y Q3 podrian caber en GPUs de 6-8 GB.
- Cabe en consumer GPU: si, con cuantizaciones Q4_K_M o inferiores en GPUs de 8 GB o mas; las variantes Q2_K y Q3 podrian ejecutarse en GPUs de 6 GB con margen ajustado.
- Opciones de despliegue: llama.cpp (version b10472 o superior recomendada por el autor de la cuantizacion), Ollama, y cualquier runtime compatible con GGUF. El tag endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos conocidos del modelo base.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones especificas en la informacion disponible.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan especificados, lo que impide garantizar un comportamiento adecuado en lenguas distintas del ingles o en conversaciones muy largas.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S, IQ3_XXS, IQ2) degradan la calidad de forma notable; el autor de la cuantizacion desaconseja Q3_K_S y advierte de que Q2_K es de muy baja calidad aunque sorprendentemente usable.
- Para el modo multimodal es imprescindible descargar y configurar el fichero mmproj junto con el GGUF; sin el, el modelo solo procesa texto.
- Licencia MIT: permite uso comercial y modificacion, pero conviene revisar el fichero LICENSE del modelo base para confirmar condiciones adicionales.
- El modelo base no incluye informacion publica sobre datos de entrenamiento, lo que limita la evaluacion de riesgos de contaminacion o sesgo.
- La fecha de creacion del repositorio (2026-11-30) y la ausencia de likes sugieren una publicacion reciente con poca validacion comunitaria; conviene realizar pruebas propias antes de usarlo en produccion.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/Scalattice/Ornith-1.5-9B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Licencia del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B/blob/main/LICENSE
- Repositorio de cuantizaciones de referencia (bartowski): https://huggingface.co/bartowski/Ornith-1.5-9B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp/
- Release de llama.cpp utilizada: https://github.com/ggml-org/llama.cpp/releases/tag/b10472
