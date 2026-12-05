# SourceHat-Labs/HY4-Flash-EXL3-4.875bpw

## Resumen

HY4-Flash-EXL3-4.875bpw es una cuantización estándar del checkpoint de instrucción Hy4-flash de Tencent, publicada por SourceHat-Labs. Se trata de un modelo de arquitectura mixture-of-experts (MoE) con 8.311.561.126 parámetros totales registrados en safetensors, orientado a generación de texto y conversación. La cuantización aplica EXL3 a 4.875 bits por peso sobre los expertos enrutados, manteniendo la cabeza de salida en BF16 original y conservando los pesos nativos de visión y el módulo de borrador DFly2.

El modelo resuelve el problema de desplegar un MoE de gran tamaño en hardware limitado: reduce la huella de los expertos enrutados a 4.875 bpw (siete octavos a 5 bits, un octavo a 4 bits) sobre 41 bloques, mientras preserva la codificación posicional original y una ventana de contexto operativa de 524.288 tokens con límite nativo de 1.048.576 tokens. Es relevante porque permite servir el modelo en 2 GPUs de 64 GiB conectadas por P2P, algo inviable con los pesos BF16 originales.

El paquete incluye las tablas Engram respaldadas en host (cuatro tablas FP8 E4M3 con escalas BF16 mapeadas en memoria), lo que implica que el artefacto completo descargado (172,2 GB, 2.698 archivos) no reside íntegramente en VRAM. La licencia es la Tencent Hy License, no permisiva por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) transformer, con módulo de borrador DFly2 y torre de visión |
| Parametros totales | 8.311.561.126 |
| Parametros activos | no disponible |
| Longitud de contexto | 524.288 tokens operativos por defecto; 1.048.576 tokens nativos |
| Tipos de cuantizacion | EXL3 a 4.875 bpw en expertos enrutados (5 bits en 7/8, 4 bits en 1/8); cabeza de salida en BF16; Engram en FP8 E4M3 con escalas BF16 |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (Tencent Hy License) |
| Formato de pesos | safetensors (packs de expertos agrupados por capa y experto; índice `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 41 bloques, donde los expertos enrutados se empaquetan en un formato propio de ExLlamaV3 (EXL3) que los cargadores estándar de Transformers y ExLlamaV3 no soportan directamente. El modelo conserva la codificación posicional RoPE original, un módulo de borrador nativo de cinco bloques DFly2 para decodificación especulativa y los pesos de visión originales. La cuantización no introduce ediciones de comportamiento ni fine-tuning adicional: es una conversión pura de precisión sobre el checkpoint `tencent/Hy4-flash` en el commit `d88c9dfd96ba`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La model card solo documenta el proceso de cuantización y verificación. La innovación técnica destacable es el empaquetado de expertos con precisión por capa (definida en `weight-contract.json`) y el uso de tablas Engram respaldadas en host mediante memory-mapping, lo que reduce la presión sobre VRAM a costa de ancho de banda de host.

## Capacidades

- Generación de texto y conversación multi-turno, con pipeline declarado `text-generation` y `conversational`.
- Razonamiento y matemáticas: capacidades heredadas del modelo base, no verificadas de forma independiente en esta cuantización.
- Generación de código: no documentada explícitamente en la información disponible.
- Visión: los pesos de visión originales se conservan, por lo que el modelo mantiene la torre multimodal del base.
- Decodificación especulativa nativa mediante el módulo DFly2 de cinco bloques.
- Contexto largo: ventana operativa de 524.288 tokens y límite nativo de 1.048.576 tokens.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Procesamiento de documentos extensos: con 524.288 tokens de contexto operativo, el modelo puede ingerir libros completos, expedientes o bases de código en una sola pasada sin fragmentación, lo que resulta adecuado para resumen y extracción sobre corpus largos.
- Servicio de chat con historial largo: la ventana amplia permite mantener conversaciones multi-turno con memoria extensa, útil en asistentes técnicos o de soporte donde el historial crece rápidamente.
- Análisis multimodal de documentos: al conservar los pesos de visión originales, puede emplearse para describir imágenes, extraer texto de capturas o interpretar diagramas junto a texto.
- Inferencia en clúster reducido: al caber en 2 GPUs de 64 GiB con P2P, es viable para equipos con un nodo de dos aceleradores que necesiten servir un MoE grande sin recurrir a infraestructura mayor.
- Decodificación especulativa en producción: el módulo DFly2 permite acelerar la generación cuando la latencia es crítica, aunque las mediciones publicadas son de fixture y no de throughput de servicio.
- Investigación sobre cuantización: el paquete documenta precisión por capa y contrato de pesos, lo que lo convierte en material útil para estudiar el impacto de EXL3 en MoE.
- Evaluación de contexto extremo: el límite nativo de 1.048.576 tokens sirve para experimentar con recuperación en contextos de un millón de tokens, siempre que se valide la latencia real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card solo reporta una verificación funcional: el modelo completo cargó en 2 GPUs de 64 GiB con P2P y una asignación KV Q8 compartida de 1.400.064 tokens. En cuatro peticiones de texto cortas y desiguales, la generación solo con target y con DFly2 nativo produjo los mismos primeros 16 tokens greedy por petición. La decodificación tardó 19,73 s sin borrador y 50,32 s con borrador en ese fixture, cifras que el autor advierte explícitamente que no constituyen afirmaciones de throughput de servicio.

## Requisitos de hardware

- VRAM estimada: el artefacto descargado ocupa 160,37 GiB, pero las tablas Engram se mapean en host y no residen en VRAM; hay que reservar memoria adicional para el borrador, la caché KV y los buffers de runtime.
- GPU recomendadas: 2 GPUs de 64 GiB con conexión P2P (por ejemplo, A100 80GB o H100 80GB en configuración equivalente); el autor probó en 2 x 64 GiB peer-connected.
- GPU de consumo: no cabe en GPUs de consumo convencionales (RTX 4090 de 24 GiB) por el tamaño del empaquetado y la necesidad de P2P.
- Opciones de despliegue: runtime propio incluido en `runtime/hy4-exl3-serving-source.tar.gz`, con guía `runtime/SERVING.md` y perfil `runtime/REFERENCE-PROFILE.json`. Los cargadores estándar de Transformers y ExLlamaV3 no soportan este layout de packs de expertos.
- Latencia y throughput: solo hay datos de fixture (19,73 s sin drafting, 50,32 s con drafting en cuatro peticiones cortas); no hay cifras de serving publicadas.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de la misma categoría que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La licencia Tencent Hy License no es permisiva por defecto; es necesario revisar sus términos antes de cualquier uso comercial.
- El modelo es una cuantización downstream de pesos de Tencent; SourceHat-Labs no es el autor original y no ofrece garantías sobre el comportamiento.
- El formato de packs de expertos requiere un runtime específico; no es cargable con Transformers ni ExLlamaV3 estándar, lo que limita la portabilidad.
- La cifra de 4.875 bpw se refiere solo a los expertos enrutados, no a la precisión media ni a la VRAM residente del artefacto completo.
- Las tablas Engram respaldadas en host pueden introducir latencia dependiente del ancho de banda de host y de PCIe.
- La verificación publicada cubre solo peticiones cortas; no se ha validado el uso completo del pool de 1M tokens con historiales reales, la latencia de servicio a 1M tokens ni la generación con visión.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero inherentes a los modelos de lenguaje; deben evaluarse en el dominio de despliegue.
- Idiomas soportados no especificados; no se puede garantizar calidad multilingüe sin evaluación previa.
- Solo 131 descargas y 1 like en el momento de la consulta: comunidad pequeña y poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SourceHat-Labs/HY4-Flash-EXL3-4.875bpw
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Commit del checkpoint base: https://huggingface.co/tencent/Hy4-flash/tree/d88c9dfd96ba4f2e6b92adba0b8e8f1c8696f959
- Licencia: https://huggingface.co/SourceHat-Labs/HY4-Flash-EXL3-4.875bpw/blob/main/LICENSE
- Guía de servicio: `runtime/SERVING.md` dentro del repositorio
- Perfil de referencia: `runtime/REFERENCE-PROFILE.json` dentro del repositorio
- Verificación de release: `release-verification.json` dentro del repositorio
