# Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-NVFP4

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-NVFP4 es una exportación cuantizada en formato NVFP4 (FP4 de NVIDIA, generado con ModelOpt) del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por Xylolabs. El modelo base, desarrollado por Meta Superintelligence Labs y liberado en diciembre de 2026 bajo licencia Apache 2.0, es un transformer causal denso de aproximadamente 29,6B parámetros con un codificador de percepción ViT-G/14 de unos 1,8B parámetros, pensado para flujos agénticos, generación de código y despliegue local eficiente.

La variante de Xylolabs aplica dos modificaciones sobre el modelo original: cuantización NVFP4 con `group_size=16` (MLPs de texto en W4A4, atención, embeddings y cabeza en W4A16, manteniendo el layout de visión original) y un proceso de "abliteration" orientado a eliminar el rechazo (refusal gate) del modelo. El resultado ocupa 17,4 GB en el repositorio y está pensado para servirse con vLLM sobre GPU NVIDIA Blackwell de 24 GB o más.

Su relevancia actual radica en que combina tres tendencias: modelos multimodales de ~30B con contexto de más de 1M de tokens, cuantización FP4 nativa para hardware Blackwell y variantes "uncensored" que eliminan las capas de rechazo del modelo original, algo relevante para investigación sobre alineación y seguridad, pero con implicaciones importantes para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepción (ViT-G/14) |
| Parametros totales | ~29,6B (incluye el codificador de visión de ~1,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | NVFP4 (W4A4 en MLPs de texto, W4A16 en atención/embedding/head, group_size=16); el modelo base dispone de esquemas cuantizados propios |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 17,4 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso con 52 capas, dimensión oculta de 6656, FFN de tipo SwiGLU con dimensión intermedia de 19.968 y patrón de atención repetido [Local, Local, Local, Global] con ventana deslizante de 2048 tokens. Usa atención con compuerta (gated attention), GQA con 32 cabezas de consulta y 2 de clave/valor (ratio 16:1), dimensión de cabeza 128 y codificación posicional RoPE (θ = 500.000) aplicada solo en capas locales. El vocabulario es de 202.048 tokens (200.000 BPE más 2.048 especiales) y admite hasta 4.096 tokens visuales por imagen. El codificador de percepción es un ViT-G/14 de 50 capas y anchura 1536 con patch de 14 píxeles.

Los datos de entrenamiento son multimodales, procedentes de fuentes públicas, terceros y productos de Meta, curados con redes de proveedores externos y personal de Meta; el corte de conocimiento es el 28 de febrero de 2026. El modelo incorpora entrenamiento con contexto extendido para soportar 1M+ tokens, destilación con conciencia de cuantización y decodificación especulativa para acelerar la inferencia local. No se detalla en la información disponible si hubo RLHF, DPO u otras fases de alineación, ni el número exacto de tokens de entrenamiento.

La variante de Xylolabs añade la cuantización NVFP4 con ModelOpt y un proceso de abliteration que elimina la puerta de rechazo: según la model card, los resultados son HarmBench 0/200, Thinking 0/26, XSTest 0/50 y Alpaca 0/200, con una divergencia KL de 0,0592.

## Capacidades

- Generación de texto, razonamiento y código con soporte para tareas agénticas de múltiples pasos.
- Entrada multimodal nativa: texto, imagen y vídeo; salida solo de texto.
- Comprensión de imágenes con hasta 4.096 tokens visuales por imagen.
- Manejo de contexto largo de 1M+ tokens, orientado a flujos de trabajo de código y agentes de larga duración.
- Uso de herramientas y secuencias de llamadas a funciones más concisas que en la versión 1.0, según la model card.
- Modo de razonamiento ("thinking"), mencionado en las métricas de refusal gate (Thinking 0/26).
- Capacidades multilingües: no disponible.
- La variante concreta está modificada para eliminar los rechazos del modelo base.

## Casos de uso

- Agentes de código autónomos: el contexto de 1M+ tokens permite mantener repositorios completos y trazas de conversación largas en tareas de refactorización o depuración multi-paso.
- Asistencia en pipelines de CI/CD: con soporte de tool calling y razonamiento multi-paso, puede integrarse en flujos que consultan logs, ejecutan comandos y proponen parches.
- Análisis de documentos técnicos con imágenes: la entrada multimodal permite procesar diagramas de arquitectura, capturas de errores o esquemas junto con texto de referencia.
- Investigación sobre alineación y seguridad: la variante abliterated sirve para estudiar el comportamiento de modelos sin puerta de rechazo y comparar con el modelo base.
- Despliegue local en estaciones de trabajo con GPU Blackwell de 24 GB: la cuantización NVFP4 reduce el peso a 17,4 GB, lo que permite ejecutar un modelo de ~30B en hardware de consumo profesional.
- Procesamiento de vídeo para resumen o extracción de información: admite vídeo como entrada, útil en tareas de inspección visual o generación de descripciones.
- Evaluación de cuantización: los datos de KL y acuerdo top-1 publicados permiten usarlo como referencia para comparar esquemas FP4 en modelos multimodales.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente al modelo base (no benchmarks de tareas estándar como MMLU o HumanEval):

| Modo | Tamano (GB) | KL medio | Top-1 | ans7 |
|---|---:|---:|---:|---:|
| NVFP4 W4A16 | 17,40 | 0,0329 | 93,52% | 7/7 |
| NVFP4 W4A4 | 17,40 | 0,0604 | 90,63% | 7/7 |

Métricas de refusal gate de la variante uncensored: HarmBench 0/200, Thinking 0/26, XSTest 0/50, Alpaca 0/200 (KL 0,0592).

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 17,4 GB; la model card recomienda GPU NVIDIA Blackwell (SM100/SM120/SM121) con 24 GB o más de VRAM.
- GPU recomendadas: Blackwell (B100, B200, RTX 50xx) por el soporte nativo de FP4; no se garantiza funcionamiento en arquitecturas anteriores sin emulación.
- Cabe en GPU de consumo: sí, en Blackwell con 24 GB o más; en GPUs consumer anteriores (RTX 4090, etc.) la compatibilidad con NVFP4 no está indicada.
- Opciones de despliegue: vLLM con `--quantization modelopt`; la model card indica que el soporte nativo en motores upstream aún no está disponible y remite a la guía de inicio del modelo base.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-NVFP4 | ~29,6B | 1M+ | Apache 2.0 | Hugging Face (Xylolabs) |
| meta-models/Muse-Glimmer-1.5-30B (base, BF16) | ~29,6B | 1M+ | Apache 2.0 | Hugging Face (Meta) |
| Muse Glimmer 1.0 | no disponible | no disponible | Apache 2.0 | colección de Meta |

La comparativa con modelos de otros fabricantes de la misma categoría no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina el rechazo del modelo: los resultados de refusal gate (0/200 en HarmBench y Alpaca) indican que el modelo no se negará a peticiones dañinas, lo que lo hace inadecuado para aplicaciones de cara al público sin capas de seguridad adicionales.
- Riesgo elevado de alucinación y de contenido no filtrado en producción; cualquier despliegue requiere moderación externa.
- La cuantización FP4 introduce pérdida de precisión medible (KL medio de 0,0329 en W4A16 y 0,0604 en W4A4, con acuerdo top-1 del 90,63% en el modo más agresivo).
- Dependencia de hardware Blackwell: NVFP4 no es portable a GPUs sin soporte FP4 nativo.
- El soporte en motores upstream es limitado; la propia model card advierte de que el soporte nativo aún no ha llegado.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado sin filtros recae en el desplegador.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir el tamaño de los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-NVFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guía de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Paper del codificador de percepción: https://arxiv.org/abs/2504.13181
- Paper adicional citado en los tags: https://arxiv.org/abs/2609.19969
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Repositorio de Xylolabs referenciado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
