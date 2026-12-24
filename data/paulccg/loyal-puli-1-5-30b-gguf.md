# paulccg/Loyal-Puli-1.5-30B-GGUF

## Resumen

Loyal Puli 1.5 30B GGUF es una conversion independiente a formato GGUF del modelo Loyal Puli 1.5 30B, desarrollado por Loyal (loyal.ai) sobre la base de Meta Muse Glimmer 1.5 30B. La conversion la firma el usuario paulccg dentro del proyecto "Which GGUF?" y su objetivo es ejecutar el modelo de texto de 52 capas en llama.cpp estandar, sin requerir CUDA ni PyTorch, gracias a una cuantizacion mixta Q4_K_M que reduce el checkpoint original a un unico archivo de 19,25 GB.

El modelo original almacena pesos ternarios empaquetados (hasta cinco pesos ternarios por byte) con escalas aprendidas. El conversor revierte la rotacion de entrada, restaura las escalas y recuantiza las matrices para que las operaciones de llama.cpp puedan procesarlas. Los parametros totales registrados en el Hub son 27.854.794.240 (unos 27,85 mil millones), y el modelo esta pensado para despliegue local en CPU con ventanas de contexto configurables desde 2.048 hasta 256K posiciones.

La relevancia de esta ficha es doble: documenta una alternativa de ejecucion local sin GPU para un modelo de 30B, y advierte de que la licencia No Anthropic v1.0 introducida por Loyal restringe la integracion con productos de Anthropic y exige atribucion incluso en ejecuciones privadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto de 52 capas (modelo base Muse Glimmer 1.5 30B); pesos ternarios con escalas aprendidas y proyecciones empaquetadas |
| Parametros totales | 27.854.794.240 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 131K anunciada por Loyal; el `config.json` del original especifica 1.048.576 posiciones. Verificado solo con prompts cortos a 2K |
| Tipos de cuantizacion | Q4_K_M mixto: 156 matrices feed-forward en Q4_K (7,41 % RMSE frente a BF16 restaurado), 262 matrices en Q8_0 (0,55 % RMSE), 313 vectores de normalizacion en F32 |
| Idiomas soportados | No disponible (no listados en la model card) |
| Licencia | No Anthropic License v1.0 para las modificaciones de Loyal; la base de Meta, Muse Glimmer 1.5 30B, retiene Apache 2.0 |
| Formato de pesos | GGUF (archivo unico de 19.246.222.336 bytes; SHA-256 `e2facde3d545aa7b9bd8fb0ffd5a12373305f22f6480f3cb7f8b26c5d4f8d189`) |

## Arquitectura y entrenamiento

La model card de la conversion no detalla datos de entrenamiento, numero de tokens, composicion del dataset ni si se aplicaron tecnicas como RLHF o DPO. Lo que si se documenta es que el modelo original es un transformer de 52 capas cuyo formato de pesos es ternario empaquetado: almacena hasta cinco pesos ternarios por byte junto con escalas aprendidas. Para compatibilidad con las operaciones estandar de llama.cpp, el conversor de "Which GGUF?" invierte la rotacion de entrada, restaura las escalas aprendidas y recuantiza las matrices a Q4_K_M mixto. Este proceso anade error respecto al checkpoint original y explica que el archivo GGUF (19,25 GB) sea mas grande que la descarga opcional del runner de CPU original (6,98 GB).

El proceso de verificacion incluye la comprobacion de los 731 tensores y la reconstruccion independiente de 198 filas seleccionadas en 18 matrices. Ademas se contrastaron IDs de token entre llama-server y la plantilla de referencia en ocho entradas, y se verificaron 93 IDs de token en seis ejemplos multilingues y de codigo. La plantilla de chat de esta conversion es distinta de la usada por el primer modelo Puli.

## Capacidades

