# wclin/DenSpark2

## Resumen

DenSpark2 es un modelo derivado de Qwen4-35B-A3B (arquitectura Mixture-of-Experts, 35B de parámetros totales y 3B activos) publicado por el usuario wclin el 21 de diciembre de 2026. Se distribuye como un único archivo GGUF de 35,18 GB (≈32,8 GiB) en cuantización Unsloth UD-Q4_K_M, al que se han fusionado cuatro adaptadores LoRA de terceros: LPFchan v3.2 (corrección de chino tradicional), Pi-Agent v4 (refuerzo de tool calling para agentes de código), Baguvics langleak-fix v1.0 (corrección de fugas de idioma) y el oficial Harness Adapter de Hugging Face (optimización de longitud de salida y eficiencia de llamadas a herramientas).

El problema que aborda es práctico: sus predecesores (DenSpark y la familia Qwen4 GGUF sin ajustar) presentaban fugas de idioma en contextos de chino tradicional, llamadas redundantes a herramientas en entornos IDE y, según la ficha del autor, una pérdida total del comportamiento de razonamiento tras el proceso de fusión. DenSpark2 afirma haber restaurado la retención de razonamiento al 100% y reducir un 19–25% los tokens de salida, además de un 19–33% las llamadas a herramientas, según su propio banco de 10 casos.

Es relevante porque demuestra el patrón de "LoRA baking" sobre GGUF: obtener un artefacto de despliegue único, sin pilas de adaptadores en tiempo de ejecución, con etiquetas think funcionales y un contexto declarado de 1.048.576 tokens. Incluye además el codificador visual `mmproj-F16.gguf` (857,6 MiB), aunque el autor declara que la multimodalidad no ha sido validada en su banco (es solo texto).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4exp (MoE híbrido: 41 bloques, 256 expertos con 8 activos más experto compartido, atención Gated-DeltaNet combinada con atención completa cada 4 capas, indexador disperso top_k=2048, Hyper-Connection y cabeza de borrador MTP de 1 capa) |
| Parametros totales | 56.376.690.560 (según metadatos del Hub) |
| Parametros activos | 3B (denominación A3B del modelo base; dato no desglosado en la información disponible) |
| Longitud de contexto | 1.048.576 tokens (declarada en la tarjeta) |
| Tipos de cuantizacion | GGUF Q4_K (`file_type=15`), calibración imatrix de Unsloth (632 entradas / 93 fragmentos); mmproj en F16 |
| Idiomas soportados | No disponible de forma explícita; la tarjeta menciona chino tradicional, corrección de chino simplificado y evitación de fugas a inglés |
| Licencia | Apache-2.0 (los cinco componentes que lo integran también son Apache-2.0) |
| Formato de pesos | GGUF (`DenSpark2.gguf`, 35.184.586.816 bytes, 912 tensores, SHA-256 `1c28f249475d79e5b9484f0c38536e6f34106e6f7f554e06eba0b132dd7ca3e1`); codificador visual `mmproj-F16.gguf` (899.283.200 bytes, SHA-256 `3805de49141d2695d7d399ec67766b9f9d9b5f7b00050c1f3e78b3793be77ac6`) |

Otros datos de la tarjeta: plantilla de chat Jinja embebida (≈11,6 KB, se aplica automáticamente con `llama.cpp --jinja`) y parámetros de muestreo recomendados temp=1.0, top_k=20, top_p=0.95.

## Arquitectura y entrenamiento

DenSpark2 no es un entrenamiento desde cero, sino una fusión quirúrgica de cuatro LoRA sobre la cuantización UD-Q4_K_M de `unsloth/Qwen4-35B-A3B-GGUF`. La arquitectura subyacente es un transformer MoE con atención híbrida: la mayoría de capas usan Gated-DeltaNet (atención lineal recurrente) y cada cuatro capas se intercala atención completa; el enrutamiento disperso emplea 256 expertos con 8 activos más un experto compartido, e incorpora un indexador disperso con top_k=2048, Hyper-Connection y una cabeza MTP (multi-token prediction) de una capa que actúa como borrador para decodificación especulativa.

Los cuatro adaptadores fusionados son: LPFchan `Qwen4-35B-A3B-Multilingual-Fix-LoRA` v3.2 (modifica solo `output.weight` para eliminar caracteres simplificados en salidas en chino tradicional), `jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA` v4 (tensores de atención, Gated-DeltaNet y MLP de experto compartido, orientado a tool calling en agentes de código), `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` v1.0 (130 tensores para reducir fugas a inglés) y `harness-hub/Qwen4-35B-A3B-pi-adapted` (40 tensores de atención, adaptador oficial de HF).

