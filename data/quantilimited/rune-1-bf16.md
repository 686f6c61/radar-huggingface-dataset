# quantilimited/rune-1-bf16

## Resumen

Rune 1 16-bit (BF16) es un ajuste fino (fine-tune) de código abierto del modelo Qwen/Qwen4-35B-A3B, publicado por Quanti AI (quantilimited) bajo licencia Apache 2.0. Se trata de un modelo de mezcla dispersa de expertos (MoE) con 35.000 millones de parámetros totales y 3.200 millones de parámetros activos por token, especializado en generación de código y tareas de "deep coding". El ajuste se realizó mediante LoRA (r=32, alpha=64) sobre el corpus de código propio de Quanti AI y el adaptador se fusionó en precisión BF16.

Esta variante BF16 es la versión de máxima calidad del modelo, sin cuantización, distribuida en 33 shards de safetensors que suman 113,7 GB. Es relevante porque ofrece el punto de referencia de precisión completa frente a la versión de 4 bits (64,1 GB en dos shards), y porque demuestra que un MoE de 35B con solo 3,2B activos puede especializarse en código manteniendo la licencia permisiva Apache 2.0 del modelo base.

El modelo está orientado a generación de texto conversacional y de código, con soporte de plantilla de chat incluida y pipeline de image-text-to-text heredado de la arquitectura Qwen4MoeForConditionalGeneration. Su publicación es independiente de Alibaba Cloud y del equipo Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla dispersa de expertos (MoE), Qwen4MoeForConditionalGeneration (transformer) |
| Parametros totales | 56.823.261.843 (metadatos del Hub); la model card indica 35B |
| Parametros activos | 3.200 millones (3.2B) por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (16-bit) en esta variante; existe una version de 4 bits en quantilimited/rune-1 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (33 shards, 113,7 GB) |

## Arquitectura y entrenamiento

Rune 1 mantiene sin cambios la arquitectura y el código del modelo base Qwen4-35B-A3B: una mezcla dispersa de expertos con 35B parámetros totales y 3,2B activos por token. El ajuste se aplicó con LoRA de rango 32 y alpha 64 sobre el corpus de "deep coding" de Quanti AI, y el adaptador resultante se fusionó en BF16. Los shards 1 a 10 son idénticos byte a byte al modelo base; los shards 11 a 33 contienen los cambios fusionados.

La model card señala que unos 41 GB del total corresponden a una tabla de n-gramas que permanece en 16 bits, lo que explica una parte importante del tamaño del repositorio. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional con plantilla de chat incluida (chat_template.jinja).
- Generación y asistencia de código, con especial énfasis en "deep coding" (tareas de programación complejas).
- Razonamiento y matemáticas: capacidad inferida de la arquitectura base, sin datos específicos publicados.
- Soporte multimodal de entrada: el pipeline declarado es image-text-to-text, heredado de la arquitectura Qwen4MoeForConditionalGeneration.
- Tool calling y function calling: no documentado en la información disponible.
- Agentes y razonamiento multi-paso: no documentado en la información disponible.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Modo de razonamiento con etiquetas think: no documentado en la información disponible.

## Casos de uso

- Asistencia de programación en IDE: el modelo puede autocompletar y explicar código en inglés gracias a su ajuste específico en código y a su ventana de contexto (longitud no publicada), integrándose en extensiones tipo copilot.
- Generación de código para pipelines de CI/CD: puede producir scripts de build, configuración y tests a partir de descripciones en lenguaje natural, con la ventaja de una licencia Apache 2.0 sin restricciones comerciales.
- Refactorización y revisión de código: el ajuste en "deep coding" lo hace adecuado para tareas de análisis de repositorios y sugerencias de mejora, siempre con supervisión humana por el riesgo de alucinación.
- Chat técnico de soporte a desarrolladores: con su plantilla de chat puede gestionar conversaciones multi-turno sobre APIs, errores y buenas prácticas en inglés.
- Despliegue en entornos con dos GPU de 80 GB: al ser la variante BF16 de máxima calidad, es la opción para evaluación de referencia y para servicios donde la precisión importa más que el coste de memoria.
- Investigación sobre ajuste fino de MoE: sirve como caso de estudio reproducible de fusión LoRA en BF16 sobre un modelo base Apache 2.0, con shards identificables como idénticos o modificados.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text permite extraer y razonar sobre contenido mixto, aunque la información disponible no detalla el rendimiento en visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la ficha principal (quantilimited/rune-1) para consultar los benchmarks y los detalles de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: no cabe en una única GPU de 80 GB; requiere dos GPU de 80 GB o una de 80 GB con offload a CPU.
- Tamaño en disco: 113,7 GB en 33 shards de safetensors.
- GPU recomendadas: dos A100 80 GB o dos H100 80 GB para carga completa en memoria; una A100/H100 de 80 GB con CPU offload.
- GPU de consumo: no cabe en tarjetas de 24 GB en BF16; para ese escenario la model card recomienda la variante de 4 bits (64,1 GB en dos shards), que según el autor cabe en una GPU de 24 GB.
- Opciones de despliegue: transformers con device_map="auto" (ejemplo oficial); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Rune 1 BF16 (quantilimited/rune-1-bf16) | 35B totales / 3,2B activos (MoE) | No disponible | Apache 2.0 | Hugging Face, 33 shards, 113,7 GB |
| Rune 1 4-bit (quantilimited/rune-1) | 35B totales / 3,2B activos (MoE) | No disponible | Apache 2.0 | Hugging Face, 2 shards, 64,1 GB |
| Qwen4-35B-A3B (modelo base) | 35B totales / 3,2B activos (MoE) | No disponible | Apache 2.0 | Hugging Face |

La comparativa con otros modelos de la misma categoría (MoE de ~35B en código) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al estar entrenado principalmente en inglés y en código, puede tener sesgos hacia ese dominio.
- Riesgo de alucinación: inherente a los modelos de lenguaje; en generación de código puede producir APIs o funciones inexistentes, por lo que requiere validación.
- Limitaciones de idioma: solo inglés según los metadatos; el rendimiento en castellano no está garantizado.
- Limitaciones de contexto: la longitud de contexto no está publicada, lo que dificulta planificar tareas de repositorios grandes.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar LICENSE y NOTICE; el modelo base es © 2026 Alibaba Cloud y las modificaciones © 2026 Quanti AI.
- Caveat de producción: el tamaño de 113,7 GB y la necesidad de dos GPU de 80 GB o offload a CPU hacen que la variante BF16 no sea adecuada para despliegues de baja latencia en hardware limitado; para ello se recomienda la variante de 4 bits.
- El modelo no está afiliado ni respaldado por Alibaba Cloud ni por el equipo Qwen.
- El repositorio no incluye algunos archivos del base (encoding_qwen4.py, tokenization_qwen4.py, tiktoken.model, etc.), lo que puede afectar a la compatibilidad con tokenizadores o pipelines que los esperen.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/quantilimited/rune-1-bf16
- Ficha principal de Rune 1 (4 bits, benchmarks y detalles de entrenamiento): https://huggingface.co/quantilimited/rune-1
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
