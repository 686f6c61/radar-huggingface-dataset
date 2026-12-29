# Trecto/ThinkingCap-Qwen4-35B-A3B-BCQ

## Resumen

ThinkingCap-Qwen4-35B-A3B-BCQ es una cuantización en formato BCQ v3.0 del modelo bottlecapai/ThinkingCap-Qwen4-35B-A3B, un modelo de arquitectura MoE (Mixture of Experts) de Qwen4 con 35B de parámetros totales y 3B activos. Ha sido creada por el usuario Trecto y está específicamente optimizada para ejecutarse en la GPU AMD BC-250, una tarjeta con 16 GB de VRAM de memoria unificada. No es un GGUF estándar, sino un formato propietario denominado BCQ v3.0 que funciona exclusivamente en el runtime PreonStar (p36).

El modelo base ThinkingCap es un ajuste fino del Qwen4-35B-A3B que, según el diff de tensores documentado, modifica únicamente las proyecciones de atención (q/k/v/o), las proyecciones de entrada y salida de GatedDeltaNet y los expertos compartidos, dejando intactos los 256 expertos enrutados en 40 capas, los routers, las normas, la tabla de embeddings, el lm_head, las conexiones hiper-conexión y la tabla PLE. También conserva la cabeza MTP (multi-token prediction) original sin retrenar.

Es relevante porque demuestra que el modelo puede ejecutarse íntegramente en una GPU de gama de entrada de segunda generación (AMD BC-250) con 11,81 GiB de memoria residente, alcanzando entre 96 y 112 tokens por segundo en decodificación y soporte de contexto de hasta ~128K tokens de forma segura. Además, el modelo tiene capacidades multimodales (imagen-texto-a-texto), lo que lo convierte en una opción interesante para entornos de desarrollo con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en Qwen4-35B-A3B |
| Parametros totales | 20.480.458.752 (~20.5B, según metadatos del Hub) |
| Parametros activos | ~3B (nomenclatura A3B del modelo base) |
| Longitud de contexto | ~128K context seguro con Q8/Q4 en BC-250 (16 GB) · ~180K con Q4/Q4 (MTP desactivado) |
| Tipos de cuantizacion | BCQ v3.0 (formato propietario, no GGUF); incluye cuantización bucketed head (q8r para filas activas, nf4b para frías) |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | BCQ v3.0 (nativo PreonStar); safetensors por expertos en `experts/`; tabla PLE en `ple/`; tronco, cabeza y MTP en safetensors raíz |

## Arquitectura y entrenamiento

El modelo base ThinkingCap-Qwen4-35B-A3B es un transformer MoE con 35B de parámetros totales y ~3B activos por token, integrando además arquitectura híbrida con atención estándar y GatedDeltaNet. La cuantización BCQ de Trecto manipula los pesos del modelo base sin retrenar: según el tensor diff documentado, las proyecciones de atención q/k/v/o, las proyecciones in/out de GatedDeltaNet y el experto compartido muestran cambios de hasta 0,25 % relativo, mientras que los 256 expertos enrutados en 40 capas, routers, normas, hiper-conexiones, lm_head, embed_tokens y las tablas PLE n-gram permanecen idénticos al modelo Qwen4 original.

La cuantización utiliza una estrategia de "bucketed head" que mantiene 72.791 filas calientes en formato q8r (28.193 filas que concentran el 99,5 % de la masa del eval6 de ThinkingCap más 44.598 filas para el 99,5 % de la masa en un set de calibración de Wikipedia en 20 idiomas) y envía las 175.529 filas frías a nf4b. Los resultados medidos con el evaluador torch indican que esta estrategia mantiene un KL de evaluador torch de 0,0663 y un top-1 del 92,93 % frente al maestro BF16, dentro del ruido de la versión completa con cabeza q8r.

La tabla PLE (probabilistic lookup embedding) está ensamblada con mmap en el host (20,27 GiB en Q8_0), mientras que los pesos del tronco y los expertos residen en VRAM (11,81 GiB residentes). La cabeza MTP se mantiene intacta respecto a Qwen4, lo que reduce su efectividad en ThinkingCap (la decodificación especulativa con MTP añade ~16 % sobre decodificación normal, frente a ~44 % en el modelo base).

## Capacidades