- Generacion de texto conversacional con etiquetas think y control de `reasoning_effort` (el lanzador usa `reasoning_effort` bajo).
- Generacion de texto en modo multiturno, orientado a chat.
- Ejecucion local en CPU sin CUDA ni PyTorch mediante llama.cpp (build b13638).
- Soporte de ventanas de contexto largas segun el planificador de memoria (hasta 131K posiciones con 19,77 GiB de buffers planificados; el allocator contempla reservas de hasta 256K).
- Tokenizacion y plantilla compatibles con llama-server, verificadas frente a la plantilla de referencia.
- Capacidades multilingues: la model card menciones a ejemplos multilingues en la verificacion de tokenizer, pero no enumera idiomas.
- Soporte de tool calling y agentes: no documentado en la informacion disponible; la propia model card indica que la prueba no evaluo tool use.
- Razonamiento de calidad: no documentado ni medido; la prueba se limito a ocho prompts cortos.

## Casos de uso

- Despliegue local conversacional sin GPU: la conversion esta pensada para ejecutarse en stock llama.cpp con un archivo de 19,25 GB y unos 18,13 GiB de buffers planificados a 2K de contexto con cache F16, lo que permite usarla en estaciones de trabajo con 24 GiB de RAM sin tarjeta grafica.
- Entornos con CPUs Linux AVX2/FMA: el lanzador `run.sh` selecciona la CPU y usa cuatro hilos, y la option de descarga de 6,98 GB del runner original de Loyal permite ejecutar sin CUDA ni PyTorch en estas CPUs.
- Laboratorios de investigacion con requisitos de soberania de datos: al ser un modelo de 30B ejecutable en CPU, puede correr en infraestructura aislada donde no se permite enviar prompts a APIs externas.
- Evaluacion de modelos ternarios recuantizados: el repositorio incluye scripts de conversion, pruebas de tokenizer, verificacion de pesos y planes de memoria que sirven para estudiar el impacto de la recuantizacion Q4_K_M sobre modelos de este tipo.
- Integracion en llama-server para aplicaciones de chat: el modelo se ha probado contra la plantilla de referencia de llama-server con coincidencia de IDs de token en ocho entradas, lo que facilita su uso en servidores compatibles con la API de OpenAI.
- Educacion y prototipado de modelos grandes en hardware modesto: el notebook de CPU publicado por el autor permite abrir y ejecutar la variante de 6,98 GB en Colab, util para pruebas de concepto sin GPU.
- Prototipos de agentes conversacionales: aunque el autor no ha evaluado tool use, la arquitectura de 52 capas y la ventana larga permiten experimentar con prompts largos y plantillas de agente, siempre que se validen los resultados manualmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta conversion GGUF. La model card indica expresamente que las puntuaciones publicadas por Loyal se refieren al modelo original, no a esta cuantizacion, y que las pruebas realizadas se limitaron a ocho prompts cortos en un lote de CPU: todas las respuestas terminaron en 16 tokens o menos, siete coincidieron con el objetivo y una fallo al copiar la cadena `K7Q9`. No se evaluaron conversaciones largas, tool use ni calidad de razonamiento.

## Requisitos de hardware

