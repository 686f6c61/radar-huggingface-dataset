# nkkbr/Mini-K3-1H-mamba2-n128-g4-v1_C

## Resumen

Mini-K3-1H-mamba2-n128-g4-v1_C es un checkpoint de investigación publicado por el usuario nkkbr en Hugging Face, concebido como una ablación arquitectónica dentro del backbone Mini-K3-1H. Se trata de un modelo de lenguaje solo texto de aproximadamente 1.009 millones de parámetros totales (unos 346 millones activos según la definición del proyecto), en el que nueve de los mezcladores de secuencia KDA del diseño base han sido sustituidos por mezcladores Mamba-2/SSD. Los cuatro niveles NoPE Gated MLA, el enrutador Stable LatentMoE, los residuos de atención por bloques de 4, el tokenizador y la cabeza de lenguaje no atada conservan el diseño original del baseline.

El modelo no es un asistente instruido ni un producto listo para producción: es un proxy de preentrenamiento a pequeña escala entrenado desde cero sobre exactamente 16.000 millones de tokens objetivo válidos, con una longitud de secuencia de 8.192 y 24.415 pasos de optimizador. Su interés es fundamentalmente metodológico, ya que permite estudiar el comportamiento de una arquitectura híbrida Mamba-2/atención frente a la variante KDA pura bajo un mismo esquema de datos, semilla e inicialización, algo poco habitual en modelos públicos de este tamaño.

La relevancia actual del checkpoint radica en que ofrece pesos completos en BF16 (16,5 GB de repositorio) junto con el código de modelado y configuración necesarios para cargarlo de forma independiente, lo que facilita reproducir experimentos de ablación de mezcladores de secuencia y comparar curvas de pérdida de validación entre variantes. No se han publicado resultados de benchmarks estándar ni datos de licencia o idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 9 capas Mamba-2/SSD + 4 capas NoPE Gated MLA, con Stable LatentMoE y residuos de atención por bloques de 4 |
| Parametros totales | 1.009.273.696 |
| Parametros activos | 346.049.376 (definición del proyecto, MoE con top-4 de 64 expertos enrutados y 2 compartidos) |
| Longitud de contexto | 8.192 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors) con código PyTorch auxiliar (configuration_mini_k3.py, modeling_mini_k3.py, mamba2_mixer.py) |

## Arquitectura y entrenamiento

El modelo sigue un esquema híbrido de 13 capas de decodificador con anchura oculta de 1.024. Las capas en los índices [1, 2, 3, 5, 6, 7, 9, 10, 11] usan Mamba-2 con expansión 2, 32 cabezas de 64 canales, dimensión de estado 128, 4 grupos B/C y convolución causal depthwise de kernel 4. Las capas [4, 8, 12, 13] son Gated MLA en modo posicional NoPE con puerta de salida retenida. La mezcla de expertos enruta con top-k 4 sobre 64 expertos enrutados más 2 compartidos. El vocabulario es de 163.840 tokens, con BOS 163.584, EOS 163.586 y PAD 163.839, y la cabeza de lenguaje no está atada a los embeddings.

El entrenamiento consumió 16.000 millones de tokens objetivo válidos en 24.415 pasos, con batch local 5 y global 80, dtype principal BF16 y parámetros de control de Mamba y del enrutador en FP32. El optimizador combina Muon para parámetros matriciales con AdamW como respaldo, eximiendo de weight decay a A_log, D y dt_bias. Los documentos empaquetados están causalmente aislados: MLA usa atención causal específica por documento y Mamba-2 recibe los mismos identificadores de documento tanto en la convolución causal como en el barrido SSD, reiniciando historial y estado recurrente en cada frontera; se verificó que la pérdida sobre un documento posterior produce gradiente exactamente nulo sobre entradas anteriores. Existen checkpoints intermedios en 0,5B, 1B, 2B, 4B, 8B y 12B tokens, y el estado del optimizador no se publica.

## Capacidades

- Generación de texto autoregresiva solo texto, sin modalidad de visión ni audio.
- Razonamiento y modelado de lenguaje base; no hay ajuste por instrucciones ni RLHF/DPO, por lo que no sigue instrucciones de forma fiable.
- Capacidad de mezcla de expertos con enrutamiento top-4 sobre 64 expertos enrutados y 2 compartidos.
- Procesamiento de secuencias de hasta 8.192 tokens con atención causal aislada por documento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas; el tokenizador tiene 163.840 entradas, pero no se especifica la composición idiomática.
- Capacidad especial de modo thinking: no disponible.

## Casos de uso