- Generación de texto y conversación multi-turno con soporte de contexto largo (~128K tokens seguro en BC-250).
- Capacidades de razonamiento, matemáticas y generación de código (la tabla de calidad muestra dominios evaluados de tools, agentic_code, math y chat).
- Capacidades multimodales de imagen-a-texto: el pipeline es `image-text-to-text` y utiliza un `mmproj` opcional (mmproj-Qwen4-35B-A3B-q6r.safetensors o q8r.safetensors) que se puede descargar por separado y reutilizar entre repositorios BCQ de Qwen4.
- Soporte multilingüe amplio: inglés, chino, portugués, español, japonés, coreano, ruso, árabe y otros.
- Compatible con modo MTP (multi-token prediction) via `--mtp-draft` y `--mtp-margin`, aunque con menor aceptación de borradores que el modelo base.
- Integración con el runtime PreonStar (`p36`) vía API compatible con OpenAI, con servidor (`./p36-server`) y benchmark (`./p36-bench`).
- No se especifica explícitamente soporte de tool calling ni function calling en la información disponible; el dominio "tools" aparece en la evaluación de calidad pero no hay declaración de capacidades de agente multi-paso.

## Casos de uso

- Asistente de código local en un PC con GPU AMD BC-250: el modelo se ejecuta con 11,81 GiB de VRAM y alcanza 110-112 t/s en decodificación con MTP, permitiendo un asistente interactivo de código sin conexión a la nube.
- Atención al cliente multilingüe: con contexto seguro de ~128K tokens y capacidad de conversación multi-turno, puede gestionar hilos largos de soporte en español, inglés, portugués, chino o árabe.
- Análisis de documentos con imágenes: el pipeline image-text-to-text y el mmproj opcional permiten describir o preguntar sobre capturas, diagramas o documentos escaneados en local.
- Evaluación de modelos en entornos con VRAM limitada: la configuración BCQ permite a investigadores con hardware consumer (BC-250 de 16 GB) ejecutar modelos MoE de 35B con contexto largo, frente a la imposibilidad de cargar el modelo en formato FP16.
- Generación de código en pipelines locales de desarrollo: el dominio `agentic_code` de la evaluación sugiere capacidades de código; puede usarse en un flujo de autocompletado o revisión de código sin salida a internet.
- Razonamiento matemático y resolución de problemas con pasos intermedios: el dominio `math` tiene KL de 0,0734 y top-1 del 94,63 % frente al maestro BF16.
- Despliegue en producción con API compatible con OpenAI mediante `p36-server` en localhost: útil para prototipos de aplicaciones que requieren privacidad de datos y baja latencia.
- Investigación sobre cuantización BCQ y técnicas de bucketed head: el repo documenta tabla de calidad, diferencia entre evaluadores torch y p36, y permite reproducir resultados con `p36-perplexity`.

## Benchmarks y rendimiento

Información disponible en la model card (evaluador `p36-perplexity`, decodificación con q8_0 K / q4_0 V, tokens de asistente del eval6, maestro BF16 ThinkingCap, top-4096):

| Dominio | Tokens | BF16 PPL | BCQ PPL | KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,440 | 1,460 | 0,0323 | 97,09 % | 99,93 % |
| agentic_code | 10.013 | 2,430 | 2,447 | 0,0598 | 92,23 % | 99,53 % |
| math | 14.916 | 1,862 | 1,858 | 0,0734 | 94,63 % | 99,83 % |
| chat | 17.080 | 3,083 | 3,103 | 0,0833 | 89,85 % | 99,72 % |
| All assistant tokens | 47.398 | 2,294 | 2,305 | 0,0694 | 92,68 % | 99,74 % |

Evaluador torch (`bcq_eval6.py`, sin cuantización KV en el runtime), cada paquete frente a su propio maestro:

| Paquete | All-assistant KL | Top-1 |
|---|---:|---:|
| ThinkingCap BCQ | 0,0663 | 92,93 % |
| Qwen4-35B-A3B BCQ v2.0/v3.0 (misma receta) | 0,0671 | 92,79 % |

Bucketed head frente a cabeza completa q8r:

| Métrica | Resultado |
|---|---:|
| eval6 assistant KL, bucket vs full head | 0,0694 vs 0,0694, IC 95 % pareado [−0,0001; 0,0000] |
| KL 7 idiomas vs full head (pt/es/zh/ja/ru/ar/ko) | 0,0021, acuerdo top-1 99,09 % |

Desglose por idioma (KL frente a cabeza completa):

| pt | es | zh | ja | ru | ar | ko |
|---:|---:|---:|---:|---:|---:|---:|
| 0,0015 | 0,0010 | 0,0034 | 0,0017 | 0,0017 | 0,0018 | 0,0038 |

Velocidad (AMD BC-250, 2K de contexto, 128 tokens, PreonStar `2dd0e50`, 2026-12-11):

| Decode | Qwen4-35B-A3B-BCQ v3.0 | ThinkingCap BCQ |
|---|---:|---:|
| MTP off | 95,7–96,0 t/s | 95,9–96,5 t/s |
| MTP on (`--mtp-draft 5 --mtp-margin 1.0`) | 150,1–154,0 t/s | 110,9–111,7 t/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de calidad mostrados son de perplejidad y KL frente al maestro BF16.

## Requisitos de hardware

