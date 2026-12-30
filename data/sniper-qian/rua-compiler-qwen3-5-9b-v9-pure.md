# sniper-qian/RUA-Compiler-Qwen3.5-9B-V9-Pure

## Resumen

RUA Compiler Qwen3.5-9B V9-Pure es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3.5-9B publicado por el usuario sniper-qian. Su tarea principal es predecir la siguiente llamada a herramienta (tool call) a partir del contexto de tarea y de una observación multimodal, orientado al dominio de robótica y al entorno de simulación RoboTwin. El modelo mantiene la arquitectura y los pesos de condicional generation estándar de Qwen3.5, con un codificador de visión congelado durante el entrenamiento y precisión BF16.

El checkpoint corresponde a la época 10 (paso de optimizador 2790) con un tamaño de lote global de 64. No se dispone de datos sobre composición del dataset ni número de tokens de entrenamiento. Su relevancia radica en ser un punto de partida especializado para pipelines de planificación de acciones robóticas con uso de herramientas, aunque las métricas de rendimiento y la documentación pública son muy limitadas (0 descargas y 0 likes en el momento de la consulta).

Por sus metadatos, el modelo se distribuye bajo licencia Apache 2.0, con 9.409.813.744 parámetros totales y un repositorio de 18,8 GB, e incluye pesos, tokenizador, plantilla de chat y ajustes de generación, sin estado de optimizador ni de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5, conditional generation); codificador de visión congelado en el ajuste fino |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (weights publicados en BF16; sin indicar cuantizaciones precalculadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo se carga con transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal de type image-text-to-text, y conserva los pesos de condicional generation estándar de Qwen3.5. Se ajustó en precisión BF16 con el codificador de visión congelado y un tamaño de lote global de 64. El checkpoint publicado corresponde a la época 10, paso de optimizador 2790.

La tarea de entrenamiento es la predicción de la siguiente llamada a herramienta a partir del contexto de la tarea y de la observación, utilizando las definiciones de herramienta y el formato de observación propios de RUA. El autor indica que se probó con Transformers 5.3.0 usando las clases `AutoProcessor` y `Qwen3_5ForConditionalGeneration`. No se publica información sobre número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Predicción del siguiente tool call a partir del contexto de tarea y de la observación.
- Procesamiento de entrada de imagen más texto (pipeline image-text-to-text).
- Uso de herramientas (tool-use) y formato de observación definido por el autor.
- Conversación multi-turno (tag conversational).
- Capacidades heredadas del modelo base Qwen3.5-9B, aunque no se detallan explícitamente.
- Aplicación en robótica y en el entorno RoboTwin (tags robotics y robotwin).

## Casos de uso

- Planificación de acciones robóticas: dado un objetivo de tarea y una observación visual del entorno, el modelo predice la siguiente llamada de herramienta (por ejemplo, una acción del robot), lo que permite encadenar secuencias de acciones en simulación.
- Integración en RoboTwin: el modelo puede usarse como componente de predicción de acciones dentro de pipelines de simulación robótica que emplean el formato de observación y herramientas de RUA.
- Asistentes con tool calling en domótica o laboratorio: seleccionar y emitir la herramienta adecuada a partir de una imagen del estado del entorno y una instrucción textual.
- Investigación en agentes con visión: actuar como base para experimentos de razonamiento multi-paso con herramientas donde la entrada sea multimodal.
- Generación de conjuntos de datos etiquetados de tool calls: usar el modelo para proponer la siguiente llamada a herramienta en escenarios de robot, como anotadores sintéticos para entrenamiento.
- Demostración y prototipado de agentes multimodales: cargar el checkpoint con `Qwen3_5ForConditionalGeneration` y `AutoProcessor` para validar flujos de observación-acción.
- Evaluación comparativa de herramientas de simulación: servir de referencia para medir la calidad de predicciones de acciones en distintos entornos simulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 9.409.813.744 parámetros en BF16 el peso bruto es de aproximadamente 18,8 GB (coincide con el tamaño del repositorio), por lo que se necesita VRAM adicional para activaciones y caché de contexto.
- GPU recomendadas: no especificadas por el autor; por el tamaño de pesos, se requiere una GPU con memoria de al menos 20-24 GB para BF16 en una sola unidad.
- ¿Cabe en GPU de consumo? Para BF16 no en tarjetas de 8-12 GB; con cuantización no documentada en el repositorio no se puede confirmar disponibilidad en consumer GPU.
- Opciones de despliegue: la model card indica carga mediante Transformers (versión probada 5.3.0), `AutoProcessor` y `Qwen3_5ForConditionalGeneration`; no se documentan soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RUA Compiler Qwen3.5-9B V9-Pure | 9.409.813.744 | no disponible | Predicción de tool call en robótica (RoboTwin) | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (modelo base) | no disponible | no disponible | Multimodal image-text-to-text | no disponible | Hugging Face |
| Alternativas especializadas en tool-use/robótica | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no evaluado; el modelo predice llamadas a herramienta y no se reportan métricas de precisión.
- Limitaciones de contexto o idioma: no se declaran idiomas soportados ni longitud de contexto máxima en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las obligaciones de atribución correspondientes.
- Caveat en producción: el checkpoint es la exposición 10 (paso 2790) de un ajuste fino; no se incluyen estado de optimizador ni de entrenamiento, y no se especifica cuáles son las herramientas y el formato de observación exactos. Es necesario aplicar el formato de RUA antes de la inferencia; sin él, los resultados pueden ser incorrectos.
- El codificador de visión se mantuvo congelado durante el ajuste, por lo que las capacidades visuales dependen del modelo base.
- Los datos de uso del repositorio son mínimos (0 descargas, 0 likes), lo que indica poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/sniper-qian/RUA-Compiler-Qwen3.5-9B-V9-Pure
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia: https://huggingface.co/sniper-qian/RUA-Compiler-Qwen3.5-9B-V9-Pure/blob/main/LICENSE
- Checksums: https://huggingface.co/sniper-qian/RUA-Compiler-Qwen3.5-9B-V9-Pure/blob/main/SHA256SUMS
