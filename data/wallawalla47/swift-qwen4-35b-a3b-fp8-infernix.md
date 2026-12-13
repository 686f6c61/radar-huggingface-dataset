# wallawalla47/Swift-Qwen4-35B-A3B-FP8-Infernix

## Resumen

Swift Qwen4-35B-A3B FP8 Infernix es un artefacto de despliegue para el motor de inferencia Infernix, creado por wallawalla47 a partir del fine-tune Swift Qwen4-35B-A3B de UkisAI. No es un modelo entrenado desde cero, sino un empaquetado bit-exacto en formato propietario `.infernix` que permite ejecutar un modelo MoE multimodal de 35 mil millones de parámetros (con 3 mil millones activos) en una única GPU de consumo RTX 5090 de 32 GB, manteniendo los expertos en FP8 en RAM detrás de una caché de VRAM.

El modelo base, Qwen4-35B-A3B, es un transformer MoE multimodal de Qwen con torre de visión, atención híbrida (Gated DeltaNet y atención dispersa), hyper-connections y embeddings por capa (PLE) que leen una tabla n-gram de más de 160 millones de filas. El fine-tune de UkisAI, Swift, se presenta como una variante de razonamiento eficiente que genera menos tokens de pensamiento que el modelo original. La conversión preserva los pesos del modelo principal y de la torre de visión sin cambios; solo los drafters (MTP y DFlash2) se recuantizan.

