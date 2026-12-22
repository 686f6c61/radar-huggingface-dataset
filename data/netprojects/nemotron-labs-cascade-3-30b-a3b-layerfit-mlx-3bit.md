# netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-3bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario netprojects (NetProjects) para su ejecucion en Macs con Apple Silicon. El modelo base es un mixture-of-experts (MoE) de 30.000 millones de parametros totales con unos 3.000 millones activos por token, disenado por NVIDIA para programacion agentica, uso de herramientas y razonamiento, con una ventana de contexto de hasta 1 millon de tokens.

La particularidad de esta build es la receta de cuantizacion LayerFit v3, que busca el rango de redondeo de cada grupo de pesos en funcion de la importancia de cada entrada sobre texto de muestra. Los expertos se cuantizan a 3 bits, mientras que las capas de atencion, Mamba y expertos compartidos, asi como los embeddings y la capa de salida, se mantienen a 8 bits; routers y normalizaciones permanecen en BF16. El resultado ocupa 15,2 GB en disco y esta pensado para equipos con 24 GB de memoria unificada.

Su relevancia actual radica en que permite ejecutar un MoE de 30B con contexto de 1M en hardware de consumo de Apple, manteniendo el soporte de tool calling en la version estandar de mlx-lm, algo que las cuantizaciones uniformes de 3 bits suelen degradar de forma notable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) hibrida con capas Mamba y atencion (tipo nemotron_h) |
| Parametros totales | 30B (segun el nombre del modelo base; recuento sin verificar) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 1M tokens (segun la model card) |
| Tipos de cuantizacion | 3-bit LayerFit v3: expertos a 3 bits, atencion/Mamba/shared-expert a 8 bits, embeddings y output layer a 8 bits, routers y norms en BF16 |
| Idiomas soportados | No disponible (la model card menciona que el texto de calibracion incluye varios idiomas, pero no se lista el conjunto soportado) |
| Licencia | openmdw-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (formato MLX), libreria mlx / mlx-lm |

## Arquitectura y entrenamiento

El modelo base es un MoE de NVIDIA con 23 capas de expertos y 128 expertos por capa, combinando bloques Mamba con bloques de atencion en una arquitectura hibrida identificada como nemotron_h. De los 30B de parametros, unos 3B se activan por token, lo que reduce el coste de inferencia frente a un denso de tamano equivalente. La model card del modelo base no proporciona en esta informacion detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de esta build concreta es LayerFit v3, una receta de cuantizacion post-entrenamiento que, para cada grupo de pesos, explora su rango de redondeo ponderando la importancia de cada entrada sobre texto de calibracion. En un MoE con 128 expertos por capa, cada experto se redondea con el texto que realmente se enruta hacia el, y se conserva el redondeo mas cercano al original sobre texto reservado. El conjunto de calibracion mezcla respuestas del propio modelo, texto general, codigo y varios idiomas, incluido el conjunto de calibracion de oMLX (Apache-2.0). Segun el autor, a igual tamano esto reduce la divergencia KL de 0,060 a 0,026 en las respuestas propias del modelo y de 0,130 a 0,083 en documentos, frente al redondeo independiente de cada peso. La receta completa esta en `layerfit-recipe.json` dentro del repositorio.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Razonamiento y resolucion de problemas multi-paso (la model card etiqueta el modelo como "reasoning").
- Programacion agentica y uso de herramientas (tool calling / function calling), funcional en la version estandar de mlx-lm.
- Soporte de agentes con razonamiento multi-paso, favorecido por la ventana de contexto de 1M tokens.
- Capacidades multilingues: la calibracion incluye varios idiomas, pero no se detalla la lista de idiomas soportados.
- Arquitectura hibrida Mamba + atencion, que permite manejar secuencias largas con menor coste de atencion.
- No se mencionan capacidades de vision, audio ni modo "thinking" explicito en la informacion disponible.

## Casos de uso

