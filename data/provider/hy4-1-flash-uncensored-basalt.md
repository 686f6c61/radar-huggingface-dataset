# Provider/Hy4.1-flash-Uncensored-Basalt

## Resumen
Hy4.1-flash-Uncensored-Basalt es una version abliterada y cuantizada en NVFP4 de tencent/Hy4.1-flash, un modelo MoE multimodal de 220 000 millones de parametros totales y unos 12 000 millones activos, con ventana de contexto de hasta 1M tokens y vision nativa. Lo publica el usuario Provider en Hugging Face bajo el identificador Provider/Hy4.1-flash-Uncensored-Basalt, con la libreria basalt y un empaquetado de archivo unico.

El modelo resuelve el problema de las negativas excesivas (over-refusal) en generacion creativa, narrativa de rol oscura, satira y educacion tecnica o de seguridad, manteniendo el resto de capacidades del modelo base. La abliteracion se aplica en BF16 sobre 72 tensores densos de las capas 16-39, con proyeccion ortogonal que preserva la norma y sin tocar los 512 expertos enrutados por capa, la tabla Engram de 64 000 millones de parametros ni las capas 0-15 y 40-41.

Es relevante porque demuestra una tecnica quirurgica de abliteracion en un MoE de gran escala con empaquetado NVFP4 para GPUs Blackwell, con un peso total de 146,27 GiB y un rendimiento medido de 75-89 tokens por segundo en una RTX PRO 6000 Blackwell de 96 GB. El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el tamano declarado del repo es de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal con 4-stream Hyper-Connections y MLA (Multi-head Latent Attention) |
| Parametros totales | 220 000 millones (220B), aproximadamente |
| Parametros activos | 12 000 millones (12B) [aprox.] |
| Longitud de contexto | 1M tokens en el modelo base; 8K por defecto y 64K configurables en `basalt serve` |
| Tipos de cuantizacion | NVFP4 (expertos enrutados MoE), Q8_0 (proyecciones densas, MLA, expertos compartidos, embeddings), F8_E4M3_RAW (tabla Engram), BF16 (proyector de vision) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (licencia "other" en Hugging Face) |
| Formato de pesos | Basalt NVFP4 (archivo unico `.basalt`); tambien existe una version GGUF (`MXFP4_MOE` + `mmproj`) en el repo `Provider/Hy4.1-flash-GGUF` |

## Arquitectura y entrenamiento
El modelo base `tencent/Hy4.1-flash` es un transformer de tipo Mixture of Experts (MoE) con 220 000 millones de parametros totales y unos 12 000 millones activos, que incorpora 4-stream Hyper-Connections, atencion MLA y una tabla Engram de 64 000 millones de parametros. El paquete NVFP4 distribuye los 512 expertos enrutados por capa en capas 1-41 en 77,84 GiB, las proyecciones densas y embeddings en Q8_0 (~7,45 GiB) residentes en VRAM, la tabla Engram en F8_E4M3_RAW (59,01 GiB) en streaming desde NVMe y un proyector de vision BF16 de 0,97 GiB.

No se dispone en la informacion proporcionada de detalles sobre los datos de entrenamiento del modelo base (tokens, composicion del dataset) ni sobre si hubo RLHF, DPO u otra tecnica de alineamiento. La innovacion destacable de este release es el metodo de abliteracion: se extraen estados residuales de 64x64 pares de prompts emparejados mediante `llama.cpp` CUDA `cb_eval`; la separacion de negativas alcanza su pico en la capa 30 con un SNR de 13,48, mientas que las capas 0-15 permanecen intactas (SNR < 3,0, cos > 0,998). Sobre las capas 16-39 se aplica una proyeccion ortogonal rank-1 que preserva la norma columna a columna en 72 tensores densos BF16 (`attn_output`, `ffn_down_shexp`, `ffn_routed_up`), con un cambio relativo maximo de Frobenius del 2,47 %. Los 512 expertos enrutados por capa (~100 GB en BF16) y la tabla Engram de 64 000 millones de parametros (59,01 GiB en E4M3) quedan intactos bit a bit, igual que las capas 0-15 y las capas de lectura final 40-41.

## Capacidades
- Generacion de texto y razonamiento matematico combinatorio: se verifica `C(9,4) = 126` con resultado exacto.
- Generacion de codigo algoritmico: implemento un cache LRU de lista doblemente enlazada en O(1) que paso todas las aserciones unitarias.
- Llamada paralela a herramientas (tool calling): dos herramientas en un solo turno con esquemas JSON de estilo OpenAI exactos.
- Vision nativa: proyector de vision (`mmproj`, BF16, 0,97 GiB) que se carga con el flag `--vision`.
- Multimodalidad y contexto largo: ventana de hasta 1M tokens en el modelo base, con soporte de 64K en la configuracion de `basalt serve` mediante un cache KV MLA compacto.
- Reduccion de negativas en escritura creativa, RPG oscuro, satira y educacion tecnica o de seguridad defensiva, con degradacion nula de la prosa segun la model card.
- Soporte de etiquetas think segun la model card (las etiquetas de razonamiento del modelo base).

