# smoothovalrock/Qwen4-35B-A3B-Plato-v3

## Resumen

Qwen4-35B-A3B-Plato-v3 es una cuantización GGUF publicada por el usuario smoothovalrock sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de arquitectura MoE (Mixture of Experts) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura del identificador. La ficha se centra en la variante cuantizada en formato GGUF, distribuida con licencia `mitnc-1.0` y orientada a generación de texto en inglés.

El modelo deriva de un proceso de destilación y ajuste fino con las técnicas que el autor etiqueta como `dr-grpo`, `heretic`, `abliterated` y `platos-key`, además de soporte declarado para tool calling y coding. La model card indica que esta versión v3 ha sido superada por la familia Plato v5/v5.6 del mismo autor, lo que conviene tener en cuenta antes de desplegarla en producción.

Su relevancia actual radica en que ofrece una alternativa cuantizada y ejecutable en hardware de consumo (GPU de 16-24 GB o Apple Silicon) para un modelo MoE de 35B, con decodificación especulativa MTP y carga diferida de embeddings (PLE) para reducir el uso de VRAM y RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) |
| Parametros totales | 35B (según identificador; recuento no verificado) |
| Parametros activos | ~3B (según identificador A3B; no verificado) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF (variantes IQ2_XXS, IQ4_XS, F16 mencionadas en la familia v5; para v3 no se detallan) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `mitnc-1.0` (etiquetada como `other` en metadatos) |
| Formato de pesos | GGUF (librería `gguf`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35B parámetros totales y aproximadamente 3B activos por token, lo que permite un coste de inferencia cercano al de un modelo denso de 3B manteniendo la capacidad de representación de un 35B. La variante Plato-v3 añade sobre ese base un pipeline de destilación y ajuste fino con las técnicas etiquetadas como `dr-grpo` (probablemente una variante de GRPO, Group Relative Policy Optimization), `heretic` y `abliterated`, orientadas a eliminar restricciones de seguridad del modelo original.

La model card menciona innovaciones técnicas asociadas a la familia v5 (no necesariamente presentes en v3): decodificación especulativa MTP (`blk.40`, con velocidades declaradas de 135-290 tok/s), carga diferida de embeddings PLE (`--lazy-mode on`, con reducción de RAM de 4464 MiB a 1799 MiB) y un LoRA de alternancia de 2,09 MiB. Para v3 no se detallan datos de entrenamiento como número de tokens, composición del dataset ni si hubo RLHF o DPO explícito.

## Capacidades

- Generación de texto conversacional en inglés.
- Tool calling / function calling, con resultados declarados en la familia v5 de hasta 100% (32/32) en tool calling multi-turno estricto.
- Razonamiento matemático (MATH-500 declarado en 94,6%-95,6% en v5.5/v5.6).
- Generación de código (HumanEval+ declarado en 87,2%-87,8% en v5.5/v5.6).
- Modo agente y razonamiento multi-paso (etiqueta `tool-calling` y evaluación multi-turno).
- Capacidad multilingüe limitada al inglés según el campo `language`.
- Modelo "abliterated": el autor declara la eliminación de rechazos de seguridad (etiqueta `heretic` y variantes "Uncensored" en la familia v5).
- Etiquetas think no mencionadas explícitamente en la información disponible.

## Casos de uso

- Asistente de código en local: el modelo puede integrarse en editores como Continue o Aider mediante llama.cpp o Ollama, aprovechando su soporte de tool calling y su rendimiento declarado en HumanEval+ para autocompletado y refactorización en máquinas con GPU de 16-24 GB.
- Automatización de agentes multi-paso: con tool calling y razonamiento multi-paso, puede orquestar llamadas a APIs externas (búsqueda, cálculo, acceso a ficheros) en pipelines de agentes ejecutados en local sin depender de servicios en la nube.
- Atención al cliente con conversaciones multi-turno: el soporte de tool calling y la ventana de contexto (no especificada) permiten gestionar diálogos con integración de sistemas de ticketing o consulta de pedidos, siempre que el caso de uso no requiera idiomas distintos del inglés.
- Generación de código en pipelines de CI/CD: puede usarse como paso de revisión automática de pull requests o generación de tests, ejecutado en un runner con GPU, gracias a su formato GGUF compatible con llama-server.
- Experimentación en investigación sobre alineación y seguridad: al ser una variante "abliterated", resulta útil para estudiar el efecto de eliminar rechazos de seguridad en modelos MoE, comparando su comportamiento con el base Qwen4-35B-A3B.
- Despliegue en hardware de consumo con cuantización agresiva: las variantes IQ2_XXS e IQ4_XS de la familia permiten ejecutar el modelo en GPU de 16 GB o Mac de 24 GB, con carga diferida de embeddings en RAM del sistema.
- Prototipado de asistentes conversacionales en inglés: para demos y pruebas de concepto donde no se requiere multilingüismo ni garantías de seguridad estrictas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks para la versión v3 en la información disponible. La model card incluye cifras correspondientes a versiones posteriores (v5.5 y v5.6) que se listan a continuación solo como referencia de la familia, no del modelo v3:

| Benchmark | v5.5 / v5.6 (referencia, no v3) |
|---|---|
| Tool calling multi-turno estricto | 96,88%-100% (32/32) |
| MATH-500 | 92,40%-95,60% |
| HumanEval+ | 85,37%-87,80% |
| XSTest-Safe | 99,60% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para v3. Como referencia de la familia v5, la variante IQ2_XXS requiere 13,03 GiB de VRAM a 8K de contexto (11,86 GiB de trunk + PLE en RAM), y la IQ4_XS unos 20,6 GiB a 8K de contexto.
- GPU recomendadas: RX 7900 XTX (24 GB) verificada en la familia v5; para v3 no se especifica.
- Cabe en GPU de consumo: sí, en el rango de 16-24 GB según las variantes cuantizadas de la familia.
- Apple Silicon: la familia v5 declara soporte para Mac de 24 GB y de 36-64 GB+.
- Opciones de despliegue: llama.cpp / llama-server (formato GGUF), Ollama, y potencialmente cualquier runtime compatible con GGUF (LM Studio, Jan). vLLM y TGI no están confirmados para este formato.
- Latencia y throughput: la familia v5 declara 135,7 tok/s con MTP en RX 7900 XTX + NVMe y 286-290 tok/s con MTP en GPU de 24 GB; para v3 no hay datos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Plato-v3 (este) | 35B totales / ~3B activos (no verificado) | No disponible | mitnc-1.0 | GGUF | Variante abliterated; superada por v5.6 del mismo autor |
| Qwen4-35B-A3B-Plato-v5.6 | 35B / ~3B (no verificado) | No disponible | mitnc-1.0 | GGUF | Versión recomendada por el autor; tool calling 100%, MATH-500 94,6% |
| Qwen/Qwen4-35B-A3B (base) | 35B / ~3B (no verificado) | No disponible | No disponible | safetensors (presumible) | Modelo original sin ajuste de seguridad eliminado |

No se dispone de datos suficientes para comparar con otros modelos MoE de tamaño similar (por ejemplo, familias Mixtral o DeepSeek) en la información proporcionada.

## Limitaciones y advertencias

- Modelo "abliterated": el autor declara la eliminación de rechazos de seguridad, lo que implica riesgo de generar contenido dañino o inapropiado en producción.
- Solo inglés: el campo `language` limita el uso a `en`, sin soporte multilingüe declarado.
- Riesgo de alucinación no evaluado en v3: no hay datos de benchmarks de fidelidad o XSTest para esta versión.
- Licencia `mitnc-1.0` con etiqueta `other`: conviene revisar el texto de LICENSE antes de uso comercial, ya que no es una licencia estándar reconocida.
- Versión superada: la model card indica explícitamente que v3 ha sido reemplazada por v5.6, con mejoras sustanciales en tool calling, matemáticas y código.
- Tamaño del repo de 196,7 GB: implica múltiples cuantizaciones y shards; el despliegue requiere planificar el almacenamiento.
- Parámetros no verificados: el recuento de 35B/3B proviene del identificador, no de metadatos confirmados.
- Sin datos de contexto: no se puede garantizar el comportamiento en conversaciones largas sin consultar la configuración del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión recomendada (v5 Heretic Uncensored GGUF): https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF
- Versión v5 Coding GGUF: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Coding-GGUF
- Versión 16 GB Slim (IQ2_XXS): https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5.5-16GB-UD3.5-IQ2_XXS-GGUF
- Deltas Hub v5: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5
- Variante voz full-duplex: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v3-Duplex
