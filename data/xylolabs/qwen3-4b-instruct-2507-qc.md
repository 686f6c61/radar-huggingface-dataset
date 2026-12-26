# Xylolabs/Qwen3-4B-Instruct-2507-QC

## Resumen
Xylolabs/Qwen3-4B-Instruct-2507-QC es una cuantizacion especializada de Qwen/Qwen3-4B-Instruct-2507 preparada para ejecutarse en la NPU Hexagon de Qualcomm mediante ONNX Runtime QNN. El paquete incluye binarios de contexto QNN en lugar de pesos genericos, con formato W4A16 (pesos de 4 bits, activaciones de 16 bits) y cache KV en UINT8, orientado a despliegue en dispositivos con QCS6490/Dragonwing y aceleradores HTP v68. Es un modelo de lenguaje de 4.000 millones de parametros con decodificador de 36 capas y atencion GQA, disenado para generacion de texto multimodal de baja latencia en entornos embebidos.

La relevancia de esta ficha radica en que permite llevar un modelo instructivo de ultima generacion a hardware Snapdragon/Hexagon sin GPU discreta. El autor publica resultados medidos en QCS6490 Dragonwing con 79,59 tokens/s en prefill (pp128) y 4,17 tokens/s en generacion (tg32), con un consumo de memoria RSS de 380 MB y temperatura de 49,6 C. La licencia Apache-2.0 heredada del modelo base facilita su integracion en productos comerciales, aunque el contexto efectivo esta limitado a 1024 tokens en esta compilacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA, 36 capas |
| Parametros totales | 4B (modelo base Qwen3-4B-Instruct-2507) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en compilacion QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), KV cache UINT8 |
| Idiomas soportados | Ingles (en), chino (zh), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX Runtime QNN context binaries (ONTX/QNN), no safetensors/GGUF |

## Arquitectura y entrenamiento
El modelo base Qwen3-4B-Instruct-2507 emplea un decoder Transformer de 36 capas con Grouped Query Attention (GQA), entrenado por Alibaba Qwen con datos multilingues (principalmente ingles, chino y coreano) y ajuste de instrucciones posterior. La variante -QC (Qualcomm Compilation) no modifica pesos ni realiza entrenamiento adicional: es una cuantizacion post-entrenamiento a W4A16 con cache KV en UINT8, compilada a binarios de contexto especificos para la NPU Hexagon via ONNX Runtime QNN (paquete onnxruntime-qnn). El proceso de compilacion genera grafos especializados por longitud de autoatencion (AR=1 y AR=64), lo que reduce la sobrecarga de ejecucion y permite prefill/generacion eficientes en el HTP v68.

## Capacidades
- Generacion de texto autoregresiva en ingles, chino y coreano.
- Razonamiento instructivo y respuesta a preguntas del modelo afinado Qwen3-4B-Instruct-2507.
- Generacion de codigo y matematicas basicas, heredada del modelo base.
- Ejecucion en NPU Hexagon con bajo consumo de memoria (380 MB RSS en QCS6490).
- Compilacion ONNX Runtime QNN con optimizaciones para AR=1 (decodificacion token a token) y AR=64 (procesamiento de slabs).
- No soporta tool calling, function calling, ni modos de razonamiento extendido explicitos en esta cuantizacion.
- No dispone de capacidades de vision, audio ni multimodalidad.

## Casos de uso
- Asistentes de voz embebidos en dispositivos wearables y moviles con QCS6490: el modelo corre completamente en Hexagon NPU con 380 MB de RAM, habilitando transcripciones conversacionales locales sin conexion a la nube.
- Generacion de respuestas en terminales industriales y edge boxes: al ejecutarse en QNN con 4,17 tokens/s en generacion, permite dejar notas de estado, resumenes de telemetria y comandos en lenguaje natural sin GPU.
- Prototipado de agentes locales en Raspberry Pi con accelerador Qualcomm/Dragonwing: el contexto de 1024 tokens es suficiente para turnos cortos de tarea y automatizacion de scripts.
- Chatbot de atencion en kioscos y tótems con Qwen3-Instruct: apropiado para interacciones de una o pocas preguntas, donde la latencia de 4 tokens/s es aceptable para usuarios que esperan una respuesta visible.
- Clasificacion y etiquetado de texto en entornos de privacidad estricta: no requiere red, por lo que el modelo puede analizar documentos en ingles, chino o coreano en equipos sin GPU.
- Pruebas de I+D de inferencia en NPU para investigadores de arquitecturas eficientes: el benchmark publicado permite validar pipelines QNN y medir intervalos de memoria y temperatura en HTP v68.