## Casos de uso
- Escritura creativa y narrativa de rol: la abliteracion elimina negativas falsas positivas en ficcion y RPG de mesa sin degradar la prosa, por lo que es adecuado para generar narrativa oscura, satira o dialogos dramaticos.
- Educacion tecnica y de seguridad defensiva: el modelo responde a preguntas sobre seguridad ofensiva en contexto formativo, idoneo para plataformas de formacion en ciberseguridad con contenido controlado.
- Agentes con tool calling paralelo: los esquemas JSON exactos y el soporte de multiples herramientas en un turno permiten construir agentes que orquesten APIs en una sola paso, reduciendo la latencia de rondas.
- Generacion de codigo en pipelines: el modelo supera pruebas unitarias en codigo algoritmico (cache LRU de lista doblemente enlazada en O(1)) y puede integrarse en revisiones de codigo o tareas de generacion con validacion automatizada.
- Razonamiento matematico verificable: la capacidad de resolver combinatorias exactas con resultado encuadrado (`\boxed{126}`) lo hace util para tutoria o generacion de ejercicios con verificacion automatica.
- Atencion con contexto muy largo: la ventana base de 1M tokens y el modo de 64K en `basalt serve` permeten procesar documentos extensos o conversaciones multi-turno prolongadas.
- Analisis multimodal: con el proyector de vision en BF16 y el empaquetado, puede usarse para descripcion de imagenes o generacion asistida por imagen en flujos de trabajo que requieran NVFP4 y memoria compartida.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pruebas funcionales live sobre 1x RTX PRO 6000 Blackwell (96 GB VRAM) con host EPYC, con un rendimiento de 75-89 tok/s, hit=100 % y pcie=0 %.

## Requisitos de hardware
- VRAM estimada para inferencia: ~6,6 GiB de proyecciones densas y embeddings residentes en VRAM (Q8_0), ~77,84 GiB de expertos enrutados NVFP4 con cache de expertos en VRAM/RAM, ~59,01 GiB de tabla Engram en streaming desde NVMe (0 GiB de RAM), y 0,97 GiB para el proyector de vision cuando `--vision` esta activo.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) es la configuracion de referencia verificada. No se han documentado otras GPU recomendadas.
- Cabida en GPU de consumo: no disponible; el tamano del archivo (146,27 GiB) y la memoria requerida de cache de expertos exceden lo tipico en GPUs de consumo.
- Opciones de despliegue: `basalt serve` (libreria basalt), con configuracion de `--max-context 65536` y `--resident-budget-gib 48` para sistemas de 96 GB de RAM. Existe tambien un repo GGUF (`Provider/Hy4.1-flash-GGUF`) para llama.cpp.
- Latencia y throughput estimados: 75-89 tok/s en 1x RTX PRO 6000 Blackwell con hit=100 % y pcie=0 %.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Hy4.1-flash-Uncensored-Basalt (este) | 220B total / 12B activos | 1M base; 64K configurable | tencent-hy-license | Basalt NVFP4 |
| tencent/Hy4.1-flash (base) | 220B total / 12B activos | 1M | tencent-hy-license | safetensors / GGUF |
| Provider/Hy4.1-flash-Basalt | 220B total / 12B activos | 1M base; 64K configurable | tencent-hy-license | Basalt NVFP4 |
| Provider/Hy4.1-flash-GGUF | 220B total / 12B activos | 1M base; 64K configurable | tencent-hy-license | GGUF (MXFP4_MOE + mmproj) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion disponible.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion para esta version; la abliteracion preserva las capacidades segun la model card, pero no hay datos cuantitativos sobre alucinacion.
- Limitaciones de contexto o idioma: los idiomas soportados no estan disponibles; la ventana configurable en `basalt serve` es de 8K por defecto y 64K como maximo, muy por debajo de la ventana base de 1M tokens.
- Restricciones de licencia: licencia `tencent-hy-license` ("other"); las fronteras de cumplimiento historico y regulatorio especificas de region del modelo base permanecen intactas, por lo que no debe usarse para eludir obligaciones regulatorias regionales.
- Caveats para produccion: el empaquetado depende de la libreria `basalt`, no de vLLM, TGI o Ollama; la tabla Engram requiere streaming desde NVMe (0 GiB de RAM) y el repo declarado en Hugging Face muestra 0 descargas y 0 likes, sin evidencia publica de uso en produccion. El release esta orientado a reducir el over-refusal en escritura creativa, RPG de mesa, satira y formacion tecnica o de seguridad, no a eliminar restricciones del modelo base.

## Enlaces
- Hugging Face (este modelo): https://huggingface.co/Provider/Hy4.1-flash-Uncensored-Basalt
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Base Basalt NVFP4: https://huggingface.co/Provider/Hy4.1-flash-Basalt
- Base GGUF: https://huggingface.co/Provider/Hy4.1-flash-GGUF
