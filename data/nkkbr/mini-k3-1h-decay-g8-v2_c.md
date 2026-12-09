# nkkbr/Mini-K3-1H-decay-g8-v2_C

## Resumen
Mini-K3-1H-decay-g8-v2_C es un checkpoint de preentrenamiento de un modelo de lenguaje de aproximadamente mil millones de parámetros lógicos desarrollado por el usuario nkkbr. Forma parte de una comparación controlada de 20 arquitecturas que reproducen a pequeña escala los operadores de Kimi-K3: atención lineal KDA, Gated MLA, Attention Residuals por bloques, Stable LatentMoE, activaciones SiTU y Quantile Balancing. Este repositorio concreto corresponde a la variante con 8 grupos de decaimiento contiguos por cabeza en las capas KDA.

El modelo es exclusivamente de texto, no ha recibido post-entrenamiento y se publica como material de investigación sobre arquitecturas, no como asistente listo para producción. Consume 16.000 millones de tokens de objetivos válidos con longitud de secuencia 8192 y 24.415 pasos de optimizador. Su valor principal es permitir estudiar el efecto de decisiones arquitectónicas concretas (granularidad del decaimiento, proporción KDA/MLA, longitud de convolución) sobre el coste y la calidad del preentrenamiento a una escala asequible.

La relevancia actual es metodológica: el autor fija semilla, orden de datos y receta de optimizador para que los parámetros compartidos entre arquitecturas empiecen idénticos byte a byte, lo que facilita comparaciones rigurosas. El checkpoint se recuperó tras un fallo de serialización del `dt_bias` y se reinició desde cero con el mismo manifiesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder híbrido: 13 capas (9 KDA de atención lineal + 4 Gated MLA), MoE enrutado |
| Parametros totales | 1.015.108.684 (lógicos) |
| Parametros activos | 351.884.364 por token |
| Longitud de contexto | 8.192 tokens (longitud de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16, con estado de control KDA, convolución, normalización y router en FP32) |

Otros datos técnicos: ancho oculto 1024, 12 cabezas de atención, ancho de cabeza KDA 128, kernel de convolución causal depthwise 4, 8 grupos de decaimiento contiguos por cabeza, MLA en modo NoPE con puerta de salida, 1 capa densa antes del MoE, 64 expertos enrutados más 2 compartidos con top-k 4, ancho oculto de experto enrutado 512, tamaño de bloque de Attention Residual 4, vocabulario 163.840 con BOS 163.584, EOS de generación 163.586 y PAD 163.839.

## Arquitectura y entrenamiento
La arquitectura es un decoder de 13 capas que alterna atención lineal KDA (índices 1, 2, 3, 5, 6, 7, 9, 10, 11) con Gated MLA (índices 4, 8, 12, 13). KDA incorpora una convolución causal depthwise de kernel 4 y un decaimiento por cabeza dividido en 8 grupos contiguos, que es precisamente la variable ablacionada en esta variante. MLA opera sin codificación posicional (NoPE) y con puerta de salida. El bloque MoE sigue el esquema Stable LatentMoE con 64 expertos enrutados, 2 compartidos y top-k 4, precedido por una única capa densa. Las activaciones son SiTU y se emplean Attention Residuals con bloques de tamaño 4.

El entrenamiento cubre 16.000 millones de tokens con secuencias de 8192, usando Muon por cabeza para las matrices Q/K/V expandidas, Muon para el resto de matrices y AdamW para vectores y embeddings, con weight decay 0,1, QK-Clip por cabeza, decaimiento coseno, 1% de warmup lineal y Quantile Balancing en línea con histograma de 1000 bins. El router selecciona expertos con puntuaciones sesgadas y los combina con puntuaciones sigmoideas sin sesgo renormalizadas. Los documentos empaquetados están aislados de forma estricta: MLA usa máscara causal bloqueada por documento y KDA reinicia su estado recurrente y el historial de la convolución corta Q/K/V en cada frontera de segmento. No se aplicó RLHF, DPO ni ninguna otra fase de post-entrenamiento.

## Capacidades
- Generación de texto autoregresiva a nivel de token, como checkpoint base de preentrenamiento.
- Modelado de lenguaje con ventana de 8192 tokens, adecuado para documentos largos empaquetados.
- Mezcla de expertos con enrutamiento aprendido, lo que permite analizar especialización de expertos.
- Capacidad multilingüe: no documentada; depende de la mezcla de datos, cuyas cuotas están en los manifiestos JSON del repositorio.
- No soporta tool calling, function calling ni uso como agente: no ha recibido instrucción tuning.
- No dispone de modo de razonamiento explícito, visión ni audio.
- No se han publicado evaluaciones de capacidades downstream.