- Asistente de programacion local en Mac: el modelo puede generar y revisar codigo con tool calling activo, integrarse en flujos tipo agente que editan archivos y ejecutan comandos, y aprovechar el contexto de 1M tokens para cargar repositorios completos o ficheros extensos sin truncar.
- Agente autonomo de tareas multi-paso: con 1M tokens de contexto y soporte de function calling, es adecuado para agentes que encadenan llamadas a herramientas, mantienen estado de tareas largas y consultan documentacion extensa en una sola sesion.
- Analisis de documentos largos en local: informes, contratos o bases de codigo que superan la ventana de modelos de 32K-128K pueden procesarse en una unica pasada, con la ventaja de privacidad de ejecutarse en el propio Mac.
- Atencion al cliente y asistentes conversacionales: el formato MLX y el tamano de 15,2 GB permiten desplegar un asistente multi-turno en un portatil o Mac mini de 24 GB, con historial de conversacion amplio sin recortes agresivos.
- Prototipado e investigacion en Apple Silicon: desarrolladores que quieren evaluar un MoE de 30B con contexto de 1M sin acceso a GPU NVIDIA pueden usar esta build con mlx-lm para experimentos de razonamiento y evaluacion de agentes.
- Automatizacion de tareas de razonamiento sobre datos estructurados: generacion de consultas, resumenes tecnicos y extraccion de informacion en pipelines locales donde no se quiere enviar datos a la nube.
- Educacion y demostraciones offline: al caber en 24 GB de memoria unificada, sirve para talleres y demos de modelos MoE y de tecnicas de cuantizacion en hardware de consumo.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion (coincidencia del siguiente token y divergencia KL frente al modelo original) y resultados en GSM8K con 50 preguntas:

| Build | Tamano | Mismo siguiente token, respuestas propias | Mismo siguiente token, documentos | KL respuestas propias | KL documentos | GSM8K (50 preguntas) | Memoria pico |
|---|---|---|---|---|---|---|---|
| LayerFit 8-bit | 33,6 GB | 97,8% | 95,1% | 0,0058 | 0,0155 | 47/50 | 35,5 GB |
| LayerFit 6-bit | 26,2 GB | 97,8% | 94,5% | 0,006 | 0,019 | 47/50 | 28,2 GB |
| LayerFit 4-bit | 18,9 GB | 96,7% | 92,2% | 0,012 | 0,040 | 46/50 | 20,8 GB |
| LayerFit 3-bit (esta build) | 15,2 GB | 95,2% | 88,9% | 0,026 | 0,083 | 47/50 | 17,2 GB |
| Plain 3-bit, mismo tamano | 15,2 GB | 92,7% | 85,5% | 0,060 | 0,130 | 45/50 | 17,2 GB |
| oQ3.5e (build publica de masaomi346) | 15,2 GB | 94,7% | 88,7% | 0,032 | 0,084 | no disponible | no disponible |
| LayerFit 2,5-bit | 13,4 GB | 93,7% | 85,8% | 0,046 | 0,142 | 47/50 | 15,4 GB |
| LayerFit 2-bit | 11,5 GB | 91,2% | 81,9% | 0,090 | 0,221 | 47/50 | 13,5 GB |
| Plain 2-bit, mismo tamano | 11,5 GB | 85,7% | 74,8% | 0,236 | 0,409 | 39/50 | 13,5 GB |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, etc.) del modelo base ni de esta cuantizacion.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 17,2 GB de pico en las pruebas del autor para esta build de 3 bits; el autor recomienda un Mac con 24 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con 24 GB o mas de memoria unificada (MacBook Pro, Mac mini, Mac Studio con chips M-series). No esta pensado para GPU NVIDIA; para ese caso existen builds GGUF del mismo autor.
- Cabe en GPU de consumo: si, en Macs de Apple Silicon de 24 GB; el autor ofrece builds de 4 bits (18,9 GB) para 32 GB, 6 bits (26,2 GB) para 48 GB y 8 bits (33,6 GB) para 64 GB o mas.
- Opciones de despliegue: mlx-lm (libreria estandar, sin necesidad de `--trust-remote-code` para esta build). Para llama.cpp existe la coleccion GGUF del mismo autor. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-3bit (esta build) | 30B totales, ~3B activos | 1M tokens | MLX, 3-bit LayerFit | openmdw-1.1 | Hugging Face, 530 descargas |
| Nemotron-Labs-Cascade-3-30B-A3B-oQ3.5e (masaomi346) | 30B totales, ~3B activos | 1M tokens | MLX, 3,5-bit | no disponible | Hugging Face |
| Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-4bit | 30B totales, ~3B activos | 1M tokens | MLX, 4-bit LayerFit (18,9 GB) | openmdw-1.1 | Hugging Face |
| Nemotron-Labs-Cascade-3-30B-A3B-GGUF | 30B totales, ~3B activos | 1M tokens | GGUF para llama.cpp | openmdw-1.1 | Hugging Face |

