# nkkbr/Mini-K3-1H-mamba2-n128-g8-v1_B

## Resumen

Mini-K3-1H-mamba2-n128-g8-v1_B es un checkpoint de investigación de tipo pretraining publicado por el usuario nkkbr en Hugging Face. Se trata de una ablación arquitectónica dentro del backbone Mini-K3-1H, una versión reducida del diseño Kimi-K3, en la que nueve de los mezcladores de secuencia KDA originales se han sustituido por mezcladores Mamba-2/SSD. El resto del diseño (cuatro capas Gated MLA con modo posicional NoPE, Stable LatentMoE, Block-4 Attention Residuals, tokenizer y cabeza de lenguaje no atada) se mantiene idéntico al baseline.

El modelo tiene 1.018.756.960 parámetros lógicos totales y 355.532.640 parámetros activos definidos por el proyecto, con una anchura oculta de 1024 y 13 capas de decodificador. Es un modelo MoE con 64 expertos enrutados, 2 expertos compartidos y top-k de 4. Se ha entrenado desde cero con 16.000 millones de tokens objetivo válidos en 24.415 pasos de optimizador, con longitud de secuencia de 8192 y dtype principal BF16.

Su relevancia es puramente metodológica: permite comparar el comportamiento de mezcladores Mamba-2 frente a KDA bajo un mismo schedule de datos, semilla e inicialización, y sirve como proxy de investigación a pequeña escala. No es un asistente instruido ni un modelo listo para producción; el propio autor advierte que los resultados a este tamaño y mezcla de datos requieren confirmación antes de extrapolarse a Kimi-K3 completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida transformer/MoE con mezcladores Mamba-2/SSD y capas Gated MLA (NoPE) |
| Parametros totales | 1.018.756.960 |
| Parametros activos | 355.532.640 (definidos por el proyecto) |
| Longitud de contexto | 8192 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16; parámetros de control Mamba y router en FP32 donde se define) |

## Arquitectura y entrenamiento

La arquitectura es un decodificador de 13 capas con anchura oculta 1024. Los índices de capa Mamba-2 son [1, 2, 3, 5, 6, 7, 9, 10, 11] y los de Gated MLA son [4, 8, 12, 13]. Cada capa Mamba-2 usa expansión 2, 32 cabezas de 64 canales, dimensión de estado 128, 8 grupos B/C y convolución depthwise causal con kernel 4. Las capas MLA emplean modo posicional NoPE y conservan la puerta de salida. La capa MoE tiene 64 expertos enrutados, 2 compartidos y top-k 4. El vocabulario es de 163840 entradas, con BOS 163584, EOS 163586 y PAD 163839.

El entrenamiento consumió exactamente 16.000 millones de tokens objetivo válidos en 24.415 pasos, con batch local 5 y global 80, y secuencia de 8192. El optimizador combina Muon para parámetros matriciales y AdamW como respaldo, con exención de weight decay para `A_log`, `D` y `dt_bias` de Mamba. Los documentos empaquetados están causalmente aislados: MLA usa atención causal específica por documento y Mamba-2 recibe los mismos IDs de documento tanto en la convolución causal como en el escaneo SSD, reiniciando historial de convolución y estado recurrente en cada frontera. El autor reporta una verificación de que la pérdida sobre un documento posterior produce gradiente exactamente cero sobre entradas anteriores, con diferencias acotadas a 0,03125 por ULPs de BF16 en reducciones FP32 fusionadas. No hay post-entrenamiento (sin RLHF ni DPO). Los checkpoints intermedios están en 0.5B, 1B, 2B, 4B, 8B y 12B.

## Capacidades

- Generación de texto autoregresiva como modelo base de lenguaje, sin ajuste instruccional.
- Modelado de lenguaje y cálculo de perplejidad/NLL para evaluación de arquitecturas.
- Razonamiento de contexto medio gracias a ventana de 8192 tokens.
- Procesamiento de documentos empaquetados con aislamiento causal verificado, útil para entrenamiento y evaluación por documentos.
- Capacidad multilingüe: no disponible (no se declaran idiomas).
- Tool calling / function calling: no disponible; no es un modelo instruido.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales: no dispone de modo thinking, visión ni audio.

## Casos de uso

