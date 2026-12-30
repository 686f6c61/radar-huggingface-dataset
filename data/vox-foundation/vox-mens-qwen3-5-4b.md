# vox-foundation/vox-mens-qwen3.5-4b

## Resumen

Vox Mens 4B es un ajuste fino (fine-tuning) de Qwen/Qwen3.5-4B publicado por vox-foundation el 16 de noviembre de 2026, orientado a la generación de código en el lenguaje Vox (`.vox`). El modelo convierte un prompt en un fichero Vox completo —esquema de base de datos, consultas, mutaciones, vistas web y flujos— en una sola pasada, y está pensado para máquinas de desarrollo modestas que necesitan editar ese fichero en local sin depender de una llamada a la nube.

El modelo parte de la arquitectura Qwen3.5, que incorpora Gated Delta Networks (mecanismos de atención lineal) en la etiqueta del repositorio junto a la familia Qwen3.5. El ajuste se ha realizado con QLoRA y RS-LoRA sobre el modelo base, con un ciclo que la propia model card describe como verificado por compilador («compiler-checked fine-tuning»), de modo que el modelo emite `.vox` que pasa la comprobación de tipos al primer intento.

Su relevancia práctica está en el resultado declarado sobre el banco de evaluación held-out de 52 ítems: el rendimiento pasa de 1/52 (1,9 %) en el modelo base a 42/52 (80,8 %) en pass@1 en modo no-thinking. La licencia Apache 2.0 y la compatibilidad con `vllm` y con los Inference Providers de Hugging Face facilitan su despliegue tanto en local como vía API.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 con Gated Delta Networks (atención lineal); tipo exacto de la variante no disponible |
| Parametros totales | 4B nominales (según el nombre del modelo); recuento sin verificar |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card menciona QLoRA durante el entrenamiento, no formatos de cuantización de inferencia) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) + PEFT; repositorio de 17,6 GB |

