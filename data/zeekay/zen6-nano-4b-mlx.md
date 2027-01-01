# zeekay/zen6-nano-4b-mlx

## Resumen

Zen 6 Nano 4B MLX 4-bit es una versión cuantizada para Apple Silicon de un modelo de lenguaje multimodal de 4.000 millones de parámetros en arquitectura densa, publicado por el desarrollador Zach Kelling (zeekay) a partir del checkpoint canónico `zenlm/zen6-nano-4b-mlx` de Hanzo AI y Zoo Labs Foundation. El modelo combina texto y visión, emplea una arquitectura híbrida de tipo Gated DeltaNet sobre Transformer con 32 capas y una dimensión oculta de 2.560, y declara una ventana de contexto de hasta 262.144 tokens.

La relevancia de esta variante reside en su empaquetado: el checkpoint original en BF16 de 16 bits se ha recuantizado a MLX affine 4-bit con `group_size=64`, reduciendo la huella de pesos a 4,19 GB repartidos en dos shards de safetensors. Esto permite ejecutar inferencia local en equipos con memoria unificada de Apple Silicon mediante `mlx-lm` o `hanzo-engine`, sin GPU dedicada.

Se trata de un fork de investigación personal del autor, con fecha de publicación y actualización del 1 de enero de 2027, cero descargas y cero likes en el momento de la consulta. Es una opción a considerar cuando se necesita un modelo multimodal de tamaño pequeño que quepa en un portátil Apple y cubra inglés y chino, siempre con las cautelas derivadas de la ausencia de benchmarks publicados y de documentación detallada sobre el entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zen 6 Nano 4B Multimodal Hybrid Gated DeltaNet Transformer (denso, texto + visión) |
| Parámetros totales | 4B (según la model card; el recuento de parámetros no está verificado) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | hasta 262.144 tokens |
| Tipos de cuantización | MLX affine 4-bit, `group_size=64` (también existe una variante ternary GGUF en el modelo homónimo sin sufijo MLX) |
| Idiomas soportados | inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 2 shards, 4,19 GB |
| Capas / tamaño oculto | 32 capas / 2.560 de dimensión oculta |
| Librería | mlx |
| Tamaño del repositorio | 4,2 GB |

## Arquitectura y entrenamiento

El modelo se describe como un Transformer multimodal híbrido con Gated DeltaNet, una familia de capas de atención con estado recurrente que intercala mecanismos de estado espacial con atención clásica. Consta de 32 capas y una dimensión oculta de 2.560, está marcado como denso (sin expertos) y procesa tanto texto como imagen, según la especificación de la model card. La integración con la librería MLX indica que los pesos están adaptados a la pila de computación de Apple para memoria unificada en Apple Silicon.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF, DPO o similares. Tampoco se documenta el procedimiento exacto de cuantización más allá de la mención a MLX affine 4-bit con `group_size=64` y a la procedencia de un checkpoint BF16 de 16 bits. El autor indica que este repositorio es un fork de investigación personal, un finetune respecto a `zenlm/zen6-nano-4b-mlx` según los metadatos, y remite a `zenlm/zen6-nano-4b` para consultar pesos ternary GGUF.

## Capacidades

- Generación de texto conversacional en inglés, chino y otros idiomas etiquetados como multilingües.
- Procesamiento de entrada multimodal con texto e imagen (el modelo se presenta como multimodal texto + visión).
- Ventana de contexto muy amplia (hasta 262.144 tokens), adecuada para documentos largos y conversaciones multi-turno extensas.
- Ejecución local en Apple Silicon mediante memoria unificada, con integración directa en `mlx-lm`.
- Compatibilidad con `hanzo-engine serve`, el motor de inferencia del ecosistema Hanzo.
- Soporte de tool calling, function calling, modos de razonamiento o agentes: no disponible en la información proporcionada.
- Modo de pensamiento explícito (thinking mode) y capacidades de audio: no disponible.

## Casos de uso

