# netgoat-ai/koda-24b-a2b

## Resumen

Koda 24B-A2B es un ajuste fino mediante LoRA del modelo LiquidAI/LFM2.5-24B-A2B, un transformer híbrido de mezcla de expertos (MoE) con 23.971.587.712 parámetros totales y 2,45B activos por token. Lo desarrolla el usuario netgoat-ai y está especializado en desarrollo frontend, generación de código y llamada de herramientas en entornos agénticos. El modelo parte de la arquitectura `lfm2_moe` de LiquidAI, que combina capas de convolución con atención GQA agrupada en 40 capas (30 de convolución y 10 de atención) con 64 expertos y top-4 por token.

El ajuste se realizó con 13.533 ejemplos procedentes de cuatro conjuntos de datos verificados (Vulcan, ui-instruct-4k, evol-codealpaca-v1 y hermes-function-calling-v1) más un bloque de identidad propio. El entrenamiento se llevó a cabo con Unsloth 2026.11.13 sobre GPUs B200 en Modal, con LoRA de rango 32 y alpha 64 en bf16, durante 23 minutos y 1.048 pasos a aproximadamente 12.743 tokens por segundo.

La relevancia de este modelo radica en su ventana de contexto de 131.072 tokens combinada con un tamaño total de 24B pero solo 2,45B activos, lo que reduce el coste de inferencia frente a modelos densos equivalentes. Está pensado para tareas de generación de interfaces, depuración de código y flujos agénticos multi-turno con tool calling, aunque su licencia heredada `lfm1.0` impone restricciones que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `lfm2_moe` — transformer híbrido convolución + atención GQA MoE (40 capas: 30 conv + 10 attention, 64 expertos top-4) |
| Parametros totales | 23.971.587.712 (24B) |
| Parametros activos | 2,45B por token |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | GGUF disponible en el repositorio (el autor no detalla los niveles concretos); safetensors en bf16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `lfm1.0` (heredada del modelo base); los datasets de entrenamiento son MIT / Apache-2.0 |
| Formato de pesos | safetensors, GGUF |
| Vocabulario | 128.000 tokens |
| Libreria | transformers |
| Tamano del repositorio | 193,0 GB |
| Metodo de ajuste | LoRA r=32, alpha=64, bf16 (no QLoRA) |
| Objetivos LoRA | `q_proj`, `k_proj`, `v_proj`, `out_proj`, `in_proj`, `w1`, `w2`, `w3` (atención + MLP denso) |
| Framework de entrenamiento | Unsloth 2026.11.13 sobre Modal B200+ |
| Tiempo de entrenamiento | 23 min (1.048 pasos, ~12.743 tok/s) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `lfm2_moe` de LiquidAI: un transformer híbrido que intercala 30 capas de convolución con 10 capas de atención con query grouping (GQA), organizadas en 40 capas totales. La componente MoE emplea 64 expertos con enrutamiento top-4 por token, lo que da lugar a 2,45B parámetros activos sobre un total de 24B. El vocabulario es de 128.000 tokens y la ventana de contexto alcanza los 131.072 tokens.

El ajuste fino se realizó con LoRA de rango 32 y alpha 64 en bf16, sin QLoRA, porque según el autor los kernels fusionados de expertos y convolución no aceptan hooks de LoRA en Unsloth. Los objetivos del adaptador cubren las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `out_proj`, `in_proj`) y las capas densas del MLP (`w1`, `w2`, `w3`). El conjunto de entrenamiento consta de 13.533 ejemplos tokenizados con la plantilla de chat nativa del modelo en formato exacto de producción: 4.750 de Vulcan (HTML5 semántico, CSS responsive con Flexbox/Grid y JavaScript vanilla), 3.737 de ui-instruct-4k (React/Next.js, ShadCN, TypeScript y Tailwind), 4.000 de evol-codealpaca-v1 (depuración y explicación, filtrado por palabras clave y limitado a semilla 42), 960 de hermes-function-calling-v1 (tool calling agéntico multi-turno en el formato nativo de herramientas del modelo) y 124 ejemplos de identidad de Koda (31 únicos repetidos cuatro veces, con trazas de razonamiento). No se especifica si hubo RLHF o DPO adicionales; el proceso descrito es un ajuste supervisado (SFT) con LoRA.