Frente a la build oQ3.5e de masaomi346, esta LayerFit 3-bit obtiene mejor coincidencia del siguiente token (95,2% frente a 94,7% en respuestas propias; 88,9% frente a 88,7% en documentos) y menor KL (0,026 frente a 0,032 en respuestas propias; 0,083 frente a 0,084 en documentos) con el mismo tamano de 15,2 GB. Frente a la build LayerFit 4-bit, esta version ahorra 3,7 GB de disco a costa de perder algo de fidelidad (95,2% frente a 96,7% en respuestas propias) y 1 punto en GSM8K (47/50 frente a 46/50, aunque en sentido favorable a la de 3 bits en esa muestra concreta). No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce degradacion medible: 95,2% de coincidencia del siguiente token en respuestas propias y 88,9% en documentos, con KL de 0,026 y 0,083 respectivamente; para tareas sensibles a la fidelidad exacta conviene usar las builds de 4, 6 u 8 bits.
- El recuento de parametros (30B totales, ~3B activos) proviene del nombre del modelo base y esta marcado como no verificado en Hugging Face; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- No se detalla la lista de idiomas soportados; aunque la calibracion incluye varios idiomas, el rendimiento multilingue fuera de los idiomas de entrenamiento del modelo base no esta garantizado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en contexto largo de hasta 1M tokens, donde la atencion puede degradarse en la parte central de la ventana.
- La licencia openmdw-1.1 (etiquetada como "other" en Hugging Face) debe revisarse antes de uso comercial; no se detallan restricciones especificas en la informacion disponible.
- Esta build esta orientada exclusivamente a Apple Silicon con mlx-lm; no es directamente utilizable en GPU NVIDIA sin recurrir a las builds GGUF.
- El modelo base no publica en esta informacion detalles de entrenamiento (tokens, dataset, RLHF/DPO), lo que limita la evaluacion de sesgos y procedencia de datos.
- Las metricas de calidad de la model card (GSM8K con 50 preguntas, KL, coincidencia de token) son evaluaciones del propio autor de la cuantizacion, no del modelo base, y las muestras son pequenas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Conjunto de calibracion oMLX: https://github.com/jundot/omlx
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Build LayerFit 8-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-8bit
- Build LayerFit 6-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-6bit
- Build LayerFit 4-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-4bit
- Build LayerFit 2,5-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2.5bit
- Build LayerFit TCQ 2,5-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-2.5bit
- Build LayerFit 2-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2bit
- Build LayerFit TCQ 1,75-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-1.75bit
- GGUF para llama.cpp: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Build oQ8e de dsif2012: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ8e
- Build oQ6e de dsif2012: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ6e
- Build oQ4e de dsif2012: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ4e
- Build oQ3.5e de masaomi346: https://huggingface.co/masaomi346/Nemotron-Labs-Cascade-3-30B-A3B-oQ3.5e
- Catalogo de builds para Mac de NetProjects: https://huggingface.co/netprojects
