# NTRanch/L3-8B-Stheno-v3.3-32K-Ultra-NEO-V1-IMATRIX-GGUF

## Resumen

Este repositorio no contiene un modelo original, sino un espejo (mirror) de un unico archivo GGUF de la familia Stheno, concretamente la cuantizacion Q6_K del modelo L3-8B-Stheno-v3.3-32K-Ultra-NEO-V1-IMATRIX. El autor del repositorio, NTRanch, declara explicitamente que no es un modelo propio y que el archivo se copia sin modificar desde el repositorio original de DavidAU. El interes practico es la disponibilidad del artefacto: un GGUF de 6,6 GB con hash SHA-256 verificado, pensado para descarga redundante y para inferencia local en entornos con llama.cpp.

El modelo subyacente es un ajuste fino de 8.030.261.248 parametros construido sobre la base Llama 3 de 8B, orientado a conversacion y con una ventana de contexto extendida a 32K tokens. La nomenclatura "Stheno v3.3" remite a la saga de merges y fine-tunes de la comunidad sobre Llama 3, e "IMATRIX" indica que la cuantizacion se calibro con una matriz de importancia para reducir la perdida de calidad en precisiones intermedias.

La relevancia de esta ficha es acotada: el repositorio no aporta model card tecnica propia, no publica benchmarks ni detalla el dataset de entrenamiento. Toda la informacion disponible procede de los metadatos del Hub y de la nota de procedencia del mirror, por lo que los datos de arquitectura, entrenamiento y rendimiento deben tratarse como no disponibles o inferidos de la familia a la que pertenece el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Llama 3, transformer decoder-only, inferido por el nombre del modelo) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32K tokens (segun el nombre del modelo) |
| Tipos de cuantizacion | Q6_K (unico archivo incluido en el mirror) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Tamano del archivo | 6.596.006.560 bytes (~6,6 GB) |
| Hash SHA-256 | 85b35aa36843c5bf4dfe195c46a2f4a19aada7c76084499bb1f305446d4503d6 |
| Calibracion de cuantizacion | imatrix (imat13) |
| Repositorio original | DavidAU/L3-8B-Stheno-v3.3-32K-Ultra-NEO-V1-IMATRIX-GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura exacta ni sobre el proceso de entrenamiento en la documentacion proporcionada. Por el identificador del modelo (L3-8B) y el recuento de parametros (8.030.261.248), cabe situarlo en la familia Llama 3 de 8B, es decir, un transformer decoder-only con atencion por cabezas agrupadas (GQA, grouped-query attention) y tokenizador BPE de 128K entradas, aunque estos detalles no se confirman en la model card del mirror.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. El sufijo "Stheno v3.3" sugiere un ajuste fino o merge comunitario sobre Llama 3, y el sufijo "32K" indica una extension de contexto respecto a la ventana original. La cuantizacion Q6_K con calibracion imatrix (imat13) es el unico detalle tecnico verificable del artefacto: se trata de una cuantizacion de 6 bits por peso en la mayoria de tensores, con matriz de importancia calculada sobre un corpus de calibracion, lo que reduce el error respecto a una Q6_K estandar.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta `conversational` del repositorio.
- Razonamiento y respuesta a instrucciones, heredado de la base Llama 3 8B y del ajuste Stheno.
- Ventana de contexto extendida a 32K tokens, adecuada para documentos largos y conversaciones extensas.
- Inferencia local en CPU y GPU mediante llama.cpp y derivados (Ollama, LM Studio, koboldcpp).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que permite servirlo con runtimes que aceptan GGUF.
- Soporte de tool calling y function calling: no disponible en la documentacion.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo thinking explicito: no disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar dialogos multi-turno en una maquina de sobremesa gracias a su tamano de 8B y a la cuantizacion Q6_K, que cabe en GPUs de consumo con 8-12 GB de VRAM.
- Procesamiento de documentos largos: con 32K tokens de contexto puede resumir contratos, articulos o hilos de correo completos sin truncar, algo inviable en modelos de 4K-8K.
- Generacion de codigo en entornos sin conexion: al ejecutarse con llama.cpp u Ollama, sirve para autocompletado y explicacion de codigo en estaciones de trabajo aisladas o con requisitos de privacidad.
- Prototipado de agentes: la etiqueta `endpoints_compatible` permite exponerlo como API compatible con OpenAI y conectarlo a frameworks de agentes para pruebas de razonamiento multi-paso, aunque sin garantias de tool calling nativo.
- Fine-tuning y experimentacion: el archivo GGUF sirve como referencia de calidad para comparar cuantizaciones (Q6_K frente a Q4_K_M) y validar pipelines de imatrix antes de desplegar variantes mas ligeras.
- Redundancia y archivo: el proposito declarado del mirror es permitir la re-descarga del artefacto con hash verificado, util para equipos que necesitan reproducibilidad a largo plazo de un modelo que puede desaparecer del repositorio original.
- Educacion e investigacion: analisis de merges comunitarios sobre Llama 3 y estudio del efecto de la calibracion imatrix en la perplejidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio mirror no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de ninguna otra tarea, y la model card original no se reproduce en los metadatos consultados.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 7-8 GB para el archivo Q6_K completo con overhead de contexto; con 32K tokens de contexto la cache KV anade varios GB adicionales (dependiendo del runtime y del numero de capas offloaded).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A100 y H100 para servir con mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para contexto corto; 12-16 GB para aprovechar la ventana completa de 32K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp, llama-cpp-python y servidores compatibles con GGUF. vLLM y TGI no cargan GGUF de forma nativa en todas sus versiones, por lo que requeririan convertir a safetensors.
- Latencia y throughput: no disponibles; dependeran del hardware, del numero de capas en GPU y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| L3-8B-Stheno-v3.3-32K Ultra NEO V1 (este) | 8,03B | 32K | Apache-2.0 | GGUF Q6_K | Mirror comunitario |
| Llama 3 8B Instruct (Meta) | 8,03B | 8K | Llama 3 Community License | safetensors, GGUF | Oficial en Meta y Hub |
| Mistral 7B Instruct v0.2 | 7,24B | 32K | Apache-2.0 | safetensors, GGUF | Oficial en Mistral y Hub |
| Qwen2.5 7B Instruct | 7,62B | 128K | Apache-2.0 | safetensors, GGUF | Oficial en Qwen y Hub |