- Investigación en ablación de mezcladores de secuencia: comparar la variante Mamba-2 con la referencia KDA y las otras variantes Mamba bajo la misma semilla, orden de datos e inicialización, usando los checkpoints intermedios de 0,5B a 16B tokens para trazar curvas de pérdida.
- Estudio de eficiencia de arquitecturas híbridas: analizar el coste y el comportamiento de 9 capas Mamba-2 frente a 4 capas de atención MLA en un modelo de 1.000 millones de parámetros, midiendo throughput y uso de memoria en secuencias de 8.192 tokens.
- Validación de aislamiento causal en documentos empaquetados: reutilizar el código y los registros de puertas de `training/` para probar que la pérdida de un documento posterior no filtra gradiente hacia documentos anteriores en arquitecturas con estado recurrente.
- Experimentos de enrutamiento MoE: inspeccionar el comportamiento del enrutador Stable LatentMoE con top-4 sobre 64 expertos en un régimen de preentrenamiento corto (16B tokens) y su efecto en la pérdida de validación.
- Base para ajuste fino controlado: partir de un checkpoint preentrenado pequeño y de código abierto en formato safetensors para experimentos de SFT o DPO a escala de laboratorio, asumiendo que no hay garantía de calidad conversacional.
- Reproducción de recetas de entrenamiento: emplear los manifiestos de receta y fuente incluidos para replicar el esquema de optimización Muon + AdamW con exenciones de weight decay en parámetros de control de Mamba.
- Docencia y prototipado de arquitecturas híbridas: cargar el modelo con los archivos de configuración y modelado incluidos para estudiar en detalle la implementación de SSD y MLA sin depender del checkout de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica únicamente que las métricas de NLL/perplejidad de entrenamiento y los diagnósticos a nivel de fuente están en los registros de ejecución, sin cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2 GB solo para pesos (1.009 millones de parámetros × 2 bytes), más memoria para activaciones, caché KV y estados recurrentes de Mamba-2; en la práctica, entre 3 y 6 GB según longitud de secuencia y batch.
- En FP32 los pesos ocuparían unos 4 GB; no se documentan cuantizaciones de 8 o 4 bits, por lo que no hay cifras oficiales para esos formatos.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090) debería poder alojar el modelo en BF16 para secuencias moderadas; para 8.192 tokens con batch grande se recomienda A100 o H100 por ancho de banda y memoria.
- Cabe en GPU consumer: sí, previsiblemente en modelos con 8 GB o más, aunque no se han publicado mediciones oficiales.
- Opciones de despliegue: el repositorio incluye código PyTorch propio (modeling_mini_k3.py, mamba2_mixer.py) y requiere cargar el checkpoint con esa implementación; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y la ruta Mamba portátil es una referencia diferenciable, no el kernel SSD fusionado usado en entrenamiento.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mini-K3-1H-mamba2-n128-g4-v1_C | 1.009.273.696 | 346.049.376 | 8.192 | no disponible | Hugging Face, safetensors + código |
| Mini-K3-1H (referencia KDA) | no disponible en la informacion | no disponible | 8.192 (misma receta) | no disponible | Referencia citada en la model card, sin enlace |
| Otras variantes Mamba del proyecto | no disponible | no disponible | 8.192 (misma receta) | no disponible | Citadas como parte de la ablación, sin enlace |

No se dispone de datos de benchmarks ni de especificaciones completas de las variantes de referencia para establecer una comparación cuantitativa con modelos de la misma categoría.

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento sin postentrenamiento: no es un asistente instruido y no debe esperarse que siga instrucciones ni mantenga formato conversacional.
- Riesgo de alucinación alto, propio de un modelo de 1.000 millones de parámetros entrenado solo 16.000 millones de tokens.
- Sesgos conocidos: no documentados, pero al no especificarse la composición del dataset ni los idiomas, no es posible evaluar sesgos ni cobertura lingüística.
- Limitación de contexto: la ventana de 8.192 tokens es la longitud de entrenamiento; no hay evidencia de generalización a secuencias más largas.
- Licencia no disponible: no se puede confirmar el uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- El estado del optimizador no se publica, lo que limita la reanudación exacta del entrenamiento.
- La ruta Mamba portátil incluida es una referencia diferenciable; el sistema de entrenamiento usó un kernel SSD fusionado fijado, por lo que puede haber diferencias numéricas entre ambos.
- Las diferencias de unos pocos ULP en BF16 entre documentos empaquetados y lanzados por separado están acotadas a 0,03125, pero conviene tenerlas en cuenta en experimentos de precisión.
- Los resultados a este tamaño, mezcla de datos y longitud de 8K no deben extrapolarse sin confirmación a Kimi-K3 completo ni a otros sistemas Mamba.

## Enlaces

- Hugging Face: https://huggingface.co/nkkbr/Mini-K3-1H-mamba2-n128-g4-v1_C
- Repositorio de código de modelado incluido en el repo: configuration_mini_k3.py, modeling_mini_k3.py, mamba2_mixer.py
- Registros de entrenamiento y manifiestos de receta: carpeta `training/` del repositorio
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
