# zelusmeetai/Frost-Cyber-Mini-v1.1-Q4_0-GGUF

## Resumen

Frost-Cyber-Mini-v1.1-Q4_0-GGUF es una cuantizacion en formato GGUF con cuantizacion pura Q4_0 del modelo FrostWolfAI/Frost-Cyber-Mini-Uncensored-v1.1, publicada por el usuario zelusmeetai. El modelo base tiene 4.112.079.360 parametros (aproximadamente 4,1 mil millones) y esta orientado a conversacion y despliegue on-device. La motivacion principal de esta publicacion concreta es disponer de un archivo GGUF en el que todos los bloques cuantizables usen Q4_0, requisito del backend Qualcomm Hexagon (NPU) de llama.cpp y de las pruebas de autodiagnostico en GPU del autor.

El archivo resultante ocupa 2.319.081.664 bytes (unos 2,3 GB) y se genero con `llama-quantize` de la release b13368 de llama.cpp a partir de una cuantizacion Q4_0 previa de bartowski, usando los parametros `--allow-requantize --pure`. Se distribuye bajo licencia Apache-2.0, la misma declarada por el modelo fuente.

Su relevancia es practica: permite ejecutar un modelo de ~4B parametros en hardware con recursos limitados (moviles con NPU Hexagon, GPUs de consumo, CPUs) con un formato compatible con llama.cpp y con pesos de bloque homogeneos Q4_0, lo que simplifica la integracion en runtimes que exigen ese tipo de cuantizacion concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, sin detalle en la informacion proporcionada) |
| Parametros totales | 4.112.079.360 (~4,1B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 pura (todos los bloques cuantizables en Q4_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Tamano del archivo | 2.319.081.664 bytes (~2,3 GB) |
| SHA-256 | 49b43c60e41147cea9ad4ca735e726145f06eec672bea2db08fa353cda73491d |
| Modelo base | FrostWolfAI/Frost-Cyber-Mini-Uncensored-v1.1 |
| Libreria | gguf |
| Herramienta de cuantizacion | llama-quantize (llama.cpp release b13368) |
| Metodo | `--allow-requantize --pure` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de atencion, numero de capas, dimensiones, uso de GQA, etc.) ni sobre su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). La model card de esta publicacion solo documenta el proceso de cuantizacion, no el entrenamiento.

El proceso de cuantizacion si esta detallado: se parte del archivo `FrostWolfAI_Frost-Cyber-Mini-Uncensored-v1.1-Q4_0.gguf` publicado por bartowski (commit `94aad7302aa97619a4e8d0aefc3a697d35a73f73`, SHA-256 `51aaf3ff37738a72303283e9e4bdf6095e52353f42cd039e2f7804c8aae95c85`) y se re-cuantiza con `llama-quantize --allow-requantize --pure ... Q4_0`. El objetivo tecnico es garantizar que todos los bloques cuantizables queden en Q4_0, ya que las GGUFs publicadas mezclan otros tipos de cuantizacion y eso rompe el backend Qualcomm Hexagon (NPU) de llama.cpp y las pruebas de autodiagnostico en GPU. No se documenta el uso de imatrix en el comando de cuantizacion, aunque la etiqueta `imatrix` aparece en los tags del repositorio.

## Capacidades

- Generacion de texto conversacional (el tag `conversational` figura en el repositorio).
- Ejecucion on-device mediante llama.cpp, incluido el backend Qualcomm Hexagon (NPU).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes o vision: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles (no se listan idiomas).
- Modo thinking, audio u otras capacidades especiales: no disponibles.

## Casos de uso

