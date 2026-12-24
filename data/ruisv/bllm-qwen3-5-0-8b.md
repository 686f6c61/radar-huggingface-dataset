# ruisv/bllm-qwen3.5-0.8b

## Resumen

`ruisv/bllm-qwen3.5-0.8b` es una compilación cuantizada y verificada en placa del modelo multimodal Qwen3.5-0.8B de Alibaba para la NPU (BPU) Nash de D-Robotics, distribuida a través del runtime BLLM. No es un checkpoint cargable con `transformers`, sino un binario compilado (`.hbm`) con pesos en int8 y activaciones en int16, pensado para ejecutarse íntegramente en el dispositivo sin GPU, CUDA ni conexión a la nube.

El modelo base emplea una arquitectura híbrida: 18 capas Gated-DeltaNet (SSM con atención lineal) y 6 capas de atención completa, con torre de visión incluida y soporte de entrada imagen + texto. Esta combinación no está cubierta por la cadena de herramientas oficial OE-LLM (`libxlm`) de D-Robotics, por lo que el valor de este repositorio radica en el runtime nativo BLLM, que compila el grafo directamente para la BPU y alcanza un 100 % de utilización de la BPU en el decodificador de texto.

Es relevante dentro del ecosistema de IA en el borde (edge): ofrece un VLM de menos de mil millones de parámetros ejecutable en placas RDK S100 y S100P con contexto de hasta 4096 tokens, en dos variantes de compilación diferenciadas por tier de SoC (Journey-6 J6E y J6M). La actualización de diciembre de 2026 fusionó los grafos de prefill y decode en un único `.hbm`, reduciendo un 38 % la memoria de BPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 18 capas Gated-DeltaNet (SSM con atención lineal) + 6 capas de atención completa; torre de visión incluida |
| Parametros totales | 0.8B (modelo base Qwen3.5-0.8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (`ctx4k`) o 512 tokens (`ctx512`) |
| Tipos de cuantizacion | int8 por canal (pesos) / int16 estático data-free (activaciones) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binario compilado BPU `.hbm` (no cargable con transformers); tokenizer.json y embed_tokens.bin |
| Hardware objetivo | D-Robotics RDK S100 (J6E, 80 TOPS, march nash-e) y RDK S100P (J6M, 128 TOPS, march nash-m) |
| Modalidad | Texto e imagen (línea de pipeline image-text-to-text) |
| Runtime | BLLM (nativo, sin libxlm) |
| Torre de vision | Bucket 320 px, 100 tokens por imagen |
| Requisitos de software | bllm >= 0.4.2 (recomendado >= 0.11), firmware sw >= 4.0.5, carveout ION ampliado |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B combina 24 capas en total: 18 capas Gated-DeltaNet, un estado recurrente con atención lineal tipo SSM, y 6 capas de atención completa clásica. Este híbrido reduce el coste computacional del contexto largo respecto a un transformer denso, si bien la `head_dim=256` y la atención lineal hacen que la arquitectura no sea compatible con la cadena oficial `libxlm` de D-Robotics. La información disponible no detalla los datos de entrenamiento (número de tokens, composición del dataset) ni si hubo RLHF/DPO.

La innovación destacable de este repositorio es la parte de compilación: los grafos de decode y prefill se compilan directamente para la BPU Nash y se fusionan en un único `model.hbm` que comparte pesos entre ambos grafos. Según el autor, esto reduce el tamaño de texto en disco de 1,70 a 0,93 GB y la memoria de BPU de 2,1 a 1,3 GiB (texto) o de 2,5 a 1,8 GiB (texto + imagen), sin requerizar y con salidas idénticas bit a bit en las pruebas realizadas. El tiempo de carga baja de 3,2 a 2,3 s, y las versiones de bllm 0.11.0 en adelante incorporan kernels de prefill en CPU más rápidos (primer token en 4,00 s en lugar de 6,18 s para prompts de 400–800 tokens en `s100p/ctx4k`).

## Capacidades

- Generación de texto en inglés y chino, con modo de razonamiento disponible en el modelo base Qwen3.5.
- Comprensión de imágenes: descripción, respuesta a preguntas sobre una fotografía (bucket 320 px, hasta 100 tokens por imagen).
- Modo texto puro sin cargar la torre de visión en memoria (`vision=False`).
- Conversación multiturno mediante la función `chat` del runtime BLLM.
- Decodificación greed (referencia de pruebas del autor con log-probabilidades).
- Ejecución completamente en dispositivo: inferencia nativa en BPU sin GPU/CUDA ni ida y vuelta a la nube.
- Gestión de contexto configurable entre 4096 y 512 tokens según el binario elegido.

No se documentan en la información disponible capacidades de tool calling, function calling ni uso de agentes.

## Casos de uso

- Inspección visual en robótica embebida: preguntas en lenguaje natural sobre la imagen de una cámara integrada (por ejemplo, "¿qué hay en esta estantería?") ejecutadas íntegramente en la placa RDK, sin latencia de red ni dependencia de la nube.
- Asistencia de accesibilidad en dispositivos sin conexión: descripción de fotografías o escenas para usuarios con discapacidad visual mediante el modo imagen + texto con 100 tokens por imagen.
- Copiloto local de comandos o documentación: respuestas de texto en contexto corto (`ctx512`) con decodificación más rápida que `ctx4k`, en un terminal o panel de operador cuyo prompt cabe en unas 512 fichas.
- Procesado de documentos breves bilingüe inglés/chino: extracción de información y respuesta a preguntas sobre tarjetas, etiquetas o formularios sencillos, aprovechando el contexto de 4096 tokens.
- Prototipado de VLM en el borde sin GPU: experimentación con arquitecturas SSM híbridas sobre BPU Nash mediante el código abierto del runtime BLLM y del zoo de modelos.
- Aplicaciones industriales en red aislada: despliegue en fábricas o vehículos donde la política de datos prohíbe salir a Internet, con el modelo ejecutándose en 1,3–1,8 GiB de memoria de BPU tras la carga.
- Evaluación comparativa de cuantización int8/int16: referencia reproducible con salidas bit a bit idénticas entre versiones para validar actualizaciones del runtime o cambios de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K ni similares) en la información disponible.

