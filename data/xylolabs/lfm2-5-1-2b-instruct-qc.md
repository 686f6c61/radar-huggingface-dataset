# Xylolabs/LFM2.5-1.2B-Instruct-QC

## Resumen

LFM2.5-1.2B-Instruct-QC es una cuantizacion del modelo instructivo LiquidAI/LFM2.5-1.2B-Instruct preparada por Xylolabs para su ejecucion sobre la NPU Hexagon de Qualcomm. El artefacto distribuido no son pesos en safetensors, sino contextos binarios QNN (ONNX Runtime con el backend onnxruntime-qnn) compilados para el HTP v68 de la plataforma QCS6490 DragonWing. El modelo base es un decoder hibrido de 16 capas que combina convolucion corta y atencion GQA, cuantizado en W4A16 con cache KV en UINT8 y una longitud de contexto configurada de 1024 tokens.

La relevancia de este repositorio es de despliegue: permite ejecutar un modelo de 1,2 mil millones de parametros en hardware de borde de bajo consumo (el benchmark del autor reporta 130 MB de RSS y 51,5 grados Celsius sobre QCS6490) sin GPU dedicada. El paquete pesa 1,5 GB en el repositorio y los binarios individuales declarados son de 658 MB (AR=1) y 526 MB (AR=64).

Se trata de un proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm, con 85 descargas y 0 likes en el momento de redactar esta ficha. Los pesos del modelo base estan bajo la licencia LFM Open License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder hibrido de 16 capas con convolucion corta y atencion GQA (por herencia del modelo base) |
| Parametros totales | 1,2B (segun la denominacion del modelo base) |
| Parametros activos | No aplica (no es MoE en la informacion disponible) |
| Longitud de contexto | 1024 tokens (ctx_len de los binarios QNN) |
| Tipos de cuantizacion | W4A16 con cache KV en UINT8; contextos binarios QNN para Hexagon NPU |
| Idiomas soportados | Ingles, coreano, chino, japones y multilingue |
| Licencia | LFM Open License v1.0 (campo license: other, license_name: lfm1.0) |
| Formato de pesos | Contextos binarios QNN (ONNX Runtime QNN) para Qualcomm Hexagon; no se distribuyen safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo base, LiquidAI/LFM2.5-1.2B-Instruct, es un decoder de 16 capas que alterna convolucion corta con atencion de grupo de consultas (GQA), una combinacion habitual en la familia LFM2 para reducir el coste de atencion manteniendo capacidad de modelado local. El repositorio QC no reentrena el modelo: toma la revision `b9d816ab510f` del modelo base y genera contextos compilados para la NPU Hexagon mediante el flujo de cuantizacion de Xylolabs.

La cuantizacion aplicada es W4A16 (pesos en 4 bits, activaciones en 16 bits) con cache KV en UINT8, y los binarios estan especializados en dos configuraciones de longitud de generacion: AR=1 y AR=64, lo que implica dos artefactos distintos optimizados para distintos regimenes de inferencia. La ventana de contexto de los binarios es de 1024 tokens. No se dispone en la informacion proporcionada de detalles sobre el corpus de entrenamiento del modelo base, el numero de tokens vistos, ni si se aplico RLHF, DPO o un modo de razonamiento con etiquetas think.

## Capacidades

