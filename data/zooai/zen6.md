# zooai/zen6

## Resumen

Zen 6 27B (NVFP4 y FP8) es un modelo denso multimodal de vision-lenguaje de 27 000 millones de parametros distribuido por Zoo Labs Foundation y desarrollado por Hanzo AI, Inc. Se presenta como una edicion abierta derivada del maestro canonico `zenlm/zen6` (relacion de fine-tune) orientada a investigacion DeAI y DeSci y a evolucion federada en `zoo.network`.

El paquete combina un transformer de 64 capas de texto con arquitectura Zen 6 Hybrid Gated DeltaNet, un codificador de vision integrado y una ventana maxima de 262 144 posiciones. La distribucion esta optimizada para GPU NVIDIA con cuantizacion mixta ModelOpt (193 modulos NVFP4 y 208 modulos FP8) y un modelo borrador companero DFlash2 para decodificacion especulativa, con soporte declarado para Blackwell, SGLang y vLLM.

Su relevancia inmediata es practica: frente al maestro en precision completa, esta edicion reduce el peso principal a 21 921 697 280 bytes en tres shards safetensors, lo que facilita el despliegue en servidores con GPU de nueva generacion y en flujos de decodificacion especulativa, manteniendo licencia Apache-2.0 y soporte multimodal imagen-texto-a-texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zen 6 Hybrid Gated DeltaNet, transformer denso de 64 capas de texto con codificador de vision integrado |
| Parametros totales | 27B (denominacion 27B; el alcance del recuento de parametros no esta verificado) |
| Parametros activos | No disponible (modelo denso, no MoE) |
| Longitud de contexto | 262 144 posiciones maximas |
| Tipos de cuantizacion | Mixta ModelOpt: NVFP4 (193 modulos) y FP8 (208 modulos); repo etiquetado como 8-bit |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (3 shards principales, 2194 tensores; 21 921 697 280 bytes) mas borrador DFlash2 en safetensors (3 848 817 896 bytes) |
| Pipeline | image-text-to-text |
| Repo | 25.8 GB; 4 archivos de pesos con 25 770 515 176 bytes totales |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Zen 6 Hybrid Gated DeltaNet con 64 capas de texto y un codificador de vision integrado, configurada para un maximo de 262 144 posiciones segun `config.json`. El componente de atencion/estado hibrido de tipo Gated DeltaNet es la innovacion estructural principal frente a un transformer clasico; la model card no detalla la mezcla exacta de capas ni la dimension oculta.

