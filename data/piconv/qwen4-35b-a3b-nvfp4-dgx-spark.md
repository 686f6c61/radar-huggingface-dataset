# piconv/Qwen4-35B-A3B-NVFP4-DGX-Spark

## Resumen

Qwen4-35B-A3B-NVFP4-DGX-Spark es un checkpoint experimental publicado por el usuario piconv, que empaqueta en un único repositorio una versión cuantizada en NVFP4 del modelo base Qwen/Qwen4-35B-A3B junto con un drafter de decodificación especulativa DFlash2 de 5 capas y una shortlist empaquetada de 64K. No se trata de un modelo entrenado desde cero, sino de un bundle de artefactos orientado a maximizar el rendimiento de inferencia en hardware NVIDIA DGX Spark mediante SGLang y el formato NVFP4.

El modelo subyacente es un transformer de tipo mixture-of-experts (MoE) con la etiqueta de arquitectura qwen4_moe, que declara 35B parámetros nominales aunque el recuento real de safetensors asciende a 55.686.081.171 parámetros totales. La cuantización NVFP4 (4 bits de coma flotante con escalado por bloques) reduce el peso del repositorio a 44,7 GB, lo que lo hace viable en plataformas con memoria unificada como DGX Spark.

La relevancia de esta ficha es doble: por un lado documenta una técnica de despliegue (NVFP4 + decodificación especulativa con drafter DFlash2) cada vez más común para servir modelos MoE grandes en hardware de borde; por otro, advierte de que se trata de un artefacto experimental, sin pipeline declarado, sin idiomas especificados y con un número muy reducido de descargas (325) y likes (2), lo que desaconseja su uso en producción sin una validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta qwen4_moe) |
| Parametros totales | 55.686.081.171 (recuento real de safetensors); 35B nominales en el nombre del modelo |
| Parametros activos | A3B segun nomenclatura (aproximadamente 3B activos por token); no disponible el desglose exacto |
| Longitud de contexto | 64K (shortlist empaquetada de 64K); no disponible el máximo nativo del modelo base |
| Tipos de cuantizacion | NVFP4 (4 bits float con escalado por bloques), etiquetado como 8-bit y modelopt en los tags |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 44,7 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura mixture-of-experts: la nomenclatura A3B indica que se activan aproximadamente 3.000 millones de parámetros por token sobre un total nominal de 35.000 millones. El checkpoint aquí publicado no reentrena el modelo, sino que aplica una cuantización NVFP4 con una técnica descrita en la model card como "NVFP4 KL-QAT top-4 target", es decir, una cuantización consciente de entrenamiento (QAT) guiada por divergencia KL y orientada a los 4 expertos principales. Los pesos derivan de RadixArk/Qwen4-35B-A3B-NVFP4 y RadixArk/Qwen4-35B-A3B-Dflash2.

El bundle incorpora además un drafter de decodificación especulativa DFlash2 de 5 capas, que propone tokens candidatos que el modelo principal verifica en paralelo, y una shortlist empaquetada de 64K. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset, ni si hubo fases de RLHF o DPO. La innovación técnica destacable es la combinación de cuantización NVFP4 con decodificación especulativa y un runtime SGLang optimizado para DGX Spark.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Capacidad de código y matemáticas presumible en la familia Qwen4, aunque no verificada en este checkpoint.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el campo de idiomas no está declarado.
- Modo thinking con etiquetas think: no disponible en la información proporcionada.
- Decodificación especulativa mediante drafter DFlash2 de 5 capas integrado en el bundle.
- Capacidad de visión o audio: no disponible.

## Casos de uso

- Despliegue en DGX Spark para experimentación con modelos MoE de gran tamaño: el bundle está empaquetado específicamente para esta plataforma y para SGLang, de modo que un investigador puede levantar el servicio sin tener que componer manualmente la cuantización NVFP4 y el drafter.
- Evaluación de decodificación especulativa: el drafter DFlash2 de 5 capas permite medir la ganancia de throughput frente a la generación autoregresiva estándar en un MoE con unos 3B parámetros activos por token.
- Pruebas de cuantización NVFP4: sirve como banco de pruebas para comparar la calidad de la cuantización KL-QAT top-4 frente a FP8 o BF16 en tareas de razonamiento y código.
- Prototipado de asistentes conversacionales con contexto largo: la shortlist de 64K permite mantener conversaciones multi-turno extensas, aunque la calidad real debe validarse antes de usarla en producción.
- Investigación en serving de bajo consumo: el tamaño de 44,7 GB y el formato NVFP4 son adecuados para estudiar latencia y memoria en hardware con memoria unificada.
- Reproducción de pipelines de inferencia con SGLang: útil para equipos que quieran replicar configuraciones de serving con drafter especulativo y comparar métricas de tokens por segundo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 44,7 GB en NVFP4, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos, más overhead de KV cache y del drafter.
- GPU recomendadas: NVIDIA DGX Spark (plataforma objetivo declarada); no se documentan otras GPU compatibles con NVFP4 en esta ficha.
- GPU de consumo: no disponible; NVFP4 requiere soporte de hardware específico y no se garantiza en RTX 4090 u otras consumer.
- Opciones de despliegue: SGLang (runtime mencionado en los tags); no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la presencia del drafter DFlash2 sugiere una mejora de throughput frente a decodificación estándar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| piconv/Qwen4-35B-A3B-NVFP4-DGX-Spark | 55,7B reales (35B nominales, ~3B activos) | 64K (shortlist) | NVFP4 | apache-2.0 | Hugging Face, experimental |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales (~3B activos) | no disponible | BF16/FP16 | apache-2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B nominales (~3B activos) | no disponible | NVFP4 | no disponible | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B nominales (~3B activos) | no disponible | no disponible | no disponible | Hugging Face |

Los tres modelos comparables son el modelo base y los dos artefactos de RadixArk de los que deriva este bundle. No se dispone de datos de benchmarks que permitan comparar rendimiento entre ellos.

## Limitaciones y advertencias

- Checkpoint experimental: la propia model card lo describe como "personal experimental" y se ofrece "as-is", sin afiliación ni respaldo del equipo de Qwen.
- Sin pipeline declarado y sin idiomas especificados, lo que impide garantizar comportamiento multilingüe.
- Riesgo de degradación por cuantización NVFP4: la técnica KL-QAT top-4 puede afectar a la precisión en tareas sensibles (matemáticas, código, razonamiento largo) y no se aportan evaluaciones.
- Riesgo de alucinación: no se documentan mitigaciones ni evaluaciones de fidelidad.
- La shortlist de 64K puede no equivaler al contexto nativo máximo del modelo base; conviene verificar el comportamiento más allá de esa ventana.
- Compatibilidad limitada: el bundle está orientado a SGLang y DGX Spark; no se confirma funcionamiento en otros runtimes.
- Licencia apache-2.0 en el bundle, pero conviene revisar las condiciones del modelo base y de los artefactos de RadixArk antes de uso comercial.
- Adopción muy baja (325 descargas, 2 likes) y fecha de creación reciente (diciembre de 2026), sin comunidad que haya validado su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/piconv/Qwen4-35B-A3B-NVFP4-DGX-Spark
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización NVFP4 de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Drafter DFlash2 de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
