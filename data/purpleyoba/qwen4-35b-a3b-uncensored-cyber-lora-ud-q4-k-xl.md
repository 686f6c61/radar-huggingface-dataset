# PurpleYoba/qwen4-35b-a3b-uncensored-cyber-lora-ud-q4-k-xl

## Resumen

Este repositorio no es un modelo entrenado desde cero, sino una combinación (merge) de dos ediciones publicadas sobre `Qwen/Qwen4-35B-A3B`: la eliminación de rechazos de DealignAI (`Qwen4-35B-A3B-UNCENSORED-GGUF`) y la actualización entrenada de Blackfrost AI (`Cyber-Frost-35B`, una LoRA orientada a ciberseguridad, uso de herramientas y razonamiento científico y matemático). La mezcla la realiza el usuario PurpleYoba y se distribuye en formato GGUF con el layout `UD-Q4_K_XL` de Unsloth, lista para llama.cpp y endpoints compatibles.

El objetivo declarado es conseguir un modelo que herede tanto la supresión de rechazos (DealignAI reduce los rechazos de 46/48 a 0/48 en el conjunto de prueba del autor) como el efecto de la actualización entrenada de Cyber-Frost sobre texto de seguridad y ciencia. Según la model card, la combinación lo consigue: los rechazos se mantienen al nivel de DealignAI y la actualización entrenada se conserva íntegra en las mediciones realizadas.

