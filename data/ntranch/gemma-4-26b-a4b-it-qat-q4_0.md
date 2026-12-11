# NTRanch/gemma-4-26B-A4B-it-qat-q4_0

## Resumen

Gemma 4 26B A4B IT es un modelo multimodal (image-text-to-text) desarrollado por Google, distribuido originalmente en formato GGUF con cuantizacion QAT Q4_0. Este repositorio concreto, alojado por el usuario NTRanch, es un espejo (estate mirror) byte a byte del fichero oficial de Google, verificado mediante hash sha256, sin ninguna modificacion por parte del autor del espejo. El modelo base es la version instruction-tuned de la familia Gemma 4.

La arquitectura es un transformer con mezcla de expertos (MoE) de 128 expertos, de los cuales se activan 8 por token. Cuenta con 25.233.142.046 parametros totales, 30 capas, una longitud de embedding de 2.816 y una ventana de contexto de 262.144 tokens. El fichero GGUF cuantizado ocupa 14,4 GB, lo que lo hace manejable en hardware de consumo de gama alta.

Su relevancia practica radica en que combina contexto muy largo, capacidades multimodales y una cuantizacion oficial QAT de Google que preserva calidad respecto al modelo en precision completa, todo bajo licencia Apache 2.0. El espejo tiene 0 descargas y 0 likes en el momento de redactar esta ficha, lo que refleja que es un artefacto de redundancia, no una distribucion de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura `gemma4`) |
| Parametros totales | 25.233.142.046 |
| Parametros activos | 8 expertos de 128 por token (numero exacto de parametros activos no disponible) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | QAT Q4_0 (`general.file_type` 2, `general.quantization_version` 2) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (658 tensores), fichero de 14.439.363.584 bytes |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos con 128 expertos y 8 activados por token, sobre 30 capas y una dimension de embedding de 2.816. Esta configuracion MoE permite un coste de inferencia proporcional a los expertos activados, no al total de parametros, lo que explica que un modelo de 25.200 millones de parametros pueda desplegarse con un fichero Q4_0 de 14,4 GB. El contexto de 262.144 tokens es uno de los mas amplios de su categoria.

La cuantizacion es QAT (quantization-aware training), es decir, realizada por Google durante el entrenamiento y no a posteriori por un tercero. El repositorio verifica que el fichero es byte-identico al del repositorio oficial `google/gemma-4-26B-A4B-it-qat-q4_0-gguf` mediante coincidencia de sha256 LFS. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO mas alla de la designacion "it" (instruction-tuned). Tampoco se detalla en la informacion disponible ninguna innovacion de atencion o decodificacion especifica.

## Capacidades

- Generacion de texto conversacional en modo instruction-tuned.
- Procesamiento de imagen y texto (pipeline image-text-to-text), aunque el fichero mmproj de vision no esta incluido en este espejo.
- Razonamiento multi-turno con contexto de hasta 262.144 tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: con 262.144 tokens de contexto, el modelo puede ingerir contratos, informes anuales o expedientes completos en una sola pasada sin troceado, manteniendo coherencia entre secciones distantes.
- Asistentes conversacionales de largo recorrido: la ventana de contexto permite mantener historiales de conversacion muy largos con contexto persistente, adecuado para soporte tecnico especializado.
- Procesamiento multimodal de documentos escaneados: al ser un modelo image-text-to-text, puede extraer y razonar sobre contenido de imagenes de documentos, siempre que se disponga del fichero mmproj de vision correspondiente (no incluido en este espejo).
- Despliegue en hardware de gama alta de consumo: el fichero Q4_0 de 14,4 GB cabe en GPUs con 16-24 GB de VRAM, lo que permite servir el modelo en estaciones de trabajo locales sin infraestructura de centro de datos.
- Generacion de codigo y asistencia a programadores: la naturaleza instruction-tuned y el contexto largo permiten trabajar sobre repositorios completos o ficheros de gran tamano en una sola consulta.
- Redundancia y archivo de artefactos: este repositorio concreto sirve como copia de respaldo verificada por hash del artefacto oficial de Google, util para pipelines que necesitan disponibilidad ante caidas del repositorio upstream.
- Investigacion sobre cuantizacion QAT: al ser un artefacto oficial de Google sin modificaciones, es una referencia limpia para comparar calidad Q4_0 frente a precision completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14,4 GB solo para los pesos en Q4_0, mas overhead de contexto KV; con contexto largo la demanda de VRAM crece de forma significativa.
- GPU recomendadas: A100 40/80 GB, H100 para contexto completo de 262.144 tokens; RTX 4090 (24 GB) o RTX 3090 (24 GB) para contexto moderado.
- Cabe en GPU de consumo: si, en GPUs con 16 GB o mas de VRAM para contexto corto; 24 GB recomendable para margen.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF v3; vLLM y TGI requieren conversion a safetensors u otro formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Gemma 4 26B A4B IT QAT Q4_0 (este) | 25,2 B totales, MoE 8/128 | 262.144 | Apache 2.0 | GGUF Q4_0 |
| Modelos comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones de modelos alternativos que permitan una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Este repositorio es un espejo de terceros (NTRanch), no la distribucion oficial; para produccion conviene referenciar el repositorio de Google.
- El fichero mmproj de vision no esta incluido, por lo que las capacidades multimodales no son utilizables solo con este artefacto.
- No se dispone de informacion sobre sesgos conocidos del modelo.
- Riesgo de alucinacion: inherente a los modelos generativos; no cuantificado en la informacion disponible.
- Idiomas soportados no documentados en este repositorio.
- La licencia declarada es Apache 2.0 segun los metadatos GGUF y las model cards de los repositorios upstream; se recomienda verificar los terminos en el enlace de licencia de Google antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes, sin validacion comunitaria independiente.
- La fecha de creacion (2026-12-11) y el contexto temporal deben tenerse en cuenta al evaluar la vigencia de la informacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NTRanch/gemma-4-26B-A4B-it-qat-q4_0
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio oficial GGUF QAT: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-gguf
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
