# zooai/zen7-35b-a3b-mlx-6bit

## Resumen

Zen 7 Base 35B-A3B en formato MLX de 6 bits es un paquete de inferencia para Apple Silicon de un modelo de lenguaje híbrido de tipo mezcla de expertos (MoE), distribuido por Zoo Labs Foundation como edición de investigación derivada del repositorio canónico `zenlm/zen7-35b-a3b-mlx-6bit`. El modelo resuelve tareas de generación de texto conversacional y codificación agéntica (etiquetas `agentic-coding` y `mcp` en el repositorio), y está pensado para ejecutarse localmente en equipos con chip de Apple mediante la librería MLX.

La configuración declara 40 capas, 256 expertos enrutados con 8 activos por token, una capa de atención con `ple_layer_ids = [2]` y una ventana de contexto máxima de 1.048.576 posiciones. El nombre del repositorio indica 35B de parámetros totales y A3B de parámetros activos (unspecified en la configuración), aunque el autor advierte de que el recuento de parámetros no está verificado. El paquete ocupa 45,2 GB en 10 archivos y se distribuye bajo licencia Apache-2.0.

Su relevancia actual radica en que ofrece una exportación cuantizada a 6 bits (con módulos puntuales a 8 bits) lista para ejecutarse en hardware Apple, con pesos en `safetensors` y sumas SHA-256 publicadas para verificación de integridad. No obstante, el autor declara explícitamente que no acompaña ningún informe de benchmarks a estos pesos y que no está establecido que esta exportación MLX provenga de la revisión BF16 publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (configuración `qwen4_moe`, 40 capas, 256 expertos enrutados, 8 activos por token) |
| Parametros totales | 35B según el nombre del repositorio (recuento no verificado por el autor) |
| Parametros activos | A3B según el nombre del repositorio (no verificado) |
| Longitud de contexto | 1.048.576 posiciones (límite de configuración; el autor no garantiza calidad de recuperación en toda la longitud) |
| Tipos de cuantizacion | MLX: 6 bits en 586 módulos y 8 bits en 76 módulos, grupo de 64 |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (9 shards, 45.200.616.060 bytes) más `extras/zen7_loop_weights.safetensors` (24.549.787 bytes) |

Otros datos de configuración: `ple_layer_ids = [2]`; índice de tensores con 2.271 nombres de tensor; tamaño total del repositorio 45.225.165.847 bytes en 10 archivos; librería `mlx`; release `v20261215-nullspace-v2f-r3`.

## Arquitectura y entrenamiento

La configuración del paquete describe un transformer híbrido con mezcla de expertos: 40 capas, 256 expertos enrutados de los que se activan 8 por token (densidad de activación del 3,125 %, coherente con la nomenclatura A3B), una capa configurada con `ple_layer_ids = [2]` y un límite de posiciones de 1.048.576. Se incluyen además pesos de recurrencia en un archivo aparte (`extras/zen7_loop_weights.safetensors`, 24,5 MB), lo que indica que el modelo combina mecanismos recurrentes o de bucle con las capas de atención. El índice de tensores enumera 2.271 tensores repartidos en 9 shards.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. El autor tampoco documenta innovaciones de decodificación especulativa, attention lineal u otras técnicas concretas más allá de lo indicado en la configuración. Del mismo modo, no consta la relación de trazabilidad exacta entre esta exportación MLX y la revisión BF16 `v20261219-v2g-enso-v2-hardortho-a085`, y el propio autor señala que la certificación de formatos emparejados permanece sin verificar.

## Capacidades

