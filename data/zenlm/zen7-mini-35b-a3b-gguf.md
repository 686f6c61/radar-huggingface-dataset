# zenlm/zen7-mini-35b-a3b-GGUF

## Resumen

Zen 7 Mini 35B-A3B es un modelo de lenguaje de arquitectura MoE dispersa desarrollado por Zen LM con la colaboracion de Hanzo AI y Zoo Labs Foundation. Este repositorio distribuye una cuantizacion GGUF de precision mixta del modelo base zenlm/zen7-35b-a3b, disenada especificamente para inferencia local en equipos con recursos limitados. El modelo activa 3.000 millones de parametros por token sobre un total nominal de 35.000 millones, lo que reduce drasticamente el coste computacional en inferencia.

La particularidad tecnica del paquete es el uso de cuantizacion ternaria PTQ1_0 en 114 de los 123 tensores de expertos enrutados, combinada con formatos Q4_K y Q6_K en los bloques 0, 39 y 40. La tabla de embeddings se distribuye por separado en Q4_0 (11,5 GB), lo que permite un despliegue modular. El repositorio suma aproximadamente 21,89 GB en tres ficheros, un tamano viable para estaciones de trabajo consumer con GPU de 24 GB o incluso configuraciones CPU con suficiente RAM.

El modelo declara una ventana de contexto de 1.048.576 posiciones y soporte para ingles, chino y multilingue, con licencia Apache-2.0. Su relevancia actual radica en la combinacion de contexto extremo, arquitectura MoE eficiente en activaciones y una cuantizacion agresiva que lleva un modelo de 35B a un rango de memoria manejable en local, ademas de compatibilidad declarada con MCP para integracion en agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (transformer con mezcla de expertos, 40 capas, 8 expertos enrutados por token de 256) |
| Parametros totales | 20.480.458.752 (según metadatos del Hub); 35.000 millones nominales en la denominacion del modelo |
| Parametros activos | 3.000 millones (A3B, según nomenclatura del modelo) |
| Longitud de contexto | 1.048.576 posiciones (límite posicional; la model card advierte que no garantiza calidad de recuperación) |
| Tipos de cuantizacion | PTQ1_0 (ternaria), Q4_K, Q6_K, Q4_0 (tabla de embeddings PLE separada), Q8_0 (referencia histórica) |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (principal) y safetensors para los pesos de recurrencia (extras/zen7_loop_weights.safetensors) |

## Arquitectura y entrenamiento

El modelo sigue la configuracion de Qwen4 MoE: 40 capas, 256 expertos totales con 8 expertos enrutados por token, y un modulo PLE (probablemente "Positional Layer Embedding" o similar, no confirmado en la documentacion) identificado en `ple_layer_ids = [2]` en la configuracion. En los ficheros GGUF, la numeracion efectiva de capas es `ple.layers = [1]`, con los seis tensores adaptadores PLE bajo `blk.1`, lo que obliga a verificar la numeracion de capas del runtime antes de usar la tabla de embeddings separada. El modelo incorpora pesos de recurrencia (`zen7_loop_weights.safetensors`, ~24,5 MB), lo que sugiere un mecanismo de procesamiento iterativo o recurrente, aunque su funcionamiento exacto no esta detallado en la informacion disponible.

Los metadatos incluyen las etiquetas QAT (quantization-aware training) y KL-QAT, lo que indica que la cuantizacion se integro durante el entrenamiento y no solo como post-entrenamiento. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La cuantizacion final se realizo como post-entrenamiento selectivo: PTQ1_0 en 114 tensores de expertos (bloques 1 a 38 en gate, up y down), y formatos Q4_K/Q6_K en los bloques 0, 39 y 40, probablemente para preservar mas precision en las capas de entrada y salida.

## Capacidades

- Generacion de texto conversacional y continuacion de secuencias en ingles, chino y multilingue.
- Razonamiento multi-paso y modo conversacional (pipeline `text-generation` y tag `conversational`).
- Soporte declarado de MCP (Model Context Protocol), orientado a integracion con servidores de herramientas y agentes.
- Arquitectura MoE con activacion dispersa, que favorece latencia baja en inferencia local.
- Ventana de contexto nominal de 1.048.576 posiciones, adecuada para documentos largos, codigo extenso y conversaciones de muchas vueltas (con la advertencia de que el limite posicional no garantiza calidad de recuperacion).
- Capacidad de inferencia local en GGUF con formatos ternarios y de 4/6 bits.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling explicito ni modo de razonamiento con etiquetas think.

## Casos de uso