Este último se entrenó según la tarjeta con GRPO multi-esfuerzo (niveles LOW, HIGH y XHIGH con límites de 8k/16k/32k tokens) y una variante Dr. GRPO que elimina defectos de normalización estándar, con una función de penalización sobre el número de llamadas a herramientas. No se informa del volumen de tokens de entrenamiento original del modelo base, de la composición del dataset ni de si hubo RLHF o DPO en Qwen4-35B-A3B. Los LoRA solo tocan tensores del modelo de texto, de modo que el codificador visual `mmproj` es idéntico byte a byte al del repositorio DenSpark oficial.

## Capacidades

- Generación de texto y razonamiento con etiquetas think restauradas: el autor mide un 100% de retención de comportamiento de razonamiento frente al 0% de DenSpark.
- Soporte de tool calling y function calling reforzado para agentes de código; el adaptador Pi-Agent v4 está orientado a integración con IDE y el Harness Adapter reduce un 19–33% el número de llamadas a herramientas.
- Razonamiento multi-paso y uso en pipelines de agentes (la tarjeta indica que esta versión está pensada para "pi agent"; existe una variante separada para opencode, `wclin/denspark_opencode`).
- Calidad mejorada en chino tradicional: eliminación de mezcla con simplificado y reducción de fugas a inglés (LoRA LPFchan y Langleak).
- Capacidad multimodal nativa texto, imagen y vídeo en el modelo base, siempre que se cargue `mmproj-F16.gguf`; la tarjeta advierte que no ha sido verificada por el banco del autor.
- Eficiencia de salida: reducción del 19–25% en tokens generados para las mismas tareas, con presupuestos de longitud adaptados por nivel de esfuerzo.
- Plantilla de chat Jinja embebida y configuración de muestreo predefinida, compatible con `llama.cpp --jinja`; el autor la marca como compatible con endpoints.
- Idiomas: no hay lista oficial; la evidencia de la tarjeta se limita a chino tradicional, chino simplificado e inglés.

## Casos de uso

- Asistente de programación dentro de un IDE: el modelo puede recibir el historial de conversación, el contenido de ficheros y la definición de herramientas del editor, y emitir llamadas acotadas gracias al refuerzo Pi-Agent y a la penalización de llamadas excesivas; el menor número de tokens de salida reduce el coste por petición en sesiones largas.
- Agente autónomo de resolución de incidencias (estilo SWE-bench): un bucle de agente con herramientas de shell y de parcheo se beneficia de las etiquetas think activas, que permiten separar planificación de acción, y de la cabeza MTP para acelerar la decodificación en bucles con muchas iteraciones cortas.
- Atención al cliente en chino tradicional: conversaciones multi-turno en tiendas o servicios de Hong Kong y Taiwán donde los modelos genéricos mezclan caracteres simplificados o responden en inglés; los LoRA LPFchan y Langleak atacan directamente ese fallo.
- Procesamiento de documentos con OCR visual: cargando `mmproj-F16.gguf`, el modelo puede transcribir capturas o escaneos y responder preguntas sobre ellos; el decodificador visual coincide con el original, aunque el autor recomienda hacer una prueba de humo propia antes de ponerlo en producción.
- Automatización de terminal y DevOps: el adaptador Harness Adapter se entrenó también sobre Terminal-Bench 2.1 y reduce la verbosidad en comandos y diagnósticos, algo útil en scripts donde la salida se parsea o se registra.
- Asistente interno con requisitos de licencia permisiva: todos los componentes son Apache-2.0, por lo que puede embeberse en productos comerciales con la obligación de conservar avisos de licencia y atribución.
- Despliegue en servicios con endpoint compatible con OpenAI: al ser un GGUF único con plantilla Jinja embebida, puede exponerse desde `llama.cpp server` o vLLM sin gestión de adaptadores, simplificando el empaquetado en contenedores.

## Benchmarks y rendimiento

La información disponible procede únicamente del banco propio del autor (10 casos, texto), no de benchmarks públicos independientes. Se reproduce tal cual, con la advertencia de que es una evaluación autoaplicada.