Otros datos del repositorio: librería `transformers`, pipeline `text-generation`, modelo base `Qwen/Qwen3.5-4B` (revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`), etiqueta `gate-passed`, 421 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5, identificada en el repositorio mediante la etiqueta `gated-delta-networks`, un mecanismo de atención lineal que combina estado recurrente con actualizaciones tipo delta, y que se usa habitualmente como alternativa o complemento de la atención cuadrática en modelos de la familia Qwen. No se detalla en la información disponible la composición exacta de capas híbridas ni la configuración de cabezas y dimensión oculta.

El entrenamiento es un ajuste supervisado con QLoRA y RS-LoRA sobre el modelo base, según las etiquetas del repositorio. La model card menciona explícitamente un ciclo «compiler-checked fine-tuning»: los datos de entrenamiento se filtran o verifican mediante el compilador de Vox, de modo que el modelo aprende a producir código que pasa el type-checker. La memoria pico medida durante el entrenamiento QLoRA fue de 42 708 MiB. Los conjuntos de datos asociados son `vox-foundation/vox-mens-data-vox-lang` (entrenamiento) y `vox-foundation/vox-mens-eval-vox-lang-bench` (evaluación). No se indica el número de tokens entrenados, la composición detallada del dataset ni si se aplicó RLHF o DPO.

El modelo soporta dos modos de funcionamiento documentados: modo thinking (por defecto, con etiquetas think activas) y modo no-thinking (`enable_thinking=False`), que la model card recomienda desactivar para generación de código, de modo que el modelo devuelve directamente el código `.vox` sin el razonamiento intermedio.

## Capacidades

- Generación de código en el lenguaje Vox (`.vox`): funciones, algoritmos (primos, búsqueda binaria, merge de listas ordenadas, etc.) que pasan la comprobación de tipos del compilador de Vox.
- Generación de ficheros Vox de pila completa: esquema de base de datos, consultas en vivo, mutaciones, vistas web y flujos en un único fichero.
- Razonamiento en modo thinking: la model card documenta resultados de regresión en GSM8K, MATH500 y un conjunto propio `vox_think`, lo que indica capacidad de razonamiento aritmético y matemático con las etiquetas think activas.
- Conversación multi-turno: la etiqueta `conversational` del repositorio indica soporte para diálogo.
- Compatibilidad con Inference Providers de Hugging Face (con rutas `:auto` y `:featherless-ai`) mediante cliente compatible con OpenAI.
- Compatibilidad declarada con `vllm` y con el ecosistema `candle`.
- Etiqueta `endpoints_compatible`, lo que indica que el checkpoint puede servirse como endpoint gestionado.
- Modelo base en inglés: no hay declaración de soporte multilingüe más allá del inglés.

## Casos de uso

- Asistente de código Vox en el IDE: el modelo recibe el prompt y devuelve funciones `.vox` tipadas en una sola pasada, aptas para insertar directamente en el editor o en un proyecto con el compilador de Vox integrado. La model card adjunta ejemplos (n-ésimo primo, búsqueda binaria, merge de listas ordenadas) que muestran este flujo.
- Generación de aplicaciones full-stack en un fichero: a partir de una descripción, el modelo produce un `.vox` con tablas, consultas, mutaciones, vistas web y flujos, lo que acelera prototipos locales que antes exigían concatenar plantillas o generar varios ficheros.
- Reparación o completado de ficheros existentes: el modelo puede editar y reparar código Vox con el contexto de un fichero de pila completa, ya que se entrenó para manejar ese formato completo en lugar de fragmentos aislados.
- Despliegue local sin conexión: al ser un modelo de 4B con licencia Apache 2.0 y pesos safetensors, puede ejecutarse en un portátil o equipo de escritorio con GPU modesta (la model card lo describe como el «default práctico» para máquinas de desarrollador), sin depender de API en la nube.
- API compatible con OpenAI: mediante los Inference Providers de Hugging Face (`https://router.huggingface.co/v1`) el modelo se integra en clientes existentes que usen el SDK de OpenAI con solo cambiar el `base_url`.
- Integración en pipelines de CI/CD para verificar o generar snippets Vox: la etiqueta `gate-passed` y el entrenamiento con verificación de compilador hacen del modelo un candidato para generación automática de código en pruebas internas o generación de fixtures en el propio ecosistema Vox.
- Uso conversacional con razonamiento: en modo thinking puede servir de apoyo en conversaciones técnicas multi-turno; la model card reporta 81,25 % en GSM8K (slice de 128 ítems) y 52,34 % en MATH500 (slice de 128 ítems).

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (model-index de la model card; todos los valores marcados como no verificados, `verified: false`):

| Benchmark / tarea | Conjunto | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Vox code generation (held-out) | Vox held-out bench (52 items) | pass@1 (`qwen3_non_thinking_codegen_v1`) | 0,8077 (42/52) | No |
| Regresión de razonamiento (thinking) | gsm8k_think (slice de 128 items) | accuracy | 0,8125 | No |
| Regresión de razonamiento (thinking) | math500_think (slice de 128 items) | accuracy | 0,5234 | No |
| Regresión de razonamiento (thinking) | vox_think (slice de 128 items) | accuracy | 0,6719 | No |

La model card indica además que la tasa pass@1 en el banco held-out de 52 ítems pasó de 1/52 (1,9 %) en el modelo base a 42/52 (80,8 %) tras el ajuste. No se han publicado resultados de MMLU, HumanEval u otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El dato de memoria publicado corresponde al entrenamiento QLoRA, con un pico medido de 42 708 MiB (42,7 GiB), que corresponde al entorno de entrenamiento y no debe extrapolarse a la inferencia.
- Tamaño del repositorio: 17,6 GB (safetensors + PEFT). La model card no desglosa el tamaño de los pesos en una única precision.
- GPU recomendadas: no disponible de forma explícita. La model card posiciona el modelo en equipos de desarrollo con GPU modesta, y remite a los modelos de 9B y 27B para lógica más exigente y a un modelo en la nube para planificación a nivel de sistema.
- Aptitud para GPU de consumo: la model card lo describe como opción para equipos de escritorio y portátiles de desarrollador, aunque no especifica modelos concretos ni cuantizaciones compatibles.
- Opciones de despliegue: `vllm` (etiqueta declarada), `candle`, `transformers`, Inference Providers de Hugging Face (`:auto`, `:featherless-ai`) y el Space de playground del autor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vox Mens 4B | 4B nominales | No disponible | 80,8 % pass@1 en Vox held-out (52 items); 81,25 % GSM8K think (slice 128) | Apache 2.0 | Hugging Face (transformers, Inference Providers, Space de playground) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | 1/52 (1,9 %) pass@1 en Vox held-out según la model card | Según el autor del modelo base (no disponible en la información proporcionada) | Hugging Face |
| Vox Mens 2B | 2B | No disponible | No disponible | No disponible | Referenciado por el autor como opción para máquinas más ligeras |
| Vox Mens 9B / 27B | 9B / 27B | No disponible | No disponible | No disponible | Referenciados por el autor para lógica más exigente |

Los modelos 2B, 9B y 27B de la línea Vox Mens solo aparecen mencionados en la model card como alternativas de la misma familia; no se han podido verificar sus datos en la información disponible. No hay benchmarks comparativos con modelos de 4B de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo está declarado solo para inglés (`en`); no se anuncia soporte multilingüe. Los prompts y el código en inglés son el caso previsto.
- Especialización estrecha: la evaluación principal es un banco propio de 52 ítems (`vox-mens-heldout-bench`), pequeño y sin verificación independiente (`verified: false`). Los resultados de razonamiento provienen de slices de 128 ítems, también no verificados, por lo que las cifras tienen alto margen de variabilidad estadística.
- Riesgo de alucinación en código: aunque el ajuste se hizo con comprobación de compilador, la model card no garantiza que todos los `.vox` generados compilen; conviene pasar el compilador de Vox en producción.
- Sesgos: no se documentan análisis de sesgos ni de composición del dataset de entrenamiento (`vox-foundation/vox-mens-data-vox-lang`).
- Licencia: Apache 2.0 permite uso comercial y modificación, pero el modelo base Qwen3.5-4B impone además sus propias condiciones (no detalladas en la información disponible).
- Longitud de contexto no especificada: no se puede asumir un valor concreto; la ventana efectiva para editar ficheros `.vox` largos debe validarse empíricamente.
- Modo thinking: la model card indica desactivarlo (`enable_thinking=False`) para generación de código; activarlo sin control puede degradar la salida en tareas de código y aumentar la latencia.
- Datos de despliegue incompletos: no se publican requisitos de VRAM de inferencia, latencia ni cuantizaciones válidas; el dato de 42 708 MiB corresponde al entrenamiento QLoRA, no a la inferencia.
- Estado de los resultados: `model-index` marca las métricas como no verificadas; conviene repetir la evaluación en el propio entorno antes de adoptar el modelo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vox-foundation/vox-mens-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B (revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`)
- Space de playground: https://huggingface.co/spaces/vox-foundation/vox-mens-playground?model=vox-foundation/vox-mens-qwen3.5-4b
- Dataset de entrenamiento: https://huggingface.co/datasets/vox-foundation/vox-mens-data-vox-lang
- Dataset de evaluación: https://huggingface.co/datasets/vox-foundation/vox-mens-eval-vox-lang-bench
- Documentación de Vox: https://voxlang.org
- Referencia de los modelos Mens: https://voxlang.org/reference/mens-models/
- Estado de la línea Mens: https://voxlang.org/reference/mens-models/#state-legend
- Hub and spoke del ecosistema Vox: https://voxlang.org/reference/mens-models/#hub-and-spoke