- VRAM/RAM estimada: 18,13 GiB de buffers planificados en CPU a 2K de contexto con cache F16; 18,21 GiB a 8K; 18,53 GiB a 32K; 19,77 GiB a 131K. Estas cifras excluyen el resto de la memoria del proceso.
- Memoria de sistema recomendada: al menos 24 GiB de RAM para dejar margen al proceso y al sistema operativo.
- GPU recomendadas: no evaluadas; el autor indica que el rendimiento en GPU y Mac no esta probado. La conversion se valido sobre CPU Linux.
- GPU de consumo: no hay datos verificados. Por tamano (19,25 GB de pesos), encajaria en GPUs de 24 GB o mas, pero no se ha probado ni documentado.
- Opciones de despliegue: llama.cpp build b13638 (llama-cli y llama-server), Hugging Face CLI para la descarga, y notebook de Colab para la variante de 6,98 GB. No se mencionan vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: no disponibles. El lanzador usa cuatro hilos en CPU; las pruebas se hicieron con dos hilos en decodificacion greedy y respuestas de hasta 16 tokens, sin mediciones de velocidad publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---:|---:|---|---|---|
| Loyal Puli 1.5 30B GGUF (esta conversion) | 27,85 mil millones | 131K anunciada; 1.048.576 en config | No Anthropic v1.0 (base Apache 2.0) | GGUF Q4_K_M, 19,25 GB | Sin benchmarks publicados de la cuantizacion |
| Loyal Puli 1.5 30B (original) | No disponible | 131K anunciada | No Anthropic v1.0 | Checkpoint original (pesos ternarios) | Puntuaciones publicadas por Loyal, no reproducidas en esta ficha |
| Loyal Puli 30B GGUF (primera version) | No disponible | No disponible | No disponible | GGUF | Sin datos; plantilla de chat distinta |
| Muse Glimmer 1.5 30B (base de Meta) | No disponible | No disponible | Apache 2.0 | No disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion introduce error adicional: los pesos feed-forward en Q4_K tienen un RMSE relativo del 7,41 % frente al BF16 restaurado. La model card advierte de que estos errores describen los pesos y no permiten predecir la precision de las respuestas.
- La verificacion funcional es muy limitada: solo ocho prompts cortos, lo que no permite garantizar calidad en conversaciones largas, tool use ni razonamiento.
- El rendimiento en GPU y en macOS no esta probado. Solo se valido en CPU Linux.
- El contexto maximo anunciado (131K) no se ha probado experimentalmente; las pruebas fueron a 2K. El `config.json` del original especifica 1.048.576 posiciones, discrepancia que el autor no resuelve.
- Licencia restrictiva: la No Anthropic License v1.0 obliga a atribucion, incluida la ejecucion privada (seccion 10), y restringe la integracion con productos de Anthropic y el uso de pesos y salidas (seccion 11). El lanzador imprime el credito requerido.
- Restriccion de edad: el modelo esta destinado a adultos.
- Posibles sesgos: no documentados en la model card; no hay informacion sobre sesgos conocidos.
- Riesgo de alucinacion: no evaluado en la conversion.
- Idiomas soportados: no listados, lo que impide asumir cobertura multilingue amplia.
- Plantilla de chat distinta a la primera version de Puli, lo que puede romper integraciones que reutilicen prompts de esa version.
- Ni Loyal ni Meta respaldan esta conversion independiente.
- No se dispone de deployment en Ollama, vLLM o TGI; la unica ruta documentada es llama.cpp b13638.

## Enlaces

- Hugging Face (esta conversion): https://huggingface.co/paulccg/Loyal-Puli-1.5-30B-GGUF
- Modelo original Loyal Puli 1.5 30B: https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B
- Configuracion del original: https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B/blob/a3a0fa4d2e87904e685058327d790f532a07efcf/config.json
- Checkpoint original (arbol): https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B/tree/a3a0fa4d2e87904e685058327d790f532a07efcf
- Primera version Puli 30B GGUF: https://huggingface.co/paulccg/Loyal-Puli-30B-GGUF
- Licencia No Anthropic v1.0: https://huggingface.co/paulccg/Loyal-Puli-1.5-30B-GGUF/blob/main/LICENSE-NAL.txt
- Licencia Apache 2.0 de la base: https://huggingface.co/paulccg/Loyal-Puli-1.5-30B-GGUF/blob/main/LICENSE
- Repositorio Which GGUF?: https://github.com/paul-cch/which-gguf
- Rama puli-cpu-v0.2.0: https://github.com/paul-cch/which-gguf/tree/puli-cpu-v0.2.0/puli-cpu
- Notebook de CPU en Colab: https://colab.research.google.com/github/paul-cch/which-gguf/blob/puli-cpu-v0.2.0/puli-cpu/quickstart-1.5.ipynb
- Herramientas de conversion: https://github.com/paul-cch/which-gguf/tree/puli-cpu-v0.2.0/tools/puli
- Release llama.cpp b13638: https://github.com/ggml-org/llama.cpp/releases/tag/b13638
- Guia de uso de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Sitio de Loyal: https://loyal.ai
