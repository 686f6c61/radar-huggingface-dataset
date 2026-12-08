# Xylolabs/Hy4-MLX-8bit

## Resumen

Hy4 MLX 8-bit es una conversión al framework MLX de Apple del modelo Hy4 de Tencent, un transformer de tipo mezcla de expertos (MoE) con 769.907.408.797 parámetros totales y 49.000 millones de parámetros activos por token. La conversión la firma Xylolabs, que aplica cuantización de 8 bits sobre los pesos originales en BF16 y los empaqueta en safetensors para su uso con la librería `mlx-lm` (versión 0.32.2 o superior), incluyendo el torre de visión y el drafter DFly2 como ficheros separados para decodificación especulativa.

El modelo base, `tencent/Hy4`, está pensado para generación de texto y conversación en inglés y chino, con arquitectura MoE y capacidades multimodales (torre de visión). Su relevancia actual radica en que permite ejecutar un modelo de escala cercana al billón de parámetros en hardware Apple Silicon de gama alta (Mac Studio M5 Ultra con 512 GB de memoria unificada), algo impensable con los pesos en BF16, que ocuparían aproximadamente 1,5 TB. La cuantización a 8 bits reduce el repositorio a 828,7 GB manteniendo una divergencia KL media muy baja frente al modelo original.

La ficha se centra en la versión MLX 8-bit, que es la variante publicada con mayor fidelidad al modelo base; existe también una variante MLX 4-bit de 456,6 GB con mayor pérdida de precisión. La licencia es la Tencent Hy License, versión 1.0, que no es una licencia de código abierto estándar y debe revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); incluye torre de visión y drafter DFly2 para decodificación especulativa |
| Parametros totales | 769.907.408.797 (aproximadamente 770B) |
| Parametros activos | 49B por token |
| Longitud de contexto | 16K tokens (según la tabla de hardware de la model card para la variante 4-bit; no se especifica de forma explícita para la 8-bit) |
| Tipos de cuantizacion | 8 bits (esta versión); existe variante 4-bit publicada por el mismo autor |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Tencent Hy License, versión 1.0 (license: other, license_name: tencent-hy-license) |
| Formato de pesos | Safetensors en formato MLX (librería `mlx-lm`) |
| Tamano del repositorio | 828,7 GB |
| Modelo base | tencent/Hy4 (relación: quantized) |
| Librería de inferencia | mlx-lm 0.32.2 o superior, con `--trust-remote-code` |
| Fecha de creacion | 2026-11-20 |
| Ultima actualizacion | 2026-12-07 |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer con mezcla de expertos (MoE): de los aproximadamente 770.000 millones de parámetros totales, solo 49.000 millones se activan por token, lo que reduce el coste computacional de la inferencia manteniendo una capacidad de representación propia de un modelo de escala mucho mayor. La model card de esta conversión no detalla la composición del dataset de entrenamiento, el número de tokens vistos, ni si hubo fases de RLHF o DPO; esa información correspondería a la model card del modelo original `tencent/Hy4`, que no se incluye en la información proporcionada.

La innovación técnica destacable de esta publicación es doble. Por un lado, la cuantización a 8 bits realizada por Xylolabs, que según sus propias métricas mantiene una divergencia KL de 0,038634 en WikiText-2 y un 94,118% de coincidencia top-1 con el modelo BF16. Por otro, la inclusión de un drafter DFly2 separado que habilita decodificación especulativa mediante la API `stream_generate` de `mlx-lm`, lo que puede acelerar la generación al proponer varios tokens candidatos que el modelo grande verifica en paralelo. La torre de visión se distribuye como fichero independiente, lo que sugiere que el pipeline multimodal requiere cargar componentes adicionales más allá del modelo de lenguaje.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y chino.
- Razonamiento y respuesta a instrucciones, al ser un modelo ajustado para uso conversacional (pipeline `text-generation`).
- Procesamiento de imágenes mediante la torre de visión incluida como fichero separado (capacidad multimodal, aunque la model card no detalla el alcance exacto).
- Decodificación especulativa con el drafter DFly2, que acelera la generación en hardware Apple Silicon.
- Cuantización de 8 bits con pérdida de precisión medida y documentada frente a BF16.
- No se documenta en la información disponible soporte explícito de tool calling, function calling, agentes multi-paso, modo de razonamiento extendido (etiquetas think), audio ni otras modalidades.

## Casos de uso

