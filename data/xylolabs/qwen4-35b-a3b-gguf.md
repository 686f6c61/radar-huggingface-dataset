# Xylolabs/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es una cuantización en formato GGUF del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 55.518.065.792 parámetros totales y 35B parámetros activos por token (de ahí el sufijo A3B), capaz de procesar entradas de imagen y texto y generar texto. Esta release incluye el cuantizado Q4_K_M calibrado con imatrix, junto con sidecars de visión (mmproj) y de decodificación especulativa MTP (multi-token prediction).

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE multimodal de gran tamaño en hardware de consumo y estaciones de trabajo con GPUs de 24-80 GB, gracias a técnicas de cuantización con precisión mixta y a un mecanismo de lazy loading que mantiene en disco la tabla n-gram de 20B por capa. El repositorio ocupa 47,3 GB e incluye todos los artefactos necesarios para inferencia con llama.cpp, incluyendo un fichero imatrix para recuantizar.

La licencia es Apache 2.0, lo que facilita el uso comercial. No obstante, la información pública disponible es limitada: la model card se centra en los detalles de cuantización y no documenta el entrenamiento, los idiomas soportados ni resultados de benchmarks del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text); detalles internos del modelo base no disponibles |
| Parámetros totales | 55.518.065.792 (55,5B) |
| Parámetros activos | 35B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 128K según tabla de hardware de la model card (no confirmado en ficha técnica del modelo base) |
| Tipos de cuantización | Q4_K_M (publicado); referencias a Q4_K_S, IQ4_XS, Q5_K_M, Q6_K y Q8_0 en la tabla de hardware; sidecars mmproj en BF16 y Q8_0; MTP en BF16, Q8_0 y Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con sidecars mmproj y MTP separados |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura mixture-of-experts y capacidad multimodal (image-text-to-text), según la etiqueta de pipeline del repositorio. Los parámetros totales ascienden a 55,5B, con 35B activos por token, lo que sitúa el coste computacional de inferencia en el rango de un modelo denso de 35B pese a almacenar 55,5B. La model card menciona tensores específicos que sugieren componentes híbridos: `ssm_beta_alpha` (posible state space model), `hc_*` (posiblemente hyper-connections), `indexer` y `ple_*`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable de esta release es la cuantización con precisión mixta y calibración imatrix: el Q4_K_M usa Q4_K en las puertas gate/up, Q6_K en down_exps, Q8_0 en capas densas y de salida, Q6_K en embeddings, Q5_0 en la tabla n-gram y BF16 en los tensores de control (`hc_*`, `ssm_beta_alpha`, `indexer`, `ple_*`). Además, se incluye un sidecar MTP para decodificación especulativa con llama.cpp (`--spec-type draft-mtp`), que acelera la generación al predecir múltiples tokens por paso.

## Capacidades

- Generación de texto conversacional y razonamiento general, según la etiqueta `conversational` del repositorio.
- Procesamiento de imagen y texto (image-text-to-text) mediante el sidecar mmproj, con soporte para describir imágenes y responder preguntas sobre ellas.
- Decodificación especulativa mediante MTP (multi-token prediction), que acelera la inferencia en llama.cpp.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que sugiere integración con APIs compatibles con OpenAI.
- Soporte de contexto largo: la tabla de hardware indica configuraciones de 16K, 32K, 64K y 128K según memoria disponible.
- Capacidades multilingües: no disponibles.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Descripción y análisis de imágenes en local: con el sidecar `mmproj-Qwen4-35B-A3B-Q8_0.gguf` (614 MB) y el Q4_K_M, se puede ejecutar `llama-mtmd-cli` en una estación con 32-48 GB de memoria para tareas de captioning, OCR asistido o respuesta visual a preguntas sin depender de la nube.
- Asistente conversacional de contexto largo: con 32K-64K de contexto en GPUs de 48-64 GB, el modelo puede mantener conversaciones multi-turno con documentos extensos, útil para soporte técnico o análisis de contratos.
- Generación de código asistida en local: al ser un modelo de 35B activos con licencia Apache 2.0, puede integrarse en entornos de desarrollo con llama.cpp o servidores compatibles con OpenAI para autocompletado y explicación de código, sin coste de API.
- Procesamiento por lotes de documentos con imágenes: pipelines que combinen texto e imágenes (informes, facturas escaneadas) pueden usar el modelo con `llama-server` y el sidecar de visión para extraer y resumir información.
- Prototipado de agentes con decodificación especulativa: el sidecar MTP permite acelerar la generación en bucles de agente multi-paso, reduciendo la latencia por token en comparación con decodificación estándar.
- Despliegue en estaciones de trabajo con Apple Silicon: con 64-128 GB de memoria unificada en Mac, se pueden ejecutar cuantizaciones Q5_K_M, Q6_K o Q8_0 con contextos de 64K-128K para investigación y experimentación local.
- Recuantización y ajuste fino de cuantizaciones: el fichero `imatrix-Qwen4-35B-A3B.gguf` (389 MB) permite generar nuevas cuantizaciones calibradas con llama.cpp para adaptar el equilibrio tamaño/precisión a hardware específico.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) del modelo base ni de la cuantización. Sí incluye métricas de fidelidad de cuantización respecto a la referencia BF16 GGUF:

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q4_K_M (Xylolabs) | 38,28 GB | 0,048690 | 91,12% | 0,057078 | 92,11% |
| ggml-Q4_K_M (referencia) | 36,01 GB | 0,091687 | 87,64% | 0,113060 | 88,59% |