La comparativa se limita a parametros, contexto y licencia, porque no hay datos de rendimiento publicados para el modelo Stheno. Frente a Llama 3 8B, la ventaja declarada es la extension de contexto a 32K; frente a Mistral 7B, la licencia Apache-2.0 es equivalente y el contexto tambien; frente a Qwen2.5 7B, el contexto de 32K queda por debajo de los 128K del modelo de Alibaba.

## Limitaciones y advertencias

- El repositorio es un mirror no oficial: no lo mantiene el autor del modelo y no hay garantia de actualizaciones, correcciones ni soporte.
- La model card original no se incluye; no hay informacion verificable sobre dataset, sesgos, alineamiento ni evaluaciones de seguridad.
- Riesgo de alucinacion propio de un modelo de 8B sin datos de RLHF documentados; no debe usarse en dominios de alta responsabilidad sin validacion humana.
- Idiomas soportados no declarados: el rendimiento fuera del ingles es incierto y probablemente inferior.
- La ventana de 32K puede degradar la calidad en el extremo superior; conviene validar la atencion a largo plazo antes de confiar en ella en produccion.
- Licencia Apache-2.0 declarada por el repositorio upstream, pero al ser un merge comunitario sobre Llama 3 conviene revisar la cadena de licencias de los modelos base antes de un uso comercial.
- Un unico archivo Q6_K: no hay variantes mas ligeras en este repositorio, lo que limita el despliegue en hardware con menos de 8 GB de VRAM.
- El escaneo de intake del mirror (gguf-radar, CLEAN) es una comprobacion del propio autor del mirror, no una auditoria independiente.

## Enlaces

- Repositorio mirror: https://huggingface.co/NTRanch/L3-8B-Stheno-v3.3-32K-Ultra-NEO-V1-IMATRIX-GGUF
- Repositorio upstream: https://huggingface.co/DavidAU/L3-8B-Stheno-v3.3-32K-Ultra-NEO-V1-IMATRIX-GGUF
- Llama 3 (modelo base): https://huggingface.co/meta-llama/Meta-Llama-3-8B
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- Papers, blogs y demos adicionales: no disponibles en la informacion proporcionada.