- Atencion al cliente automatizada: la ventana de 1M tokens permite gestionar conversaciones multi-turno con historial extenso y documentos de producto adjuntos, manteniendo el contexto sin truncar. La licencia Apache-2.0 facilita su uso comercial en produccion.
- Procesamiento de documentos largos en local: para legal o auditoria, el modelo puede trabajar sobre contratos o informes de cientos de miles de tokens sin enviar datos a la nube, algo critico en entornos con requisitos de privacidad.
- Agentes locales con MCP: la compatibilidad declarada con MCP permite conectar el modelo a servidores de herramientas locales (ficheros, bases de datos, APIs internas) y orquestar flujos multi-paso en una estacion de trabajo.
- Asistente de codigo en IDE local: la combinacion de contexto largo y cuantizacion PTQ1_0/Q4_K reduce el consumo de VRAM y permite mantener el modelo cargado junto al entorno de desarrollo en GPUs consumer de 24 GB.
- Traduccion y generacion bilingue EN/ZH: el soporte nativo de ingles y chino encaja en equipos de soporte o documentacion que manejan ambos idiomas, con capacidad multilingue adicional.
- Prototipado e investigacion de cuantizacion: el paquete sirve como referencia de reproduccion de PTQ1_0 ternaria con KL-QAT sobre un MoE grande, util para investigadores que estudian metodos de compresion.
- Chat offline en entornos sin conectividad: la distribucion GGUF con ficheros separados permite desplegar el modelo en portatiles o servidores aislados mediante llama.cpp u Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks detallados (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card menciona un informe histórico de sondas (`eval_ptq1_0_receipt.json`) en el que pasan 3 de 6 sondas, pero se realizo con la tabla de embeddings PLE-Q8_0, no con la PLE-Q4_0 que se distribuye en este repositorio. Por tanto, el rendimiento de la combinacion publicada no esta verificado.

## Requisitos de hardware

- VRAM estimada para la pareja completa: los tres ficheros suman 21,89 GB, por lo que se necesita al menos 24 GB de VRAM o memoria unificada para cargarlo completo sin offloading.
- Desglose: tabla de embeddings PLE-Q4_0 de 11,52 GB, modelo de lenguaje PTQ1_0 de 10,35 GB y pesos de recurrencia de 24,5 MB.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), RTX A6000 (48 GB) para margen de contexto, L40S (48 GB), A100 (40/80 GB) o H100 para produccion y mayor throughput.
- Cabe en consumer GPU: si, en tarjetas de 24 GB o superiores; en GPUs de 16 GB o menos probablemente requerira offloading parcial de la tabla PLE a RAM del sistema.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) son las vias naturales por el formato GGUF; vLLM y TGI requieren soporte especifico para PTQ1_0 y para la tabla PLE separada, no confirmado en la informacion disponible.
- La model card advierte de que la numeracion de `ple.layers` difiere entre el `config.json` (`[2]`) y los GGUF (`[1]`), por lo que hay que revisar la logica del runtime antes de usar la tabla de embeddings separada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye benchmarks ni datos de modelos comparables de la misma categoria (MoE con cuantizacion ternaria y contexto de 1M). Hay que reseñar que la denominacion "Qwen4 MoE" sugiere linaje Qwen, pero no se confirma en la documentacion disponible una equivalencia directa con modelos publicos comparables.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado principalmente en ingles y chino, es esperable menor calidad en otros idiomas.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el contexto de 1M posiciones no garantiza recuperacion fiable (la propia model card lo advierte).
- Limitacion de verificacion: la model card indica que la certificacion del formato emparejado (PLE-Q4_0 + PTQ1_0) "sigue sin verificarse", y que las sondas historicas se hicieron con PLE-Q8_0 (3 de 6 pasando).
- Riesgo de configuracion: la discrepancia de numeracion de capas PLE entre `config.json` y los GGUF puede romper integraciones que no la contemplen.
- Cuantizacion ternaria agresiva: PTQ1_0 puede degradar tareas sensibles a precision numerica (matematicas finas, codigo con sintaxis estricta); no hay benchmarks publicados que lo cuantifiquen.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion; hay que conservar el aviso de NOTICE.
- Dependencia de la tabla separada: no se puede usar el modelo de lenguaje PTQ1_0 sin cargar tambien los 11,5 GB de la tabla PLE.
- Estado de madurez: repositorio con 2 likes y creado en 2026-12-13, muy reciente; conviene probar en entorno controlado antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Licencia: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF/raw/main/NOTICE
- Checksums: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF/raw/main/SHA256SUMS
- Configuracion: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF/blob/main/config.json
- Informe de sondas: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF/blob/main/eval_ptq1_0_receipt.json
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Perfil CEO: https://www.linkedin.com/in/antje-worring/
- Perfil CTO: https://www.linkedin.com/in/zeekay/
