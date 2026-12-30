# Xylolabs/Raon-1-nano-NVFP4

## Resumen
Raon-1-nano-NVFP4 es la version cuantizada en NVFP4 de Raon-1-nano, un modelo de lenguaje denso desarrollado por KRAFTON AI y empaquetado por Xylolabs. El modelo original tiene 1,5B parametros efectivos y 3,1B parametros totales, incluyendo una tabla de embeddings por capa de 1,5B. Esta pensado para seguir instrucciones, mantener contexto conversacional y ejecutar llamadas a herramientas en coreano e ingles, con licencia Apache 2.0.

El paquete NVFP4 reduce el almacenamiento de pesos a 6,08 GB frente a los pesos BF16 originales, facilitando el despliegue en GPU con soporte FP4. No obstante, el propio autor advierte de que las versiones publicadas de vLLM no reconocen Raon-1-nano y que la rama `raon` del fork de KRAFTON solo acepta pesos BF16 sin cuantizar. Para GGUF existe una alternativa del mismo autor compatible con un build especifico de llama.cpp.

La relevancia de esta ficha radica en que permite evaluar rapidamente una cuantizacion de 4 bits con metricas de fidelidad publicadas (KL y agreement Top-1) y con requisitos de memoria explicitos: 6,1 GB para los pesos y 0,4 GB de cache adicional para un contexto de 32K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con embeddings por capa (arquitectura `raon1_nano`, `custom_code`) |
| Parametros totales | 3,1B totales (1,5B efectivos + tabla de embeddings por capa de 1,5B) |
| Parametros activos | No es MoE |
| Longitud de contexto | 262.144 tokens nativos en el modelo base; la guia de llama.cpp emplea `-c 32768` |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4); tambien existe una coleccion GGUF del mismo autor |
| Idiomas soportados | Coreano e ingles (modelo base); no se detallan otros |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 6,1 GB); el modelo base ofrece tambien GGUF, MLX y LiteRT-LM |

## Arquitectura y entrenamiento
El modelo base es un transformer denso con un diseno particular: aunque el numero efectivo de parametros es de 1,5B, incorpora una tabla de embeddings por capa de otros 1,5B, lo que eleva el total a 3,1B. El encapsulado usa la arquitectura personalizada `raon1_nano` y requiere `custom_code` en transformers. La cuantizacion NVFP4 se ha generado con modelopt y permite dos modos de evaluacion: W4A16, con activaciones en 16 bits, y W4A4, con activaciones tambien en 4 bits.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones de decodificacion o mecanismos de atencion mas alla del soporte nativo de contexto largo. Una advertencia tecnica relevante del autor es que, al ejecutarse en vLLM, algunas capas se fusionarian y compartirian una unica escala por grupo, lo que penalizaria la precision respecto a la evaluacion en PyTorch con las escalas tal como estan almacenadas.

## Capacidades
- Generacion de texto e instrucciones en coreano e ingles, con capacidades solidas en ingles segun el autor.
- Conversacion multi-turno con seguimiento de contexto hasta 262.144 tokens en el modelo base.
- Tool calling dentro de conversaciones, orientado a tareas de oficina y control movil.
- Razonamiento de varios pasos y uso como agente, gracias al soporte de herramientas y contexto largo.
- Formato conversacional nativo (`conversational`) y plantillas gestionadas mediante `--jinja` en llama.cpp.
- Capacidades multilingues limitadas a coreano e ingles segun la informacion disponible.
- No se documentan capacidades de vision, audio ni modo de razonamiento con etiquetas think.

## Casos de uso
- Asistentes de atencion al cliente en coreano e ingles: el modelo mantiene conversaciones multi-turno con hasta 262K tokens de contexto nativo, lo que permite incluir historial extenso e informacion de cuenta sin perder el hilo.
- Agentes de automatizacion de oficina con tool calling: integrado en un orquestador que expone funciones de calendario, correo o documentos, Raon-1-nano puede seleccionar la herramienta adecuada durante la conversacion.
- Control de dispositivos moviles mediante herramientas: el modelo base se disena expresamente para tareas de control movil, por lo que puede traducir ordenes en lenguaje natural a llamadas de funcion.
- Despliegue en portatiles o equipos con una sola GPU de 8-12 GB: con 6,1 GB de pesos NVFP4 y 0,4 GB de cache a 32K, es viable ejecutar inferencia local en hardware con soporte FP4 o mediante los GGUF en llama.cpp.
- Procesamiento de documentos largos en coreano: los 262K tokens de contexto permiten resumir contratos, informes o actas extensas en una sola pasada.
- Pipelines de CI para traduccion o generacion de respuestas en aplicaciones bilingues: al tener licencia Apache 2.0, puede incrustarse en servicios propietarios sin obligaciones de apertura del codigo propio.
- Prototipado rapido de agentes conversacionales: su tamano reducido y las metricas KL publicadas permiten validar fidelidad frente a BF16 antes de escalar en produccion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica medidas de fidelidad de la cuantizacion frente al modelo original, evaluadas en PyTorch sobre WikiText-2 (80x512), chat (30x512) y texto reservado (38x512):

