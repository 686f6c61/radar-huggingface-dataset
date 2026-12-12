# SC117/Qwen3.6-35B-A3B-uncensored-heretic-Native-MTP-Preserved-APEX-GGUF

## Resumen

Qwen3.6-35B-A3B-uncensored-heretic-Native-MTP-Preserved-APEX-GGUF es una cuantización GGUF del modelo base llmfan46/Qwen3.6-35B-A3B-uncensored-heretic-Native-MTP-Preserved, publicada por el usuario SC117. Se trata de una variante "abliterated" o "decensored" del Qwen3.6-35B-A3B, un modelo de arquitectura MoE (mixture of experts) de la familia Qwen3.5, en la que se han eliminado los mecanismos de rechazo y alineación de seguridad, y que preserva el módulo MTP (multi-token prediction) nativo del modelo original.

El interés de esta ficha reside en dos factores. Por un lado, la técnica de cuantización APEX, desarrollada por mudler (apex-quant), que aplica precisión mixta consciente de la estructura MoE: clasifica cada tensor según su rol (experto enrutado, experto compartido o atención) y aplica un gradiente de precisión por capas, dando más precisión a las capas extremas y comprimiendo más las capas medias redundantes. El autor afirma que APEX supera la perplejidad de Q8_0 con la mitad de tamaño e incluso supera a F16. Por otro lado, el modelo es multimodal (pipeline image-text-to-text) y está pensado para despliegue local en formato GGUF.

