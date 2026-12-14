# optimatechlabs/ternzip-8b

## Resumen

Ternzip-8b es un paquete de recompresión sin pérdida del modelo Ternary Bonsai 8B de Prism ML, publicado por Optimatech Labs. No es un modelo nuevo: es una redistribución del GGUF Q2_0 original de Ternary Bonsai 8B en un formato propietario (`.trits`) que reduce el tamaño del archivo de 2.182 GB a 1.624 GB, un ahorro del 25,59 % (558,45 MB) manteniendo la reconstrucción bit a bit de todos los pesos y escalas.

El modelo subyacente, Ternary Bonsai 8B, es una versión ternaria (1,58 bits) derivada de Qwen3-8B, por lo que hereda la arquitectura transformer de Qwen3 con aproximadamente 8.000 millones de parámetros. Ternzip no altera el comportamiento del modelo; solo cambia cómo se almacenan los pesos en disco, lo que lo hace relevante para escenarios con restricciones de almacenamiento y ancho de banda, especialmente en Apple Silicon.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de compresión sin pérdida aplicada a pesos ternarios (emparejamiento de filas y columnas más codificación rANS); por otro, advierte de que el archivo no es directamente consumible por llama.cpp ni por otras herramientas estándar, ya que requiere un cargador propio. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-8B), pesos ternarios (1,58 bits) |
| Parametros totales | Aproximadamente 8.000 millones (heredados de Qwen3-8B, no confirmado de forma explícita en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria Q2_0 (formato original de Prism ML); el paquete Ternzip conserva exactamente los pesos ternarios y las escalas FP16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.trits` (formato propio de Ternzip, requiere cargador específico); el GGUF Q2_0 original está disponible por separado |

## Arquitectura y entrenamiento

El modelo subyacente es Ternary Bonsai 8B, desarrollado por Prism ML a partir de Qwen3-8B (copyright 2024 Alibaba Cloud). Se trata de un transformer con pesos ternarios (valores en {-1, 0, +1}) almacenados a 1,58 bits por peso, acompañados de escalas en FP16. La model card no detalla el proceso de entrenamiento, el número de tokens ni si hubo RLHF o DPO; esa información corresponde a la model card de Prism ML, no a la de Ternzip.

La innovación de Ternzip es puramente de compresión. El codificador busca coincidencias de filas y columnas completas entre capas seleccionadas, incluso cuando los índices difieren o los signos están invertidos. Esas coincidencias alimentan un codificador entrópico rANS con probabilidades ajustadas a este checkpoint concreto. Además, la mayoría de los tensores almacenan los índices de sus escalas FP16 como diferencias exactas respecto a predicciones de fila y columna. La decodificación recupera cada peso y cada escala bit a bit, y el proceso de restauración verifica el SHA-256 publicado por Prism.

## Capacidades

- Generación de texto: el modelo subyacente es de tipo text-generation, según el pipeline declarado.
- Razonamiento y código: hereda las capacidades de Qwen3-8B, aunque la model card de Ternzip no las detalla ni las cuantifica.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas no están declarados.
- Modo thinking: no disponible en la información proporcionada.
- Visión y audio: no disponibles; el pipeline es exclusivamente de texto.
- Restauración del modelo: capacidad operativa destacada del paquete, con comando `./ternzip restore` y verificación de checksum.

## Casos de uso

- Distribución de modelos en entornos con almacenamiento limitado: el paquete reduce el archivo en 558,45 MB frente al GGUF original, lo que facilita su transporte en dispositivos con poco espacio libre, a costa de requerir el cargador Ternzip.
- Despliegue en Apple Silicon: el benchmark del autor sobre un M4 Pro reporta unos 19 segundos de carga y una mediana de 61,38 tokens/s de salida en diez ejecuciones greedy, con un uso de memoria física del proceso completo de 2,99 a 3,35 GB.
- Archivado a largo plazo de checkpoints ternarios: al ser una recompresión sin pérdida con checksum SHA-256 verificado, sirve para conservar una copia compacta y comprobable del modelo original.
- Investigación en compresión de pesos: el código fuente en GitHub documenta el emparejamiento de filas y columnas y el uso de rANS, lo que permite reproducir y extender la técnica a otros checkpoints.
- Pipelines de CI que validan integridad de artefactos: el comando de restauración comprueba el SHA-256 publicado por Prism, útil como paso de verificación en la cadena de suministro de modelos.
- Evaluación comparativa de formatos: permite medir el coste real de decodificación frente al GGUF TQ2_0 de 2,12 GB de Minarut en llama.cpp estándar.
- Prototipado local de generación de texto en un portátil: con alrededor de 3 GB de memoria física total, el modelo cabe en equipos de consumo, siempre que se acepte la dependencia del cargador propietario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento son operativos, medidos por el autor en un Apple M4 Pro:

| Metrica | Valor |
|---|---|
| Tamano del archivo `.trits` | 1.623.736.952 bytes (1,624 GB) |
| Tamano del GGUF Q2_0 original | 2.182.184.672 bytes (2,182 GB) |
| Ahorro | 558,45 MB (25,59 %) |
| Tiempo de carga | Aproximadamente 19 s |
| Throughput de salida (mediana, 10 ejecuciones greedy) | 61,38 tokens/s |
| Asignaciones del modelo (incluida reserva) | 1.999.704.327 bytes |
| Memoria fisica del proceso tras generacion | 2,99–3,35 GB |

## Requisitos de hardware

- VRAM o memoria unificada estimada: alrededor de 2 GB para las asignaciones del modelo y entre 2,99 y 3,35 GB de memoria física del proceso completo, según la medición del autor en Apple M4 Pro.
- GPU recomendadas: no hay datos para GPU discretas; el benchmark publicado es exclusivamente sobre Apple Silicon (M4 Pro).
- Compatibilidad con GPU de consumo: por tamaño, el modelo debería caber en GPUs con 4 GB o más de VRAM, pero no se ha verificado con el cargador Ternzip.
- Opciones de despliegue: el archivo `.trits` requiere el cargador propio de Ternzip v0.1.0 (CPython 3.14 y Rust estable). Para llama.cpp y Ollama existe el GGUF TQ2_0 de Minarut (2,12 GB), no el paquete Ternzip.
- Latencia y throughput: 61,38 tokens/s de mediana en M4 Pro tras el procesamiento del prompt; no hay datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano en disco | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ternzip-8b (este) | Aproximadamente 8B | `.trits` (cargador propio) | 1,624 GB | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Ternary Bonsai 8B Q2_0 (Prism ML) | Aproximadamente 8B | GGUF Q2_0 | 2,182 GB | No disponible | Apache 2.0 | Hugging Face (origen) |
| Ternary Bonsai 8B TQ2_0 (Minarut) | Aproximadamente 8B | GGUF TQ2_0 compatible con llama.cpp | 2,12 GB | No disponible | Apache 2.0 | Hugging Face |
| Qwen3-8B (modelo de partida) | 8B | Safetensors, GGUF | Variable según cuantizacion | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- No es un modelo nuevo: es una recompresión de terceros, no oficial, de Ternary Bonsai 8B; Prism ML no la respalda.
- El archivo `.trits` no es directamente utilizable por llama.cpp, Ollama, vLLM ni TGI; exige el cargador Ternzip v0.1.0 y dependencias concretas (CPython 3.14 y Rust estable).
- La model card no documenta sesgos, tasas de alucinación ni comportamiento multilingüe del modelo subyacente.
- No hay datos de benchmarks de calidad; no se puede afirmar que el modelo ternario mantenga el rendimiento de Qwen3-8B en tareas concretas.
- El rendimiento medido (61,38 tokens/s) corresponde únicamente a un Apple M4 Pro; no hay datos para GPU NVIDIA, AMD ni para otros chips de Apple.
- La licencia Apache 2.0 se aplica al paquete, pero el modelo base arrastra las condiciones de Qwen (Alibaba Cloud) y el aviso de Prism ML; conviene revisar `NOTICE.txt` y `QWEN-LICENSE.txt` antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en noviembre de 2026; no hay evidencia de uso en producción ni de mantenimiento a largo plazo.
- La verificación de integridad depende del SHA-256 publicado por Prism; si el archivo original cambia de ubicación, la restauración puede fallar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/optimatechlabs/ternzip-8b
- Descarga del archivo `.trits`: https://huggingface.co/optimatechlabs/ternzip-8b/resolve/main/ternzip-8b.trits
- Checksum SHA-256: https://huggingface.co/optimatechlabs/ternzip-8b/blob/main/SHA256SUMS
- GGUF original de Prism ML: https://huggingface.co/prism-ml/Ternary-Bonsai-8B-gguf/blob/c2aefbeb4b24469cd11579c3384b990404c17a30/Ternary-Bonsai-8B-Q2_0.gguf
- Código fuente y cargador Ternzip v0.1.0: https://github.com/Optimatech-Labs-LLC/ternzip/tree/v0.1.0
- Mediciones de benchmark: https://github.com/Optimatech-Labs-LLC/ternzip/blob/v0.1.0/benchmark.json
- GGUF TQ2_0 compatible con llama.cpp (Minarut): https://huggingface.co/Minarut/Ternary-Bonsai-8B-GGUF-llamacpp-compatible
- TernaInfer: https://github.com/Gu-J/TernaInfer
- Intel BITCOS (arXiv:2609.16338): https://arxiv.org/abs/2609.16338
- Pull request de llama.cpp TQ1_0: https://github.com/ggml-org/llama.cpp/pull/8151
- Storer y Helfgott, 1997: https://doi.org/10.1093/comjnl/40.2_and_3.137
- Licencia Apache 2.0 del paquete: https://huggingface.co/optimatechlabs/ternzip-8b/blob/main/LICENSE
- Aviso de Prism ML: https://huggingface.co/optimatechlabs/ternzip-8b/blob/main/NOTICE.txt
- Licencia de Qwen: https://huggingface.co/optimatechlabs/ternzip-8b/blob/main/QWEN-LICENSE.txt
