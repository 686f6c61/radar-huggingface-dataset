# wallawalla47/Qwen3.8-Flash-Next-NVIDIA-FP4-Local-Infernix

## Resumen

Qwen3.8-Flash-Next-NVIDIA-FP4-Local-Infernix es un artefacto de cuantización y empaquetado del modelo NVIDIA Qwen3.8-Flash-Next-FP4-Local, publicado por el usuario wallawalla47. No es un modelo nuevo, sino una conversión de un checkpoint de NVIDIA a un formato propio (`infernix`) para el motor de inferencia Infernix, un motor en C++/CUDA desarrollado por el mismo autor. El objetivo declarado es ejecutar un modelo MoE de gran tamaño en una única GPU de consumo (RTX 5090, 32 GB de VRAM) apoyándose en RAM del host, caché de expertos en VRAM y lectura de la tabla n-gram desde NVMe.

El modelo base es una destilación con cuantización consciente (quantization-aware distillation) de Qwen3.8-Flash-Next, con 48 capas, 512 expertos enrutados por capa y top-10 de selección, más un drafter MTP y un módulo de visión. El artefacto ocupa 106,8 GB repartidos en tres ficheros `.infernix` y un volumen n-gram de 29,1 GB. La conversión es bit-exacta para los expertos NVFP4, las proyecciones MXFP8 y la tabla n-gram; solo el drafter MTP se recuantiza.

Su relevancia es práctica: demuestra una vía para servir modelos MoE de decenas de miles de expertos en hardware de consumo mediante una combinación de offload a RAM, caché selectiva y cuantización NVFP4/MXFP8 en Blackwell. La licencia es la NVIDIA Open Model Agreement (etiquetada como `other` en Hugging Face), con restricciones que conviene revisar antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (48 capas, 512 expertos enrutados por capa, top-10) con drafter MTP y visión; proyecciones GDN y de atención |
| Parametros totales | no disponible (24.576 expertos enrutados en total; tamaño del repo 106,8 GB) |
| Parametros activos | no disponible (top-10 sobre 512 expertos por capa) |
| Longitud de contexto | 262.144 tokens (valor de ejemplo en el comando de ejecución de la model card) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, MLP de visión, merger y tabla n-gram), MXFP8 (proyecciones GDN, atención e indexer, expertos compartidos), BF16 (activaciones por defecto, proyecciones a/b de GDN y atención de visión), FP32 (normas entrenadas); copias 2-bit del LM head y del proposal head; opción `--expert-a4-activations` para activaciones de 4 bits |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model Agreement (`other`); el repositorio incluye además Qwen Community License 1.0 en `LICENSE` |
| Formato de pesos | `.infernix` (tres partes: 32 GB + 32 GB + 13,38 GB), `.ngram` (29,13 GB), `.conversion.json`, `loop-adapter/` |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE multimodal con 48 capas y 512 expertos enrutados por capa, de los cuales se activan los 10 mejores (top-10), lo que da un total de 24.576 expertos enrutados. Incorpora además un drafter MTP (multi-token prediction) para decodificación especulativa, un módulo de visión con MLP y merger, proyecciones GDN (gated delta network) y proyecciones de atención con indexer. El modelo base es una destilación con cuantización consciente de Qwen3.8-Flash-Next realizada por NVIDIA; la model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica del artefacto está en el empaquetado y la ejecución, no en el entrenamiento. La conversión preserva literalmente los códigos NVFP4 y las escalas de bloque de los expertos, las palabras MXFP8 de las proyecciones y las filas NVFP4 de la tabla n-gram; la verificación con `tools.flash_next.verify_artifact` reporta 24.576 expertos, 1.616 tensores y 320.001.536 filas n-gram sin discrepancias. Solo se recuantiza el drafter MTP (1.556 tensores) y se añaden un proposal head y copias 2-bit del LM head para los "screened heads" experimentales de Infernix. El motor reparte los expertos entre RAM del host fijada (pinned), una caché de expertos calientes en VRAM, cálculo parcial en CPU de los fallos de caché por capa y lectura aleatoria en bloques de 4 KiB de la tabla n-gram desde NVMe. Se soporta además el drafter DFlash2 de Inco AI (776 MB), que según la model card decodifica entre un 8 % y un 11 % más rápido que el MTP propio, y hasta un 26 % en código muestreado.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto (`image-text-to-text`), con módulo de visión cuantizado en NVFP4.
- Razonamiento y matemáticas: no hay datos específicos en la información disponible, pero el pipeline multimodal y el tamaño del modelo son compatibles con tareas de razonamiento.
- Generación de código: la model card menciona explícitamente el muestreo de código en el contexto del drafter DFlash2.
- Decodificación especulativa mediante drafter MTP propio y, opcionalmente, DFlash2.
- Contexto largo de hasta 262.144 tokens según el comando de ejemplo.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el campo de idiomas del repositorio está vacío.

## Casos de uso