## Capacidades

- Generación de texto y razonamiento con trazas de pensamiento (etiquetas think), heredadas del modelo base y reforzadas en el bloque de identidad.
- Generación de código frontend: HTML5 semántico, CSS responsive con Flexbox y Grid, JavaScript vanilla, React/Next.js, ShadCN, TypeScript y Tailwind.
- Depuración y explicación de código, con capacidad de razonar sobre errores y proponer correcciones.
- Tool calling / function calling en el formato nativo de herramientas del modelo, con soporte multi-turno.
- Razonamiento agéntico de varios pasos, orientado a flujos de desarrollo y automatización.
- Capacidades matemáticas básicas y de razonamiento cuantitativo (evaluadas en MATH-500).
- Identidad propia garantizada tanto a nivel de pesos como mediante la plantilla de chat, que inyecta un system prompt por defecto cuando el usuario no proporciona uno.
- Soporte multilingüe limitado: el modelo declara únicamente inglés.
- No se documentan capacidades de visión ni de audio.

## Casos de uso

- Generación de interfaces web en producción: el modelo puede producir componentes React/Next.js con ShadCN y Tailwind, o HTML/CSS/JS vanilla, a partir de descripciones en lenguaje natural, gracias al entrenamiento específico en ui-instruct-4k y Vulcan.
- Asistente de depuración en el IDE: dado un fragmento de código y un mensaje de error, el modelo explica la causa y propone una corrección, apoyándose en los 4.000 ejemplos de evol-codealpaca-v1 y en su ventana de 131.072 tokens para incluir archivos completos en el contexto.
- Agente de automatización de tareas de desarrollo: con tool calling multi-turno en formato nativo, puede encadenar llamadas a funciones (leer archivos, ejecutar tests, consultar APIs) dentro de un bucle agéntico.
- Generación de documentación técnica y explicaciones de código: el modelo puede resumir módulos, describir APIs y redactar guías a partir del código fuente incluido en el contexto largo.
- Prototipado rápido de landing pages y tarjetas de precios: el ejemplo de la model card (construir una tarjeta de precios) ilustra su uso para generar maquetación y estilos en una sola pasada.
- Integración en pipelines de CI/CD como revisor automático de pull requests: puede analizar diffs y sugerir cambios, aunque requiere validación humana por el riesgo de alucinación.
- Chatbot de soporte para equipos de desarrollo: con la plantilla de chat que inyecta un system prompt por defecto, mantiene una identidad coherente en conversaciones multi-turno sobre cuestiones de frontend y tooling.

## Benchmarks y rendimiento

Resultados medidos por el autor en Modal B200, flujo único, temperatura 0,1, subconjuntos con semilla 42 y el mismo evaluador para ambas columnas. La columna «Card ref» recoge resultados del harness completo de LiquidAI con prompts, samplers y bucles agénticos distintos, por lo que no son comparables en valor absoluto.

| Benchmark | Base (ckpt-0) | Koda | Δ | Card ref |
|---|---|---|---|---|
| Held-out val loss (450 filas, 4 slices) | 0,8985 | 0,5255 | −41,5% | — |
| ToolCall / estilo BFCL (n=20, nombre y args exactos) | 0,60 | 0,80 | +20 pts | BFCLv4 65,01 (proxy) |
| MATH-500 (n=40, respuesta en caja) | 0,700 | 0,725 | +2,5 pts | 96,04 |

Benchmarks no ejecutados en el contenedor del autor (requieren harness externo):