El paquete distribuido por `zooai/zen6` es un fine-tune del maestro `zenlm/zen6` con cuantizacion mixta ModelOpt: 193 modulos en NVFP4 y 208 en FP8. Incluye un modelo borrador DFlash2 para decodificacion especulativa, orientado a GPUs Blackwell y a backends como SGLang y vLLM. Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO u otras tecnicas de alineamiento) no estan disponibles en la informacion proporcionada. Existen ediciones companeras `zenlm/zen6-mlx` para Apple Silicon y `zenlm/zen6-gguf` en formato ternario GGUF.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `image-text-to-text`, etiqueta `conversational`).
- Comprension multimodal de imagen y texto: entrada de imagenes acompanadas de instrucciones textuales.
- Ventana de contexto de hasta 262 144 posiciones, adecuada para documentos e historiales extensos.
- Soporte multilingue con enfasis declarado en ingles y chino.
- Despliegue acelerado mediante decodificacion especulativa con el borrador DFlash2 incluido.
- Integracion declarada con ecosistemas de inferencia de alto rendimiento: vLLM, SGLang y Hanzo Engine.
- Soporte de tool calling / function calling y capacidades de agente: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo procesa capturas, figuras o paginas escaneadas junto a texto en una ventana de 262 144 posiciones, lo que permite resumir informes tecnicos completos sin truncar el contexto.
- Atencion al cliente multimodal: gestiona conversaciones multi-turno donde el usuario adjunta imagenes (capturas de error, facturas, productos) y el modelo responde en ingles o chino con continuidad de contexto.
- Extraccion estructurada de informacion de imagenes: lectura de tablas, formularios y diagramas para generar JSON o texto normalizado en pipelines de ingestion de datos.
- Asistente de investigacion cientifica en entorno DeSci: la edicion de Zoo Labs esta pensada para investigacion colectiva y evolucion federada en `zoo.network`, con licencia Apache-2.0 que permite redistribucion y modificacion.
- Despliegue en produccion con vLLM o SGLang: el formato NVFP4/FP8 y el borrador DFlash2 estan orientados a reducir latencia por token en GPUs Blackwell, util en servicios de inferencia de alto volumen.
- Evaluacion comparativa y benchmarking de cuantizacion: al existir ediciones MLX y GGUF ternario del mismo maestro, la version NVFP4/FP8 sirve para medir el impacto de la cuantizacion mixta en calidad y throughput frente a esas alternativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El alcance del recuento de parametros no esta verificado; no se deben inferir el tamano real de los pesos ni la VRAM a partir de la etiqueta 27B.
- El peso principal ocupa 21 921 697 280 bytes (unos 21,9 GB) y el borrador DFlash2 3 848 817 896 bytes (unos 3,85 GB); el total de archivos de pesos es 25 770 515 176 bytes.
- La cuantizacion mixta NVFP4/FP8 esta disenada para GPUs NVIDIA; las etiquetas mencionan explicitamente Blackwell como plataforma objetivo.
- GPU recomendadas: no disponibles de forma explicita; por el volumen de pesos y el uso de NVFP4/FP8, el despliegue encaja en GPU de centro de datos con soporte de formatos de baja precision, pero la model card no lista modelos concretos como A100, H100 o RTX 4090.
- Encaje en GPU consumer: no disponible en la informacion proporcionada.
- Opciones de despliegue: vLLM (`vllm serve zooai/zen6 --trust-remote-code`), SGLang (etiqueta declarada) y Hanzo Engine (`hanzo-engine serve -m zooai/zen6 --port 36900`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zooai/zen6 (NVFP4 y FP8) | 27B (denso; recuento no verificado) | 262 144 | NVFP4/FP8 mixta ModelOpt, safetensors + borrador DFlash2 | Apache-2.0 | Hugging Face: zooai/zen6 |
| zenlm/zen6 (maestro canonico) | 27B (segun la edicion derivada) | No disponible | No disponible | Apache-2.0 (segun la edicion derivada) | Hugging Face: zenlm/zen6 |
| zenlm/zen6-mlx | No disponible | No disponible | MLX para Apple Silicon | No disponible | Hugging Face: zenlm/zen6-mlx |
| zenlm/zen6-gguf | No disponible | No disponible | GGUF ternario | No disponible | Hugging Face: zenlm/zen6-gguf |

No se dispone de datos de rendimiento de ninguno de estos modelos en la informacion proporcionada, por lo que no es posible comparar calidad ni throughput.

## Limitaciones y advertencias

- La relacion con el modelo base es de fine-tune sobre `zenlm/zen6`; el comportamiento puede diferir del maestro y no se documentan los datos de dicho ajuste.
- El alcance del recuento de parametros no esta verificado: no conviene derivar requisitos de VRAM de la etiqueta 27B.
- No hay benchmarks publicados en la informacion disponible; el riesgo de alucinacion y el rendimiento real en tareas de razonamiento o vision no estan cuantificados.
- La cobertura linguistica declarada se limita a ingles, chino y "multilingual" sin detalle; el rendimiento en castellano no esta documentado.
- La cuantizacion NVFP4/FP8 puede degradar la calidad frente a precision completa, especialmente en tareas sensibles a precision numerica; no se aportan metricas de esa degradacion.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse las atribuciones del archivo NOTICE, que incluye avisos de terceros no detallados aqui.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validacion en produccion.
- El despliegue con `--trust-remote-code` implica ejecutar codigo del repositorio; conviene fijar una revision concreta (`--revision <full-commit-sha>`) y verificar los hashes con SHA256SUMS.

## Enlaces

- Hugging Face: https://huggingface.co/zooai/zen6
- Modelo base: https://huggingface.co/zenlm/zen6
- Edicion MLX: https://huggingface.co/zenlm/zen6-mlx
- Edicion GGUF: https://huggingface.co/zenlm/zen6-gguf
- SHA256SUMS: https://huggingface.co/zenlm/zen6/raw/main/SHA256SUMS
- NOTICE: https://huggingface.co/zenlm/zen6/raw/main/NOTICE
- Licencia Apache-2.0: https://huggingface.co/zenlm/zen6/raw/main/LICENSE
- Zen LM: https://zenlm.io
- Hanzo AI, Inc.: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Red de investigacion: https://zoo.network
