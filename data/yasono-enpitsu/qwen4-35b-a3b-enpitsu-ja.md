# yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA

## Resumen

Qwen4-35B-A3B-Enpitsu-JA v2.1 es una derivación comunitaria no oficial de Qwen4-35B-A3B (Alibaba Cloud), modificada por el usuario yasono-enpitsu para producir respuestas en japonés con menor contaminación de inglés y chino, y con una tasa de rechazo reducida. Se construye sobre Qwen4-35B-A3B-Unbound v1.4 de nokeep, que a su vez parte del modelo base de Qwen, y aplica un parche japonés de una columna (escala 1,15) directamente sobre la etapa de salida en BF16.

El modelo es un MoE de 35B parámetros totales con aproximadamente 3B activos (denominación A3B), e incluye capacidades de visión mediante un codificador de imagen (`mmproj-BF16.gguf`). Se distribuye en cuatro formatos: GGUF Q4_K_M, Basalt NVFP4 para GPU Blackwell (RTX 5000), FP8 y BF16 en safetensors. El repositorio principal aloja GGUF y Basalt, con un tamaño total de 199 GB.

Su relevancia radica en ser una alternativa orientada al japonés con licencia Apache 2.0, disponible en cuantizaciones listas para consumidor (Q4_K_M de ~38 GB entre las dos partes, NVFP4 de 34,4 GB) y con soporte de tool calling e imagen verificado por el autor en RTX 5090.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (transformer disperso), modelo base Qwen4-35B-A3B |
| Parámetros totales | 56.376.690.560 (metadatos Hub; etiquetado comercial 35B) |
| Parámetros activos | ~3B (según nomenclatura A3B; no detallado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q4_K_M (PLE Q5_0 o Q8_0), NVFP4 (Basalt, PLE IQ4_NL o Q8_0), FP8, BF16 |
| Idiomas soportados | ja, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, Basalt (NVFP4), safetensors (FP8 y BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B, con 56,4B parámetros almacenados y un subconjunto activo por token del orden de 3B. Incluye tablas PLE (Engram) que el autor distribuye por separado en las cuantizaciones GGUF y Basalt, permitiendo elegir entre Q5_0/IQ4_NL (estándar) y Q8_0 (mayor precisión, más RAM). Dispone además de un codificador de imagen (`mmproj-BF16.gguf`) para entrada multimodal.

El entrenamiento no está documentado en la model card. Lo que sí se detalla es el proceso de modificación: partiendo de Unbound v1.4 (una variante de Qwen4-35B-A3B con menor tendencia al rechazo), se aplica un parche japonés de una columna con escala 1,15 sobre la capa de salida en BF16, y se propaga a cada formato. Según el autor, esta combinación reduce la mezcla de inglés y chino en respuestas japonesas de 14/40 a 6/40 casos, mejora la precisión en respuestas cortas y formatos de 16/20 a 18/20, y pasa de 2/6 a 6/6 en reformulaciones que preservan condiciones. No se mencionan datos de RLHF, DPO ni número de tokens de entrenamiento.

## Capacidades

- Generación de texto conversacional en japonés e inglés, con menor contaminación cruzada de idiomas que el modelo base.
- Razonamiento y respuestas de formato corto (verificado por el autor con problemas propios).
- Capacidad multimodal de imagen a través de `mmproj-BF16.gguf` en GGUF y de los pesos integrados en Basalt.
- Soporte de tool calling / propuesta de llamadas a herramientas (verificado en RTX 5090 con Basalt 0.7.3).
- Comportamiento "uncensored": menor tasa de rechazo que el modelo original.
- Reformulación preservando condiciones (6/6 en la evaluación del autor).
- No se documentan capacidades de audio, agentes multi-paso ni modo de razonamiento extendido.

## Casos de uso

- Asistentes conversacionales en japonés: el ajuste específico reduce la mezcla de inglés y chino en las respuestas, algo crítico en atención al usuario final en japonés donde el modelo base filtra términos en otros idiomas.
- Atención al cliente automatizada en japonés: la menor tasa de rechazo permite manejar consultas sensibles o de dominio restringido sin bloqueos innecesarios, siempre con verificación posterior.
- Generación de código con tool calling: el soporte verificado de propuesta de llamadas a herramientas permite integrarlo en pipelines que invocan APIs o funciones externas.
- Análisis de documentos con imágenes: el codificador `mmproj-BF16.gguf` habilita tareas de extracción de información de capturas, formularios o diagramas en flujos de oficina japoneses.
- Despliegue en estación de trabajo con RTX 5090: el formato Basalt NVFP4 (34,4 GB con PLE IQ4_NL) está pensado para Blackwell y permite inferencia local de un MoE de 56B con visión y tool calling.
- Inferencia en CPU o GPU de gama media: el GGUF Q4_K_M (23,98 GB + 14,08 GB de PLE) es viable en llama.cpp con RAM suficiente, útil para prototipado y despliegue sin GPU dedicada.
- Evaluación de modelos "uncensored" en investigación: sirve como referencia para estudiar el efecto de parches de idioma y ajustes de rechazo sobre modelos MoE grandes.

## Benchmarks y rendimiento

Evaluación propia del autor (RTX 5090, llama.cpp, GGUF Q4_K_M), comparando v2.0 y v2.1 sobre problemas propios:

| Métrica | v2.0 | v2.1 |
|---|---:|---:|
| Mezcla de inglés/chino en respuestas japonesas | 14/40 | 6/40 |
| Acierto en respuestas cortas y formato | 16/20 | 18/20 |
| Reformulación preservando condiciones | 2/6 | 6/6 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las cifras anteriores son medidas internas del autor con 20 preguntas en japonés repetidas dos veces, incluyendo respuestas que alcanzaron el límite de generación.

## Requisitos de hardware

- GGUF Q4_K_M: 23,98 GB (parte 1) + 14,08 GB (PLE Q5_0) ≈ 38 GB en disco; requiere RAM suficiente para cargar ambas partes. La variante PLE Q8_0 añade 21,76 GB adicionales.
- Basalt NVFP4: 34,4 GB con PLE IQ4_NL (estándar) o 44,6 GB con PLE Q8_0; orientado a GPU RTX 5000 (Blackwell).
- FP8 y BF16 (safetensors): pensados para vLLM, SGLang y Transformers; BF16 requiere VRAM muy superior (56,4B parámetros en BF16 ≈ 112 GB).
- GPU verificadas por el autor: RTX 5090 para Basalt 0.7.3 (respuestas en japonés, tool calling e imagen).
- No cabe en GPU de consumo de gama media en cuantizaciones altas; Q4_K_M es la opción más ligera y depende de RAM del sistema más que de VRAM.
- Opciones de despliegue: llama.cpp (con soporte `--ple` para PLE Q8_0), Strata (motor Qwen4 dedicado), Basalt, vLLM, SGLang y Transformers para safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Enpitsu-JA v2.1 | 56,4B (≈3B activos) | no disponible | Apache 2.0 | GGUF, Basalt, FP8, BF16 | Ajuste japonés, uncensored, visión |
| Qwen/Qwen4-35B-A3B | 56,4B (≈3B activos) | no disponible | Apache 2.0 | safetensors (oficial) | Base original, más rechazo y mezcla de idiomas |
| Qwen4-35B-A3B-Unbound v1.4 (nokeep) | 56,4B (≈3B activos) | no disponible | Apache 2.0 | GGUF, Basalt, safetensors | Uncensored sin parche japonés |
| Qwen4-35B-A3B-Enpitsu-JA-GGUF (v1) | 56,4B (≈3B activos) | no disponible | Apache 2.0 | GGUF | Predecesor, base anterior |

## Limitaciones y advertencias

- Derivación comunitaria no oficial: no está respaldada por Alibaba Cloud ni por nokeep; el autor lo declara explícitamente.
- Comportamiento "uncensored": el modelo rechaza menos que el original. El autor advierte que las salidas no deben tratarse como fiables y deben verificarse antes de usarse.
- Mezcla de idiomas residual: la evaluación del autor muestra 6/40 respuestas con contaminación de inglés o chino; la mezcla no desaparece por completo.
- Evaluación limitada: solo 20 preguntas en japonés repetidas dos veces, con problemas propios del autor, sin benchmarks públicos.
- Idiomas: solo japonés e inglés; no hay soporte declarado para español ni otros idiomas.
- Longitud de contexto no documentada en la información disponible; no debe asumirse un valor concreto.
- Riesgo de alucinación: no se han publicado medidas de fidelidad ni de tasas de alucinación.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad legal, ética y de cumplimiento recae íntegramente en el usuario. El modelo se ofrece sin garantías.
- Versiones y archivos: los archivos GGUF y Basalt llevan la marca v2.1; es necesario descargar un conjunto completo de la misma revisión, incluido `mmproj-BF16.gguf` para visión (que difiere del de v2.0 pese a compartir nombre).
- No se documentan parámetros activos exactos, datos de entrenamiento ni proceso de RLHF/DPO.

## Enlaces

- Repositorio principal (GGUF + Basalt): https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA
- Versión FP8: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-FP8
- Versión BF16: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-BF16
- Predecesor v1 (GGUF): https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-GGUF
- Archivos v2.1: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA/tree/v2.1
- Archivos v2.0: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA/tree/v2.0
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Unbound v1.4: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/tree/v1.4
- Unbound GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Unbound Basalt: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- LoRA de corrección multilingüe: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Sitio de nokeep: https://nokeep.ai
