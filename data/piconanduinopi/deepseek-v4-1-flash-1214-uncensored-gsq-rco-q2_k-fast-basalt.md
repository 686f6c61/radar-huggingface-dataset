# piconanduinopi/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-Q2_K-Fast-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-Q2_K-Fast-Basalt es un empaquetado en formato Basalt (single-file pack, version 2) de una cuantizacion Q2_K-Fast de la variante sin censura del modelo DeepSeek-V4.1-Flash-1214. El paquete lo ha convertido el usuario piconanduinopi a partir del GGUF cuantizado por AtomicChat, y esta dirigido al port Lapilli V100 (v0.18+) del motor Basalt, pensado para GPU NVIDIA Tesla V100-SXM2-32GB (sm_70). No es un modelo nuevo: es una redistribucion con formato alternativo que conserva vision, tabla Engram y drafter especulativo DSpark Q8_0.

El modelo subyacente es un transformer de DeepSeek con arquitectura `deepseek41` de 40 capas, 384 expertos enrutados por capa (6 activos por token y un experto compartido), anchura de embedding 5120 y atencion con 64 cabezas, 1 cabeza KV y Q-LoRA de rango 1280. La variante Uncensored anade una edicion de direccion de rechazo (refusal-direction) aplicada como adaptador rank-one fusionado en los pesos GSQ-RCO a escala 2.0.

La relevancia de este repositorio es de nicho: permite ejecutar un modelo de contexto largo (1.048.576 tokens maximos en el pack, probado a 262.144) en hardware V100 mediante el motor Basalt y decodificacion especulativa con el drafter DSpark integrado. El repositorio ocupa 315,4 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `deepseek41` (DeepSeek-V4.1-Flash); 40 capas; MoE con 384 expertos enrutados por capa y 6 activos por token (+ experto compartido); atencion con 64 cabezas, 1 cabeza KV, head dim 512 y Q-LoRA de rango 1280 |
| Parametros totales | no disponible |
| Parametros activos | 6 expertos enrutados por token de 384 por capa (numero absoluto de parametros activos no disponible) |
| Longitud de contexto | 1.048.576 tokens maximos en el pack; testeado a 262.144 |
| Tipos de cuantizacion | GSQ-RCO Q2_K-Fast (mezcla de Q2_K y K-quants superiores); tabla Engram en IQ4_NL; drafter DSpark en Q8_0; proyector de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT (modelo base) |
| Formato de pesos | Basalt single-file pack, version 2, 14 secciones (dividido en 146 partes de 2 GiB); origen GGUF; drafter embebido como `dspark/gguf`; vision como `vision/mmproj`; Engram como `engram` |

## Arquitectura y entrenamiento

El modelo de base es un transformer MoE de la familia DeepSeek-V4.1-Flash con 40 capas, 384 expertos enrutados por capa (6 activos por token mas un experto compartido) y anchura de embedding de 5120. La atencion usa 64 cabezas con una unica cabeza KV (GQA muy agresivo), dimension de cabeza 512 y una proyeccion Q-LoRA de rango 1280, enfoque habitual en DeepSeek para reducir el coste de proyecciones de query en contextos muy largos. El pack incluye ademas dos modulos auxiliares: un proyector de vision en BF16 (32 bloques, ~0,97 GB) y una tabla Engram de 2 capas x 24 columnas hash cuantizada en IQ4_NL.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF, DPO u otras tecnicas de alineacion en el modelo original. La unica modificacion documentada es la edicion Uncensored: un adaptador rank-one de direccion de rechazo fusionado en los pesos GSQ-RCO a escala 2.0, sin cargar el adaptador por separado. El pack incorpora un drafter DSpark Q8_0 para decodificacion especulativa, lo que permite acelerar la generacion en el motor Basalt explotando tokens propuestos por un modelo borrador pequeno.

## Capacidades

