# Prometheus-Project/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF es una coleccion de cuantizaciones GGUF (generadas con imatrix por mradermacher) del modelo xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic, un modelo de 9.197.093.888 parametros (aproximadamente 9,2 mil millones) construido sobre la familia Qwen3.5 y destilado a partir de DeepSeek. El modelo combina etiquetas de razonamiento, destilacion, SFT, RL (GSPO), MTP (multi-token prediction), matematicas, STEM y uso de herramientas, y ha sido sometido a un proceso de "abliteration" o decensurado que elimina las capas de rechazo del modelo base.

El repositorio pertenece a Prometheus-Project y redistribuye las cuantizaciones ponderadas con imatrix del modelo base de xtools-at, con licencia Apache 2.0 y soporte para seis idiomas (ingles, chino, coreano, japones, espanol y ruso). La relevancia de esta ficha radica en que permite ejecutar en hardware de consumo un modelo de 9B con capacidades de razonamiento y tool calling, aunque con las advertencias propias de un modelo "uncensored" y de cuantizaciones agresivas de baja precision.

El tamano total del repositorio es de 115,6 GB, lo que refleja la gran cantidad de variantes GGUF disponibles (desde IQ1_S de 3,3 GB hasta Q6_K y superiores). El pipeline no esta declarado en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5 (no se detalla en la informacion disponible) |
| Parametros totales | 9.197.093.888 (aproximadamente 9,2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, Q2_K, IQ2_M, Q2_K_S, IQ3_XXS, Q3_K_S, IQ3_S, IQ3_M, IQ3_XS, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q4_1, IQ3_XXS, entre otras |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones imatrix); el modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic, construido sobre la arquitectura Qwen3.5 y destilado desde DeepSeek. Las etiquetas del repositorio mencionan tecnicas de entrenamiento como SFT, RL con GSPO (Group Sequence Policy Optimization), MTP (multi-token prediction) y destilacion, orientadas a mejorar razonamiento, matematicas, STEM y uso de herramientas. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO de forma explicita.

El sufijo "UNCENSORED-heretic" indica que el modelo ha sido sometido a un proceso de abliteration o decensurado que modifica los pesos para reducir los mecanismos de rechazo del modelo original. La cuantizacion GGUF se ha realizado con imatrix (importance matrix) para preservar mejor la calidad en niveles de compresion bajos. La model card indica que el modelo es de vision y que los archivos mmproj, si existen, se encuentran en el repositorio de cuantizaciones estaticas de mradermacher.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" (etiquetas think).
- Razonamiento matematico y tareas STEM.
- Generacion de codigo y uso de herramientas (tool-use / function-calling).
- Razonamiento multi-paso y soporte para agentes.
- Capacidades multilingues en ingles, chino, coreano, japones, espanol y ruso.
- Capacidades de vision segun la model card (requiere archivos mmproj del repositorio estatico).
- Modelo decensurado/abliterated, con menor tendencia a rechazar peticiones.

## Casos de uso

- Asistente de razonamiento local: el modelo puede ejecutarse en GPU de consumo mediante llama.cpp u Ollama en cuantizaciones Q4_K_M (aproximadamente 5,6 GB), adecuado para tareas de razonamiento y matematicas en entornos sin conexion.
- Generacion de codigo con tool calling: sus etiquetas de function-calling permiten integrarlo en pipelines de agentes que invocan funciones externas, aunque la precision real no esta verificada con benchmarks.
- Analisis de documentos multilingues: el soporte de seis idiomas permite procesar contenido en ingles, chino, coreano, japones, espanol y ruso en una unica ventana de contexto (longitud no disponible).
- Prototipado de agentes multi-paso: el modelo esta etiquetado para razonamiento multi-paso y uso de herramientas, lo que lo hace apto para experimentos de agentes autonomos en entornos controlados.
- Investigacion sobre modelos decensurados: util para estudiar el efecto de la abliteration en el comportamiento del modelo y en la tasa de rechazo.
- Despliegue en entornos con restricciones de conectividad: al ser GGUF, puede ejecutarse con llama.cpp, Ollama o TGI en servidores locales sin dependencia de APIs externas.
- Tareas de vision (si se anaden los archivos mmproj): clasificacion o descripcion de imagenes en cuantizaciones compatibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 3,3 GB (IQ1_S) hasta mas de 10 GB en cuantizaciones Q6_K o superiores; Q4_K_M ronda los 5,6 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para cuantizaciones medias y altas; A100/H100 solo si se busca maxima precision o contexto muy largo.
- Cabe en GPU de consumo: si, en cuantizaciones IQ3/IQ4/Q4_K_M en GPUs con 6-8 GB de VRAM; las cuantizaciones IQ1/IQ2 son para GPUs con 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (TGI), transformers con el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF | 9,2B | no disponible | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-9B (base) | 9,2B (aprox.) | no disponible | no disponible | no disponible |
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic (base) | 9,2B | no disponible | Apache 2.0 | safetensors en Hugging Face |
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF (estatico) | 9,2B | no disponible | Apache 2.0 | GGUF estatico en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo decensurado/abliterated: puede generar contenido que los modelos alineados rechazan; requiere filtros y politicas de uso en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; el proceso de abliteration puede degradar la coherencia en tareas sensibles.
- Cuantizaciones muy bajas (IQ1_S, IQ2_XXS, Q2_K_S) tienen calidad reducida segun la propia model card ("very low quality", "for the desperate").
- Longitud de contexto no documentada: no se puede garantizar el rendimiento en ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y las cuantizaciones deben cumplir las condiciones de atribucion.
- El modelo esta etiquetado como de vision, pero los archivos mmproj no estan en este repositorio; hay que descargarlos del repositorio estatico.
- No hay benchmarks publicados que respalden las capacidades declaradas en las etiquetas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Prometheus-Project/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF
- README de referencia para GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
