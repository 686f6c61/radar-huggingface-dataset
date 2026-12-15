# Xylolabs/SmolLM2-135M-Instruct-QC

## Resumen

SmolLM2-135M-Instruct-QC es una version cuantizada del modelo SmolLM2-135M-Instruct de Hugging Face, empaquetada como binarios de contexto QNN para ejecutarse sobre la NPU Hexagon de Qualcomm. El autor de la conversion es Xylolabs, un proyecto comunitario independiente no afiliado a Qualcomm. El modelo original es un decoder compacto de 30 capas con atencion GQA y 135 millones de parametros, pensado para tareas de generacion de texto en entornos con recursos muy limitados.

La relevancia de esta variante radica en que traslada la inferencia a hardware movil y de borde con aceleracion NPU: los binarios ocupan entre 111 MB y 138 MB segun el modo de ejecucion, y en una placa QCS6490 DragonWing (Hexagon HTP v68) alcanzan 527,43 tokens/s en prefill y 57,40 tokens/s en generacion con una ventana de contexto de 1024 tokens. Es una opcion practica para prototipos de IA generativa en dispositivos Qualcomm sin depender de la GPU.

El modelo esta cuantizado en W8A16 con KV cache en UINT8, se distribuye en formato ONNX para el runtime onnxruntime-qnn y hereda la licencia Apache-2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer de 30 capas con atencion GQA (grupos de consulta agrupados) |
| Parametros totales | 135 millones (modelo base SmolLM2-135M-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len configurado en los binarios QNN) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) con KV cache UINT8 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / binarios de contexto QNN para Hexagon NPU (tamano de repo 0,3 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a SmolLM2-135M-Instruct, un transformer decoder de 30 capas con atencion GQA, disenado por Hugging Face para ser extremadamente compacto. Sobre esa base, Xylolabs ha generado binarios de contexto QNN compilados para la NPU Hexagon de Qualcomm, con cuantizacion W8A16 en pesos y activaciones y KV cache en UINT8, fijando la longitud de contexto en 1024 tokens. El modelo base fue entrenado y ajustado por instrucciones por Hugging Face; la model card de esta variante no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica principal de esta ficha es el empaquetado para inferencia en NPU: se ofrecen dos binarios segun el factor de auto-regresion (AR=1 y AR=64), con tamanos de 138 MB y 111 MB respectivamente, y un script de ejecucion (`run_qnn_llm.py`) que utiliza el runtime onnxruntime-qnn. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles con un modelo de 135 millones de parametros.
- Razonamiento basico y respuesta a preguntas sencillas, limitado por el tamano del modelo.
- Generacion de codigo muy basica y tareas de matematicas elementales, sin garantias de precision.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles.
- No se documenta modo de razonamiento explicito (etiquetas think), vision ni audio.

## Casos de uso

- Asistentes conversacionales en dispositivos moviles con NPU Qualcomm: el modelo puede ejecutar generacion de texto en local con 57,40 tokens/s en generacion y 527,43 tokens/s en prefill, lo que permite respuestas interactivas sin conexion a la nube en placas como QCS6490.
- Clasificacion y etiquetado de texto en el borde: con una ventana de 1024 tokens, es adecuado para categorizar mensajes cortos, correos o tickets en un dispositivo empotrado.
- Autocompletado y sugerencias en aplicaciones de escritorio o moviles: el bajo consumo de memoria (130 MB de RSS en la medicion) permite integrarlo en apps ligeras.
- Prototipado de pipelines de IA generativa en hardware Qualcomm: sirve como banco de pruebas para validar el runtime onnxruntime-qnn y los binarios de contexto antes de escalar a modelos mayores.
- Educacion y demostraciones de inferencia en NPU: el modelo es lo bastante pequeno para mostrar el flujo completo de cuantizacion, compilacion QNN y ejecucion en Hexagon en entornos academicos.
- Filtrado y resumen de textos breves en sistemas de borde: con contexto de 1024 tokens puede resumir o reformular parrafos cortos en escenarios de bajo consumo energetico.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible corresponden a la placa QCS6490 DragonWing (Hexagon HTP v68, modo burst, ctx_len=1024):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 + UINT8 KV | 138 MB / 111 MB | 527,43 | 57,40 | 130 MB / 47,3 °C |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: los binarios QNN ocupan 111 MB (AR=64) o 138 MB (AR=1), con un RSS medido de 130 MB durante la inferencia.
- GPU recomendadas: no aplica; el modelo esta compilado para la NPU Hexagon de Qualcomm (HTP v68 en la medicion).
- Compatibilidad con GPU de consumo: no es el objetivo de esta variante; requiere hardware Qualcomm con soporte QNN.
- Opciones de despliegue: onnxruntime con el proveedor onnxruntime-qnn, mediante el script `run_qnn_llm.py` incluido en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta variante.
- Latencia y throughput: 527,43 tokens/s en prefill (pp128) y 57,40 tokens/s en generacion (tg32) sobre QCS6490 DragonWing en modo burst.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-135M-Instruct-QC (este) | 135 M | 1024 | ONNX / QNN para Hexagon NPU | Apache-2.0 | Hugging Face (Xylolabs) |
| SmolLM2-135M-Instruct (base) | 135 M | No disponible en la informacion | Safetensors / transformers | Apache-2.0 | Hugging Face (HuggingFaceTB) |
| SmolLM2-360M-Instruct | 360 M | No disponible en la informacion | Safetensors / transformers | Apache-2.0 | Hugging Face (HuggingFaceTB) |

La comparativa se limita a la familia SmolLM2 porque la informacion disponible no incluye datos de otros modelos cuantizados para NPU Hexagon. El modelo base y el de 360M no estan compilados para QNN y no ofrecen el rendimiento en NPU documentado aqui.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo de 135M entrenado principalmente en ingles, es probable que presente sesgos del corpus de entrenamiento.
- Riesgo de alucinacion: elevado para un modelo de este tamano, especialmente en tareas de razonamiento, matematicas y conocimiento factual.
- Limitaciones de contexto e idioma: ventana de 1024 tokens y soporte unicamente en ingles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe consultar el archivo NOTICE del repositorio para atribuciones.
- Caveats para produccion: el modelo esta compilado para hardware Qualcomm Hexagon concreto; no es portable a GPU o CPU sin reconversion. El proyecto es comunitario e independiente, sin soporte oficial de Qualcomm. La cuantizacion W8A16 y el KV cache UINT8 pueden degradar la calidad respecto al modelo base en tareas sensibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/SmolLM2-135M-Instruct-QC
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de benchmarks del autor: BENCHMARKS.md dentro del repositorio de Hugging Face
- Archivo de licencia y atribuciones: NOTICE dentro del repositorio de Hugging Face