- Generacion de texto y razonamiento de proposito general con contexto de hasta 1.048.576 tokens (probado a 262.144).
- Capacidad multimodal image-text-to-text: proyector de vision BF16 integrado de 32 bloques (~0,97 GB).
- Decodificacion especulativa nativa mediante el drafter DSpark Q8_0 embebido.
- Tabla Engram (2 capas x 24 columnas hash, IQ4_NL) para memorias o asociaciones externas segun el diseno del motor Basalt.
- Edicion Uncensored: menor tendencia a rechazos por direccion de rechazo fusionada en los pesos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos en V100: con 1.048.576 tokens maximos y 262.144 probados, el modelo puede procesar libros completos, expedientes o repositorios de codigo en una sola pasada usando el motor Basalt con KV en fp8 y `ple-io ram`.
- Procesamiento multimodal de imagenes y texto: el pipeline image-text-to-text y el proyector BF16 permiten describir imagenes, extraer informacion de capturas o contestar preguntas sobre diagramas tecnicos.
- Generacion asistida con decodificacion especulativa: el drafter DSpark Q8_0 integrado reduce la latencia de generacion autoregresiva, util en entornos interactivos donde se sirve desde una sola V100.
- Investigacion sobre alineacion y censura: la variante Uncensored con edicion de direccion de rechazo sirve para estudiar como afecta la ablacion de la direccion de rechazo al comportamiento del modelo en tareas de seguridad.
- Evaluacion de cuantizacion Q2_K-Fast en modelos MoE grandes: permite comparar la calidad de una cuantizacion agresiva Q2_K con quants superiores en un modelo de contexto largo, midiendo degradacion en tareas de razonamiento y vision.
- Despliegue on-premise en hardware legacy: al requerir solo una V100-SXM2-32GB y ~342 GiB de RAM de sistema, encaja en infraestructuras con GPUs Volta que no pueden ejecutar modelos de este tamano en BF16.
- Experimentacion con tablas Engram: investigadores que trabajen con el diseno Engram de Basalt pueden usar este pack como referencia con la tabla IQ4_NL ya embebida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU: una NVIDIA Tesla V100-SXM2-32GB (sm_70) con Linux y CUDA 12.x; el motor Basalt/Lapilli V100 v0.18+ debe compilarse para sm_70.
- RAM de sistema: al menos ~342 GiB usables (se recomienda 384 GiB instalados), porque el pack mantiene los expertos y la tabla Engram en RAM de host.
- Disco: ~630 GiB libres durante el reensamblado (313 GB de partes mas 313 GB del pack ensamblado); tras verificar se pueden borrar las partes.
- Tamano del pack: 313.281.330.628 bytes (291,766 GiB), distribuido en 146 partes de 2 GiB (la ultima de 1.896.201.668 bytes).
- No cabe en GPU consumer: el modelo completo requiere 32 GB de VRAM de V100 mas el desalojo de expertos a RAM de host; no hay datos de ejecucion en RTX 4090 u otras consumer.
- Opciones de despliegue: motor Basalt con el port Lapilli V100 (`basalt serve --config basalt_config.json --port 7713`); el config incluido usa ruta relativa, contexto 262144, `kv fp8`, `ple-io ram` y vision dinamica. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI en esta informacion.
- Latencia y throughput: no disponibles. Se indica soporte de decodificacion especulativa con DSpark Q8_0, pero sin cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este pack (piconanduinopi, Q2_K-Fast Basalt) | 384 expertos/capa, 6 activos; totales no disponibles | 1.048.576 max; 262.144 probado | Basalt v2, 146 partes, 291,766 GiB | MIT | Requiere V100 sm_70 y ~342 GiB RAM; vision y DSpark Q8_0 embebidos |
| AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF (Q2_K-Fast) | Mismo modelo base | no disponible | GGUF (7 shards) | MIT | Fuente directa de este pack; mismo quant y misma edicion Uncensored |
| AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | Mismo modelo base | no disponible | GGUF | MIT | Version de referencia sin edicion Uncensored |
| WaveCut/DeepSeek-V4.1-Flash-1214-GGUF | Mismo modelo base | no disponible | GGUF | MIT | Fuente del drafter DSpark Q8_0 empleado en este pack |

## Limitaciones y advertencias

- La cuantizacion Q2_K-Fast es agresiva: mezcla Q2_K con K-quants superiores y puede degradar tareas de razonamiento y vision frente al modelo en BF16; el autor no publica benchmarks de calidad.
- El modelo ha sufrido una edicion Uncensored mediante adaptador rank-one de direccion de rechazo fusionado a escala 2.0: puede producir contenido sensible que el modelo base rechazaria; no es apto para despliegues en produccion sin filtros externos.
- La edicion de direccion de rechazo tambien puede afectar negativamente a tareas benignas, con respuestas menos prudentes o menos precisas en dominios regulados.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones publicadas en esta informacion.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.
- Requiere hardware muy especifico (V100-SXM2-32GB sm_70) y ~342 GiB de RAM de sistema; no es portable a GPUs consumer ni a otros motores sin conversion adicional.
- El repositorio se distribuye en 146 partes de 2 GiB; el reensamblado exige ~630 GiB de disco libres y verificar SHA-256 antes de servir.
- La licencia MIT del modelo base se mantiene; no obstante, conviene revisar las condiciones de uso de las fuentes intermedias (AtomicChat, WaveCut) y la legislacion aplicable al contenido sin censura.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de validacion comunitaria del pack.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/piconanduinopi/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-Q2_K-Fast-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- GGUF fuente (Uncensored, GSQ-RCO): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
- GGUF de referencia sin Uncensored: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- GGUF fuente del drafter DSpark: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GGUF
- Motor Lapilli V100 (port de Basalt): https://github.com/chris83-dev/lapilli-v100
