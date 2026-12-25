# Provider/Hy4.1-flash-Uncensored-GGUF

## Resumen

Hy4.1-flash-Uncensored-GGUF es una cuantización GGUF del modelo tencent/Hy4.1-flash, un transformer MoE multimodal de 220.000 millones de parámetros totales y unos 12.000 millones activos por token, publicado por el usuario Provider en Hugging Face. El modelo base incorpora atención MLA, Hyper-Connections de 4 flujos, una tabla Engram de 64.000 millones de parámetros, ventana de contexto de 1 millón de tokens y visión nativa. Esta variante aplica una abliteración ortogonal biproyectada que preserva la norma sobre 72 proyecciones residuales densas en BF16 antes de cuantizar, con el objetivo de reducir los rechazos falsos positivos sin degradar capacidades.

La cuantización emplea el formato MXFP4_MOE de llama.cpp: los 512 expertos enrutados por capa se almacenan en MXFP4, las proyecciones densas, la atención MLA y los expertos compartidos en Q8_0, y las normas, puertas y routers en F32. El resultado son cinco ficheros GGUF de 143,32 GiB en total (5,62 bits por peso) más un proyector de visión en BF16 de 0,97 GiB. Es relevante porque permite ejecutar localmente un MoE multimodal de 220B con contexto de 1M usando llama.cpp y un único fichero de pesos por rango.