- Inferencia local en estaciones de trabajo Apple Silicon: un Mac Studio M5 Ultra con 512 GB de memoria unificada puede cargar la variante 4-bit (456,6 GB) con contexto de 16K; la variante 8-bit de 828,7 GB requiere elevar el límite de memoria GPU de macOS y, según la tabla del autor, no aparece asignada a ningún hardware de la lista, por lo que su despliegue práctico exige configuraciones de memoria muy superiores o sharding.
- Asistente conversacional bilingüe inglés-chino: el modelo cubre ambos idiomas de forma nativa, adecuado para atención al cliente o soporte interno en organizaciones con operaciones en China y mercados angloparlantes.
- Análisis de documentos con imágenes: la torre de visión permite procesar capturas, diagramas o documentos escaneados junto con texto, útil en flujos de extracción de información.
- Generación de texto de alta calidad en local sin depender de la nube: para equipos con requisitos de privacidad o soberanía del dato, ejecutar el modelo en hardware propio evita enviar información sensible a APIs externas.
- Investigación y evaluación de cuantización: el repositorio incluye métricas de divergencia KL y coincidencia top-1 frente a BF16, lo que lo convierte en un banco de pruebas para estudiar el impacto de la cuantización de 8 bits en modelos MoE de gran escala.
- Prototipado de decodificación especulativa: el drafter DFly2 y la API `stream_generate` permiten experimentar con técnicas de aceleración de inferencia en MLX sin entrenar un drafter propio.
- Servicio de generación de texto vía `mlx_lm.server`: el modelo puede exponerse como endpoint HTTP local para integrarse en aplicaciones internas, aunque el throughput estará limitado por el hardware Apple.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización frente al modelo en BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Se reproducen a continuación:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 828,681 GB | 0,038634 | 94,118% | 0,119845 | 93,565% | 0,016506 | 96,088% |
| Xylolabs MLX 4-bit | 456,630 GB | 0,142528 | 88,549% | 0,193011 | 90,126% | 0,066185 | 92,363% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores miden únicamente la divergencia respecto al modelo original, no la calidad absoluta del modelo.

## Requisitos de hardware

- La variante 8-bit ocupa 828,7 GB en disco y requiere al menos esa cantidad de memoria unificada para cargarse, más overhead de contexto y activaciones. La tabla del autor no asigna esta variante a ningún equipo de la lista, lo que indica que no cabe en las configuraciones Apple Silicon convencionales.
- La variante 4-bit (456,6 GB) sí aparece asignada al Mac Studio M5 Ultra con 80-core GPU y 512 GB de memoria unificada, con contexto de 16K y elevando el límite de memoria GPU de macOS.
- Hardware Apple Silicon soportado según la tabla: Mac Studio M5 Max (36, 48, 64 y 128 GB) y Mac Studio M5 Ultra (96, 256 y 512 GB). Las configuraciones de 36 a 256 GB no tienen ningún fichero asignado en la tabla, es decir, no pueden ejecutar el modelo.
- GPU NVIDIA (A100, H100, RTX 4090) no son compatibles con esta conversión MLX; para esas plataformas habría que usar los pesos originales de `tencent/Hy4` u otra conversión.
- Despliegue mediante `mlx-lm` (comandos `mlx_lm.generate`, `mlx_lm.chat`, `mlx_lm.server`) con `--trust-remote-code`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta conversión.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Hy4-MLX-8bit | 770B / 49B | 16K (según tabla) | MLX safetensors 8-bit | Tencent Hy License 1.0 | Hugging Face, 529 descargas |
| Xylolabs/Hy4-MLX-4bit | 770B / 49B | 16K | MLX safetensors 4-bit | Tencent Hy License 1.0 | Hugging Face |
| tencent/Hy4 (BF16) | 770B / 49B | no disponible | Safetensors BF16 | Tencent Hy License 1.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE de escala cercana al billón de parámetros) en los datos proporcionados, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- La licencia Tencent Hy License 1.0 no es una licencia de código abierto estándar; es imprescindible revisar sus términos antes de cualquier uso comercial o redistribución.
- El modelo solo soporta inglés y chino de forma declarada; el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Riesgo de alucinación inherente a los modelos de lenguaje de gran escala; no se documentan mitigaciones específicas en la model card.
- La cuantización a 8 bits introduce una divergencia medible frente a BF16 (KL de 0,038634 en WikiText-2 y 0,119845 en el conjunto de chat), mayor en dominios conversacionales que en texto genérico.
- El requisito de memoria (828,7 GB para la variante 8-bit) limita su uso a configuraciones de hardware extremas; la tabla del autor no asigna esta variante a ningún equipo de la lista.
- Requiere `--trust-remote-code`, lo que implica ejecutar código Python del repositorio; conviene auditar `hy_v4.py` antes de desplegarlo en entornos sensibles.
- El soporte de tool calling, agentes y otras capacidades avanzadas no está documentado en la información disponible.
- No se han publicado benchmarks de tareas en la información disponible, por lo que no es posible evaluar la calidad absoluta del modelo frente a alternativas.
- La torre de visión y el drafter se distribuyen como ficheros separados; su carga y uso requieren pasos adicionales no cubiertos por los comandos básicos de `mlx-lm`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy4-MLX-8bit
- Modelo base: https://huggingface.co/tencent/Hy4
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Hy4-MLX-4bit
- Licencia: https://huggingface.co/Xylolabs/Hy4-MLX-8bit/blob/main/LICENSE
- Benchmarks completos: https://huggingface.co/Xylolabs/Hy4-MLX-8bit/blob/main/BENCHMARKS.md
- Repositorio de código de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Framework MLX: https://github.com/ml-explore/mlx
