# NIMASHAH95/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF es una cuantizacion GGUF del modelo xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic, publicada por el usuario NIMASHAH95. Se trata de un modelo de 9.197.093.888 parametros (aproximadamente 9,2 mil millones) que combina la arquitectura de la familia Qwen 3.5 con un proceso de entrenamiento orientado a razonamiento, matematicas, STEM y uso de herramientas, segun los tags declarados. El sufijo "heretic" y las etiquetas "uncensored", "decensored" y "abliterated" indican que se ha aplicado una tecnica de ablacion de direcciones de rechazo para reducir los comportamientos de negativa del modelo base.

Esta publicacion concreta es un repositorio de cuantizaciones en formato GGUF generadas con imatrix (importancia matricial) por mradermacher, lo que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y derivados. El repositorio ofrece un abanico de cuantizaciones desde Q2_K (4,0 GB) hasta Q6_K (7,7 GB), lo que facilita el despliegue en GPUs con VRAM limitada o incluso en CPU.

La relevancia actual del modelo radica en tres factores: su tamano contenido (9B) que lo hace desplegable en una sola GPU de consumo, su soporte declarado de tool calling y function calling, y su orientacion multilingue (ingles, chino, coreano, japones, espanol y ruso). La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, aunque las capacidades "uncensored" requieren una evaluacion de riesgos previa a cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, segun tags qwen3_5); detalles de capas y atencion no disponibles |
| Parametros totales | 9.197.093.888 (9,2B) |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base se construye sobre la arquitectura Qwen 3.5, segun el tag `qwen3_5` y la libreria `transformers`. Los tags del repositorio indican un pipeline de entrenamiento que incluye destilacion (`distillation`), ajuste supervisado (`sft`), aprendizaje por refuerzo (`rl`), GSPO (`gspo`) y multi-token prediction (`mtp`). Tambien se declaran capacidades de razonamiento (`reasoning`), matematicas (`math`), STEM y uso de herramientas (`tool-use`, `function-calling`). No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni los detalles del proceso de RLHF o DPO.

La naturaleza "heretic" / "abliterated" del modelo implica que se ha aplicado una tecnica de ablacion de direcciones en el espacio de activaciones para eliminar la direccion de rechazo, un procedimiento que modifica los pesos del modelo base para reducir las respuestas de negativa ante ciertas peticiones. Esta publicacion concreta no contiene los pesos originales, sino las cuantizaciones GGUF generadas con imatrix por mradermacher, lo que implica una perdida adicional de precision respecto al modelo base en safetensors. El autor del repositorio tambien menciona que se trata de un modelo de vision y que los ficheros mmproj, si existen, estarian en el repositorio estatico de mradermacher.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento explicito, presumiblemente con etiquetas think segun el tag `reasoning`.
- Resolucion de problemas matematicos y de STEM (tags `math`, `stem`).
- Generacion y comprension de codigo en el contexto de uso de herramientas.
- Tool calling y function calling, segun los tags `tool-use` y `function-calling`.
- Capacidades de agente y razonamiento multi-paso, inferidas del entrenamiento con RL y GSPO.
- Soporte multilingue en ingles, chino, coreano, japones, espanol y ruso.
- Capacidad de vision declarada en la model card, aunque los ficheros mmproj no estan en este repositorio.
- Comportamiento "uncensored" / "abliterated", con menor tendencia a rechazar peticiones.

## Casos de uso

- Asistente de codigo en local: con cuantizacion Q4_K_M (5,9 GB) el modelo cabe en una GPU de 8 GB y puede integrarse en editores o pipelines de CI/CD para autocompletado y generacion de tests, aprovechando su soporte de tool calling.
- Agente de automatizacion con function calling: el modelo puede invocar APIs y ejecutar flujos multi-paso en entornos controlados, gracias a su entrenamiento declarado en tool-use y RL.
- Tutoria de matematicas y STEM: su entrenamiento especifico en math y stem lo hace adecuado para resolver problemas paso a paso en entornos educativos, con la salvedad de verificar las respuestas.
- Procesamiento multilingue: atencion al cliente o traduccion asistida en ingles, chino, coreano, japones, espanol y ruso, con la ventaja de un unico modelo para seis idiomas.
- Investigacion sobre alineacion y seguridad: el caracter abliterated permite estudiar el comportamiento del modelo sin las capas de rechazo, util para analisis de sesgos y robustez en entornos de laboratorio.
- Prototipado rapido en hardware de consumo: las cuantizaciones Q2_K a Q4_K_S permiten ejecutar el modelo en portatiles con GPU modesta o incluso en CPU, ideal para demos y pruebas de concepto.
- Generacion de contenido creativo sin restricciones: el modo uncensored puede emplearse en escritura de ficcion o guiones donde el modelo base rechazaria ciertos temas, siempre con revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): desde ~4,0 GB (i1-Q2_K) hasta ~7,7 GB (i1-Q6_K); anadir entre 1 y 2 GB para KV cache y overhead segun longitud de contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 para las cuantizaciones mayores; A100 o H100 no son necesarias para un modelo de 9B.
- Cabe en GPU de consumo: si, desde una GTX 1660 6 GB con Q2_K hasta una RTX 4090 con Q6_K sin problemas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con la API de OpenAI mediante llama.cpp server; tambien es posible usar vLLM o TGI con el modelo base en safetensors, no con estos GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependeran de la GPU, la cuantizacion y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic (este) | 9,2B | no disponible | Apache 2.0 | GGUF | Multilingue (6 idiomas), tool calling, uncensored |
| Qwen2.5-7B-Instruct | 7,6B | 32K (tipico) | Apache 2.0 | safetensors, GGUF | Referencia de la familia Qwen, sin modo uncensored |
| Llama-3.1-8B-Instruct | 8,0B | 128K | Llama 3.1 Community | safetensors, GGUF | Contexto largo, licencia con restricciones de uso |
| Mistral-7B-Instruct-v0.3 | 7,2B | 32K | Apache 2.0 | safetensors, GGUF | Ecosistema amplio, sin capacidades uncensored |

La comparativa se basa en caracteristicas generales de la categoria; no se dispone de datos de rendimiento comparativo para este modelo concreto.

## Limitaciones y advertencias

- El caracter "uncensored" / "abliterated" implica que el modelo puede generar contenido sensible, ofensivo o inseguro sin las salvaguardas habituales; requiere filtros externos y revision humana en produccion.
- Riesgo de alucinacion inherente a los modelos de 9B, especialmente en tareas de razonamiento complejo o datos factuales.
- La cuantizacion GGUF introduce perdida de precision respecto al modelo base en safetensors; las cuantizaciones Q2 y Q3 son especialmente agresivas.
- No se especifica la longitud de contexto soportada, lo que impide planificar despliegues con ventanas largas.
- El repositorio no incluye los ficheros mmproj de vision, por lo que la capacidad multimodal no esta disponible en esta publicacion concreta.
- La licencia Apache 2.0 permite uso comercial, pero el autor original del modelo base y el proceso de abliteration pueden plantear cuestiones legales o eticas que conviene revisar.
- El modelo base es una creacion de xtools-at con denominacion "DeepSeek-V4-Pro" que no corresponde a un modelo oficial de DeepSeek; se trata de un nombre compuesto y no debe confundirse con los modelos oficiales de DeepSeek.
- No hay resultados de benchmarks publicados, por lo que el rendimiento real en tareas concretas es desconocido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NIMASHAH95/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Cuantizaciones estaticas de mradermacher: https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF
- Pagina de overview de mradermacher: https://hf.tst.eu/model#DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
