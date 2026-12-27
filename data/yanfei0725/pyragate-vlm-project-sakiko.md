# yanfei0725/PyraGate-VLM-Project-Sakiko

## Resumen

PyraGate-Sakiko V1.0 Preview mini es un modelo de difusión de vídeo (pipeline text-to-video e image-to-video) de 4.558.147.469 parámetros en BF16, desarrollado por el usuario yanfei0725. Se presenta como un modelo de difusión de vídeo de "propagación estructurada extensible de un solo flujo" (single-stream structured-extensible propagation), construido sobre un armazón DiT compatible con Wan2.2, lo que permite reutilizar tooling de ComfyUI que lo detecta como `WAN22_T2V`.

El modelo sustituye la atención estándar por ASP-X² (atención estructurada de bajo rango en 27 capas) y el FFN por SXPL (FFN de propagación estructurada con SpatialRipple, FunctionalRipple, CrossDomainCoupling y StateUpdate), comprimido con BDLR y con anchura real de 12.800, en 30 capas. Incorpora además guiado de alta frecuencia en seis orientaciones (DTCWT6Guide), atención de 8 bits (SageAttention con QK en INT8 y PV en FP16), codificación posicional RoPE optimizada y un módulo de iluminación de ~1M parámetros (LiveLight).

Es relevante porque combina un tamaño contenido (4,56B, un 8,8% menor que un denso de 5B) con un pico de VRAM de muestreo declarado de 13,42 GB (frente a los ≥24 GB oficiales de Wan2.2) y 12 pasos de muestreo en 33,3 s sobre una RX 7900 XT con ROCm. Su licencia MITNC-1.1 no es OSI Open Source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) de flujo único con propagación estructurada; armazón compatible con Wan2.2; ASP-X² en 27 capas + SXPL/BDLR en 30 capas |
| Parametros totales | 4.558.147.469 (BF16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusión de vídeo, no LLM; no se declara ventana de tokens) |
| Tipos de cuantizacion | BF16 (pesos publicados); atención de 8 bits (SageAttention: INT8 QK + FP16 PV) |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | MITNC-1.1 (MIT + No Capture, Source-Available, no OSI Open Source) |
| Formato de pesos | safetensors en BF16, ensamblados mediante `code/assemble_pyragate.py`; manifiesto con SHA-256 en `weights_manifest.json` |

Desglose de parámetros declarado por el autor:

| Componente | Parametros |
|---|---:|
| FFN SXPL comprimido con BDLR (30 capas) | 2.607.589.880 |
| Cuerpo del backbone (no FFN / no self-attn) | 1.223.838.912 |
| Atención ASP-X² (27 capas) | 612.080.640 |
| Self-attention retenida (L22–24) | 113.301.504 |
| DTCWT6Guide (L13–15) | 1.336.533 |
| Total | 4.558.147.469 |

## Arquitectura y entrenamiento

La arquitectura es un transformer de difusión (DiT) de flujo único con propagación estructurada y extensible. La atención ASP-X² es una atención estructurada de bajo rango distribuida en 27 capas con ratios de rango 0,30 / 0,45 / 0,60, complementada por self-attention convencional retenida en las capas 22 a 24. El bloque FFN se denomina SXPL (structured propagation FFN) e integra SpatialRipple, FunctionalRipple, acoplamiento entre dominios activo (CrossDomainCoupling) y actualización de estado (StateUpdate), con compresión BDLR, 30 capas y anchura de núcleo de 12.800. Nota del autor: ComfyUI informa `ffn_dim=14336` a partir de la clave de sondeo `blocks.0.ffn.0.weight`, pero ese valor es una constante de detección del armazón Wan2.2 y no la anchura real del FFN.

Otros componentes declarados: DTCWT6Guide aplica guiado de alta frecuencia en seis orientaciones en las capas 13 a 15; LiveLight (999.809 parámetros) inyecta tokens de iluminación 3D en la cross-attention superficial de las capas 0 a 5 mediante una rama residual con compuerta; y la atención de 8 bits usa SageAttention (implementación ROCm incluida, más la implementación CUDA/Triton upstream empaquetada). El RoPE está optimizado con el kernel nativo `comfy_kitchen.apply_rope1` en bf16 y caché de pasos K/V de cross-attention (`_infer_accel.py`), con equivalencia numérica al baseline en fp32.

El muestreo se organiza en tres capas: solucionadores (RPU-Solver-X2 `E4_fast` por defecto, que combina base UniPC-2M con corrección de alto orden por diferencias divididas de Newton, amortiguación racional y orden adaptativo 2–6, sin NFE extra; alternativas Euler, UniPC 2M y Flow-WLS en L1), refinamiento (L2 Self-Refining, desactivado por defecto) y FlowMo/SADrift en L3. Funciones sin entrenamiento por defecto: I2V anclado a primer fotograma, RefGAP en línea y TeDiO aplicado sobre la ruta Euler. La model card no detalla volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de vídeo texto-a-vídeo (pipeline `text-to-video`) con condicionamiento por prompt en inglés y chino.
- Generación vídeo imagen-a-vídeo con anclaje al primer fotograma (I2V, sin entrenamiento adicional).
- Condicionamiento de iluminación 3D mediante LiveLight en las capas superficiales.
- Guiado de detalle de alta frecuencia en seis orientaciones (DTCWT6Guide) para texturas y bordes.
- Muestreo acelerado con solucionadores de alto orden adaptativos (orden 2–6, sin NFE extra) y muestreo en 12 pasos.
- Generación con reducción de memoria mediante atención de 8 bits (SageAttention) y caché de K/V de cross-attention.
- Compatibilidad con herramientas de ComfyUI para la familia Wan2.2 mediante el armazón DiT compartido.
- Soporte multilingüe limitado a inglés y chino; no se declara soporte de audio, tool calling, function calling ni razonamiento agéntico.

