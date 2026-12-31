# Xylolabs/Llama-3.1-8B-Instruct-NPU40

## Resumen

Llama-3.1-8B-Instruct-NPU40 es una versión cuantizada y compilada por Xylolabs del modelo meta-llama/Llama-3.1-8B-Instruct (revisión `0e9e39f249a16976918f6564b8830bc894c89659`), dirigida a su ejecución en tarjetas NPU conectadas mediante PCIe. Los ficheros distribuidos recogen únicamente el decodificador de texto del modelo original y se presentan en el formato propietario de paquetes `.n40pack`, generado con la herramienta xylo-npu-compiler del propio autor.

El modelo conserva la tarea de generación de texto del Llama 3.1 de 8 mil millones de parámetros, con soporte declarado para inglés, coreano y multilingüe, y se publica bajo una licencia propietaria de Xylolabs (Xylolabs Proprietary License 1.0) que se superpone a la licencia original Llama 3.1 Community License. Es relevante para desarrolladores que despliegan LLM en hardware NPU o en entornos con restricciones de precisión numérica, aunque el repositorio se publica con 0 descargas y 0 likes y la model card advierte de que los ficheros actuales usan un contenedor antiguo que requiere conversión con el runtime npu40-rt.

El repositorio ocupa aproximadamente 32,6 GB y contiene cuatro paquetes con precisiones mixtas (W8A16, W6A16, W8A8) orientadas a distintos modos de ejecución en la tarjeta NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Llama-3.1-8B-Instruct), compilado para NPU |
| Parametros totales | 8B (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | W8A16 (act. 16-bit, pesos 8-bit), W6A16 (GPTQ Hadamard), W8A8 |
| Idiomas soportados | ingles, coreano, multilingue |
| Licencia | Xylolabs Proprietary License 1.0 (sobre Llama 3.1 Community License) |
| Formato de pesos | `.n40pack` (formato propietario de Xylolabs) |

Precisiones y tamanos publicados en el repositorio:

| Paquete | Precision | Tamano |
|---|---|---:|
| `llama31_8b_w8a16o16_hadamard_global8_m64_h4.n40pack` | W8A16, Global8 | 8.63 GB |
| `llama31_8b_w6a16o16_had_gptq_global8.n40pack` | W6A16, Global8, GPTQ | 6.76 GB |
| `llama31_8b_w8a16_4core.n40pack` | W8A16, 4-core | 8.60 GB |
| `w8a8/llama31_8b_w8a8_4core.n40pack` | W8A8, 4-core | 8.60 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Llama-3.1-8B-Instruct de Meta: un transformer decoder-only con atención por grupos (GQA) y ventana de contexto del modelo original (no documentada en esta ficha de Xylolabs). Sobre esa base, Xylolabs no ha reentrenado el modelo en sentido estricto, sino que ha aplicado cuantización específica para NPU —incluyendo variantes con transformada Hadamard y GPTQ para el nivel W6A16— y compilado el grafo mediante `xylo-npu-compiler` para ejecutarse en sus tarjetas NPU. Las diferentes variantes (`global8`, `4core`) corresponden a modos de partición del cómputo entre núcleos o bloques de la NPU, no a modelos distintos.

No se documentan en la información proporcionada detalles de los datos de entrenamiento originales (volumen de tokens, composición), ni etapas de RLHF/DPO, más allá de lo que hereda del checkpoint `meta-llama/Llama-3.1-8B-Instruct`. Tampoco se describe el proceso exacto de calibración aplicado en cada cuantización.

## Capacidades

- Generación de texto multilingüe (ingles, coreano y multilingue según la ficha).
- Razonamiento y respuesta instructiva, heredados del modelo base Llama-3.1-8B-Instruct.
- Generación de código y matemáticas en la medida que el modelo base lo soporta.
- Uso de etiquetas think y modo de razonamiento del Llama-3.1-Instruct (sin confirmación específica en esta ficha).
- Soporte de tool calling y function calling: heredado del modelo base, no verificado en el fracmento de model card.
- Ejecución en tarjeta NPU PCIe con runtime xylo-npu-compiler / npu40-rt.

## Casos de uso

- Despliegue on-premise en hardware NPU de Xylolabs para asistentes de texto general; el modelo ofrece 8B parámetros en 6,7–8,6 GB por paquete, lo que permite cargar la variante W6A16 en una NPU con memoria moderada.
- Inferencia de baja precisión (W8A8 y W8A16) en servicios de generación de texto donde el consumo de memoria y el ancho de banda de la memoria son críticos.
- Aplicaciones multilingües orientadas a coreano e inglés, alineadas con los idiomas declarados en el repositorio.
- Prototipado y evaluación de pipelines NPU en entornos de investigación, usando la cuantización GPTQ W6A16 como variante más agresiva.
- Integración como backend de generación en herramientas que soporten el formato `.n40pack` y el runtime npu40-rt.
- Evaluación comparativa de cuantización: el repositorio incluye exponentes con W6A16 y W8A8 que permiten contrastar calidad frente a memoria en la misma arquitectura.

No se documentan casos de uso adicionales (visión, audio, agentes autónomos) más allá de lo heredado del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tarjeta NPU PCIe compatible con el runtime `xylo-npu-compiler` y `npu40-rt`. No se especifican modelos concretos de NPU en la información proporcionada.
- Tamaño de cada paquete: 6,76 GB (W6A16), 8,60 GB (W8A16), 8,60 GB (W8A8). Como guía, la VRAM/host memory necesaria debe ser al menos del orden del tamaño del paquete más los buffers de activaciones y KV cache; no se dispone de cifras exactas.
- Compatibilidad con GPU consumer (RTX 4090, etc.) o GPUs de datacenter (A100, H100) no confirmada: el formato `.n40pack` y el compilador están orientados a NPU propietaria.
- Opciones de despliegue: `xylo-npu-compiler` https://github.com/XylolabsInc/xylo-npu-compiler y runtime `npu40-rt`. No se mencionan vLLM, llama.cpp, Ollama ni TGI como compatibles.
- Latencia y throughput estimados: no disponibles.
- Nota: la model card avisa de que los ficheros publicados usan un contenedor antiguo y que `npu40-rt` solo los carga tras convertirlos a las nuevas copias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.1-8B-Instruct-NPU40 | 8B | no disponible | W8A16, W6A16 GPTQ, W8A8 | Xylolabs Proprietary 1.0 + Llama 3.1 | NPU xylo-npu-compiler / npu40-rt |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128K (base) | bf16/fp16 | Llama 3.1 Community License | vLLM, TGI, llama.cpp, transformers |
| Llama-3.1-8B-Instruct GGUF (comunidad) | 8B | 128K (base) | Q4_K_M, Q5_K_M, Q8_0 | Llama 3.1 Community License | llama.cpp, Ollama |

La diferencia clave respecto a las alternativas es el formato `.n40pack` y el runtime específico de Xylolabs, además de la licencia propietaria añadida; en rendimiento y calidad no hay datos comparativos publicados.

## Limitaciones y advertencias

- Licencia propietaria Xylolabs Proprietary License 1.0 superpuesta a la licencia original del modelo base: es imprescindible revisar `LICENSE` y `LICENSE-ORIGINAL` antes de uso comercial; el uso comercial queda condicionado a ambas.
- Los ficheros usan un contenedor antiguo; el runtime `npu40-rt` no puede cargarlos sin conversión previa, lo que puede requerir pasos adicionales no documentados.
- El repositorio solo contiene el decodificador de texto; cualquier componente adicional (tokenizer, configuraciones) debe obtenerse del modelo base o de los ficheros del repositorio.
- Riesgo de alucinación inherente al modelo base Llama-3.1-8B-Instruct, sin mitigaciones adicionales documentadas.
- No se documentan los efectos de la cuantización W6A16/W8A8 sobre la calidad; la variante GPTQ W6A16 puede degradar resultados respecto al modelo original, especialmente en tareas sensibles.
- Idiomas declarados limitados a ingles, coreano y multilingue; no se confirma cobertura de español.
- No hay descargas ni validaciones públicas del repositorio (0 descargas, 0 likes), por lo que la fiabilidad del paquete no está contrastada.
- No se especifica la longitud de contexto soportada por la versión compilada; el runtime NPU puede imponer límites distintos a los del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-NPU40
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct/tree/0e9e39f249a16976918f6564b8830bc894c89659
- Compilador NPU: https://github.com/XylolabsInc/xylo-npu-compiler
- Compilador / herramientas BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia original Llama 3.1: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-NPU40/blob/main/LICENSE-ORIGINAL
- Aviso (NOTICE): https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-NPU40/blob/main/NOTICE
- Política de uso aceptable: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-NPU40/blob/main/USE_POLICY.md