- Generacion de texto autoregresiva en ingles, coreano, chino y japones, con declaracion de soporte multilingue.
- Uso como modelo instructivo: sigue instrucciones y mantiene conversaciones de un solo turno o multiturno dentro de la ventana de 1024 tokens.
- Ejecucion en NPU Hexagon mediante ONNX Runtime QNN, sin requerir GPU dedicada.
- Dos modos de generacion precompilados (AR=1 y AR=64) que permiten ajustar huella de memoria frente a paralelismo de generacion.
- Inferencia en flujo de prefilling y decodificacion medido en hardware real (pp128 y tg32 en el benchmark del autor).
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Asistentes locales en dispositivos de borde: el modelo cabe en un binario de 526-658 MB y consume 130 MB de RSS en QCS6490, por lo que es adecuado para aplicaciones de texto en equipos embebidos con NPU Hexagon y memoria limitada.
- Clasificacion y extraccion de informacion en el dispositivo: tareas de etiquetado, resumen corto o extraccion de campos sobre entradas de hasta 1024 tokens, evitando enviar datos a la nube.
- Traduccion y atencion multilingue de frases cortas: el modelo declara soporte de ingles, coreano, chino y japones, lo que encaja en interfaces de usuario de dispositivos vendidos en esos mercados.
- Prototipado de aplicaciones de voz a texto con LLM de posprocesado: con una ventana de 1024 tokens se pueden procesar transcripciones breves y generar respuestas o comandos en el propio dispositivo.
- Validacion de pipelines QNN en laboratorio: el repositorio sirve para medir prestaciones reales de la NPU (475,40 tokens/s en pp128 y 20,54 tokens/s en tg32 con AR=1/64) antes de portar modelos mayores.
- Generacion de respuestas en modulos de accesibilidad o automatizacion industrial: con 51,5 grados Celsius en carga y 130 MB de RSS, el modelo es viable en entornos sin refrigeracion activa y sin GPU.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos sobre QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 658 MB / 526 MB | 475,40 | 20,54 | 130 MB / 51,5 °C |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) del modelo base ni de esta cuantizacion en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo se ejecuta en NPU Hexagon y el benchmark reporta 130 MB de RSS en el SoC.
- GPU recomendadas: no disponible; el artefacto esta compilado para Hexagon HTP v68 (QCS6490) y no es un formato portable a GPU.
- Cabe en hardware de consumo: si, en plataformas con NPU Hexagon compatibles (referencia medida: QCS6490 DragonWing). No se documenta compatibilidad con otras plataformas de consumo.
- Opciones de despliegue: ONNX Runtime con el paquete `onnxruntime-qnn`, siguiendo el script `run_lfm25_qc.py` incluido en el repositorio. No se soportan en este repo vLLM, llama.cpp, Ollama ni TGI, que requieren pesos en formatos habituales.
- Latencia y throughput: 475,40 tokens/s en prefill de 128 tokens (pp128) y 20,54 tokens/s en generacion de 32 tokens (tg32) con AR=1/64 en QCS6490.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato de despliegue | Licencia | Estado en el repositorio |
|---|---:|---:|---|---|---|
| LFM2.5-1.2B-Instruct-QC (este) | 1,2B | 1024 tokens (ctx_len QNN) | Contextos binarios QNN para Hexagon NPU | LFM Open License v1.0 | 85 descargas, 0 likes |
| LiquidAI/LFM2.5-1.2B-Instruct | 1,2B | No disponible en la informacion | Pesos del modelo base (no detallado aqui) | LFM Open License v1.0 | Modelo de referencia, revision b9d816ab510f |
| Otras cuantizaciones para NPU Hexagon de modelos de ~1B | No disponible | No disponible | QNN | Variable | No disponible |

No se dispone en la informacion proporcionada de comparativas de rendimiento frente a otros modelos de tamano similar; los unicos numeros son los benchmarks propios sobre QCS6490.

## Limitaciones y advertencias

- El artefacto esta compilado para Hexagon HTP v68 y la plataforma QCS6490; no es portable a GPU o CPU sin recompilar desde el modelo base.
- La longitud de contexto efectiva es de 1024 tokens: insuficiente para documentos largos, historiales extensos o tareas de recuperacion con muchos pasajes.
- La cuantizacion W4A16 y el cache KV en UINT8 pueden degradar la calidad frente al modelo base en tareas sensibles a precision numerica; no se publican evaluaciones comparativas.
- Riesgo de alucionacion no cuantificado: no hay benchmarks de fidelidad ni de tasas de error en la informacion disponible.
- Idiomas: solo se declaran ingles, coreano, chino y japones; el castellano no figura entre los idiomas soportados.
- Licencia LFM Open License v1.0: revisar NOTICE y los terminos antes de uso comercial, ya que el campo de licencia figura como `other`.
- Es un proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- El script `run_lfm25_qc.py` fue reemplazado el 2026-12-29: la version anterior podia bloquear la placa si la NPU rechazaba un archivo de pesos. Usar la version actual.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento con etiquetas think.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-1.2B-Instruct-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct/tree/b9d816ab510f9a28dca37cb182e9da8b0226e13c
- Guia del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/lfm2.5-1.2b-instruct-qc/
- Benchmarks de NPU de Xylolabs: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantizacion bfp-gptq de Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/
