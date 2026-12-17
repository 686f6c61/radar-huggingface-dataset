# Xylolabs/Qwen3-VL-2B-Instruct-QCS6490

## Resumen

Xylolabs/Qwen3-VL-2B-Instruct-QCS6490 es una distribucion cuantizada y empaquetada en binarios de contexto QNN del modelo multimodal Qwen/Qwen3-VL-2B-Instruct, preparada por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm. El objetivo no es ofrecer un checkpoint generico de Hugging Face, sino un artefacto listo para desplegar en el SoC QCS6490 (plataforma DragonWing, Hexagon HTP v68) mediante onnxruntime-qnn, con un encoder de vision en W8A16 a 384x384 y un decoder de texto en W4A16 con KV en UINT8 y longitud de contexto de 1024 tokens.

El modelo base es un VLM de 2B parametros de la familia Qwen3-VL en version Instruct, con capacidad de conversacion image-text-to-text en ingles, chino y coreano. La relevancia de esta variante radica en que lleva inferencia multimodal a hardware de borde con NPU dedicada: segun la model card, el vision tower tarda 710,2 ms por imagen y el decoder alcanza 186,58 tokens/s en prefill de 128 tokens y 7,19 tokens/s en generacion, con un consumo de memoria RSS de en torno a 245-265 MB por componente. Es un proyecto comunitario independiente, no afiliado a Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (vision-language transformer, encoder de vision + decoder de texto); empaquetado como binarios QNN para Hexagon NPU |
| Parametros totales | 2B (modelo base Qwen3-VL-2B-Instruct) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en el decoder empaquetado) |
| Tipos de cuantizacion | Vision encoder W8A16; text decoder W4A16 con KV cache UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (onnxruntime-qnn); libreria onnxruntime |
| Tamano del repo | 3,0 GB |
| Resolucion de vision | 384x384 |
| Hardware objetivo | Qualcomm QCS6490 (Hexagon HTP v68), modo burst |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El artefacto deriva de Qwen/Qwen3-VL-2B-Instruct (commit 89644892e4d8), un modelo vision-language de tipo transformer con torre de vision y decoder de texto acoplados. Sobre ese checkpoint, Xylolabs aplica cuantizacion y compilacion especifica para la NPU Hexagon: el encoder visual se cuantiza en W8A16 y el decoder de texto en W4A16 con cache KV en UINT8, generando binarios de contexto QNN ejecutables con onnxruntime-qnn. El paquete fija la entrada visual a 384x384 y el contexto de texto a 1024 tokens, lo que reduce huella de memoria y latencia a costa de capacidad de contexto respecto al modelo original.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos, ni sobre si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones tecnicas propias de esta distribucion mas alla de la cuantizacion y el empaquetado para NPU.

## Capacidades

- Generacion de texto y conversacion multimodal image-text-to-text.
- Comprension de imagenes a 384x384 con prompts en lenguaje natural.
- Razonamiento visual basico y descripcion de escenas.
- Soporte multilingue limitado a ingles, chino y coreano.
- Ejecucion en NPU Hexagon via onnxruntime-qnn, con modo burst.
- No se documenta soporte de tool calling ni function calling en la model card.
- No se documenta modo thinking, audio ni otras modalidades.
- No se documenta soporte de agentes o razonamiento multi-paso.

## Casos de uso

