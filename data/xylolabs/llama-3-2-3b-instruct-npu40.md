# Xylolabs/Llama-3.2-3B-Instruct-NPU40

## Resumen

Llama-3.2-3B-Instruct-NPU40 es una compilación del decodificador de texto de meta-llama/Llama-3.2-3B-Instruct (revisión `0cb88a4f764b7a12671c53f0838cd831a0843b95`) realizada por Xylolabs para su ejecución en tarjetas NPU PCIe mediante el compilador `xylo-npu-compiler`. No se trata de un modelo nuevo ni de un reentrenamiento: es una conversión cuantizada a formatos propietarios `.n40pack` que empaquetan los pesos para el hardware NPU de Xylolabs.

El paquete incluye dos variantes en precisión W8A16 (pesos de 8 bits, activaciones de 16 bits): una con esquema Global8 de 4,05 GB y otra con configuración 4-core de 4,03 GB. El repositorio completo ocupa 8,1 GB y se carga con `xylo-npu-runtime` v0.16.0 o superior. Su relevancia es acotada: interesa únicamente a quienes despliegan inferencia sobre tarjetas NPU de Xylolabs y necesitan un modelo de 3B con licencia permisiva para tareas de texto en inglés, coreano y multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct); empaquetada en formato NPU propietario `.n40pack` |
| Parametros totales | 3B (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | W8A16; variantes Global8 (4,05 GB) y 4-core (4,03 GB) |
| Idiomas soportados | Ingles, coreano, multilingue |
| Licencia | Xylolabs Proprietary License 1.0 para los archivos compilados; Llama 3.2 Community License Agreement y Acceptable Use Policy para el modelo original |
| Formato de pesos | `.n40pack` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct, un transformer decoder-only denso con 3.000 millones de parámetros desarrollado por Meta. Xylolabs no ha reentrenado el modelo: parte de la revisión `0cb88a4f764b7a12671c53f0838cd831a0843b95` del checkpoint original y aplica una cuantización W8A16 con dos configuraciones de empaquetado (Global8 y 4-core) orientadas a su tarjeta NPU PCIe.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO específicos de esta compilación; dichos detalles corresponderían al modelo base de Meta y no se incluyen en la model card. La innovación técnica de esta publicación es exclusivamente el formato `.n40pack` y la compatibilidad con `xylo-npu-runtime` v0.16.0 o posterior.

## Capacidades

- Generación de texto en inglés, coreano y otros idiomas etiquetados como multilingüe.
- Razonamiento y respuesta a instrucciones, heredados del ajuste instruct de Llama 3.2 3B.
- Generación de código y matemáticas básicas, propias del modelo base de 3B.
- No se documenta soporte explícito de tool calling o function calling en la información proporcionada.
- No se documenta soporte de agentes ni de razonamiento multi-paso en la model card.
- Capacidades multimodales: no disponibles (la compilación contiene únicamente el decodificador de texto).
- Ejecución restringida al runtime y hardware NPU de Xylolabs.

## Casos de uso

- Inferencia de texto sobre tarjetas NPU PCIe de Xylolabs: el paquete está compilado específicamente para `xylo-npu-runtime` v0.16.0+, por lo que es la vía directa para desplegar un modelo de 3B en ese hardware sin conversiones adicionales.
- Asistentes conversacionales ligeros en inglés y coreano: el modelo base está ajustado para instrucciones y su tamaño de 3B permite respuestas de baja latencia en entornos con recursos limitados.
- Clasificación y extracción de información en pipelines de texto: tareas de etiquetado, resumen o extracción de entidades donde no se requiere un modelo de gran escala.
- Prototipado en entornos de borde con NPU: útil para validar cargas de trabajo de generación de texto antes de migrar a modelos mayores.
- Generación de borradores de documentación técnica en inglés: el ajuste instruct permite producir texto estructurado a partir de prompts.
- Traducción y procesamiento multilingüe básico: la etiqueta multilingüe y el soporte de coreano lo hacen apto para tareas sencillas entre esos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: tarjeta NPU PCIe de Xylolabs compatible con `xylo-npu-runtime` v0.16.0 o superior.
- VRAM estimada: no disponible; el tamaño de los archivos `.n40pack` es de 4,05 GB (Global8) y 4,03 GB (4-core), lo que da una referencia del espacio de almacenamiento necesario.
- GPU recomendadas: no disponible; el formato no es ejecutable en GPUs convencionales (A100, H100, RTX 4090) sin conversión previa.
- Compatibilidad con GPU de consumo: no disponible; requiere hardware NPU específico.
- Opciones de despliegue: `xylo-npu-runtime` v0.16.0+; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-NPU40 | 3B | No disponible | `.n40pack` (W8A16) | Xylolabs Proprietary 1.0 + Llama 3.2 Community | Hugging Face, solo para NPU Xylolabs |
| meta-llama/Llama-3.2-3B-Instruct | 3B | No disponible | Safetensors | Llama 3.2 Community License | Hugging Face, ejecutable en GPU/CPU |
| Alternativas de 3B en formato GGUF | ~3B | No disponible | GGUF | Variable segun modelo | Amplia disponibilidad en llama.cpp/Ollama |

La diferencia clave frente al modelo base es el formato propietario y la dependencia de hardware; en capacidades de texto el modelo subyacente es el mismo.

## Limitaciones y advertencias

- Restricción de hardware: los archivos `.n40pack` solo se cargan con `xylo-npu-runtime` v0.16.0+ sobre tarjetas NPU de Xylolabs; no son portables a GPUs ni a runtimes estándar.
- Licencia restrictiva: los archivos compilados se distribuyen bajo Xylolabs Proprietary License 1.0, distinta de la licencia del modelo original; es necesario revisar ambos textos antes de un uso comercial.
- Obligaciones heredadas: el uso debe cumplir la Llama 3.2 Community License Agreement y la Acceptable Use Policy de Meta.
- Riesgo de alucinación: inherente a un modelo de 3B; no se han publicado evaluaciones específicas de esta compilación.
- Cobertura idiomática limitada: solo se declaran inglés, coreano y multilingüe; no hay confirmación de rendimiento en castellano.
- Cuantización W8A16: puede introducir degradación de precisión respecto al checkpoint original en tareas sensibles.
- Longitud de contexto no documentada en la información disponible.
- Sin datos de benchmarks ni de latencia/throughput publicados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-NPU40
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct/tree/0cb88a4f764b7a12671c53f0838cd831a0843b95
- Compilador NPU: https://github.com/XylolabsInc/xylo-npu-compiler
- Repositorio relacionado: https://github.com/XylolabsInc/tensix-bfp-gptq