El Q4_K_M de Xylolabs reduce la divergencia KL aproximadamente a la mitad respecto al Q4_K_M estándar de ggml, con una mejora de 3,5 puntos en top-1 en WikiText-2 y de 3,5 puntos en el conjunto held-out, a costa de un fichero 2,27 GB mayor.

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada: el Q4_K_M ocupa 38,28 GB en disco; con `--lazy-mode auto` la memoria residente es aproximadamente 11-13 GB inferior al tamaño total del fichero, ya que la tabla n-gram de 20B por capa permanece en disco.
- GPU de 24 GB / Mac de 32 GB: Q4_K_S o IQ4_XS con contexto de 16K.
- GPU de 32 GB / Mac de 36-48 GB: Q4_K_M con contexto de 32K.
- GPU de 48 GB / Mac de 64 GB: Q5_K_M o Q6_K con contexto de 64K.
- GPU de 80+ GB / Mac de 128 GB: Q8_0 con contexto de 128K.
- Cabe en GPUs de consumo de 24 GB (RTX 3090/4090) solo con cuantizaciones Q4_K_S o IQ4_XS y contexto de 16K; para Q4_K_M se recomienda 32 GB o más.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-mtmd-cli`), con soporte de decodificación especulativa MTP y endpoints compatibles con OpenAI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GGUF (Xylolabs) | 55,5B totales / 35B activos | Hasta 128K (según hardware) | Apache 2.0 | GGUF + mmproj + MTP | Cuantización imatrix con precisión mixta; KL 0,0487 en WikiText-2 |
| ggml-Q4_K_M (referencia del mismo base) | 55,5B totales / 35B activos | No disponible | Apache 2.0 | GGUF | Cuantización estándar; KL 0,0917 en WikiText-2; 36,01 GB |
| Qwen/Qwen4-35B-A3B (modelo base) | 55,5B totales / 35B activos | No disponible | Apache 2.0 | Safetensors (presumiblemente) | Pesos originales en BF16; sin cuantizar |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE multimodal de ~35B activos) en la documentación proporcionada.

## Limitaciones y advertencias

- La información sobre el modelo base es escasa: no se documentan idiomas soportados, datos de entrenamiento, sesgos conocidos ni resultados de benchmarks de tareas.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad factual para este modelo.
- El Q4_K_M introduce una divergencia KL de 0,0487-0,0571 respecto a BF16, lo que puede afectar a tareas sensibles a la precisión numérica (matemáticas, código).
- La decodificación especulativa MTP requiere el sidecar correspondiente y puede no estar soportada en todas las versiones de llama.cpp.
- El modo lazy (`--lazy-mode auto`) depende de la versión de llama.cpp y del sistema de ficheros; en algunos entornos la tabla n-gram podría cargarse en memoria y superar la VRAM estimada.
- No se confirma soporte de tool calling ni de modo thinking en la documentación disponible; conviene validarlo antes de usarlo en producción con agentes.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base podría tener términos adicionales no reflejados en esta ficha; se recomienda revisar la licencia del repositorio Qwen/Qwen4-35B-A3B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria de la calidad de la cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de herramientas de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggml-org/llama.cpp
