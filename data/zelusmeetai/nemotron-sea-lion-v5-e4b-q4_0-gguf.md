# zelusmeetai/Nemotron-SEA-LION-v5-E4B-Q4_0-GGUF

## Resumen

Nemotron-SEA-LION-v5-E4B-Q4_0-GGUF es una cuantizacion en formato GGUF, en precision pura Q4_0, del modelo aisingapore/Nemotron-SEA-LION-v5-E4B, publicada por el usuario zelusmeetai. El objetivo concreto de esta ficha es disponer de un archivo con todos los pesos en bloques Q4_0, requisito del backend Qualcomm Hexagon (NPU) de llama.cpp y de las pruebas de autodiagnostico en GPU, ya que los GGUF publicados por el autor original mezclan K-quants y Q4_1.

El modelo base es un modelo conversacional de la familia Nemotron de NVIDIA, adaptado por AI Singapore al contexto del sudeste asiatico (SEA-LION). La cuantizacion ocupa un unico archivo de 4.286.250.336 bytes (aproximadamente 4,3 GB) y se ha generado con `llama-quantize` de llama.cpp (release b12774) a partir del GGUF Q8_0 oficial, usando el flag `--allow-requantize --pure`. Los metadatos del Hub indican 7.518.069.290 parametros de pesos completos.

Es relevante porque permite ejecutar el modelo en dispositivos con NPU Hexagon o en GPUs modestas con un formato homogeneo Q4_0, sin la heterogeneidad de cuantizaciones de los GGUF mixtos, y bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Nemotron; no se detalla en la informacion proporcionada) |
| Parametros totales | 7.518.069.290 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 puro (todos los bloques de pesos en Q4_0) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (archivo unico `Nemotron-SEA-LION-v5-E4B-Q4_0.gguf`) |

Datos adicionales del repositorio: tamano del repo 4,3 GB; SHA-256 del archivo `d03dc7f3629807ffd257c76915581d5234657201dc08c7c5113c2a38819eb851`; libreria `gguf`; pipeline no disponible; creado el 2026-12-18.

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la informacion proporcionada (ni tipo de transformer, ni numero de capas, ni atencion utilizada). Tampoco hay datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Lo unico documentado es el proceso de cuantizacion: se parte del archivo `Nemotron-SEA-LION-v5-E4B-Q8_0.gguf` del repositorio aisingapore/Nemotron-SEA-LION-v5-E4B-GGUF (commit `2687a9faedfd0ffcc691caaeeb7518bbb9d851ef`, SHA-256 `3279281acbbadfcfec547910d4c6853d1ad33c965a3257c4e4604ab6f304c10e`) y se recuantiza con `llama-quantize --allow-requantize --pure ... Q4_0` usando llama.cpp b12774. El flag `--pure` fuerza que todos los tensores cuantizables queden en Q4_0, evitando la mezcla de K-quants y Q4_1 presente en los GGUF oficiales.

## Capacidades

- Generacion de texto conversacional (el tag `conversational` aparece en los metadatos del Hub).
- Ejecucion en llama.cpp, incluido el backend Qualcomm Hexagon (NPU) y GPUs, gracias al formato Q4_0 puro.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingues: no disponibles en la informacion proporcionada, aunque el nombre SEA-LION sugiere orientacion al sudeste asiatico; no se confirma en los datos.
- Tool calling, function calling, modo thinking, vision, audio o razonamiento multi-paso: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia en dispositivos con NPU Qualcomm Hexagon: el formato Q4_0 puro es requisito del backend Hexagon de llama.cpp, por lo que este GGUF permite desplegar el modelo en moviles, portatiles ARM o placas con Snapdragon sin reconvertir pesos.
- Pruebas de autodiagnostico en GPU: el autor indica que su test automatico de GPU necesita bloques Q4_0 homogeneos; este archivo sirve como referencia reproducible para validar kernels de cuantizacion.
- Asistentes conversacionales locales: con 4,3 GB de pesos cabe en equipos de consumo y permite mantener un chatbot en local sin conexion, usando llama.cpp u Ollama.
- Prototipado rapido de aplicaciones en sudeste asiatico: al derivar de SEA-LION, es candidato para pruebas de dialogo regional, aunque la cobertura linguistica debe verificarse empiricamente.
- Evaluacion comparativa de cuantizaciones: permite medir la perdida de calidad de Q4_0 frente al Q8_0 original en tareas de generacion de texto.
- Integracion en pipelines de CI con recursos limitados: el archivo unico y el tamano reducido facilitan tests de regresion de inferencia en runners con poca VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,3 GB solo para pesos en Q4_0; con cache KV y overhead de llama.cpp, entre 5 y 6 GB para contextos moderados (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cabe en GPUs de consumo con 6-8 GB o mas (por ejemplo, RTX 3060, RTX 4060, RTX 4090) y en aceleradores de datacenter (A100, H100) sin problema de capacidad.
- Cabe en GPU de consumo: si, en tarjetas con al menos 6-8 GB de VRAM.
- Opciones de despliegue: llama.cpp (incluido backend Hexagon), Ollama y cualquier runtime compatible con GGUF; vLLM y TGI no estan confirmados para este archivo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| zelusmeetai/Nemotron-SEA-LION-v5-E4B-Q4_0-GGUF | 7.518.069.290 | no disponible | GGUF Q4_0 puro | MIT | Cuantizacion comunitaria, 0 descargas |
| aisingapore/Nemotron-SEA-LION-v5-E4B-GGUF (Q8_0) | 7.518.069.290 | no disponible | GGUF Q8_0 | MIT | Fuente oficial; mayor tamano y calidad |
| aisingapore/Nemotron-SEA-LION-v5-E4B | 7.518.069.290 | no disponible | safetensors (no confirmado) | MIT | Modelo base sin cuantizar |

No se dispone de datos de rendimiento para establecer comparaciones de calidad entre estas variantes.

## Limitaciones y advertencias

- La cuantizacion Q4_0 introduce perdida de precision frente al Q8_0 original; no hay evaluaciones publicadas que cuantifiquen esa degradacion.
- El autor advierte explicitamente de que no se ha encontrado archivo LICENSE en el repositorio fuente ni en el base, por lo que recomienda verificar la licencia antes de publicar o usar en produccion, pese a que los metadatos declaran MIT.
- Repositorio comunitario con 0 descargas y 0 likes: no hay validacion externa del funcionamiento del archivo.
- Idiomas soportados no documentados; no asumir cobertura multilingue sin pruebas.
- Longitud de contexto desconocida: no planificar casos de uso con ventanas largas sin verificar.
- Riesgo de alucinacion inherente a modelos de lenguaje; no hay datos de alineacion ni de mitigaciones.
- No hay informacion sobre sesgos, tool calling ni capacidades de agente.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/zelusmeetai/Nemotron-SEA-LION-v5-E4B-Q4_0-GGUF
- Modelo base: https://huggingface.co/aisingapore/Nemotron-SEA-LION-v5-E4B
- GGUF oficial del modelo base: https://huggingface.co/aisingapore/Nemotron-SEA-LION-v5-E4B-GGUF