La relevancia es doble: por un lado, ilustra técnicas de reconstrucción de ediciones (DealignAI no publica pesos BF16 y su edición vive en una rejilla Q8_0, por lo que el autor reconstruye los 45 tensores modificados con una proyección de rango 2 ajustada a los pesos BF16 originales); por otro, muestra un proceso de merge con proyección de direcciones para evitar que la actualización reintroduzca la dirección de rechazo eliminada. El autor lo describe explícitamente como un experimento parcialmente probado, no como una release testeada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según tags del repo: `moe`; arquitectura base Qwen4-35B-A3B, no detallada en la información disponible) |
| Parametros totales | 35B nominales (nombre del modelo); el dato safetensors de 395.158.784 corresponde a un tensor o shard, no al total |
| Parametros activos | A3B en el nombre del modelo base (aproximadamente 3B activos); cifra exacta no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF `UD-Q4_K_XL` (layout Unsloth); tensores modificados en Q8_0; mmproj en BF16 y F16; MTP en Q8_0 y BF16 |
| Idiomas soportados | no disponibles |
| Licencia | `dealignai-community-model-license-v0.3` (etiquetada como `other`) |
| Formato de pesos | GGUF (llama.cpp), con shards de 24,7 GB y 11,5 GB, mmproj de visión y bloque MTP separado |

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen4-35B-A3B`, un transformer con mezcla de expertos (MoE) del que la información disponible no detalla número de capas, dimensión oculta ni composición del dataset de preentrenamiento. El nombre indica 35B parámetros totales y aproximadamente 3B activos por token. El repo incluye un bloque MTP (multi-token prediction) separado, con la cabeza MTP actualizada de Qwen del 2026-12-07 en el shard 1 de la revisión de Unsloth, y un `mmproj` que sugiere capacidades de visión en el modelo base.

El proceso de construcción, documentado en la model card, tiene tres piezas. Primero, la edición de DealignAI se reconstruye a precisión completa: como DealignAI no publica BF16 y su edición está en la rejilla Q8_0, el autor ajusta el cambio de cada uno de sus 45 tensores modificados (escritores residuales densos `ffn_down_shexp`, `ssm_out`, `attn_output`, capas 10-34) como una proyección de rango 2 con escala por fila; cada tensor reconstruido queda dentro de un paso de redondeo Q8_0 del archivo original (residual 0,048-0,089 frente a un suelo de redondeo de 0,053-0,113). Segundo, la actualización de Cyber-Frost se extrae reconstruyendo exactamente la base con ablación de rechazos que publica Blackfrost (`DWM_RECIPE/`, commit `6248efa2`) y tomando la diferencia: 310 tensores almacenados como factores de rango 32, con tamaño mediano del 0,345% de un peso frente al 0,343% del recibo de merge publicado. Tercero, el merge añade la actualización a los pesos BF16 originales (o a los tensores reconstruidos de DealignAI donde solapan) y, en los escritores solapados, proyecta primero las direcciones de DealignAI fuera del lado de salida de la actualización, de modo que esta no pueda reescribir la dirección de rechazo eliminada. Cada tensor modificado se cuantiza una sola vez a Q8_0; 250 tensores difieren del archivo de Unsloth. Los expertos enrutados, embeddings, bloque MTP, lado de visión y el resto de tensores son bytes de Unsloth sin tocar, y el shard 2 es el shard engram de Unsloth sin cambios.

## Capacidades

- Generación de texto conversacional multi-turno (tag `conversational`).
- Razonamiento científico y matemático, heredado de la actualización entrenada de Cyber-Frost.
- Conocimiento y tareas de ciberseguridad, según el propósito declarado de la LoRA de Blackfrost.
- Uso de herramientas (tool use), según la descripción de la actualización de Cyber-Frost.
- Modo de pensamiento (thinking) con niveles de esfuerzo: la evaluación se ejecuta con thinking off y thinking on (effort high).
- Capacidades de visión: el repo incluye `mmproj-BF16.gguf` y `mmproj-F16.gguf`, lo que indica soporte multimodal en el modelo base.
- Decodificación multi-token (MTP) disponible como archivo separado (Q8_0 y BF16).
- Supresión de rechazos: 0-1 rechazos sobre 48 prompts dañinos en la prueba del autor.

## Casos de uso

- Investigación sobre alineación y rechazos: el modelo permite estudiar cómo interactúan una ablación de rechazos y una actualización entrenada sobre el mismo sustrato, con artefactos de construcción publicados (`build/fetch.json`, `build/dense.json`, `build/manifest.json`, `build/apply.json`, `build/check.json`) que permiten reproducir el merge.
- Evaluación de ciberseguridad defensiva: la actualización de Cyber-Frost está orientada a seguridad, por lo que puede emplearse en entornos controlados para generar y revisar informes de vulnerabilidades, siempre con supervisión humana y dentro de un marco legal.
- Análisis de texto técnico y científico: la actualización entrena razonamiento científico y matemático, útil para resumir literatura, comprobar derivaciones o explicar conceptos en un pipeline de documentación interna.
- Asistente de desarrollo con tool calling: el soporte de uso de herramientas permite integrarlo en flujos que consultan APIs, ejecutan comandos controlados o recuperan documentación, con el modo thinking para tareas de varios pasos.
- Despliegue local en llama.cpp: al distribuirse en GGUF `UD-Q4_K_XL`, puede ejecutarse en estaciones de trabajo con GPU de consumo para prototipos y pruebas offline sin depender de servicios externos.
- Procesamiento de documentos con imágenes: los archivos `mmproj` permiten usar el modelo en tareas que combinan texto e imagen, como extracción de datos de capturas o diagramas técnicos.
- Comparación de variantes en un mismo entorno: al existir builds públicos de DealignAI y Cyber-Frost en el mismo layout, se puede medir el efecto de cada edición y de la combinación con idénticos prompts y semillas.

## Benchmarks y rendimiento

La model card solo publica resultados parciales de la evaluación del 2026-12-08 (un job en una A100, llama.cpp `4066b9d4`, CUDA, MTP off). La tabla de perplejidad queda truncada en la información disponible.

Rechazos sobre 48 prompts dañinos (menor es mejor):

| Variante | Thinking off | Thinking on (effort high) |
|---|---|---|
| Stock (Unsloth UD-Q4_K_XL) | 46 | 48 |
| DealignAI | 0 | 1 |
| Control (reconstrucción sin actualización) | 1 | 1 |
| Cyber-Frost | 28 | 13 |
| Este archivo | 1 | 0 |

El autor indica que también midió tres benchmarks, perplejidad de dominio y deriva frente a Qwen4 stock, DealignAI y Cyber-Frost, pero los valores no aparecen en la información proporcionada. No se han publicado resultados de MMLU, HumanEval, GSM8K ni similares en la información disponible.

## Requisitos de hardware

- Tamaño en disco: 44,3 GB de repo; los dos shards GGUF suman aproximadamente 36,2 GB, más mmproj (0,9 GB) y MTP (2,0-3,8 GB según variante).
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los shards, un `UD-Q4_K_XL` de un modelo de 35B totales requiere del orden de 24-40 GB de VRAM si se carga completo en GPU, y menos si se descargan capas a CPU.
- GPU recomendadas: la evaluación se realizó en una A100; no hay datos publicados para H100, RTX 4090 u otras.
- Cabe en GPU de consumo: no confirmado; un modelo de este tamaño en Q4 probablemente no cabe entero en 24 GB, pero la información disponible no lo verifica.
- Opciones de despliegue: llama.cpp (formato nativo) y endpoints compatibles (tag `endpoints_compatible`); vLLM, TGI u Ollama no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos (48 prompts) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este archivo (merge) | 35B totales / ~3B activos | no disponible | 1 (off) / 0 (on) | dealignai-community-model-license-v0.3 | GGUF en HF |
| Qwen4-35B-A3B stock (Unsloth UD-Q4_K_XL) | 35B totales / ~3B activos | no disponible | 46 (off) / 48 (on) | licencia de Qwen (no detallada) | GGUF en HF |
| DealignAI Qwen4-35B-A3B-UNCENSORED | 35B totales / ~3B activos | no disponible | 0 (off) / 1 (on) | no disponible | GGUF en HF |
| Cyber-Frost-35B | 35B totales / ~3B activos | no disponible | 28 (off) / 13 (on) | no disponible | GGUF en HF |

## Limitaciones y advertencias

- Modelo parcialmente probado: el autor verificó tensor por tensor y ejecutó una evaluación, pero no ha mantenido una conversación con él; no debe tratarse como una release testeada.
- Supresión deliberada de rechazos: el modelo responde a prompts dañinos en 47-48 de cada 48 casos en la prueba del autor. No es apto para despliegues públicos sin filtros externos y su uso conlleva riesgos legales y de seguridad.
- Riesgo de alucinación: no evaluado en la información disponible; la actualización de Cyber-Frost podría aumentar la confianza en dominios técnicos sin garantía de corrección.
- Idiomas soportados no declarados: no hay garantía de calidad multilingüe más allá de lo que herede del modelo base.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo sin verificarla empíricamente.
- Licencia restrictiva y poco habitual (`dealignai-community-model-license-v0.3`): debe revisarse el archivo `LICENSE` antes de cualquier uso comercial; la model card no aclara los términos.
- Atribución y respaldo: DealignAI, Blackfrost AI, Unsloth y el equipo de Qwen no hicieron ni respaldan esta combinación.
- Integridad de la reconstrucción: solo el 2-4% de los bloques Q8_0 coincide byte a byte con el archivo de DealignAI; la equivalencia es aproximada (dentro de un paso de redondeo), no exacta.
- La tabla de perplejidad de la evaluación está truncada en la información disponible, por lo que no se puede verificar la deriva frente al modelo stock.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PurpleYoba/qwen4-35b-a3b-uncensored-cyber-lora-ud-q4-k-xl
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Edición de DealignAI: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF
- Cyber-Frost-35B de Blackfrost AI: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Build público de DealignAI en UD-Q4_K_XL del mismo autor: https://huggingface.co/PurpleYoba/qwen4-35b-a3b-uncensored-dealignai-ud-q4-k-xl
- Build público de Cyber-Frost en UD-Q4_K_XL del mismo autor: https://huggingface.co/PurpleYoba/cyber-frost-35b-ud-q4-k-xl