La relevancia de este artefacto es acotada pero específica: demuestra una receta de offload de expertos para MoE de gran tamaño en hardware Blackwell de consumo, con decodificación especulativa y decodificación multi-token. Su utilidad práctica depende por completo del motor Infernix, de código cerrado en la práctica para este formato, y de la disponibilidad de un volumen n-gram externo de unos 20 GB que no se incluye en el repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con atención híbrida (Gated DeltaNet y atención dispersa), hyper-connections, embeddings por capa (PLE) y torre de visión |
| Parámetros totales | 35 mil millones (modelo base Qwen4-35B-A3B) |
| Parámetros activos | 3 mil millones (MoE) |
| Longitud de contexto | 32.768 tokens en las pruebas del autor (`--max-context 32768`); máximo no disponible |
| Tipos de cuantización | FP8 para pesos del modelo principal y expertos; INT8 para KV cache; drafters recuantizados; cabezas en copias de 2 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.infernix` (formato propietario del motor Infernix, dos ficheros de 32 GB y 8,11 GB) |
| Tamaño del repositorio | 40,2 GB |
| Motor requerido | Infernix release windows-2026.12.11 (`main` en `3c059182d`) o posterior |
| Hardware de referencia | NVIDIA RTX 5090 (Blackwell, `sm_120a`, 32 GB) |
| Volumen n-gram externo | 20.480.462.848 bytes (tabla Qwen FP8), no incluido en el repositorio |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un MoE multimodal de Qwen con 35 mil millones de parámetros totales y 3 mil millones activos por token. La arquitectura combina capas de atención Gated DeltaNet con atención dispersa, hyper-connections y embeddings por capa que consultan una tabla n-gram de 160.003.584 filas. Incorpora una torre de visión para entrada image-text-to-text y un drafter MTP (multi-token prediction) para decodificación especulativa. El fine-tune Swift de UkisAI modifica las proyecciones de atención (Gated DeltaNet y atención dispersa) con valores BF16 propios, mientras que expertos enrutados, router, expertos compartidos, hyper-connections y torre de visión conservan los bytes del checkpoint de Qwen; la tabla n-gram es idéntica byte a byte a la de Qwen.

La conversión a formato Infernix es bit-exacta para el modelo principal y la torre de visión: cada peso se almacena sin cambios. Solo los drafters, que proponen tokens para que el modelo los verifique, se recuantizan. El artefacto integra en dos ficheros el modelo de texto, el drafter MTP, el drafter DFlash2 de RadixArk, la torre de visión, una cabeza de propuesta para `--lm-head-draft` y copias de 2 bits de las cabezas. Los 30 GiB de expertos enrutados en FP8 no caben en la VRAM de la tarjeta junto al resto del modelo, por lo que residen en RAM o SSD detrás de una caché de expertos en VRAM. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo de pensamiento eficiente: el fine-tune Swift genera menos tokens de razonamiento que el modelo base, según UkisAI.
- Entrada multimodal image-text-to-text mediante torre de visión integrada.
- Decodificación especulativa con drafter MTP y drafter DFlash2 de RadixArk.
- Decodificación multi-token (MTP) para acelerar la generación.
- Cabeza de propuesta para `--lm-head-draft`, orientada a mejorar la aceptación especulativa.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Inferencia local de un MoE de 35B en una RTX 5090: el artefacto permite ejecutar el modelo completo en una GPU de consumo de 32 GB gracias al offload de los 30 GiB de expertos FP8 a RAM con caché en VRAM. Adecuado para desarrolladores que quieren probar un MoE grande sin acceso a A100 o H100.
- Razonamiento con presupuesto de tokens reducido: el fine-tune Swift genera menos tokens de pensamiento que el base, lo que reduce latencia y coste por consulta en tareas de razonamiento encadenado donde la longitud del razonamiento importa.
- Procesamiento de documentos con imagen y texto: la torre de visión integrada permite tareas image-text-to-text, como extracción de información de capturas, diagramas o formularios escaneados, en un único modelo.
- Prototipado de pipelines especulativos: la inclusión de drafter MTP, drafter DFlash2 y cabeza de propuesta `--lm-head-draft` sirve para evaluar técnicas de decodificación especulativa sobre un MoE real en hardware Blackwell.
- Evaluación de recetas de cuantización bit-exacta: el artefacto y su `conversion.json` documentan por tensor la conversión, útil para investigadores que estudian el impacto de preservar pesos frente a recuantizar drafters.
- Despliegue de un asistente conversacional con contexto de 32.768 tokens: suficiente para conversaciones multi-turno largas o documentos extensos en una sola GPU, con KV cache en INT8 para ajustar el uso de VRAM.
- Investigación sobre alineación y rechazo: el sidecar opcional `ablation/refusal-cut-v1-qwen4-35b-a3b` permite comparar el comportamiento del modelo con y sin un corte de rechazo, útil en estudios de seguridad y alineación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que UkisAI publica método y benchmarks del fine-tune Swift en su propia card, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM: en las pruebas del autor con `--max-context 32768` y KV cache INT8, la caché de expertos retuvo 8.543 de los 10.240 expertos (3,0 MiB cada uno) en una RTX 5090 de 32 GB.
- GPU recomendada: NVIDIA RTX 5090 (Blackwell, `sm_120a`, 32 GB). Otras tarjetas no han sido probadas según el autor.
- RAM: necesaria para alojar los expertos FP8 no residentes en VRAM (aproximadamente 30 GiB de expertos enrutados) y, opcionalmente, el volumen n-gram de 20,48 GB si se mantiene en memoria con `--ngram-residency`.
- Almacenamiento: se recomienda NVMe tanto para los ficheros del artefacto (40,2 GB) como para el volumen n-gram (20,48 GB), ya que el motor puede leerlos desde SSD.
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GB con offload de expertos a RAM. No se ha verificado en otras GPU de consumo.
- Opciones de despliegue: exclusivamente el motor Infernix (C++/CUDA) en versión windows-2026.12.11 o posterior. No hay soporte para vLLM, llama.cpp, Ollama ni TGI en el formato `.infernix`.
- Herramienta de planificación: `infernix-serve --plan plan.json` informa qué cabe en la máquina del usuario.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato y motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift Qwen4-35B-A3B FP8 Infernix (este artefacto) | 35B totales, 3B activos | 32.768 en pruebas | `.infernix`, motor Infernix | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B-FP8-Infernix | 35B totales, 3B activos | no disponible | `.infernix`, motor Infernix | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | safetensors y otras | no disponible | Hugging Face |
| Swift Qwen4-35B-A3B (FP8) de UkisAI | 35B totales, 3B activos | no disponible | FP8, ecosistema estándar | no disponible | Hugging Face |

El artefacto se distingue de sus alternativas por el formato propietario y el offload de expertos, no por capacidades del modelo. Frente al checkpoint de UkisAI, pierde portabilidad pero gana la posibilidad de ejecutarse en una RTX 5090. Frente al artefacto de Qwen del mismo autor, la diferencia es el fine-tune Swift y sus proyecciones de atención propias.

## Limitaciones y advertencias

- Dependencia total del motor Infernix: el formato `.infernix` no es estándar y requiere una versión concreta del motor (windows-2026.12.11 o posterior). No se puede cargar en vLLM, llama.cpp, Ollama ni TGI.
- El volumen n-gram no está incluido: el artefacto necesita un fichero externo de 20,48 GB (tabla Qwen FP8) y está vinculado a él. Sin ese volumen, el modelo no funciona.
- Hardware no verificado: solo se ha probado en RTX 5090 con `sm_120a`. Otras GPU, incluidas A100 y H100, no han sido testadas según el autor.
- Trabajo de hobby con advertencia explícita de IA: el autor indica que el artefacto, la receta, el motor y buena parte de la card se hicieron con IA y que es probable que no estén completos ni sean exactos.
- Cero adopción: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción.
- Idiomas no documentados: no se especifican los idiomas soportados, lo que impide evaluar su comportamiento en castellano.
- Sesgos y alucinaciones: no hay información específica sobre sesgos del fine-tune Swift ni sobre tasas de alucinación; el modelo base Qwen4-35B-A3B tampoco los documenta en la información disponible.
- Dependencia de RAM y NVMe: el rendimiento real depende de la velocidad de la RAM y del SSD, ya que los expertos se leen fuera de VRAM; no se publican cifras de latencia ni throughput.
- Licencia Apache 2.0: permite uso comercial, pero el motor Infernix y el volumen n-gram tienen sus propias condiciones, no detalladas en la información proporcionada.
- Sidecar de corte de rechazo: su uso altera el comportamiento de seguridad del modelo y debe evaluarse antes de cualquier despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wallawalla47/Swift-Qwen4-35B-A3B-FP8-Infernix
- Modelo base del fine-tune: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Checkpoint FP8 de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-FP8
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Artefacto equivalente sobre Qwen base: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-FP8-Infernix
- Volumen n-gram Qwen FP8: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-FP8-Infernix/blob/main/Qwen4-35B-A3B-FP8-Infernix.ngram
- Volumen n-gram BF16 P12: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Infernix/blob/main/Qwen4-35B-A3B-BF16-P12.ngram
- Artefacto NVFP4 con volumen RadixArk: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Infernix
- Drafter DFlash2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