| Metrica | DenSpark | DenSpark2 | Nota |
|---|---|---|---|
| Retencion de razonamiento | 0% | 100% | Metrica del banco propio del autor |
| Tasa de exito global | 90% (9/10) | 90% (9/10) | Empate |
| Puntuacion media | ~48,5% | 55,3% | Banco propio |
| Concisión en chino tradicional | ~10% | 65% | Banco propio |
| Tokens de salida | Base | -19% a -25% | Cifras de la tarjeta de HF Harness Adapter |
| Llamadas a herramientas | Base | -19% a -33% | Cifras de la tarjeta de HF Harness Adapter |
| SWE-bench Pro (avg@3) | Base | +1,5% | Cifra reportada por la tarjeta de Harness Adapter |
| Terminal-Bench 2.1 (avg@3) | Base | +1,5% | Cifra reportada por la tarjeta de Harness Adapter |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K ni para capacidades de visión.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF pesa ≈32,8 GiB; con caché KV y buffers de cálculo se necesitan aproximadamente 36–40 GiB en Q4_K para contextos moderados, y bastante más para aprovechar los 1.048.576 tokens de contexto declarados (no se publican mediciones concretas).
- GPU recomendadas: GPU de 48 GB o más para el contexto declarado completo (A6000, L40S, A100 40/80 GB, H100). En GPU de 24 GB como la RTX 4090 el modelo no cabe entero en Q4_K y habría que recurrir a descarga parcial a memoria de sistema con fuerte penalización de rendimiento.
- GPU de consumo: cabría en tarjetas de 48 GB (RTX A6000, RTX 6000 Ada) y en configuraciones dual-GPU con tensor split de 24 GB + 24 GB; no en 8, 12 ni 16 GB.
- Opciones de despliegue: `llama.cpp` / `llama-server` con `--jinja` y `--mmproj mmproj-F16.gguf` para la parte visual, Ollama (importando el GGUF), y vLLM o TGI solo si se dispone de la versión no cuantizada del modelo base, ya que el artefacto entregado es GGUF.
- Latencia y throughput: no disponibles. La cabeza MTP de 1 capa permite decodificación especulativa en `llama.cpp`, pero no hay cifras medidas publicadas. Parámetros de muestreo sugeridos por el autor: temp=1.0, top_k=20, top_p=0.95.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenSpark2 (wclin) | 56,4 B totales, 3 B activos | 1.048.576 | Retención de razonamiento 100%, media 55,3% en banco propio | Apache-2.0 | GGUF único + mmproj en HF |
| DenSpark (wclin) | 56,4 B totales, 3 B activos | No disponible | Retención de razonamiento 0%, media ~48,5% en banco propio | Apache-2.0 | GGUF en HF |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 35B totales, 3B activos | No disponible | No disponible | Apache-2.0 | GGUF en HF; referencia de calidad para comparar las fusiones |
| denspark_opencode (wclin) | No disponible | No disponible | No disponible | No disponible | GGUF en HF; variante orientada a opencode |

No se dispone en la información proporcionada de comparaciones con modelos de otras familias ni de resultados reproducibles fuera del banco de 10 casos del autor.

## Limitaciones y advertencias

- La evaluación se basa en un banco propio de 10 casos y en métricas declaradas por el autor; no hay verificación independiente de las cifras de reducción de tokens ni de retención de razonamiento.
- La multimodalidad no está validada: el autor indica explícitamente que su banco es solo texto y recomienda una prueba de humo visual antes de confiar en imágenes o vídeo.
- Riesgo de alucinación: no se reportan mediciones de fidelidad; en tareas de agente con contexto de un millón de tokens el riesgo de citar contenido inexistente o herramientas no definidas es alto y requiere validación de las llamadas en el entorno de ejecución.
- Fugas de idioma: los LoRA atenúan, pero no eliminan, las mezclas de idioma y el paso al inglés en chino tradicional; conviene incluir comprobaciones de idioma en el pipeline.
- Licencia Apache-2.0 permisiva para uso comercial, con obligación de conservar avisos de autoría; no obstante, procede heredar también las condiciones del modelo base Qwen4-35B-A3B y de los cuatro LoRA, todos Apache-2.0 según la tarjeta.
- El artefacto entregado es solo GGUF cuantizado en Q4_K: la calidad nunca puede superar la de esa cuantización y no hay safetensors disponibles en el repositorio para recomputar o fusionar adaptadores.
- El repositorio no declara idiomas oficiales en los metadatos del Hub, por lo que la lista de idiomas debe tratarse como no disponible y verificarse empíricamente.
- La tarjeta tiene 0 likes y 1.079 descargas en el momento de redactar: el grado de adopción y de revisión por la comunidad es bajo.
- La arquitectura qwen4exp (atención híbrida, indexador disperso, Hyper-Connection, MTP) depende de que el motor de inferencia la soporte; versiones antiguas de Ollama, vLLM o TGI pueden no cargarla correctamente.
- El contexto declarado de 1.048.576 tokens no implica que la calidad se mantenga en esa longitud: no se han publicado pruebas de aguja en un pajar ni de degradación a largo plazo.

## Enlaces

- Repositorio del modelo: https://huggingface.co/wclin/DenSpark2
- Modelo predecesor (DenSpark): https://huggingface.co/wclin/DenSpark
- Variante para opencode (denspark_opencode): https://huggingface.co/wclin/denspark_opencode
- Modelo base cuantizado (unsloth/Qwen4-35B-A3B-GGUF): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- LoRA de corrección multilingüe (LPFchan v3.2): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- LoRA de agente de código (Pi-Agent v4): https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- LoRA de corrección de fugas de idioma (Baguvics v1.0): https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Adaptador oficial de harness (harness-hub): https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted
- Paper, blog y demo: no disponibles en la información proporcionada.