## Casos de uso
- Investigación en arquitecturas de atención lineal: comparar esta variante de 8 grupos de decaimiento contra las otras 19 del estudio con la misma semilla y orden de datos para aislar el efecto de la granularidad del decaimiento en la perplejidad de validación.
- Estudio de eficiencia de MoE a pequeña escala: con 351,9 millones de parámetros activos frente a 1015 millones totales, sirve para medir el compromiso entre coste por token y calidad en un entorno de un solo nodo.
- Reproducción de recetas de entrenamiento: los manifiestos incluyen hashes de revisión de fuentes, cuotas de tokens y configuración del optimizador, lo que permite replicar el preentrenamiento y verificar la estabilidad de Muon con QK-Clip.
- Análisis de serialización y portabilidad de checkpoints: el incidente documentado con `dt_bias` y la separación entre layout de entrenamiento y layout portátil convierten el repositorio en un caso práctico para diseñar formatos de checkpoint robustos.
- Ajuste fino supervisado como base: al ser un modelo de 1015 millones de parámetros en BF16 (unos 2 GB de pesos), se puede adaptar con LoRA en una GPU de consumo para tareas concretas de clasificación o generación de dominio.
- Evaluación de Attention Residuals y SiTU: permite experimentos controlados sobre estabilidad del entrenamiento y gradientes en profundidades moderadas.
- Generación de texto de dominio tras ajuste: útil para probar la calidad del tokenizador de 163.840 entradas en corpus especializados antes de escalar a modelos mayores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que es un checkpoint intermedio de investigación sin evaluar en tareas downstream; solo se registran NLL y perplejidad de desarrollo en W&B y en las métricas JSONL del run.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: aproximadamente 2,0 GB solo para pesos, más estado de caché KDA y MLA y activaciones; en la práctica unos 4-6 GB con secuencias de 8192.
- Al no publicarse versiones cuantizadas, no hay cifras verificadas para GGUF de 4 u 8 bits; una cuantización a 8 bits reduciría los pesos a cerca de 1 GB y a 4 bits a unos 0,5 GB, pero requeriría convertir el paquete standalone.
- GPU recomendadas: cualquier GPU con 8 GB o más para BF16 con contexto completo; A100, H100 o L40S para lotes mayores y entrenamiento; RTX 4090, RTX 3090 o RTX 4080 para inferencia y ajuste con LoRA.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en BF16 y en 4-6 GB si se cuantiza.
- Opciones de despliegue: el repositorio incluye `modeling_mini_k3.py`, `configuration_mini_k3.py`, `initialize_model.py` y `smoke_test.py` para uso con PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y la arquitectura híbrida KDA/MLA probablemente requiera implementación propia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| Mini-K3-1H-decay-g8-v2_C | 1.015 M | 352 M | 8.192 | no disponible | Híbrido KDA + Gated MLA con MoE, ablación arquitectónica |
| Qwen2.5-1.5B | 1.540 M | denso | 32.768 | Apache 2.0 | Transformer denso con RoPE, post-entrenado |
| Llama 3.2-1B | 1.240 M | denso | 131.072 | Llama 3.2 Community | Transformer denso, instruido y alineado |
| OLMo-1B | 1.176 M | denso | 2.048 | Apache 2.0 | Transformer denso con datos y receta abiertos |

La comparación es solo orientativa: los tres alternativos son modelos densos con post-entrenamiento y evaluación pública, mientras que Mini-K3 es un proxy de investigación sin alineación y con una arquitectura híbrida poco habitual. En parámetros activos es el más pequeño del grupo, lo que reduce el coste por token a cambio de una menor capacidad efectiva.

## Limitaciones y advertencias
- Es un checkpoint solo de preentrenamiento: no sigue instrucciones y no debe tratarse como asistente.
- Las salidas pueden ser inexactas, sesgadas, inseguras o repetitivas, según advierte el propio autor.
- No se han publicado evaluaciones downstream, por lo que no hay evidencia de calidad en tareas reales.
- La licencia no está disponible, lo que impide determinar si se permite uso comercial; hay que contactar con el autor antes de cualquier despliegue productivo.
- Los rankings de arquitecturas a esta escala y con longitud de entrenamiento de 8192 necesitan confirmación antes de extrapolarse a Kimi-K3 completo.
- El estado del optimizador no se publica, lo que limita reanudar el entrenamiento exactamente donde se dejó.
- El repositorio no redistribuye el texto de los datasets originales, que mantienen sus propias licencias y términos.
- El incidente de serialización de `dt_bias` obligó a reiniciar el run; aunque se documenta, conviene verificar los hashes del manifiesto antes de reutilizar el checkpoint.
- Idiomas soportados no documentados: el rendimiento fuera de la mezcla de entrenamiento es incierto.

## Enlaces
- Hugging Face: https://huggingface.co/nkkbr/Mini-K3-1H-decay-g8-v2_C
- Repositorio del experimento y diagnósticos planificados: referenciado en la model card como "experiment repository", sin URL explícita en la información disponible.
- Documentación incluida en el repo: `ARCHITECTURE_PACKAGE_README.md`, `ARCHITECTURE.md`, `VARIANT.md`, `config.json`, `modeling_mini_k3.py`, `configuration_mini_k3.py`, `initialize_model.py`, `smoke_test.py`.
- Métricas de entrenamiento: registros W&B y JSONL del run, sin enlace público en la información disponible.
- Paper, blog o demo: no disponibles.