## Benchmarks y rendimiento
Se han publicado mediciones en la model card sobre QCS6490 Dragonwing (Hexagon HTP v68, modo burst, ctx_len=1024):

| Hardware | Precision | Binary (AR=1/AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
| --- | --- | ---: | ---: | ---: | --- |
| QCS6490 Dragonwing | W4A16 + UINT8 KV | 2,28 GB / 1,91 GB | 79,59 | 4,17 | 380 MB / 49,6 C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor enlaza a BENCHMARKS.md para desglose adicional de precisiones.

## Requisitos de hardware
- VRAM/RAM: el paquete ocupa 5,0 GB en disco; en QCS6490 el modelo compilado ocupa 2,28 GB (AR=1) o 1,91 GB (AR=64) y consume 380 MB de RSS en ejecucion con ctx_len=1024.
- GPU recomendadas: no es GPU-compatible de forma nativa; esta compilado para Qualcomm Hexagon HTP v68. No se proporcionan estimaciones para A100, H100 o RTX 4090 porque el modelo no se distribuye en safetensors/GGUF.
- Consumer GPU: no aplica directamente; el modelo esta orientado a NPU Hexagon en SoC QCS6490/Dragonwing.
- Despliegue: onnxruntime con provider QNN (onnxruntime-qnn), Python con tokenizers<1 y scikit/numpy segun quickstart del autor. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: medidos 79,59 tokens/s en pp128 y 4,17 tokens/s en tg32, con temperatura de 49,6 C en el escenario de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Instruct-2507-QC | 4B | 1024 tokens en QNN | ONNX Runtime QNN (Qualcomm) | Apache-2.0 | Hugging Face, 132 descargas |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | No disponible en la informacion (modelo base) | safetensors/GGUF | Apache-2.0 | Hugging Face |
| Modelos QNN equivalentes de 4B en Hugging Face | No disponible | No disponible | ONNX QNN | Variable | No disponible |
| Otros LLM de 4B para NPU (p. ej. Phi-3-mini QNN) | 3.8B | 1024-4096 tokens segun compilacion | ONNX QNN | MIT o similar | No disponible en la informacion |

La comparativa directa no esta disponible en la informacion proporcionada. Frente al modelo base sin cuantizar, el paquete -QC reduce drasticamente el contexto (1024 tokens) y el formato de pesos, pero se gana capacidad de ejecucion en NPU Hexagon.

## Limitaciones y advertencias
- La ventana de contexto es de solo 1024 tokens: no sirve para tareas de documentos largos, resumen de libros ni conversaciones extensas.
- La cuantizacion W4A16 puede introducir degradacion de calidad en tareas que requieren precision por debajo del modelo base Qwen3-4B-Instruct-2507 sin cuantizar.
- El modelo esta compilado exclusivamente para Qualcomm Hexagon HTP v68 (QCS6490/Dragonwing); no se ejecuta en GPU NVIDIA, AMD o Apple sin nueva compilacion.
- La licencia Apache-2.0 permite uso comercial, pero el aviso del autor indica que es un proyecto comunitario independiente, no afiliado, respaldado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas de Qualcomm.
- No se reportan datos de sesgo, tasas de alucinacion ni evaluaciones de seguridad especificas en la model card.
- El soporte de agentes/function calling no esta verificada en esta cuantizacion y debe asumirse no disponible.
- La temperatura del dispositivo de referencia (49,6 C) sugiere que en cargas sostenidas puede ser necesario disipacion pasiva y vigilancia termica en cajas cerradas.
- El modelo tiene solo 132 descargas y 0 likes en el momento de la ficha; el soporte de comunidad y mantenimiento es limitado.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-4b-instruct-2507-qc/
- Benchmarks del autor: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio/referencia de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