El repositorio se publicó el 25 de diciembre de 2026, tiene 0 descargas y 1 like en el momento de la consulta, y se distribuye bajo la licencia tencent-hy-license. El autor indica que las salvaguardas de cumplimiento regulatorio e histórico específicas de región del modelo base pueden permanecer intactas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con MLA, 4-stream Hyper-Connections y tabla Engram de 64B |
| Parametros totales | 218.938.353.741 (~220B) |
| Parametros activos | ~12B (dato indicado por el autor; no desglosado en la ficha) |
| Longitud de contexto | 1.048.576 tokens (1M); el ejemplo de uso configura 65.536 |
| Tipos de cuantizacion | MXFP4 para expertos enrutados; Q8_0 para proyecciones densas, MLA, expertos compartidos e indexer; F32 para normas, gates y routers; BF16 para el proyector de visión |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (etiqueta Hub: license:other) |
| Formato de pesos | GGUF en 5 shards (143,32 GiB, 5,62 BPW) + mmproj BF16 (0,97 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 220B parámetros totales y aproximadamente 12B activos por token. La atención utiliza MLA (Multi-head Latent Attention) y el bloque de capas incorpora Hyper-Connections de 4 flujos, que mantienen varias corrientes residuales paralelas entre capas. Dispone además de una tabla Engram de 64B parámetros y visión nativa gestionada mediante un proyector multimodal. Cada capa contiene 512 expertos enrutados y expertos compartidos, con ventana de contexto de 1 millón de tokens.

La variante Uncensored aplica una abliteración quirúrgica de ortogonalización biproyectada que preserva la norma en BF16 *antes* de la cuantización, limitada a 72 proyecciones densas que escriben en el residual (`attn_output`, `ffn_down_shexp`, `ffn_routed_up`, capas 16–39), con una diferencia Frobenius relativa máxima del 2,47 %. Los 512 expertos enrutados por capa y la tabla Engram de 64B quedan intactos bit a bit. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF, DPO u otras etapas de alineamiento; el autor solo indica que la abliteración reduce rechazos falsos positivos en escritura creativa, narración oscura de RPG, sátira y discusiones de seguridad defensiva, y que verificó 3/3 en matemáticas combinatorias, código con caché LRU DLL O(1) y llamadas paralelas a múltiples herramientas.

## Capacidades

- Generación de texto y razonamiento multi-paso con contexto de hasta 1M tokens.
- Razonamiento matemático y combinatorio (el autor reporta 3/3 en pruebas de combinatoria).
- Generación de código, incluida lógica de estructuras de datos con complejidad O(1) verificada por ejecución.
- Llamada a herramientas en paralelo (multi-tool calling) según las pruebas del autor.
- Visión nativa mediante el proyector `mmproj-Hy4.1-flash-BF16.gguf`.
- Modo conversacional, compatible con endpoints (tag `endpoints_compatible`).
- Comportamiento "uncensored/abliterated": menor tasa de rechazos por contenido creativo o sensible.
- Capacidades multilingües: no disponible (no se especifican idiomas).

## Casos de uso

- Inferencia local de un MoE de 220B con llama.cpp y `llama-server`: el formato MXFP4_MOE reduce el peso a 143,32 GiB y permite servir el modelo con un único comando y contexto de 65.536 tokens o más, útil en equipos con mucha memoria.
- Análisis de documentos e imágenes largos: la ventana de 1M tokens y la visión nativa permiten procesar informes extensos, capturas de pantalla o escaneos en una sola pasada sin trocear.
- Generación de código asistida en pipelines de desarrollo: el soporte de tool calling y su uso con `--jinja` permiten integrarlo como backend de agentes de código que ejecutan comandos y validan resultados.
- Narración de rol y escritura creativa sin fricción: la abliteración elimina rechazos en contenido oscuro, sátira y ficción, lo que encaja en juegos de RPG y generadores de narrativa.
- Discusiones de seguridad defensiva: el autor reporta reducción de refusals en análisis de seguridad; encaja en herramientas de revisión de vulnerabilidades donde otros modelos rechazan preguntas legítimas.
- Prototipado multimodal conversacional: combinando el GGUF y el proyector BF16 en `llama-server`, se pueden construir demos de chat con imágenes y contexto largo sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento proporcionado es la cifra de su hermano en NVFP4 (Basalt): 75–89 tok/s en una RTX PRO 6000 Blackwell; no se reporta throughput para esta versión GGUF MXFP4_MOE.

## Requisitos de hardware

- Peso del GGUF: 143,32 GiB (5,62 BPW) más 0,97 GiB del mmproj BF16; el repositorio completo ocupa 154,9 GB.
- VRAM mínima en inferencia: ~145 GiB si se cargan todos los pesos en GPU; el modelo no cabe en una GPU de consumo individual.
- Opciones de ejecución: CPU + GPU con `-ngl` parcial o descarga total a CPU, con el consecuente impacto en latencia.
- GPU recomendadas: configuraciones de varias GPUs de 80 GB (H100/A100) o GPUs Blackwell con NVFP4 (variante Basalt del mismo autor).
- Compatibilidad con GPUs de consumo: RTX 4090 (24 GB) o similares no pueden cargar el modelo completo; solo son viables con offloading agresivo o contexto muy reducido.
- Herramientas de despliegue: `llama.cpp >= b13689` con `llama-server`, soporte `--jinja` para plantillas de chat, `-ngl 99` y `--flash-attn on` (como recomienda el autor con `-fa on`).
- Throughput conocido: 75–89 tok/s únicamente para la variante NVFP4 Basalt en RTX PRO 6000 Blackwell; no hay datos para GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Hy4.1-flash-Uncensored-GGUF (este) | 220B (12B activos) | 1M | GGUF MXFP4_MOE | tencent-hy-license | Abliterado, multimodal |
| Provider/Hy4.1-flash-GGUF | 220B (12B activos) | 1M | GGUF | tencent-hy-license | Base sin abliterar, mismo autor |
| Provider/Hy4.1-flash-Uncensored-Basalt | 220B (12B activos) | 1M | NVFP4 | tencent-hy-license | Variante Blackwell, 75–89 tok/s |
| tencent/Hy4.1-flash | 220B (12B activos) | 1M | pesos originales | tencent-hy-license | Modelo base oficial |

## Limitaciones y advertencias

- La abliteración modifica 72 proyecciones; aunque el autor reporta preservación de capacidades, existe riesgo de degradar alineamiento en dominios sensibles.
- El autor advierte que ciertas barreras de cumplimiento regulatorio e histórico dependientes de región del modelo base pueden permanecer activas.
- Riesgo de alucinación no cuantificado: no hay benchmarks ni evaluaciones publicadas.
- Licencia `tencent-hy-license` distinta de Apache/MIT; debe revisarse antes de uso comercial.
- Requiere `llama.cpp >= b13689`; versiones anteriores no soportan el formato MXFP4_MOE completo.
- El modelo es de 143,32 GiB: no es viable en una sola GPU de consumo y exige infraestructura con mucha memoria.
- Los idiomas soportados no están declarados explícitamente; no se garantiza calidad multilingüe.
- Repositorio recién publicado (0 descargas): poca validación independiente de la comunidad.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Provider/Hy4.1-flash-Uncensored-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Variante NVFP4 Uncensored (Basalt): https://huggingface.co/Provider/Hy4.1-flash-Uncensored-Basalt
- Variante GGUF base: https://huggingface.co/Provider/Hy4.1-flash-GGUF
- Variante NVFP4 base: https://huggingface.co/Provider/Hy4.1-flash-Basalt