## Casos de uso

- Generación de vídeo corto a partir de texto en estaciones de trabajo con GPU consumer: el pico de VRAM declarado de 13,42 GB permite ejecutar muestreo de 12 pasos en menos de 35 s en una RX 7900 XT, lo que encaja en prototipado rápido de clips.
- Animar una imagen fija (I2V) para previsualizaciones de producto o storyboards: el modo I2V anclado al primer fotograma mantiene la composición inicial sin reentrenamiento.
- Control de iluminación en piezas generadas: los tokens de iluminación 3D de LiveLight inyectados en cross-attention permiten ajustar la iluminación de la escena sin cambiar el prompt.
- Pipelines de producción dentro de ComfyUI: al ser detectable como `WAN22_T2V`, se puede cargar en nodos existentes de la familia Wan2.2 y reutilizar los flujos ya montados.
- Entornos con VRAM limitada (16 GB) donde Wan2.2 denso no cabe: los 13,42 GB de pico de muestreo abren la ejecución en GPUs como RX 7900 XT o RTX 4080/4090.
- Inferencia sobre hardware AMD con ROCm: el modelo incluye la implementación SageAttention para ROCm, algo poco común en modelos de vídeo, útil en clústeres o estaciones con GPUs AMD.
- Evaluación de investigación en arquitecturas de atención estructurada de bajo rango y FFN de propagación: el código de ensamblado y los módulos (ASP-X², SXPL, DTCWT6Guide) están disponibles para inspección y ablaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta métricas internas de eficiencia y calidad:

| Metrica | Valor | Contexto |
|---|---|---|
| Parámetros vs. Wan2.2 denso 5B | 4,5581B (−8,8%) | Modelo completo |
| Pico de VRAM en muestreo | 13,42 GB | Frente a ≥24 GB oficiales de Wan2.2 |
| Tiempo de muestreo | 33,3 s en 12 pasos | RX 7900 XT / ROCm |
| Calidad RPU-Solver-X2 | +0,696 dB PSNR | Frente a UniPC-2M a 12 pasos (referencia de 50 pasos UniPC-2M) |

## Requisitos de hardware

- VRAM estimada: 13,42 GB de pico en muestreo según el autor (BF16, 4,56B parámetros); el repositorio ocupa 9,2 GB.
- GPUs recomendadas: RX 7900 XT (dato declarado con ROCm); por encima de 13,42 GB de VRAM quedan RTX 4080/4090 (16–24 GB), A100 40/80 GB, H100.
- GPU consumer: sí, cabe en GPUs de 16 GB o más; no cabe en GPUs de 8–12 GB con los pesos BF16 publicados.
- Opciones de despliegue: ComfyUI (detectado como `WAN22_T2V`), `code/assemble_pyragate.py` para ensamblar los pesos, scripts `_infer_accel.py` del repositorio; no se declara soporte de vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de difusión de vídeo).
- Latencia y throughput: 33,3 s para 12 pasos de muestreo en RX 7900 XT con ROCm; no se declaran resoluciones, número de fotogramas ni throughput en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PyraGate-Sakiko V1.0 Preview mini | 4,5581B (BF16) | no disponible | 13,42 GB pico VRAM, 12 pasos en 33,3 s (RX 7900 XT) | MITNC-1.1 (source-available) | Hugging Face + GitHub |
| Wan2.2 (referencia citada por el autor) | ~5B denso | no disponible | ≥24 GB VRAM oficiales | no disponible en la información | no disponible en la información |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparativa con datos es frente a Wan2.2 denso de 5B, indicada por el propio autor.

## Limitaciones y advertencias

- Licencia MITNC-1.1 (MIT + No Capture): es source-available y no OSI Open Source; hay que revisar `LICENSE` antes de uso comercial o de redistribución.
- Versión "V1.0 Preview mini": estado de vista previa, con 0 descargas y 1 like en el momento de la consulta; no hay validación comunitaria ni benchmarks públicos independientes.
- Riesgo de alucinación visual y artefactos propios de modelos de difusión de vídeo; el autor no publica métricas objetivas de calidad (FVD, VBench, etc.).
- Idiomas limitados a inglés y chino en los prompts; no se declara soporte de otros idiomas.
- La compatibilidad con ComfyUI se basa en la detección del armazón Wan2.2 (`ffn_dim=14336`), que no refleja la anchura real del FFN (12.800); fiar del valor detectado puede inducir a errores al configurar nodos.
- Requiere ejecutar `assemble_pyragate.py` para verificar el esqueleto e identidad del modelo antes de cargar; no es un checkpoint de carga directa.
- El rendimiento reportado se ha medido en una única GPU AMD con ROCm; no hay datos de latencia o VRAM en GPUs NVIDIA.
- La model card no documenta composición del dataset de entrenamiento ni sesgos conocidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yanfei0725/PyraGate-VLM-Project-Sakiko
- Pesos: https://huggingface.co/yanfei0725/PyraGate-VLM-Project-Sakiko/tree/main/weights
- Repositorio GitHub: https://github.com/yanfei0725/PyraGate-VLM-Project-Sakiko-
- Documento de comparación con Wan2.2: docs/COMPARISON_VS_WAN22.md (dentro del repositorio GitHub)