- Generación de texto y conversación multi-turno (etiquetas `text-generation` y `conversational`).
- Codificación agéntica: el repositorio incluye las etiquetas `agentic-coding` y `mcp`, lo que sugiere soporte para flujos de trabajo con el Model Context Protocol.
- Soporte multilingüe limitado a inglés, chino y etiqueta genérica `multilingual`; no se documenta cobertura de otros idiomas.
- Capacidad de contexto largo nominal de hasta 1.048.576 posiciones según la configuración.
- Pesos de recurrencia adicionales (loop weights) que indican mecanismos iterativos o recurrentes integrados en la arquitectura.
- No se documentan capacidades de visión, audio, ni un modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Asistencia de programación local en macOS: el paquete está exportado en MLX para Apple Silicon, lo que permite ejecutar el modelo en un Mac sin dependencia de servicios en la nube. Su condición de MoE activa 8 de 256 expertos por token, lo que reduce el coste computacional por token frente a un modelo denso de tamaño equivalente.
- Flujos de gestión de repositorios mediante MCP: la etiqueta `mcp` en el repositorio sugiere integración con el Model Context Protocol; podría conectarse a servidores MCP locales para consultar archivos, ejecutar comandos o gestionar issues en tareas de desarrollo.
- Persistencia de contexto largo en análisis de documentos extensos: con una ventana configurada de 1.048.576 posiciones, el modelo puede recibir volcados de código o documentación monolítica sin troceado previo, aunque el autor advierte que el límite de configuración no garantiza calidad de recuperación.
- Prototipado de agentes multi-paso en entornos de investigación: el perfil de Foundation Edition de Zoo Labs Foundation apunta a distribución para investigación colectiva, útil para experimentar con agentes autónomos sobre redes federadas en `zoo.network`.
- Generación conversacional en inglés y chino: para aplicaciones con usuarios de ambos idiomas, el modelo declara soporte nativo sin necesidad de traductores intermedios.
- Evaluación comparativa de cuantizaciones en Apple Silicon: los pesos publicados en MLX de 6 bits (con 76 módulos a 8 bits) permiten medir la degradación frente al paquete BF16 de referencia.
- Verificación de integridad en pipelines de ML: el repositorio incluye `SHA256SUMS`, lo que permite incorporar una comprobación de integridad en el proceso de descarga de modelos dentro de un CI interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que ningún informe de benchmarks acompaña a estos pesos.

## Requisitos de hardware

- VRAM/RAM unificada: el repositorio ocupa 45,2 GB en disco (9 shards de safetensors más un archivo de pesos recurrentes). Para la ejecución en MLX sobre Apple Silicon es razonable prever un consumo de memoria unificado del orden del tamaño del paquete más los overheads de activación, aunque el autor no publica cifras de consumo en ejecución.
- GPU recomendadas: dado que la librería indicada es MLX, el destino principal son equipos Apple con Apple Silicon. No se documentan GPU CUDA de referencia.
- Cabe en GPU de consumo: en el contexto de Apple Silicon, encajaría en equipos con 64 GB o más de memoria unificada; no se documenta compatibilidad con GPUs de consumo de otros fabricantes para este export.
- Opciones de despliegue: MLX (librería declarada). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI para este paquete.
- Latencia y throughput: no documentados por el autor.

## Comparativa con modelos similares

| Modelo | Parámetros (total / activos) | Contexto | Cuantización publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 7 Base 35B-A3B MLX 6-bit (zooai) | 35B / A3B (no verificado) | 1.048.576 posiciones | MLX 6/8 bits | Apache-2.0 | Hugging Face |
| zenlm/zen7-35b-a3b-mlx-6bit (canónico) | No disponible en la información | No disponible | MLX 6 bits | Apache-2.0 según NOTICE referenciada | Hugging Face |
| zenlm/zen7-35b-a3b (BF16) | No disponible | No disponible | BF16 | No disponible | Hugging Face |

No se dispone de datos de benchmarks ni de arquitectura de los repositorios canónicos para comparar rendimiento. Se recomienda revisar las fichas de los repositorios enlazados en el paquete original.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el recuento de parámetros no está verificado; no deben inferirse totales ni requisitos de memoria a partir de él.
- No se acompaña informe de benchmarks; no hay evidencia publicada de calidad en tareas estándar (MMLU, HumanEval, GSM8K, etc.).
- La certificación de formatos emparejados frente al paquete BF16 permanece sin verificar: no está establecido que esta exportación MLX provenga de la revisión BF16 publicada.
- La ventana configurada de 1.048.576 posiciones no implica calidad de recuperación sobre esa longitud, según el propio autor.
- Cobertura idiomática limitada a inglés y chino más una etiqueta genérica `multilingual`; no hay evidencia de calidad en castellano.
- Riesgo de alucinación: es un modelo base/instrucción sin documentación de alineación (no se informa de RLHF o DPO), por lo que el comportamiento en producción no está garantizado.
- Uso de contexto largo en producción: sin benchmarks, conviene validar empíricamente el comportamiento a partir de longitudes moderadas.
- Licencia Apache-2.0: permite uso comercial con atribución y cumplimiento de las condiciones; debe revisarse el archivo `NOTICE` del repositorio canónico para las atribuciones que acompañan a los datos o derivados.
- El paquete está orientado a MLX; su uso fuera de Apple Silicon no está soportado por la librería declarada.

## Enlaces

- Hugging Face: https://huggingface.co/zooai/zen7-35b-a3b-mlx-6bit
- Repositorio canónico: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-6bit
- Paquete BF16 de referencia: https://huggingface.co/zenlm/zen7-35b-a3b
- Sumas de verificación: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-6bit/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-6bit/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-6bit/raw/main/NOTICE
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Red de investigación: https://zoo.network
