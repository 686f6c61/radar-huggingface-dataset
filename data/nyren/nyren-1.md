# nyren/nyren-1

## Resumen

Nyren-1 es un modelo de lenguaje de 752.393.024 parámetros, desarrollado por el equipo de nyren, especializado en una única tarea de seguridad defensiva: clasificar ventanas de telemetría del kernel de Linux como `malicious` o `benign`. Se construye mediante destilación y aprendizaje por refuerzo sobre el modelo base Qwen/Qwen3.5-0.8B (Apache-2.0), del que hereda la arquitectura `Qwen3_5ForCausalLM` con atención híbrida lineal/completa de 24 capas y un vocabulario de 248.320 tokens. La versión publicada es v0.1, con fecha de 4 de diciembre de 2026.

El modelo no es un asistente conversacional ni un generador de código: es la etapa de puntuación local del daemon de defensa en tiempo de ejecución nyren, donde se sitúa detrás de prefiltros deterministas del kernel, listas de permitidos de servicios del host y políticas de contención. Su salida operativa no es texto libre, sino una puntuación derivada de las probabilidades del primer token generado (`malicious` frente a `benign`), que un umbral por perfil convierte en veredicto. Está pensado para ejecutarse en CPU del host, sin GPU.

Su relevancia actual radica en el enfoque: un modelo pequeño y cuantizado (529 MB en Q4_K_M) que actúa como señal dentro de una pipeline de detección por capas, con contexto de 4.096 tokens entrenado y servido, y un formato de entrada estructurado y acotado a 40 líneas de eventos del kernel. Es un lanzamiento de investigación de un equipo pequeño, y el propio autor advierte de que debe leerse la sección de evaluación y limitaciones antes de confiar en él.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForCausalLM` (`qwen3_5_text`), atención híbrida lineal/completa, 24 capas |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (entrenado y servido en el daemon) |
| Tipos de cuantizacion | BF16 (original), GGUF Q4_K_M y Q8_0 publicados |
| Idiomas soportados | inglés |
| Licencia | nyren-community-1.0 (licencia `other`, archivo LICENSE en el repo) |
| Formato de pesos | safetensors (BF16, 1,50 GB) y GGUF (Q4_K_M 529 MB, Q8_0 812 MB) |

Otros datos técnicos: tamaño del repositorio 4,4 GB; vocabulario de 248.320 tokens con embeddings de entrada/salida atados; dimensión oculta 1.024; modalidad solo texto (las ramas de visión y audio del modelo base no están presentes en estos pesos); 641 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

Nyren-1 reutiliza la arquitectura del modelo base Qwen3.5-0.8B: un transformer causal con atención híbrida (lineal y completa) de 24 capas, dimensión oculta 1.024 y un vocabulario heredado de 248.320 tokens con embeddings atados. El vocabulario tan grande hace que la matriz de embeddings represente aproximadamente un tercio del recuento total de parámetros (248.320 × 1.024). Los 752 millones de parámetros se actualizaron íntegramente durante el entrenamiento, sin adaptadores ni LoRA.

El entrenamiento combina destilación y aprendizaje por refuerzo (según las etiquetas del repositorio) para especializar el modelo en la tarea de veredicto sobre telemetría del kernel. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO. La innovación operativa no está en la arquitectura, sino en el modo de uso: la inferencia puntúa el reparto de logits del primer token entre las variantes de `malicious` y `benign`, en lugar de muestrear una respuesta libre, lo que reduce la latencia y evita la deriva generativa.

## Capacidades

- Clasificación binaria de seguridad: dado un perfil de host y una ventana de eventos del kernel de un árbol de procesos, emite un veredicto `malicious` o `benign` mediante el reparto de logits del primer token.
- Puntuación con umbral configurable: la salida es una puntuación tipo log-odds entre ambas clases; el daemon aplica un umbral por perfil (por defecto 0,967 para Nyren-1).
- Razonamiento breve opcional: puede solicitarse una justificación corta además del veredicto.
- Procesamiento de telemetría estructurada: interpreta líneas de eventos de tipo exec, exit, connect, open (lectura/escritura), ptrace, carga de módulos del kernel, bpf y setuid, con marca temporal relativa, `comm` del proceso, uid, hasta tres ancestros y unidad systemd resuelta.
- Memoria de comprobación de falsos positivos: admite un bloque opcional con veredictos previos sobre el mismo objetivo cuando se reconsidera una decisión.
- Integración con prefiltros: consume una línea de prior con la regla que coincidió y su puntuación, tratándola como información contextual y no como instrucción.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni generación de código; está fuera de su alcance declarado.

## Casos de uso

- Detección de intrusiones en servidores Linux: el modelo se integra como etapa de puntuación del daemon nyren, evaluando ventanas de telemetría del kernel de un árbol de procesos y emitiendo un veredicto que alimenta la política de contención. Es adecuado porque su formato de entrada está diseñado exactamente para ese flujo y su latencia en CPU permite ejecutarlo en el propio host.
- Triaje de alertas generadas por reglas: cuando un prefiltro determinista marca una actividad sospechosa (por ejemplo, una carga de módulo del kernel o un `ptrace` inusual), Nyren-1 recibe la regla y su prior y decide si la alerta merece escalado, reduciendo el ruido antes de la revisión humana.
- Reconsideración de falsos positivos: con el bloque de memoria de veredictos previos, el modelo puede revisar una decisión anterior sobre el mismo objetivo a la luz de nueva telemetría, útil en entornos con procesos legítimos que disparan reglas de forma recurrente.
- Despliegue en hosts sin GPU: al ejecutarse en CPU con la cuantización Q4_K_M (529 MB), encaja en servidores de producción modestos o en entornos edge donde no hay acelerador disponible y se requiere puntuación local sin enviar telemetría a la nube.
- Ajuste de sensibilidad por perfil de host: distintos perfiles (el autor reporta `boat` y `strict`) permiten fijar umbrales diferentes según la criticidad del servidor, de modo que el mismo modelo sirve tanto para hosts tolerantes a falsos positivos como para entornos más restrictivos.
- Investigación en detección basada en modelos de lenguaje: el formato estructurado de eventos y la metodología de evaluación con tasas de falsos positivos fijas lo convierten en una base reproducible para experimentar con destilación y RL aplicados a seguridad defensiva.

## Benchmarks y rendimiento

La información disponible describe el método de evaluación (puntuación por logits del primer token con `eval_metrics_v2` sobre grabaciones reales de Linux, población `n = 707`: 94 maliciosos en 13 grupos de escenarios de ataque y 613 benignos, perfiles `boat` y `strict`), pero los resultados numéricos de recall a tasas fijas de falsos positivos quedaron truncados en el material proporcionado.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está pensado para ejecutarse en CPU del host. En BF16 ocupa 1,50 GB de pesos; en GGUF Q4_K_M, 529 MB; en Q8_0, 812 MB.
- GPU recomendadas: no aplica para el caso de uso previsto. Cualquier GPU con al menos 2 GB de memoria podría alojar los pesos en BF16, pero el diseño apunta a inferencia en CPU.
- GPU de consumo: cabe en cualquier GPU de consumo moderna por tamaño de pesos, aunque no es el escenario objetivo.
- Opciones de despliegue: transformers (puntuación de logits en una sola pasada) y llama.cpp con los GGUF publicados (`llama-cli -m nyren-1-Q4_K_M.gguf -c 4096 --temp 0 -n 96`). Los checksums están en `SHA256SUMS.txt`.
- Latencia y throughput: las cifras de latencia y memoria del autor se midieron con el archivo Q4_K_M, pero los valores concretos no están disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de Nyren-1 ni de alternativas directamente comparables en la información proporcionada. Como referencia estructural, se incluye el modelo base del que deriva:

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nyren-1 | 752.393.024 | 4.096 | Clasificación de telemetría del kernel | nyren-community-1.0 | Hugging Face (safetensors y GGUF) |
| Qwen/Qwen3.5-0.8B | no disponible en la información | no disponible en la información | Generación de texto general | Apache-2.0 | Hugging Face |

No se conocen en la información disponible otros modelos especializados en detección de intrusiones sobre telemetría del kernel con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- No es un producto de seguridad autónomo ni sustituye a los prefiltros del kernel, las listas de permitidos del host ni el triaje humano; es una señal más dentro de una pipeline por capas.
- Fuera de alcance: chat general, seguimiento de instrucciones, generación de código y cualquier tarea ajena al juicio de telemetría del kernel de Linux.
- La puntuación no es una probabilidad calibrada; el umbral debe elegirse por perfil de host y el valor por defecto del daemon (0,967) no coincide con el punto operativo de la evaluación reportada.
- Solo inglés: el modelo no está entrenado para otros idiomas.
- Riesgo de alucinación y deriva si se usa en modo generativo libre; el uso previsto es la puntuación del primer token, no el muestreo de texto.
- Es una versión de investigación (v0.1) de un equipo pequeño; el autor recomienda leer las secciones de evaluación y limitaciones antes de confiar en él.
- Restricciones de licencia: la licencia nyren-community-1.0 es de tipo `other`; deben consultarse los términos del archivo LICENSE del repositorio antes de cualquier uso comercial.
- Uso ofensivo prohibido: no debe emplearse para pruebas de evasión contra sistemas que no se posean ni para respuestas destructivas desatendidas sin listas de permitidos y rutas de recuperación.
- El contexto está limitado a 4.096 tokens y la entrada a las últimas 40 líneas de eventos, cada una truncada a 200 caracteres; ventanas más largas o eventos más detallados pueden perder información relevante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nyren/nyren-1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio del daemon nyren: https://github.com/nyrenai/nyren
- Licencia del modelo: archivo LICENSE en el repositorio de Hugging Face
- Checksums de los GGUF: archivo SHA256SUMS.txt en el repositorio de Hugging Face