Sí constan datos de rendimiento operativo del artefacto compilado, medidos en una RDK S100P:

| Metrica | Valor |
|---|---|
| Grafos de texto en disco (por carpeta) | 1,70 GB → 0,93 GB tras la fusión |
| Memoria de BPU, solo texto | 2,1 GiB → 1,3 GiB (`ctx4k`); 1,7 → 1,0 GiB (`ctx512`) |
| Memoria de BPU, texto + imagen | 2,5 GiB → 1,8 GiB (`ctx4k`); 2,2 → 1,4 GiB (`ctx512`) |
| Tiempo de carga, solo texto | 3,2 s → 2,3 s (`s100p/ctx4k`) |
| Primer token (prompt 400–800 tokens, `s100p/ctx4k`) | 4,00 s (bllm 0.11.0) frente a 6,18 s antes |
| Utilizacion de BPU (decodificador de texto) | 100 % (`CPU_inference_time_cost == 0`) |

## Requisitos de hardware

- El modelo **no se ejecuta en GPU**: requiere una placa D-Robotics RDK S100 (SoC J6E, 80 TOPS, 1 núcleo BPU, 12 GB) o RDK S100P (SoC J6M, 128 TOPS, 1 núcleo BPU, 24 GB).
- Cada carpeta del repositorio corresponde a un march de compilación: `s100/` para nash-e (J6E) y `s100p/` para nash-m (J6M). Un `.hbm` solo carga en su propio tier.
- Memoria de BPU necesaria: 1,3 GiB (texto) o 1,8 GiB (texto + imagen) en `ctx4k`; 1,0 / 1,4 GiB en `ctx512`.
- Software: BLLM vía conda (`conda install -c https://mirrors.ruis.ai/conda -c conda-forge bllm`), firmware sw >= 4.0.5 y carveout ION ampliado (`hb_switch_ion.sh balanced` + reinicio).
- Despliegue: únicamente mediante el runtime BLLM; no hay integración con vLLM, llama.cpp, Ollama ni TGI, ni Inference API en Hugging Face.
- Latencia estimada: primer token en 4,00 s para prompts de 400–800 tokens en `s100p/ctx4k`; carga de 2,3–2,4 s. No se publican tasas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ruisv/bllm-qwen3.5-0.8b | 0.8B | 4096 / 512 tokens | BPU Nash (RDK S100 / S100P) | Apache-2.0 | Repo HF + runtime BLLM |
| ruisv/bllm-qwen3.5-2b | 2B (por el nombre del repo) | No disponible | BPU Nash (mismo runtime) | Apache-2.0 (no verificado en esta búsqueda) | Repo HF + runtime BLLM |
| ruisv/bllm-qwen3.5-4b | 4B (por el nombre del repo) | No disponible | BPU Nash (mismo runtime) | Apache-2.0 (no verificado en esta búsqueda) | Repo HF + runtime BLLM |
| Qwen/Qwen3.5-0.8B | 0.8B | No disponible | GPU/general (formato transformers) | Apache-2.0 | Repo HF del modelo base |

## Limitaciones y advertencias

- Solo admite inglés y chino; no hay soporte documentado para castellano ni otras lenguas.
- La ventana de contexto está limitada a 4096 tokens como máximo (`ctx4k`); `ctx512` reduce aún más el espacio disponible.
- No es un checkpoint estándar de Hugging Face: no se puede cargar con `transformers` ni con herramientas genéricas de inferencia; requiere BLLM y una placa RDK concreta.
- Un `.hbm` compilado para un march no carga en otro (por ejemplo, `s100/` en una S100P).
- El mensaje de fallo de carga del runtime puede etiquetar mal el march; hay que leerlo del propio `.hbm` (`hbdk4.compiler.hbm_extract_desc` o la cadena `nash-x`).
- No hay resultados de benchmarks publicados en la información disponible, por lo que el rendimiento de razonamiento frente a modelos de tamaño similar no está verificado.
- Riesgo de alucinación no evaluado: no se han publicado mediciones de precisión ni de sesgos.
- Uso comercial permitido por la licencia Apache-2.0, pero la compilación concreta está ligada a hardware y runtime específicos, lo que condiciona la portabilidad.
- El repositorio muestra 0 descargas y 0 likes: es un artefacto reciente y con poca validación por la comunidad.
- El tamaño del repositorio (15,5 GB) es mucho mayor que lo necesario para un único despliegue, ya que incluye las cuatro variantes de carpeta.

## Enlaces

- Repositorio del modelo: https://huggingface.co/ruisv/bllm-qwen3.5-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Runtime BLLM: https://github.com/ruisv/bllm
- Zoo de modelos BLLM (metodología y datos de aceptación): https://github.com/ruisv/bllm-model-zoo
- Variantes de la familia: https://huggingface.co/ruisv/bllm-qwen3.5-2b y https://huggingface.co/ruisv/bllm-qwen3.5-4b
- Mirror conda: https://mirrors.ruis.ai/conda