| Benchmark | Card ref | Motivo |
|---|---|---|
| IFEval | 96,75 | Requiere harness de verificación |
| SciCode | 32,71 | Requiere ejecución de código de investigación |
| WebArena Verified | 26,75 | Requiere entorno web alojado y agente de navegador |
| SWE-Bench Verified (OpenCode) | 51,00 | Requiere harness agéntico de SWE y GPUs de alto coste |
| ToolSandbox | 80,71 | Entorno multi-turno de herramientas; el ToolCall propio es el proxy de un solo turno |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 48 GB solo para pesos (24B × 2 bytes), más overhead de activaciones y caché KV; se recomienda un mínimo de 80 GB para contexto largo.
- En cuantización de 8 bits: aproximadamente 24 GB de pesos, viable en una RTX 4090 de 24 GB solo con contexto reducido y cuantizaciones más agresivas.
- En cuantización de 4 bits (GGUF): aproximadamente 12-14 GB de pesos, cabe en GPUs de consumo como RTX 4090, RTX 3090 o RTX 4080, con degradación de calidad esperable.
- GPUs recomendadas: A100 80 GB, H100 80 GB o B200 para bf16 y contexto completo; RTX 4090/3090 para cuantizaciones GGUF de 4-8 bits.
- Opciones de despliegue: transformers (referencia del autor), llama.cpp u Ollama para GGUF, vLLM o TGI para serving en bf16 con throughput alto.
- Latencia y throughput: el autor reporta ~12.743 tok/s durante el entrenamiento en B200, pero no publica cifras de inferencia. No disponible.
- El modelo base usa kernels fusionados de expertos y convolución; conviene verificar la compatibilidad de vLLM y TGI con `lfm2_moe` antes de desplegar.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Koda 24B-A2B | 24B / 2,45B | 131.072 | `lfm1.0` | Ajuste LoRA de LFM2.5-24B-A2B especializado en frontend y tool calling |
| LiquidAI/LFM2.5-24B-A2B | 24B / 2,45B | 131.072 | `lfm1.0` | Modelo base sin especializar; referencia de los benchmarks del autor |
| Otros MoE de ~24B con ~2-3B activos | no disponible | no disponible | no disponible | No se dispone de datos verificados de alternativas equivalentes en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea inferior.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en explicaciones de código y en llamadas a herramientas con argumentos inventados; el propio benchmark ToolCall del autor solo alcanza 0,80 de acierto exacto.
- El ajuste se realizó sobre 13.533 ejemplos, un volumen modesto; puede producirse sobreajuste al estilo de los datasets (Vulcan, ui-instruct-4k) y menor generalización fuera de frontend y tool calling.
- La licencia `lfm1.0` heredada del modelo base puede imponer restricciones al uso comercial; es necesario revisar sus términos antes de desplegar en producción.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.
- Los benchmarks publicados usan muestras pequeñas (n=20 en ToolCall, n=40 en MATH-500) y no cubren IFEval, SciCode, WebArena, SWE-Bench ni ToolSandbox, por lo que la evaluación es parcial.
- La identidad del modelo se fuerza mediante un system prompt por defecto en la plantilla de chat; si se sustituye la plantilla, esa garantía desaparece.
- El autor indica que los kernels fusionados del modelo base no aceptan hooks de LoRA en Unsloth, lo que limita las opciones de reajuste por parte de terceros.
- No se documentan evaluaciones de sesgo, toxicidad ni seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netgoat-ai/koda-24b-a2b
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- Dataset xlelords/vulcan: https://huggingface.co/datasets/xlelords/vulcan
- Dataset iamdyeus/ui-instruct-4k: https://huggingface.co/datasets/iamdyeus/ui-instruct-4k
- Dataset theblackcat102/evol-codealpaca-v1: https://huggingface.co/datasets/theblackcat102/evol-codealpaca-v1
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Unsloth: https://github.com/unslothai/unsloth
- Modal: https://modal.com