- VRAM estimada: 11,81 GiB residentes en la GPU para el paquete BCQ v3.0 (en BC-250 con 16 GB). El modelo base en BF16 no cabría en 16 GB.
- GPU objetivo: AMD BC-250 con 16 GB (familia AMD RDNA, backend Vulkan). No se ha validado en otras GPU en la información disponible.
- Cabe en GPU consumer: la GPU objetivo es una tarjeta de gama de entrada con 16 GB; no se documenta compatibilidad con RTX 4090, A100, H100 ni otras GPU NVIDIA o AMD con ROCm.
- Opciones de despliegue: exclusivamente PreonStar (`p36`, runtime Vulkan propietario del autor de la cuantización). No es compatible con llama.cpp, vLLM, Ollama, TGI ni otros runtimes GGUF estándar porque el formato es BCQ v3.0, no GGUF.
- Versión mínima de PreonStar: commit `4882b3d`+ (bucketed head) o `9c7d94e`+ (Q8_0 PLE).
- Latencia/throughput: 95,9–96,5 t/s con MTP desactivado; 110,9–111,7 t/s con MTP activo (`--mtp-draft 5 --mtp-margin 1.0`) en BC-250, contexto 2K, 128 tokens.
- Memoria host: la tabla PLE en Q8_0 requiere 20,27 GiB de mmap del host; es un requisito adicional al de VRAM.
- Visión: el `mmproj` opcional q6r ocupa 338 MiB y q8r 444 MiB, con codificación de imagen ~2× más rápida que el GGUF mmproj equivalente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-BCQ (este) | ~20,5B totales / ~3B activos | ~128K seguro en BC-250 | KL all-assistant 0,0694; top-1 92,68 % (evaluador p36) | Apache 2.0 | Hugging Face, runtime PreonStar |
| Qwen4-35B-A3B-BCQ v3.0 (misma receta) | ~20,5B totales / ~3B activos | ~128K seguro en BC-250 | KL 0,0671; top-1 92,79 % (evaluador torch) | Apache 2.0 | Hugging Face, runtime PreonStar |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | Hasta 180K con configuraciones Q4 | Maestro de referencia (BF16 PPL all-assistant 2,294) | Apache 2.0 | Hugging Face, requiere VRAM muy superior |

La comparativa se limita a variantes del mismo modelo base y sus cuantizaciones; no se dispone de comparación con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad exclusiva: el formato BCQ v3.0 solo funciona en PreonStar (`p36`); no puede cargarse en llama.cpp, Ollama, vLLM ni otros runtimes estándar.
- Dependencia de hardware específico: el modelo está optimizado para AMD BC-250 con Vulkan; no se documenta su funcionamiento en otras GPU, lo que limita la portabilidad.
- Requisito de VRAM alta para el contexto largo: aunque el modelo cabe en 16 GB, pretender contextos superiores a 128K-180K requiere configuraciones específicas (MTP desactivado para ~180K) y no se garantiza en todos los backends.
- MTP menos efectivo: la cabeza MTP no fue retrenada con el cuerpo ThinkingCap, por lo que las ganancias de decodificación especulativa son ~16 % en lugar de ~44 % del modelo base.
- Riesgo de alucinación: no se documentan evaluaciones de factualidad, sesgo ni seguridad. Como modelo conversacional cuantizado, se esperan tasas de error mayores en tareas sensibles.
- Idiomas: la cuantización bucketed head degrada ligeramente algunos idiomas (KL 0,0034-0,0038 en zh y ko frente a 0,0010-0,0018 en es/pt/ja/ru/ar), lo que implica que los idiomas asiáticos tienen menor fidelidad relativa frente a la cabeza completa.
- Licencia Apache 2.0 aplicada a la cuantización; el uso comercial está permitido siempre que se respete la atribución y las condiciones de la licencia.
- El modelo tiene ~20,5B de parámetros en disco (no 35B como sugiere el nombre) según metadatos del Hub, por lo que su tamaño efectivo puede diferir de lo que sugiere la nomenclatura A3B/B.
- No hay soporte documentado de tool calling ni de agentes multi-paso en la información disponible; el dominio "tools" evaluado no implica capacidad de ejecución de herramientas.
- El tamaño del repositorio (47,4 GB) implica descargas significativas; se pueden excluir vision y ple para reducir el espacio en disco.
- Dependencia de commit concreto de PreonStar: build antiguos pueden fallar al cargar la cabeza bucketed o la tabla PLE Q8_0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Trecto/ThinkingCap-Qwen4-35B-A3B-BCQ
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Repositorio PreonStar (`p36`): https://github.com/Trecto34/PreonStar
- Evaluador de calidad `bcq_eval6.py`: no disponible en la información proporcionada (referenciado en la model card)
- Documentación técnica de BCQ v3.0 y PLE: no hay URL directa proporcionada; ver la model card del repositorio
- Banner y recursos visuales del repositorio: no disponible