- Inferencia local de un MoE grande en una RTX 5090: el artefacto está diseñado para ejecutarse en una única GPU de 32 GB con offload a RAM y NVMe, lo que permite probar un modelo de 106,8 GB en hardware de consumo.
- Investigación sobre cuantización NVFP4 y MXFP8: al ser una conversión bit-exacta con informe de conversión (`conversion.json`), sirve para estudiar el impacto de formatos de bloque y escalas en modelos MoE.
- Evaluación de decodificación especulativa: permite comparar el drafter MTP integrado con el drafter DFlash2 externo usando `--spec dflash2 --draft-tokens auto`.
- Desarrollo de motores de inferencia: el formato `.infernix` y el motor Infernix son un caso de estudio de gestión de expertos fuera de VRAM, caché de expertos calientes y cálculo en CPU.
- Asistentes multimodales con contexto largo: el pipeline `image-text-to-text` y la ventana de 262.144 tokens permiten conversaciones con documentos o imágenes extensas, siempre que el hardware lo soporte.
- Prototipado de aplicaciones de visión-lenguaje: el módulo de visión cuantizado en NVFP4 y el merger permiten tareas de descripción de imagen y respuesta a preguntas visuales.
- Benchmarking de "screened heads": las copias 2-bit del LM head y del proposal head permiten experimentar con puntuación aproximada de filas y cálculo exacto solo de las mejores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento que aparecen son relativos a la decodificación especulativa: DFlash2 decodifica entre un 8 % y un 11 % más rápido que el drafter MTP propio con `--draft-tokens auto`, y hasta un 26 % en código muestreado. No hay cifras absolutas de latencia ni throughput.

## Requisitos de hardware

- VRAM: el modelo está pensado para una RTX 5090 de 32 GB. El repo ocupa 106,8 GB; el volumen n-gram (29,13 GB) se lee desde NVMe y los 24.576 expertos residen en RAM del host, con una caché de expertos calientes en VRAM.
- GPU recomendadas: RTX 5090 (Blackwell, 32 GB) es el objetivo declarado por los tags `blackwell` y `rtx-5090`. No se indican otras GPU compatibles.
- Cabe en GPU de consumo: sí, en RTX 5090, con apoyo obligado de RAM del host y NVMe.
- Almacenamiento: los tres ficheros `.infernix` (77,38 GB en total) en un mismo directorio; el `.ngram` (29,13 GB) en una unidad NVMe por el acceso aleatorio en bloques de 4 KiB.
- Despliegue: motor Infernix (`infernix-serve`), build de GitHub `main` en el commit `51bdd498` o posterior. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Opciones de ejecución relevantes: `--kv-dtype int8`, `--max-context 262144`, `--max-concurrency 2`, `--vram-past-budget` (en Windows), `--expert-a4-activations` y `--lm-head-draft`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-NVIDIA-FP4-Local-Infernix | no disponible (24.576 expertos enrutados, top-10) | 262.144 tokens (ejemplo de ejecución) | `.infernix` / Infernix | NVIDIA Open Model Agreement | Hugging Face, 201 descargas, 11 likes |
| nvidia/Qwen3.8-Flash-Next-FP4-Local | no disponible | no disponible | checkpoint NVIDIA | NVIDIA Open Model Agreement | Hugging Face (modelo base) |
| Qwen3.8-Flash-Next-DFlash2-Infernix | drafter de 776 MB | no aplica (drafter) | `.infernix` / Infernix | no disponible | Hugging Face (drafter complementario) |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- La propia model card advierte de que el artefacto, la receta de conversión, el motor y buena parte de la documentación se hicieron con IA (mayoritariamente Claude Opus 5.5) y que es trabajo de aficionado, probablemente incompleto o no del todo exacto.
- Licencia NVIDIA Open Model Agreement: es necesario revisar sus términos antes de cualquier uso comercial; el repositorio incluye también Qwen Community License 1.0, lo que añade condiciones adicionales.
- Dependencia fuerte de un motor propio (Infernix) y de una versión concreta (commit `51bdd498` o posterior); no hay soporte en ecosistemas estándar como vLLM, llama.cpp u Ollama.
- Requiere RAM del host amplia, NVMe para la tabla n-gram y una RTX 5090; el rendimiento depende de la tasa de aciertos de la caché de expertos y de la velocidad de la CPU en los fallos.
- La opción `--expert-a4-activations` cambia la salida respecto al comportamiento por defecto de NVIDIA; hay que documentar qué modo se usa en producción.
- El campo de idiomas está vacío y no hay información sobre sesgos, alucinación o cobertura lingüística.
- No hay benchmarks publicados, por lo que no se puede validar la calidad frente a alternativas.
- El drafter MTP se recuantiza en la conversión, a diferencia del resto de componentes, que son bit-exactos.
- El repositorio tiene pocas descargas (201) y likes (11), lo que sugiere un uso limitado y poca validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wallawalla47/Qwen3.8-Flash-Next-NVIDIA-FP4-Local-Infernix
- Modelo base: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-FP4-Local
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Drafter DFlash2 empaquetado para Infernix: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-DFlash2-Infernix
- Drafter DFlash2 original de Inco AI: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Tablas n-gram alternativas: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Dense8-Infernix#ple-n-gram-tables
- Licencia NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