- Asistente local en portátil Apple: el modelo cabe en 4,19 GB de pesos, por lo que se puede cargar en un Mac con 16 GB o más de memoria unificada y servir respuestas conversacionales sin conexión a red ni GPU dedicada.
- Procesamiento de documentos extensos: la ventana de 262.144 tokens permite resumir, extraer información o responder preguntas sobre contratos, informes o código fuente de gran tamaño en una sola llamada, reduciendo la necesidad de trocear y recuperar.
- Atención al cliente en chino e inglés: el soporte declarado de en y zh, junto con la etiqueta multilingüe, encaja en bases de usuarios bilingües donde se necesitan respuestas coherentes entre idiomas.
- Análisis de capturas y documentos escaneados: las capacidades de visión permiten describir imágenes, extraer texto de pantallazos o interpretar gráficos dentro de un flujo conversacional, siempre que la calidad de la parte visual se valide con pruebas propias al no haber benchmarks.
- Prototipado de asistentes con contexto largo: desarrolladores que investiguen arquitecturas híbridas de estado recurrente pueden usar el modelo para experimentar con prompts de cientos de miles de tokens en un entorno MLX reproducible.
- Despliegue en entornos con restricciones de licencia permisivas: al ser Apache 2.0, encaja en proyectos comerciales o derivados sin necesidad de negociar licencias adicionales, con la obligación de mantener avisos de atribución.
- Servidor de inferencia en el ecosistema Hanzo: mediante `hanzo-engine serve` se puede exponer como servicio local en pipelines internos de la organización que ya usen esa pila.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Huella de pesos en disco: 4,19 GB en dos shards safetensors con cuantización MLX affine 4-bit.
- VRAM o memoria unificada para inferencia: no disponible como dato publicado; la model card no aporta cifras. En Apple Silicon, la memoria unificada debe alojar los 4,19 GB de pesos más la caché KV y buffers de activación.
- GPU recomendadas: no disponible; el formato MLX está orientado a Apple Silicon (series M).
- Compatibilidad con GPU de consumidor NVIDIA o AMD: no disponible; el repositorio se empaqueta para `mlx-lm`, no para CUDA.
- Opciones de despliegue documentadas: `mlx-lm` y `hanzo-engine serve`. Para vLLM, llama.cpp, Ollama o TGI no se documentan recetas en este repositorio; la model card remite a una variante GGUF separada.
- Latencia y throughput estimados: no disponible.
- Verificación de integridad: el repositorio incluye un archivo `SHA256SUMS` para validar la descarga.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zeekay/zen6-nano-4b-mlx (este) | 4B denso | hasta 262.144 tokens | texto + visión | Apache 2.0 | Hugging Face, descargas 0 en la fecha de consulta |
| zenlm/zen6-nano-4b-mlx (base canónico) | 4B denso (misma familia) | hasta 262.144 tokens | texto + visión | Apache 2.0 | Hugging Face |
| zenlm/zen6-nano-4b (ternary GGUF) | 4B denso (misma familia) | no disponible | texto + visión | no indicada en la información disponible | Hugging Face |

No se han incluido otros modelos comparables de terceros porque la información proporcionada no detalla sus parámetros, ventanas de contexto ni licencias para establecer una comparación verificable.

## Limitaciones y advertencias

- Sesgos conocidos: la model card no documenta sesgos; al ser un modelo entrenado en inglés y chino, es probable que su comportamiento en castellano no esté optimizado, aunque no hay datos que lo confirmen.
- Riesgo de alucinación: al ser un modelo de 4B parámetros, la capacidad de razonamiento y de adherencia a hechos está limitada; conviene validar salidas en aplicaciones sensibles.
- Idiomas: los idiomas oficialmente declarados son en, zh y multilingüe; el castellano no figura de forma explícita en la lista.
- Ventana de contexto: aunque se declara hasta 262.144 tokens, no hay benchmarks que verifiquen el rendimiento real en longitudes extremas.
- Licencia: Apache 2.0 permite uso comercial y obras derivadas, pero exige conservar avisos de copyright, la licencia y el archivo NOTICE con las atribuciones de terceros.
- Fork de investigación personal: el repositorio pertenece a un autor individual, no a la organización canónica, con cero descargas registradas; conviene verificar la procedencia de los pesos frente al checkpoint base.
- Recuento de parámetros no verificado: el tamaño de 4B procede de los metadatos y de la model card, no de un cálculo comprobado sobre los shards.
- Cuantización 4-bit: la reducción a 4 bits con `group_size=64` introduce pérdida de precisión frente al BF16; evaluar la degradación en la tarea concreta de forma empírica.
- Formato MLX: no es directamente portable a GPUs NVIDIA o AMD sin reconvertir los pesos a otro formato.
- Ausencia de benchmarks y de información sobre entrenamiento: no hay datos públicos de MMLU, HumanEval, GSM8K ni similares para compararlo con modelos de su segmento.

## Enlaces

- Hugging Face: https://huggingface.co/zeekay/zen6-nano-4b-mlx
- Modelo base canónico: https://huggingface.co/zenlm/zen6-nano-4b-mlx
- Variante ternary GGUF: https://huggingface.co/zenlm/zen6-nano-4b
- Licencia: https://huggingface.co/zenlm/zen6-nano-4b-mlx/raw/main/LICENSE
- Avisos y atribuciones: https://huggingface.co/zenlm/zen6-nano-4b-mlx/raw/main/NOTICE
- Sitio web del autor: https://zeekay.io
- Blog del autor: https://blog.zeekay.io
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
