# ruisv/bllm-qwen3.5-2b

## Resumen

bllm-qwen3.5-2b es una compilación nativa y cuantizada de Qwen/Qwen3.5-2B realizada por el autor ruisv para la unidad de procesamiento neuronal (BPU) Nash de D-Robotics, dirigida específicamente a las placas RDK S100 y S100P. No se trata de un checkpoint cargable con `transformers`, sino de un binario BPU compilado (`.hbm`) que se ejecuta íntegramente a través de BLLM, un runtime on-device que habla directamente con la BPU mediante `hbDNN`/`hbUCP`, sin GPU, CUDA ni conexión a la nube.

El modelo base Qwen3.5-2B emplea una arquitectura híbrida: 18 capas de Gated-DeltaNet (atención lineal tipo SSM) combinadas con 6 capas de atención completa, con `head_dim=256`. Esta arquitectura no está cubierta por la toolchain oficial OE-LLM (`libxlm`) de D-Robotics, por lo que esta compilación existe precisamente porque el runtime nativo de BLLM compila el grafo directamente. El artefacto es multimodal (imagen y texto, con torre de visión incluida) y está cuantizado a int8 en pesos (per-channel) e int16 en activaciones (estático, data-free).

La relevancia actual radica en su enfoque de despliegue en el borde: consigue el 100% de utilización de la BPU en el decodificador de texto (`CPU_inference_time_cost == 0`) y una actualización de noviembre de 2026 que reduce el tiempo hasta el primer token entre 6,0 y 6,5 veces para prompts cortos, mediante un grafo de prefill con relleno de cola. El paquete ocupa unos 5,3 GB de `.hbm`, lo que condiciona su encaje en la placa S100 de 12 GB frente a la S100P de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 18 capas Gated-DeltaNet (atención lineal SSM) + 6 capas de atención completa; `head_dim=256` |
| Parametros totales | 2B (heredados del modelo base Qwen/Qwen3.5-2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (`ctx4k`, por defecto) o 512 tokens (`ctx512`, decodificación más rápida) |
| Tipos de cuantizacion | Pesos int8 per-channel; activaciones int16 estáticas (data-free) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | Binario BPU compilado: `.hbm` (modelo de decodificador, grafo de prefill, torre de visión), más `embed_tokens.bin`, `tokenizer.json` y `model.json` |
| Hardware objetivo | D-Robotics RDK S100 (`s100/`, march `nash-e`, J6E, 80 TOPS, 12 GB) y RDK S100P (`s100p/`, march `nash-m`, J6M, 128 TOPS, 24 GB) |
| Modalidad | Imagen + texto (torre de visión, bucket de 320 px, 100 tokens por imagen) |
| Runtime | BLLM (nativo, sin `libxlm`) |
| Utilizacion de BPU | 100% en el decodificador de texto |
| Tamano del repo | 27,8 GB |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer híbrido que intercala 18 capas de Gated-DeltaNet, un mecanismo de atención lineal basado en modelos de espacio de estados (SSM), con 6 capas de atención completa. Esta combinación busca reducir el coste computacional y de memoria del KV cache en secuencias largas manteniendo la capacidad de atención global en puntos clave de la red. El `head_dim=256` es un detalle relevante porque no está soportado por la toolchain oficial de D-Robotics, lo que motivó la compilación nativa con BLLM.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base pasó por RLHF o DPO; estos datos corresponden a Qwen/Qwen3.5-2B y no se detallan en la información proporcionada. La innovación técnica destacable de esta compilación es el grafo de prefill con relleno de cola introducido en la actualización de noviembre de 2026: el prompt se prellena en fragmentos de 32 tokens y la cola que no completa un fragmento se procesa como un único fragmento rellenado, cuyas filas de relleno no alteran el estado recurrente y cuyos K/V se eliminan de la ventana de atención. Esto convierte el tiempo hasta el primer token de un acantilado en una pendiente, con resultados bit-idénticos en cachés y logits cuando el fragmento está completo.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Comprensión de imágenes y respuesta a preguntas sobre ellas (image-text-to-text) mediante la torre de visión integrada.
- Razonamiento multimodal básico: descripción de imágenes, respuesta a preguntas visuales.
- Ejecución de texto sin cargar la torre de visión en memoria (`vision=False`), útil para ahorrar recursos.
- Inferencia completamente on-device, sin GPU, CUDA ni round-trip a la nube.
- Gestión de contexto de hasta 4096 tokens (o 512 en la variante rápida).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de pensamiento (thinking): no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Visión artificial en el borde para robótica: la placa RDK S100/S100P está orientada a robótica (tag `d-robotics`), y el modelo puede procesar imágenes de cámara y responder preguntas en lenguaje natural sobre la escena sin depender de la nube, gracias a la torre de visión de 100 tokens por imagen.
- Asistente conversacional embebido en dispositivos: con contexto de 4096 tokens y decodificación 100% en BPU, puede gestionar diálogos multi-turno en inglés o chino en un dispositivo alimentado por batería.
- Inspección visual de calidad en línea de producción: el modelo puede describir defectos o responder preguntas sobre imágenes capturadas por la cámara del dispositivo, con latencia local y sin enviar datos a servidores externos.
- Interacción humano-máquina en entornos sin conectividad: al no requerir cloud round-trip, es adecuado para aplicaciones en campo, vehículos o instalaciones industriales aisladas.
- Procesamiento de documentos con imagen y texto: puede extraer información de capturas o fotografías y responder preguntas sobre su contenido, con la ventaja de privacidad que supone el procesamiento local.
- Prototipado rápido en placas RDK: el paquete incluye variantes `ctx512` y `ctx4k` para distintos compromisos de latencia y capacidad, lo que facilita ajustar el despliegue según la aplicación.
- Aplicaciones de bajo consumo con prompts cortos: la mejora de prefill reduce el tiempo hasta el primer token de 2,37 s a 0,36 s en un prompt de 31 tokens en `s100p/ctx4k`, lo que hace viable la interacción conversacional ágil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye datos de rendimiento de la compilación:

| Metrica | s100p/ctx4k | s100p/ctx512 | s100/ctx4k | s100/ctx512 |
|---|---|---|---|---|
| Prompt de 31 tokens, antes → después | 2,37 s → 0,36 s | 2,05 s → 0,34 s | 2,36 s → 0,36 s | 2,05 s → 0,34 s |
| `prefill_min_tail` | 5 | 6 | 5 | 6 |
| Fragmento completo de 32 tokens (grafo) | 331 → 337 ms | 301 → 308 ms | 331 → 336 ms | 302 → 308 ms |
| Top-1 del siguiente token, con relleno vs por pasos | 64/64 | 63/64 | 64/64 | 63/64 |
| Primer token de respuesta, 12 chats | 12/12 | 12/12 | 12/12 | 12/12 |

Medido en una RDK S100P (las builds `s100/` también se ejecutan allí). Donde el fragmento está completo, el nuevo grafo produce cachés y logits bit-idénticos a los anteriores.

## Requisitos de hardware

- VRAM/RAM: el paquete ocupa aproximadamente 5,3 GB de `.hbm`. En la RDK S100 (12 GB de RAM) debe encajar junto con un carveout ION normal, aunque no se ha probado en esa placa; la opción de bajo riesgo allí es la build de 0,8B (~2,2 GB). La S100P dispone de 24 GB.
- GPU: no aplica; el modelo se ejecuta en la BPU Nash de D-Robotics, sin GPU ni CUDA.
- Placas compatibles: RDK S100 (march `nash-e`, J6E, 80 TOPS, 1 núcleo BPU) y RDK S100P (march `nash-m`, J6M, 128 TOPS, 1 núcleo BPU). Un `.hbm` solo carga en su propio tier; `nash-p` (J6P, 4 núcleos BPU) corresponde a la RDK S600 y no está incluido.
- Cabe en GPU de consumo: no aplica.
- Despliegue: runtime BLLM, instalable mediante `conda install -c https://mirrors.ruis.ai/conda -c conda-forge bllm`. Requiere `sw >= 4.0.5` y un carveout ION ampliado (`hb_switch_ion.sh balanced` más reinicio).
- Latencia: primer token en torno a 0,34–0,36 s para prompts cortos tras la actualización; fragmento de prefill de 32 tokens en 301–337 ms según la variante. El throughput de decodificación no se detalla numéricamente, pero se indica que `ctx512` decodifica más rápido que `ctx4k` porque un KV window mayor cuesta más tráfico DDR por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bllm-qwen3.5-2b (este) | 2B | 4096 / 512 | `.hbm` para BPU Nash | apache-2.0 | Hugging Face, requiere RDK S100/S100P |
| bllm-qwen3.5-0.8b | 0,8B | no disponible | `.hbm` para BPU Nash | no disponible en la información | Hugging Face (ruisv/bllm-qwen3.5-0.8b) |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | safetensors (transformers) | apache-2.0 | Hugging Face |

La comparación con alternativas de propósito general no está disponible en la información proporcionada, ya que este artefacto es un binario específico de hardware y no un checkpoint estándar.

## Limitaciones y advertencias

- No es un checkpoint cargable con `transformers`: es un binario BPU compilado, por lo que no existe Inference API ni widget en la página de Hugging Face.
- Solo se ejecuta en RDK S100 o S100P con la carpeta correspondiente al march correcto; un `.hbm` no carga en otro tier de SoC.
- El presupuesto de memoria en la S100 (12 GB) es ajustado para los 5,3 GB del paquete; el encaje no se ha probado en esa placa.
- Idiomas limitados a inglés y chino; no se declara soporte de castellano.
- Contexto máximo de 4096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Riesgo de alucinación: no se documenta en la información proporcionada, pero es inherente a los modelos de lenguaje; conviene validar salidas en producción.
- Sesgos conocidos: no disponible en la información proporcionada.
- Requiere software `>= 4.0.5` y un carveout ION ampliado con reinicio; sin ello el modelo no arranca correctamente.
- La licencia apache-2.0 permite uso comercial, pero las condiciones del runtime BLLM y de la toolchain de D-Robotics deben verificarse por separado.
- El rendimiento de la torre de visión está limitado a un bucket de 320 px y 100 tokens por imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruisv/bllm-qwen3.5-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Runtime BLLM: https://github.com/ruisv/bllm
- Model zoo y metodología de compilación: https://github.com/ruisv/bllm-model-zoo
- Build de 0,8B: https://huggingface.co/ruisv/bllm-qwen3.5-0.8b
- Documentación de despliegue (`docs/LLM_ONBOARD.md`): https://github.com/ruisv/bllm/blob/main/docs/LLM_ONBOARD.md
- Repositorio de conda: https://mirrors.ruis.ai/conda
