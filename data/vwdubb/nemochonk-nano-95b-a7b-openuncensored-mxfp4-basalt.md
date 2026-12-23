# vwdubb/NemoChonk-Nano-95B-A7B-OpenUncensored-MXFP4-Basalt

## Resumen

NemoChonk-Nano-95B-A7B-OpenUncensored-MXFP4-Basalt es un empaquetado en formato Basalt (`.basalt`) del modelo NemoChonk-Nano-95B-A7B-Uncensored, una variante "abliterated" del checkpoint Mistral NemoChonk-Nano-95B-A7B-Preview. Lo publica el usuario vwdubb mediante el conversor oficial `jesdga95/basalt` (motor v0.10.0, arquitectura `mistral5`) a partir del checkpoint consolidado nativo de Mistral (`consolidated-*.safetensors`, `params.json`, `tekken.json`). El modelo es un híbrido denso+MoE multimodal de 95.000 millones de parámetros totales con aproximadamente 7.000 millones activos por token, y soporta visión, modo de razonamiento configurable y decodificación especulativa mediante un bloque MTP (multi-token prediction) incluido en el propio release.

La relevancia de esta ficha radica en que el paquete es una conversión sin pérdida (lossless repack) del release sin censura, no una recuantización: los 14.336 expertos MXFP4 enrutados, el codificador de visión, el drafter MTP, el router y el resto de tensores son idénticos byte a byte al checkpoint de Mistral, salvo 72 tensores densos "residual-writer" de los bloques 8 a 35 que fueron abliterated. El resultado es un único archivo `.basalt` de 59,2 GB con 8 secciones verificadas por SHA-256, pensado para servirse con `basalt serve` en una sola GPU o en modo `--gpu-mode split`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido denso+MoE (`mistral5`), multimodal con torre de visión y bloque MTP para decodificación especulativa |
| Parametros totales | 95B (según nomenclatura del modelo; no se detalla desglose en la información disponible) |
| Parametros activos | A7B, aproximadamente 7B activos por token |
| Longitud de contexto | Hasta 1.048.576 tokens (pool KV de ~6,4 KB por posición) |
| Tipos de cuantizacion | MXFP4 en los 14.336 expertos enrutados (E2M1 con escalas UE8M0); MXFP8 en tensores densos, atención dispersa y expertos compartidos; BF16 en embeddings, routers y torre de visión; F32 en normas. Caché KV en FP8 (nativo) o INT8 |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`) |
| Formato de pesos | `.basalt` (pack Basalt v0.10.0); secciones internas `experts`, `experts.layout`, `gguf`, tokenizer y meta |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura híbrida densa+MoE denominada `mistral5` en el motor Basalt. Consta de 28 capas MoE con 14.336 expertos enrutados en total, más un bloque MTP que actúa como drafter para decodificación especulativa. La sección `experts` del pack ocupa 46,2 GiB y contiene todos los expertos MXFP4 empaquetados bit a bit desde los nibbles E2M1 y las escalas UE8M0 del release original; la sección `gguf` ocupa 8,9 GiB e incluye los tensores densos, de atención dispersa y de expertos compartidos en MXFP8, los embeddings, routers y torre de visión en BF16, y las normas en F32. El tokenizador incluido es `tekken.json`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base. La innovación técnica destacable de esta variante concreta es el proceso de abliteration aplicado sobre 72 tensores densos residual-writer de los bloques 8 a 35, que elimina direcciones de rechazo sin tocar el resto de pesos. La conversión a Basalt se verificó con `convert.py --verify`, confirmando que todas las secciones SHA-256 coinciden, que los 49.627.004.928 bytes de expertos se repiten desde el release y que 1.048 tensores gguf se compararon byte a byte sin discrepancias.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (`low`, `high`, `max`).
- Capacidad multimodal: entrada de texto e imagen mediante el codificador de visión, que se carga dinámicamente con `--vision dynamic`.
- Decodificación especulativa nativa mediante el bloque MTP incluido en el release, controlada con el flag `--spec`.
- Modo "uncensored" / abliterated: el modelo ha sido modificado para reducir rechazos en dominios sensibles.
- Contexto extenso de hasta 1.048.576 tokens, adecuado para documentos largos y conversaciones multi-turno.
- Muestreo recomendado por el autor del modelo base: temperature 1.0, top_p 1.0, min_p 0.005.
- Soporte de tool calling, agentes y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos: con hasta 1.048.576 tokens de contexto y caché KV de ~6,4 KB por posición, el modelo puede procesar libros completos, expedientes o bases de código en una sola pasada sin fragmentación.
- Procesamiento de documentos con imagen: la torre de visión permite extraer información de capturas, escaneos o diagramas combinados con texto, útil en pipelines de digitalización y extracción estructurada.
- Generación de código en producción: el bloque MTP acelera la decodificación especulativa, lo que reduce la latencia en tareas de autocompletado y generación de código en entornos interactivos.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, sirve como caso de estudio para evaluar cómo la eliminación de direcciones de rechazo afecta al comportamiento del modelo en dominios sensibles.
- Despliegue en una sola GPU: el pack está diseñado para servirse con `basalt serve` en una única tarjeta o con `--gpu-mode split`, lo que simplifica la infraestructura frente a modelos MoE de tamaño comparable.
- Aplicaciones de razonamiento con presupuesto variable: los niveles `low`, `high` y `max` permiten ajustar el coste computacional según la tarea, desde respuestas rápidas hasta razonamiento profundo.
- Evaluación de cuantización MXFP4: el pack permite comparar el rendimiento de expertos MXFP4 frente a otras precisiones en un modelo de 95B, útil para estudiar el impacto de la cuantización en MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el pack pesa 59,2 GB; con caché KV FP8 a ~6,4 KB por posición, un contexto de 128K tokens añade aproximadamente 0,8 GB, por lo que se necesita al menos ~64-80 GB de VRAM para contexto moderado.
- GPU recomendadas: H100 (80 GB) o A100 (80 GB) para servir en una sola tarjeta; el modo `--gpu-mode split` permite repartir entre varias GPUs.
- Cabe en GPU de consumo: no cabe en RTX 4090 (24 GB) ni en tarjetas de 48 GB sin offloading agresivo; el tamaño del pack excede la VRAM de cualquier GPU consumer actual.
- Opciones de despliegue: `basalt serve --model NemoChonk-Nano-95B-A7B-OpenUncensored-MXFP4.basalt` con motor Basalt ≥ 0.10.0; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-OpenUncensored-MXFP4-Basalt | 95B totales, ~7B activos | 1.048.576 | Mistral 5 Ecosystem Open-Weight | Pack `.basalt` en Hugging Face |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B totales, ~7B activos | no disponible | Mistral 5 Ecosystem Open-Weight | Checkpoint consolidado Mistral |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales, ~7B activos | no disponible | Mistral 5 Ecosystem Open-Weight | Checkpoint Mistral |

La diferencia principal frente a los dos modelos base es el formato: el pack Basalt integra expertos MXFP4, torre de visión y drafter MTP en un único archivo con verificación SHA-256, mientras que los checkpoints originales usan el layout consolidado de Mistral. El modelo de OpenUncensored añade la abliteration de 72 tensores densos; el Preview de Mistral es la versión sin modificar.

## Limitaciones y advertencias

- Sesgos conocidos: al ser una variante abliterated, el modelo puede producir contenido que los modelos alineados rechazarían; no se han publicado evaluaciones de sesgo en la información disponible.
- Riesgo de alucinación: no se han publicado métricas de fidelidad; como todo modelo de 95B sin benchmarks verificados, el riesgo existe y debe mitigarse con validación externa.
- Limitaciones de contexto o idioma: el contexto máximo es de 1.048.576 tokens, pero el rendimiento en contextos muy largos no está documentado; los idiomas soportados no se especifican.
- Restricciones de licencia: la Mistral 5 Ecosystem Open-Weight License puede imponer condiciones al uso comercial; es necesario revisar el `LICENSE.md` incluido antes de desplegar en producción.
- Caveats para producción: el formato `.basalt` requiere el motor Basalt ≥ 0.10.0, lo que limita la portabilidad frente a GGUF o safetensors; el modelo no está afiliado a OpenUncensored ni a Mistral AI; el repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria del pack.
- El modo `--vision dynamic` carga el codificador de visión desde el pack, lo que añade VRAM en tiempo de ejecución.

## Enlaces

- Hugging Face: https://huggingface.co/vwdubb/NemoChonk-Nano-95B-A7B-OpenUncensored-MXFP4-Basalt
- Modelo base sin censura: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo base Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Conversor Basalt: https://github.com/jesdga95/basalt
