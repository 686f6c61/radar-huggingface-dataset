# Xylolabs/Qwen3.5-9B-CoreML

## Resumen

Qwen3.5-9B-CoreML es una conversion a Core ML del modelo de texto Qwen3.5-9B, empaquetada por Xylolabs para ejecutarse en el Apple Neural Engine con pesos de 8 bits. El paquete ocupa 9,1 GB e incluye todo lo necesario para la inferencia local en Macs con chip de Apple, con ventana de hasta 4096 tokens para prompt y respuesta combinados.

Su relevancia radica en que permite ejecutar un modelo de 9B parametros en hardware de consumo de Apple sin GPU dedicada, con una tasa de lectura de prompt de 349 tokens por segundo y de generacion de 7,6 tokens por segundo en un Mac mini con M4. La fidelidad respecto al modelo original en FP32 es alta: la divergencia KL en WikiText-2 es de 0,00043 y el 99,8% de los tokens mas probables coinciden.

Publicado el 29 de diciembre de 2026 y actualizado el dia siguiente, el repositorio tiene un perfil bajo de adopcion (102 descargas, 1 like) y no incluye resultados de benchmarks estandar de calidad como MMLU o HumanEval en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-9B); empaquetado Core ML para Neural Engine |
| Parametros totales | 9B (según nombre del modelo base) |
| Parametros activos | No disponible (no indicado como MoE) |
| Longitud de contexto | 4.096 tokens (prompt y respuesta combinados) |
| Tipos de cuantizacion | Pesos de 8 bits |
| Idiomas soportados | No disponible oficialmente; la evaluacion menciona ingles y coreano |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (paquete `.mlmodelc`/`.mlpackage`; libreria `coreml`) |

## Arquitectura y entrenamiento

El modelo es una conversion cuantizada a 8 bits del text model Qwen3.5-9B, empaquetada en formato Core ML para aprovechar el Apple Neural Engine. No se aportan datos en la informacion disponible sobre la arquitectura interna detallada del modelo original (atencion, capas, mecanismos de atencion lineal o decodificacion especulativa), ni sobre el volumen o composicion de los datos de entrenamiento, ni sobre si hubo fases de RLHF o DPO.

La contribucion tecnica de este repositorio es el pipeline de cuantizacion y empaquetado (Xylolabs referencia su proyecto `tensix-bfp-gptq`), orientado a mantener la fidelidad del modelo original en BF16/FP32 tras la conversion. La evaluacion contra el original en FP32 reporta divergencias KL muy bajas y porcentajes de coincidencia del token mas probable entre 98,8% y 99,8% en distintos conjuntos.

## Capacidades

- Generacion de texto autoregresiva con un bucle de muestreo propio (la clase `Model` expone `read` y `logits`).
- Razonamiento y generacion de texto en ingles y coreano segun los conjuntos evaluados; el resto de idiomas no esta documentado.
- Ejecucion local en el Apple Neural Engine sin GPU dedicada.
- Prompt y respuesta conjuntos de hasta 4096 tokens.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking.
- El modelo base Qwen3.5-9B puede tener mas capacidades que las listadas aqui, pero en esta ficha solo se documentan las verificables en la informacion disponible.

## Casos de uso

- Asistentes locales en macOS: ejecutar un modelo de 9B en un Mac con chip M (M1/M2/M3/M4) sin conexion a la nube, aprovechando la ventana de 4096 tokens para conversaciones moderadas.
- Resumen y analisis de documentos cortos: leer hasta ~4096 tokens de contenido y generar resumenes o extracciones en local, con la ventaja de privacidad de no enviar datos a un servidor.
- Generacion de texto en herramientas de escritorio: integrar la clase `Model` de `q35.py` en aplicaciones Swift/Python que necesiten completions o redaccion asistida.
- Procesamiento por lotes de prompts largos: con 349 tokens/s de lectura, encaja en tareas de clasificacion o extraccion sobre volumenes moderados de texto.
- Escenarios con requisito de privacidad: analisis de texto confidencial (clinico, legal, interno) que no puede salir de la maquina.
- Prototipado de investigacion sin GPU: usar el paquete Core ML como referencia rapida para validar prompts e hipotesis en hardware Apple.
- Generacion en ingles y coreano: la evaluacion cubre especificamente ambos idiomas, por lo que es adecuado para tareas en esos dos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publica una evaluacion de fidelidad y rendimiento en el repositorio:

| Metrica | Resultado |
|---|---|
| Divergencia KL (WikiText-2) | 0,00043 |
| Coincidencia token mas probable (WikiText-2) | 99,8% |
| Divergencia KL (Wikipedia coreana) | 0,00023 |
| Coincidencia token mas probable (Wikipedia coreana) | 99,8% |
| Divergencia KL (texto plano EN/KO) | 0,00021 |
| Coincidencia token mas probable (texto plano EN/KO) | 98,8% |
| Divergencia KL (chats EN/KO) | 0,00030 |
| Coincidencia token mas probable (chats EN/KO) | 99,6% |

Rendimiento en Mac mini M4 (Neural Engine):

| Operacion | Velocidad | Energia |
|---|---|---|
| Generacion de respuesta | 7,6 tokens/s | 0,70 J por token |
| Lectura de prompt | 349 tokens/s | 0,021 J por token |

Tiempo de arranque: ~88 segundos la primera vez (preparacion del empaquetado Core ML), ~1 segundo en arranques posteriores.

## Requisitos de hardware

- Apple silicon (M1/M2/M3/M4) con macOS 15 o superior.
- ~20 GB de espacio libre en disco, la mitad para la copia que macOS prepara para el Neural Engine.
- Paquete de 9,1 GB descargable.
- Inferencia en el Apple Neural Engine; no requiere GPU dedicada.
- No esta disenado para CUDA, A100, H100 ni RTX: es un paquete Core ML exclusivo de hardware Apple.
- No se documenta despliegue via vLLM, llama.cpp, Ollama o TGI; la ejecucion es mediante `q35.py` con `pyobjc-framework-CoreML` y `pyobjc-framework-Quartz`.
- Latencia y throughput estimados: 7,6 tokens/s de generacion y 349 tokens/s de lectura de prompt en M4 (segun la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-CoreML | 9B | 4096 tokens (prompt+respuesta) | Core ML, 8 bits | Apache-2.0 | HF (102 descargas) |
| Qwen/Qwen3.5-9B (original) | 9B | No disponible especificamente para esta ficha | Transformers/BF16/FP32 | Apache-2.0 | HF oficial |
| Qwen3.5-9B en GGUF/llama.cpp (no disponible) | 9B | No disponible | GGUF | Apache-2.0 | No disponible |

Comparativas de rendimiento (MMLU, HumanEval, etc.) no disponibles. La alternativa mas directa es el modelo original Qwen3.5-9B en GPU o el paquete GGUF para CPU/GPU, pero no se dispone de datos de comparacion numerica en la informacion proporcionada.

## Limitaciones y advertencias

- Sospecha de sesgos: no se documentan sesgos especificos del modelo; hereda los del modelo base Qwen3.5-9B, que no estan descritos aqui.
- Riesgo de alucinacion: no cuantificado en la model card; la evaluacion cubre fidelidad frente al original, no veracidad.
- Contexto limitado a 4096 tokens combinados, inferior a otros modelos de la misma familia.
- Idiomas: solo ingles y coreano estan evaluados; el rendimiento en castellano u otros idiomas no esta documentado.
- Licencia Apache-2.0, sin restricciones conocidas de uso comercial; el repositorio referencia `LICENSE` y `NOTICE` para los detalles.
- Requiere macOS 15+, Apple silicon y ~20 GB de disco; no es portable a Linux/Windows.
- Necesita numpy, tokenizers, huggingface_hub, pyobjc-framework-CoreML y pyobjc-framework-Quartz.
- Primera ejecucion lenta (~88 s) por preparacion del empaquetado por parte de macOS.
- El bajo numero de descargas y likes sugiere un modelo poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-CoreML
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-9b-coreml/
- Proyecto Xylolabs (referencia en el README): https://github.com/XylolabsInc/tensix-bfp-gptq
- `BENCHMARKS.md`: https://huggingface.co/Xylolabs/Qwen3.5-9B-CoreML/blob/main/BENCHMARKS.md
- `LICENSE`: https://huggingface.co/Xylolabs/Qwen3.5-9B-CoreML/blob/main/LICENSE
- `NOTICE`: https://huggingface.co/Xylolabs/Qwen3.5-9B-CoreML/blob/main/NOTICE