- Inferencia on-device en dispositivos con NPU Qualcomm Hexagon: el archivo esta pensado explicitamente para el backend Hexagon de llama.cpp, que exige pesos de bloque Q4_0; se usaria para ejecutar el modelo localmente en moviles o dispositivos embebidos con esa NPU sin depender de la nube.
- Chat local en equipos de consumo: con ~2,3 GB de pesos Q4_0, el modelo cabe en GPUs de consumo y en CPUs modernas via llama.cpp, permitiendo un asistente conversacional offline.
- Pruebas de autodiagnostico en GPU: el autor menciona que su self-test en GPU necesita Q4_0 puro, por lo que este archivo sirve como referencia para validar kernels y backends de cuantizacion.
- Integracion en pipelines con llama.cpp: al ser un GGUF estandar generado con `llama-quantize`, se puede cargar directamente en llama.cpp, Ollama u otros runtimes compatibles con GGUF para prototipos de aplicaciones conversacionales.
- Evaluacion de cuantizacion: util para comparar la calidad de una Q4_0 pura frente a cuantizaciones mixtas del mismo modelo base en tareas de generacion de texto.
- Despliegue en entornos con memoria muy limitada: el tamano de 2,3 GB permite ejecutar el modelo en dispositivos con 4-8 GB de RAM/VRAM, escenario habitual en portatiles y placas embebidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~2,3 GB solo para los pesos en Q4_0; con overhead de contexto y runtime, el consumo real sera mayor (no se proporcionan cifras exactas).
- GPU recomendadas: no se especifican; por tamano, el modelo es apto para GPUs de consumo (por ejemplo, RTX 3060/4060 o superiores) y para NPU Qualcomm Hexagon.
- Cabe en GPU de consumo: si, dado el tamano de 2,3 GB en Q4_0.
- Opciones de despliegue: llama.cpp (incluido backend Qualcomm Hexagon), y en general runtimes compatibles con GGUF; compatibilidad con Ollama, vLLM o TGI no esta confirmada en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el unico comparable directo identificable es el propio modelo base y sus otras cuantizaciones:

| Modelo | Parametros | Formato | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| zelusmeetai/Frost-Cyber-Mini-v1.1-Q4_0-GGUF | ~4,1B | GGUF Q4_0 pura | no disponible | Apache-2.0 | Re-cuantizacion pura Q4_0 para Hexagon/GPU self-test |
| FrostWolfAI/Frost-Cyber-Mini-Uncensored-v1.1 | ~4,1B | no disponible | no disponible | Apache-2.0 (segun fuente) | Modelo base |
| bartowski/FrostWolfAI_Frost-Cyber-Mini-Uncensored-v1.1-GGUF | ~4,1B | GGUF (cuantizacion mixta) | no disponible | Apache-2.0 (segun fuente) | Origen de la Q4_0 re-cuantizada |

## Limitaciones y advertencias

- El modelo base se denomina "Uncensored"; no se documenta el filtrado de contenido ni las salvaguardas, por lo que el riesgo de generar contenido inapropiado o no alineado debe considerarse en produccion.
- Riesgo de alucinacion: no se proporcionan evaluaciones de fiabilidad; al ser un modelo de ~4B, es esperable una tasa de alucinacion mayor que en modelos de mayor tamano (no cuantificada en la informacion disponible).
- No se listan idiomas soportados ni longitud de contexto, lo que impide garantizar el comportamiento multilingue o en contextos largos.
- La cuantizacion Q4_0 es agresiva; puede degradar la calidad respecto a pesos de mayor precision (no se aportan metricas de esa degradacion).
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de la cuantizacion intermedia de bartowski, ya que la informacion solo declara Apache-2.0 "segun la model card fuente".
- El archivo esta pensado para requisitos concretos (Q4_0 pura para Hexagon/GPU); en otros backends puede no ofrecer ventajas frente a cuantizaciones mixtas.
- No hay informacion sobre tool calling, agentes ni capacidades de codigo, por lo que no deben asumirse en produccion sin validacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zelusmeetai/Frost-Cyber-Mini-v1.1-Q4_0-GGUF
- Modelo base: https://huggingface.co/FrostWolfAI/Frost-Cyber-Mini-Uncensored-v1.1
- Cuantizacion de origen (bartowski): https://huggingface.co/bartowski/FrostWolfAI_Frost-Cyber-Mini-Uncensored-v1.1-GGUF
- llama.cpp (herramienta de cuantizacion): https://github.com/ggml-org/llama.cpp