| Cuantizacion | Tamano | KL WikiText-2 | KL chat | KL reservado | KL medio | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 6,08 GB | 0,01735 | 0,03349 | 0,01909 | 0,02331 | 92,48 % |
| Xylolabs NVFP4 (W4A4) | 6,08 GB | 0,04936 | 0,07278 | 0,04369 | 0,05528 | 88,36 % |

El modo W4A16 conserva un 92,48 % de coincidencia en Top-1 y un KL medio de 0,02331; el modo W4A4 cae a un 88,36 % de Top-1 y un KL medio de 0,05528.

## Requisitos de hardware
- VRAM estimada: 6,1 GB para los pesos y 0,4 GB de cache para un contexto de 32K; el total ronda los 6,5 GB.
- GPU con soporte FP4: necesaria para aprovechar la cuantizacion NVFP4 a pleno rendimiento; no disponible la lista oficial de GPU recomendadas.
- GPU recomendadas por el autor: no disponibles.
- Encaje en GPU de consumo: por tamano encajaria en tarjetas de 8-12 GB, aunque se desconoce la compatibilidad efectiva con FP4 en cada gama.
- Opciones de despliegue:
  - vLLM: las versiones publicadas no reconocen Raon-1-nano, y la rama `raon` del fork de KRAFTON solo acepta BF16.
  - llama.cpp: requiere la rama `raon-1-nano` de krafton-ai/llama.cpp compilada con CUDA y los archivos GGUF del repositorio hermano.
  - transformers con `custom_code`: el repo se etiqueta como `transformers` y `safetensors`.
- Latencia y throughput: no disponibles.
- El formato NVFP4 no parece pensado para ejecucion directa en llama.cpp; para ello el autor recomienda sus GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Raon-1-nano-NVFP4 | 3,1B totales (1,5B efectivos) | 262.144 (base) | safetensors NVFP4, Apache 2.0 | HF, 257 descargas |
| KRAFTON/Raon-1-nano | 3,1B totales (1,5B efectivos) | 262.144 | BF16, GGUF, MLX, LiteRT-LM; Apache 2.0 | HF, upstream |
| Xylolabs/Raon-1-nano-GGUF | 3,1B totales (1,5B efectivos) | 262.144 (base) | GGUF; Apache 2.0 | HF, mismo autor |

No se han proporcionado resultados comparativos frente a modelos de terceros de tamano similar, por lo que no disponible esa comparacion.

## Limitaciones y advertencias
- Compatibilidad limitada: las versiones publicadas de vLLM no reconocen el modelo; la rama `raon` del fork de KRAFTON solo acepta pesos BF16.
- Riesgo de perdida de precision en vLLM: fusiona capas y comparte escala por grupo, lo que reduce la precision frente a los datos publicados en PyTorch.
- La cuantizacion W4A4 reduce la fidelidad a un 88,36 % de Top-1 y un KL medio de 0,05528; en produccion conviene validar frente a W4A16 o BF16.
- Idiomas: solo se documentan coreano e ingles; el comportamiento en castellano no esta evaluado.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; debe asumirse el riesgo habitual en modelos de 1,5B efectivos.
- Licencia Apache 2.0 permite uso comercial, pero exige conservar atribucion y avisos (ver NOTICE).
- El uso de `custom_code` implica ejecutar codigo remoto al cargar el modelo; revisar la confianza en el repositorio antes de desplegarlo.

## Enlaces
- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/Raon-1-nano-NVFP4
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- GGUF del mismo autor: https://huggingface.co/Xylolabs/Raon-1-nano-GGUF
- Guia Model Zoo: https://modelzoo.xylolabs.com/m/raon-1-nano-nvfp4/
- Fork de llama.cpp: https://github.com/krafton-ai/llama.cpp (rama `raon-1-nano`)
- Fork de vLLM: https://github.com/krafton-ai/vllm (rama `raon`, solo BF16)
- Repositorio del autor de la cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Web de KRAFTON AI: https://krafton.ai/en/
- Organizacion en Hugging Face: https://huggingface.co/KRAFTON
- Discord de la comunidad: https://discord.gg/sDG7mmZPnc
- X de KRAFTON AI: https://x.com/Krafton_AI
- Paper referenciado en las etiquetas: arXiv:2605.28207
- Ficheros de metricas en el repo: BENCHMARKS.md y accuracy-by-size.csv
