# William-WSDS/Qwen3.8-27B-GGUF

## Resumen

Qwen3.8-27B-GGUF es una conversión a formato GGUF del modelo multimodal Qwen/Qwen3.8-27B, publicada por el usuario William-WSDS (Ward Software Defined Systems LLC) para su uso como modelo nativo dentro del sistema operativo embraOS. El modelo base lo desarrolla el equipo Qwen de Alibaba y combina procesamiento de texto e imagen (pipeline image-text-to-text), con 27.320.697.856 parámetros totales y una ventana de contexto de 262.144 tokens.

El repositorio no aporta ningún ajuste fino ni matriz de importancia: se limita a convertir los pesos originales a GGUF con llama.cpp v1.0.0, cuantizar el modelo a Q4_K_M y exportar el proyector multimodal en F16. El resultado son dos ficheros: el modelo cuantizado de 17.005.351.136 bytes y el proyector `mmproj` de 927.607.008 bytes, ambos fijados por hash sha256 en la imagen del sistema operativo.

La relevancia de esta ficha es doble: por un lado, documenta una de las pocas distribuciones GGUF de un modelo Qwen multimodal de 27B con contexto de 256K; por otro, ilustra las decisiones prácticas de conversión (proyector F16 en lugar de BF16 para evitar penalizaciones de velocidad en Arm) que afectan al rendimiento real en producción. La licencia Apache-2.0 del modelo original se mantiene sin cambios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision), base Qwen3.8-27B con proyector `qwen3vl_merger` |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q4_K_M (modelo); F16 (proyector multimodal) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp v1.0.0) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer multimodal que procesa texto e imagen. La conversión a GGUF conserva 770 tensores en el fichero principal: 343 tensores en Q4_K (11.289 MiB), 67 en Q6_K (4.908 MiB) y 360 en F32 (10 MiB). El proyector multimodal contiene 334 tensores (112 en F16, 873 MiB; 222 en F32, 12 MiB) y emplea el tipo `qwen3vl_merger` para la fusión de representaciones visuales y textuales.

El proceso de conversión se realizó con `convert_hf_to_gguf.py` a partir de la revisión `37561816e66b5b9153b1b64c10968c18c1e6f4a0` del repositorio original, verificando el sha256 de cada fichero de pesos antes de convertir. El conversor también escribe el bloque de predicción de varios tokens a la vez (`qwen35.nextn_predict_layers = 1`, 251 MiB), aunque llama.cpp 1.0.0 no lo utiliza y avisa al cargar ("model has unused tensor"). No se aplicó fine-tuning, ni matriz de importancia, ni modificación de la plantilla de chat. El proyector se almacena en F16 en lugar de BF16 porque llama.cpp 1.0.0 solo tiene código vectorizado para BF16 en x86: desde un fichero BF16, la codificación de una imagen tardaba entre 11 y 14 minutos en cuatro núcleos de Apple Silicon. La diferencia entre ambos formatos afecta a 166.773 de los 460.730.096 valores del proyector (0,04 %), con una desviación máxima de 3e-8.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes (image-text-to-text) mediante el proyector `mmproj`; no procesa vídeo en llama.cpp 1.0.0.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos o conversaciones prolongadas.
- Modo de razonamiento ("thinking") configurable, segun la model card de Qwen.
- Soporte de tool calling y function calling heredado del modelo base (segun la model card original de Qwen).
- Capacidades multilingües: no detalladas en la informacion disponible.
- Integración con llama.cpp mediante `llama-server`, con parámetros `--image-min-tokens 1024 --image-max-tokens 1024`.

## Casos de uso

