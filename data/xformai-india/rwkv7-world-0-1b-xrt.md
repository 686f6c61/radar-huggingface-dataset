# XformAI-india/RWKV7-World-0.1B-xrt

## Resumen

RWKV7-World-0.1B-xrt es una conversión del modelo base RWKV/RWKV7-Goose-World2.8-0.1B-HF al formato `.xrt`, un contenedor de archivo único para el runtime de inferencia en dispositivo XRT de XformAI. El modelo original pertenece a la familia RWKV-7 "Goose", una arquitectura recurrente (no transformer) de 0,1B parámetros desarrollada por el proyecto RWKV. Esta conversión no reentrena pesos: solo cambia el número de bits por peso y empaqueta el modelo junto con su tokenizador en un único fichero.

La relevancia de esta ficha radica en que ilustra el despliegue de modelos recurrentes de muy bajo coste computacional en dispositivos móviles. Según la model card, la versión cuantizada a 4 bits ocupa 131 MB y alcanza 142 tokens/s en la CPU de un MediaTek Dimensity 1200 con cuatro hilos. El autor advierte que se trata de un modelo muy pequeño, capaz de responder preguntas simples pero propenso a añadir detalles incorrectos.

La licencia declarada es Apache 2.0, heredada del modelo base. El repositorio ocupa 1,0 GB e incluye cinco variantes de cuantización (16, 8, 6, 5 y 4 bits por peso).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 "Goose" (recurrente, no transformer) |
| Parametros totales | 0,1B (aproximadamente 100 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 16, 8, 6, 5 y 4 bits por peso (formato .xrt) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .xrt (archivo único con tokenizador incluido) |

## Arquitectura y entrenamiento

El modelo base es RWKV-7 "Goose" World2.8 0.1B, una arquitectura recurrente de la familia RWKV que sustituye la atención cuadrática de los transformers por un mecanismo de estado recurrente lineal. Esta característica reduce el coste de inferencia y permite ejecutar el modelo en CPU de dispositivos móviles. La conversión a `.xrt` no modifica los pesos: según la model card, el proceso de conversión coincide con el paquete oficial de los creadores en 58 de 58 posiciones probadas, con una diferencia máxima de 0,00002 en una puntuación.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card indica únicamente que los pesos provienen del checkpoint publicado por el proyecto RWKV y que no se reentrenó nada durante la conversión. Se probó una variante de 3 bits que no se publicó porque, aunque nombraba correctamente París, sumaba mal.

## Capacidades

- Generación de texto en modo texto-a-texto.
- Respuesta a preguntas simples de conocimiento general (la model card cita como ejemplo que nombra París como capital de Francia en todas las anchuras de bits).
- Ejecución en dispositivo (on-device) mediante el runtime XRT, con soporte de chat por línea de comandos.
- Inferencia en CPU de teléfono móvil con múltiples hilos (cuatro hilos en el ejemplo).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de preguntas simples en móvil sin conexión: el modelo cabe en 131 MB en cuantización de 4 bits y responde a 142 tokens/s en CPU de un Dimensity 1200, lo que permite integrarlo en aplicaciones Android para consultas básicas de conocimiento general sin depender de la nube.
- Clasificación o etiquetado ligero de texto en dispositivo: al ser un modelo de 0,1B con inferencia rápida en CPU, puede usarse para tareas de categorización de mensajes o detección de intención en aplicaciones locales donde no se requiere alta precisión.
- Prototipado de pipelines de inferencia con runtime XRT: los ficheros `.xrt` incluyen el tokenizador y permiten validar el flujo completo de carga, tokenización y generación con un solo comando (`xrt ... chat`).
- Evaluación de cuantización en modelos recurrentes: las cinco variantes de bits permiten comparar el impacto de la cuantización en calidad y velocidad (de 68 tokens/s a 16 bits hasta 142 tokens/s a 4 bits) en un mismo dispositivo.
- Generación de texto corto en entornos con restricciones de memoria: la variante de 4 bits (131 MB) es adecuada para dispositivos con poca RAM donde no caben modelos transformer equivalentes.
- Experimentación educativa con arquitecturas recurrentes: sirve para demostrar el funcionamiento de RWKV-7 en un entorno de bajo coste, aunque la model card advierte que el modelo añade detalles que pueden ser incorrectos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta datos de velocidad de inferencia en un MediaTek Dimensity 1200 (cuatro hilos, CPU):

| Fichero | Bits por peso | Tamano | Velocidad en telefono |
|---|---|---|---|
| `RWKV7-World-0.1B-q16.xrt` | 16 | 386 MB | 68 tokens/s |
| `RWKV7-World-0.1B-q8.xrt` | 8 | 201 MB | 132 tokens/s |
| `RWKV7-World-0.1B-q6.xrt` | 6 | 177 MB | 121 tokens/s |
| `RWKV7-World-0.1B-q5.xrt` | 5 | 154 MB | 132 tokens/s |
| `RWKV7-World-0.1B-q4.xrt` | 4 | 131 MB | 142 tokens/s |

La model card indica que las capas del modelo se ejecutan solo en el procesador; solicitar la GPU no cambia el resultado.

## Requisitos de hardware

- VRAM estimada para inferencia: no se especifica VRAM porque el modelo está pensado para CPU; el tamaño en disco y memoria oscila entre 131 MB (4 bits) y 386 MB (16 bits).
- GPU recomendadas: no disponibles; la model card indica que el modelo se ejecuta solo en CPU y que la GPU no aporta mejora.
- Cabe en GPU de consumo: sí, por tamaño (131-386 MB), aunque el runtime XRT documentado no aprovecha la GPU.
- Opciones de despliegue: runtime XRT de XformAI mediante el comando `xrt <fichero>.xrt chat "<prompt>" --threads 4`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: 68 tokens/s (16 bits) a 142 tokens/s (4 bits) en CPU de MediaTek Dimensity 1200 con cuatro hilos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables en la información proporcionada para establecer una comparativa rigurosa con alternativas de la misma categoría.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| RWKV7-World-0.1B-xrt | 0,1B | no disponible | Apache 2.0 | .xrt | Recurrente, on-device, cuantizado |
| RWKV7-Goose-World2.8-0.1B-HF (base) | 0,1B | no disponible | no disponible en esta ficha | safetensors (presumible) | Checkpoint original del proyecto RWKV |
| Alternativas de 0,1B | no disponible | no disponible | no disponible | no disponible | Sin datos en la información proporcionada |

## Limitaciones y advertencias

- Modelo muy pequeño: la model card advierte explícitamente que responde preguntas simples y añade detalles que pueden ser incorrectos.
- Riesgo de alucinación elevado en tareas de conocimiento general y aritmética; la variante de 3 bits se descartó porque sumaba mal.
- No se documentan sesgos conocidos ni composición del dataset de entrenamiento.
- Longitud de contexto e idiomas soportados no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base RWKV7-Goose-World2.8-0.1B-HF, no detallada en esta ficha.
- Dependencia del runtime XRT de XformAI: el formato `.xrt` no es estándar y requiere ese runtime para su despliegue.
- Ejecución solo en CPU según la model card; no hay soporte documentado de aceleración por GPU.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/XformAI-india/RWKV7-World-0.1B-xrt
- Modelo base: https://huggingface.co/RWKV/RWKV7-Goose-World2.8-0.1B-HF
- Proyecto RWKV: no disponible en la información proporcionada
- Runtime XRT: no disponible en la información proporcionada