- Asistente visual en dispositivos de borde: el modelo se ejecuta sobre la NPU del QCS6490 y responde a preguntas sobre imagenes capturadas por la camara, con un contexto de 1024 tokens suficiente para dialogos cortos.
- Clasificacion y descripcion automatica de imagenes en camaras IP o terminales industriales: el vision tower a 384x384 procesa cada fotograma en torno a 710 ms, adecuado para analisis bajo demanda mas que para video en tiempo real.
- Accesibilidad en dispositivos empotrados: generacion de descripciones de escenas para usuarios con discapacidad visual en hardware de bajo consumo, con RSS inferior a 300 MB por componente.
- Inspeccion visual de calidad en linea de produccion: comparacion de imagenes de piezas con prompts en ingles o chino para detectar defectos, aprovechando la cuantizacion W4A16 del decoder para reducir memoria.
- Kioscos interactivos multilingues: atencion en ingles, chino y coreano con entrada de imagen, integrando el modelo en aplicaciones onnxruntime-qnn sobre SoC Qualcomm.
- Prototipado de asistentes de vision en robotica movil: el bajo consumo (temperatura reportada de 48,4 grados C) y la ejecucion en NPU permiten integrar el modelo en drones o robots con presupuesto termico y energetico ajustado.
- Documentacion de campo: captura y resumen de imagenes en aplicaciones de mantenimiento, con generacion a 7,19 tokens/s, suficiente para respuestas breves.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo burst, vision 384x384 y ctx_len=1024):

| Componente | Hardware | Precision | Binario | Latencia / Throughput | RSS / Temp |
|---|---|---|---|---|---|
| Vision tower | QCS6490 DragonWing | W8A16 | 551,7 MB | 710,2 ms | 245 MB / 48,4 °C |
| Text decoder | QCS6490 DragonWing | W4A16 + UINT8 KV | 1.076,4 MB (AR=1) | pp128 186,58 tokens/s; tg32 7,19 tokens/s | 265 MB / 48,4 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Qualcomm QCS6490 con Hexagon HTP v68; no esta pensado para GPU de escritorio ni para CPU generica.
- Memoria: RSS de 245 MB para el vision tower y 265 MB para el text decoder; el repo completo ocupa 3,0 GB.
- Binarios: 551,7 MB para el encoder de vision y 1.076,4 MB para el decoder de texto (AR=1).
- No cabe en GPU consumer (RTX 4090, etc.) porque los pesos son binarios QNN especificos de Hexagon, no checkpoints estandar.
- Despliegue: onnxruntime con onnxruntime-qnn, numpy, tokenizers, pillow y huggingface-hub; script incluido run_qwen3_vl_qc.py.
- Latencia y throughput: 710,2 ms por imagen en vision; 186,58 tokens/s en prefill de 128 tokens y 7,19 tokens/s en generacion de 32 tokens.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI para este artefacto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-2B-Instruct-QCS6490 | 2B | 1024 | QNN (onnxruntime-qnn) | Apache-2.0 | Hugging Face, 72 descargas |
| Qwen/Qwen3-VL-2B-Instruct | 2B | no disponible en la informacion | safetensors (modelo base original) | Apache-2.0 | Hugging Face |
| Otros VLM de 2B para borde | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base original, que ofrece el mismo backbone sin la cuantizacion ni el empaquetado para NPU Hexagon. No se dispone de datos de rendimiento de calidad para comparar frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion W4A16 del decoder y W8A16 del encoder puede degradar la precision respecto al modelo base; no se publican evaluaciones de calidad que lo cuantifiquen.
- El contexto se limita a 1024 tokens, muy inferior al del modelo base, lo que restringe dialogos largos y documentos extensos.
- Resolucion de vision fija a 384x384; imagenes de mayor resolucion requieren redimensionado previo.
- Solo soporta ingles, chino y coreano; no hay soporte documentado de castellano.
- Riesgo de alucinacion inherente a modelos de 2B, agravado por la cuantizacion.
- No se documenta soporte de tool calling, agentes ni modo thinking, lo que limita su uso en pipelines complejos.
- El artefacto esta atado al hardware QCS6490/Hexagon HTP v68; no es portable a otras plataformas sin recompilacion.
- Es un proyecto comunitario independiente, no afiliado a Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Licencia Apache-2.0 heredada del modelo base; se recomienda revisar NOTICE y LICENSE antes de uso comercial.
- El repositorio tiene 72 descargas y 0 likes, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-QCS6490
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Commit del modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct/tree/89644892e4d85e24eaac8bacfd4f463576704203
- Repositorio de assets y herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md en el repositorio de Hugging Face
- Licencia: LICENSE en el repositorio de Hugging Face
- Aviso legal: NOTICE en el repositorio de Hugging Face