La relevancia actual viene del creciente ecosistema de cuantizaciones especializadas para modelos MoE grandes, donde el coste de VRAM es el principal cuello de botella. Esta ficha documenta una opción de despliegue local de un modelo de ~35B parámetros totales con activación dispersa, orientada a usuarios que necesitan un modelo sin restricciones de contenido y con capacidades multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe), multimodal image-text-to-text, con MTP nativo preservado |
| Parametros totales | 35B (según nombre del modelo); 446.571.248 según safetensors del repo (dato no coherente con el nombre, ver limitaciones) |
| Parametros activos | A3B (aproximadamente 3B activos, según nomenclatura del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con perfiles APEX: I-Compact (15,85 GB), I-Balanced (24,18 GB), I-Quality (21,90 GB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo también etiquetado como transformers) |

## Arquitectura y entrenamiento

El modelo base es un Qwen3.6-35B-A3B, es decir, un transformer con arquitectura de mezcla de expertos (MoE) de la familia qwen3_5_moe, con aproximadamente 35B parámetros totales y unos 3B activos por token. Incorpora MTP (multi-token prediction) nativo, una técnica de decodificación especulativa integrada que permite predecir varios tokens por paso y acelerar la generación. El pipeline es image-text-to-text, lo que indica capacidades multimodales de entrada de imagen y texto.

Sobre el modelo base se ha aplicado un proceso de "abliteration" o "decensoring" (etiquetas heretic, uncensored, decensored, abliterated) que elimina las direcciones de rechazo en el espacio de activaciones, dando lugar a la variante llmfan46. Posteriormente, SC117 ha cuantizado esa variante a GGUF usando APEX, una técnica de cuantización de precisión mixta consciente de MoE que asigna precisión según el rol del tensor y la posición de la capa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Generación de código y matemáticas (heredadas del modelo base Qwen3.6).
- Decodificación multi-token mediante MTP nativo preservado, con potencial de aceleración de inferencia.
- Comportamiento sin rechazo (uncensored/abliterated): responde a peticiones que el modelo original rechazaría.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: los perfiles APEX I-Compact (15,85 GB) permiten ejecutar un MoE de ~35B totales y ~3B activos en GPUs con 16-24 GB de VRAM, usando llama.cpp u Ollama, con un equilibrio razonable entre calidad y huella de memoria.
- Investigación sobre alineación y seguridad: la variante abliterated permite estudiar el comportamiento de un modelo sin mecanismos de rechazo, comparando respuestas frente al modelo base alineado en tareas de evaluación de sesgos y robustez.
- Generación de contenido creativo sin restricciones: escritura de ficción, guiones o material editorial donde el modelo original aplicaría filtros de contenido; el perfil I-Quality (21,90 GB) ofrece la mayor fidelidad respecto al original.
- Procesamiento multimodal local: al ser image-text-to-text, puede usarse para descripción de imágenes, extracción de información de documentos escaneados o respuesta a preguntas sobre capturas, todo en local sin enviar datos a la nube.
- Evaluación de técnicas de cuantización: el repo sirve como caso práctico para comparar APEX frente a Q8_0 y F16 en perplejidad y tamaño, útil para investigadores que estudian cuantización de MoE.
- Prototipado de asistentes conversacionales de contexto largo: aunque la longitud de contexto no está documentada, la arquitectura Qwen3.5 base suele soportar ventanas amplias; conviene verificar el valor real antes de usarlo en producción con documentos largos.
- Fine-tuning o destilación sobre la variante decensored: el formato GGUF no es ideal para reentrenamiento, pero el modelo base en safetensors (llmfan46) puede servir como punto de partida para ajustes posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente afirma, sin cifras concretas en la model card proporcionada, que APEX supera la perplejidad de Q8_0 con la mitad de tamaño y que incluso supera a F16; no se aportan números de MMLU, HumanEval, GSM8K ni comparativas cuantitativas verificables.

## Requisitos de hardware

- VRAM estimada para inferencia: I-Compact ~15,85 GB; I-Quality ~21,90 GB; I-Balanced ~24,18 GB (tamaños de archivo; la VRAM real depende del contexto y del offloading).
- GPU recomendadas: RTX 4090 (24 GB) para I-Compact e I-Quality; RTX 3090 (24 GB) para I-Compact e I-Quality; A100/H100 para I-Balanced con contexto largo o para servir múltiples peticiones.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y GPUs de 24 GB para los perfiles Compact y Quality; el perfil Balanced requiere 24 GB justos o offloading parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el repo está etiquetado como endpoints_compatible. Para el modelo base en safetensors, vLLM o TGI si se dispone del checkpoint original.
- Latencia y throughput: no disponibles. El MTP nativo preservado puede reducir la latencia de decodificación, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| SC117/Qwen3.6-35B-A3B-uncensored-heretic-Native-MTP-Preserved-APEX-GGUF | 35B totales / ~3B activos | no disponible | GGUF (APEX) | apache-2.0 | Variante decensored cuantizada con APEX |
| llmfan46/Qwen3.6-35B-A3B-uncensored-heretic-Native-MTP-Preserved | 35B totales / ~3B activos | no disponible | safetensors | apache-2.0 | Modelo base del que deriva esta cuantización |
| Qwen/Qwen3.6-35B-A3B | 35B totales / ~3B activos | no disponible | safetensors | apache-2.0 | Modelo original alineado, sin abliteration |

No se dispone de datos de rendimiento comparativo verificables entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Discrepancia de parámetros: el nombre indica 35B y A3B, pero el dato de safetensors del repo es 446.571.248 parámetros, cifra incompatible con un MoE de 35B. Conviene verificar el checkpoint real antes de dimensionar hardware.
- Modelo decensored: al estar abliterated, no aplica rechazos de seguridad; puede generar contenido dañino, ofensivo o ilegal. No es apto para aplicaciones de cara al público sin moderación externa.
- Riesgo de alucinación: inherente al modelo base y potencialmente agravado por la cuantización agresiva en los perfiles Compact y Balanced.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingüe sin evaluación previa.
- Longitud de contexto no documentada: no asumir ventanas largas sin verificar.
- Licencia apache-2.0: permite uso comercial, pero el usuario es responsable del contenido generado y de cumplir la normativa aplicable; la licencia del modelo base Qwen puede imponer condiciones adicionales que conviene revisar.
- Formato GGUF: no adecuado para fine-tuning directo; para reentrenamiento hay que partir del checkpoint en safetensors.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a Q8_0 o F16 más allá de la afirmación del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SC117/Qwen3.6-35B-A3B-uncensored-heretic-Native-MTP-Preserved-APEX-GGUF
- Modelo base: https://huggingface.co/llmfan46/Qwen3.6-35B-A3B-uncensored-heretic-Native-MTP-Preserved
- Repositorio de la técnica APEX: https://github.com/mudler/apex-quant
- Documentación en chino del modelo: https://huggingface.co/SC117/Qwen3.6-35B-A3B-uncensored-heretic-Native-MTP-Preserved-APEX-GGUF/blob/main/README_zh.md
- Licencia del modelo Qwen original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