- Ablación arquitectónica comparada: usar este checkpoint junto al baseline Mini-K3-1H y las otras variantes Mamba para medir el efecto de sustituir KDA por Mamba-2/SSD bajo idéntico schedule de datos, semilla e inicialización.
- Estudio de eficiencia de mezcladores de secuencia: evaluar perplejidad y coste computacional de Mamba-2 frente a KDA en secuencias de 8192 tokens con la misma mezcla de datos.
- Investigación sobre MoE de grano fino: analizar el comportamiento de 64 expertos enrutados con top-k 4 y 2 compartidos en un modelo de ~1B parámetros totales y ~355M activos.
- Validación de aislamiento causal en datos empaquetados: reproducir las pruebas de frontera de documento y los gates de kernel fusionado descritos en `training/`.
- Punto de partida para fine-tuning experimental: al ser un checkpoint base con pesos safetensors y código de modelado incluido, sirve para probar recetas de post-entrenamiento a pequeña escala antes de escalar.
- Docencia y divulgación: modelo de tamaño contenido para explicar arquitecturas híbridas Mamba/atención y MoE con código autocontenido en el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona que las métricas de NLL/perplejidad y diagnósticos a nivel de fuente están en los run logs, sin cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,1 GB solo para pesos (1.018.756.960 parámetros × 2 bytes), más overhead de activaciones, caché KV y estados recurrentes de Mamba; el repositorio ocupa 16,7 GB, lo que sugiere que incluye artefactos adicionales además de los pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 en inferencia básica; A100/H100 para entrenamiento o evaluación a gran escala.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares, aunque no se han publicado mediciones específicas.
- Opciones de despliegue: el repositorio incluye `modeling_mini_k3.py`, `configuration_mini_k3.py` y `mamba2_mixer.py` para carga con PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y la ruta Mamba portátil es una referencia diferenciable, no el kernel SSD fusionado de entrenamiento.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mini-K3-1H-mamba2-n128-g8-v1_B | 1.018.756.960 | 355.532.640 | 8192 | no disponible | Hugging Face (33 descargas) |
| Mini-K3-1H (baseline, misma familia) | no disponible en la información | no disponible | 8192 | no disponible | Referenciado en la model card |
| Otras variantes Mamba de la ablación | no disponible | no disponible | 8192 | no disponible | Referenciadas en la model card |

No se dispone de datos de rendimiento comparado con modelos de la misma categoría; la comparación relevante es interna a la familia Mini-K3, donde este checkpoint se distingue por sustituir nueve mezcladores KDA por Mamba-2/SSD manteniendo el resto del diseño.

## Limitaciones y advertencias

- Es un checkpoint de pretraining sin post-entrenamiento: no sigue instrucciones ni está alineado para uso conversacional.
- Modelo de investigación a pequeña escala (~1B parámetros totales, 16B tokens): los resultados no deben extrapolarse sin confirmación a Kimi-K3 completo ni a otros sistemas Mamba.
- No se declara licencia, por lo que el uso comercial queda sin marco legal explícito y requiere contactar con el autor.
- No se declaran idiomas soportados; el comportamiento multilingüe es desconocido.
- Riesgo de alucinación inherente a un modelo base entrenado con 16B tokens y sin ajuste.
- Los sesgos del dataset de entrenamiento no se documentan en la información disponible.
- El estado del optimizador no se publica, lo que limita la reanudación exacta del entrenamiento.
- La ruta Mamba del código incluido es una referencia diferenciable; el rendimiento en producción puede diferir del obtenido con el kernel SSD fusionado usado en entrenamiento.
- El repositorio ocupa 16,7 GB, muy por encima del tamaño de los pesos en BF16, por lo que conviene revisar qué artefactos adicionales contiene antes de descargarlo.
- Las diferencias por ULPs de BF16 entre documentos empaquetados y ejecuciones separadas están acotadas pero existen.

## Enlaces

- Hugging Face: https://huggingface.co/nkkbr/Mini-K3-1H-mamba2-n128-g8-v1_B
- Repositorio de artefactos de entrenamiento y gates: carpeta `training/` dentro del repositorio de Hugging Face
- Paper, blog, repositorio de código o demo independientes: no disponible en la información proporcionada