- Análisis de documentos técnicos extensos: con 262.144 tokens de contexto, el modelo puede ingerir manuales, informes o bases de código completas y responder preguntas sobre ellos sin truncar.
- Asistencia en entornos de escritorio con embraOS: al ejecutarse sobre la CPU de la máquina mediante el llama.cpp integrado en la imagen del sistema, permite un asistente local sin dependencia de la nube.
- Procesamiento de capturas de pantalla y diagramas: el proyector multimodal permite extraer información de imágenes fijas (interfaces, gráficos, esquemas) con un coste fijo de 1.024 tokens por imagen.
- Automatización de tareas de accesibilidad: descripción de imágenes y generación de texto alternativo en aplicaciones de escritorio, aprovechando la inferencia local.
- Chat multi-turno con memoria larga: atención al cliente o asistentes personales que necesitan recordar conversaciones de decenas de miles de tokens.
- Desarrollo y depuración de código con contexto de repositorio: el modelo puede recibir fragmentos amplios de código y mantener coherencia entre ficheros, siempre que el soporte de tool calling del modelo base esté disponible en el runtime.
- Evaluación de modelos multimodales en hardware sin GPU: al ser GGUF Q4_K_M, permite probar un modelo de 27B en CPU con 17 GB de pesos, útil para investigación y benchmarking en entornos restringidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 17 GB para los pesos Q4_K_M más ~0,9 GB del proyector F16, es decir, en torno a 18 GB de memoria total; el contexto de 262.144 tokens requiere además memoria para la caché KV, que puede ser considerable.
- GPU recomendadas: no especificadas en la informacion disponible; por tamaño, una GPU con 24 GB o más (RTX 4090, A100 40 GB, H100) podría alojar el modelo cuantizado con contexto reducido.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más (RTX 3090, RTX 4090) si se limita el contexto; en 16 GB no cabe el modelo completo en Q4_K_M.
- Opciones de despliegue: llama.cpp v1.0.0 (probado por el autor), `llama-server` con `--mmproj`; compatible con endpoints; otras herramientas (Ollama, vLLM, TGI) no están verificadas en la informacion disponible.
- Latencia y throughput: no disponibles de forma agregada; el autor reporta que la codificación de una imagen con proyector BF16 tardaba 11-14 minutos en cuatro núcleos de Apple Silicon, lo que motivó el cambio a F16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-27B-GGUF (este) | 27,3 B | 262.144 | Sí (imagen) | Apache-2.0 | GGUF Q4_K_M |
| Qwen/Qwen3.8-27B (original) | 27,3 B | 262.144 | Sí (imagen) | Apache-2.0 | safetensors/BF16 |
| Alternativas de ~27B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otras alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los ficheros son modificados por un tercero (Ward Software Defined Systems LLC), no por el equipo Qwen; la conversión y cuantización pueden alterar el comportamiento y reducir la precisión.
- El equipo Qwen no ha probado, aprobado ni respaldado estos ficheros; el autor no está afiliado al equipo Qwen.
- El proyector en F16 difiere del BF16 original en 166.773 valores (0,04 %), con desviación máxima de 3e-8; es una pérdida pequeña pero no nula.
- llama.cpp 1.0.0 no utiliza el bloque `nextn_predict_layers`, por lo que se pierde la capacidad de predicción especulativa de varios tokens incluida en el modelo base.
- No se procesa vídeo con este runtime; solo imágenes fijas.
- El contexto de 262.144 tokens exige memoria adicional para la caché KV; en la práctica habrá que reducirlo en hardware de consumo.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones específicas de esta cuantización.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del modelo base Qwen.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Uso comercial permitido por Apache-2.0, pero dentro de embraOS estos ficheros quedan sujetos a la Sección 5 y el Anexo A de la licencia de embraOS.

## Enlaces

- Repositorio GGUF: https://huggingface.co/William-WSDS/Qwen3.8-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- embraOS: https://github.com/Ward-Software-Defined-Systems/embraOS
- Licencia de embraOS: https://github.com/Ward-Software-Defined-Systems/embraOS/blob/main/LICENSE
- Revisión BF16 anterior del proyector: https://huggingface.co/William-WSDS/Qwen3.8-27B-GGUF/tree/930332595f8f72f27ce2bd9ae5dfc7aea4e877da
