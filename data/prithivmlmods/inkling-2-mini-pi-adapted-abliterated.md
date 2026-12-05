# prithivMLmods/Inkling-2-Mini-pi-adapted-abliterated

## Resumen

Inkling-2-Mini-pi-adapted-abliterated es un checkpoint multimodal de pesos abiertos publicado por prithivMLmods que fusiona el adaptador LoRA `harness-hub/Inkling-2-Mini-pi-adapted` sobre el modelo base `thinkingmachines/Inkling-2-Mini` y le aplica una ablación de la dirección de rechazo (abliteration). El resultado es un modelo autónomo que no requiere soporte de LoRA en tiempo de ejecución y que conserva los formatos numéricos NVFP4 y MXFP8 del checkpoint original. El adaptador subyacente se entrenó con AsyncGRPO (TRL) durante 100 pasos sobre entornos sandbox de Harbor con tareas de programación y ciberseguridad del dataset `UltraTerminal`, con el objetivo de servir como columna vertebral del agente de código **pi** a esfuerzo de razonamiento alto (ventana de 131k tokens, hasta 32k tokens de salida por turno).

El modelo es un transformer híbrido multimodal con arquitectura MoE (según los tags `moe` y `multi-token-prediction`), 26.388.646.440 parámetros totales y pesos en safetensors de 19,5 GB, lo que sugiere cuantización de precisión mixta (8-bit / NVFP4 / MXFP8). Acepta entradas de imagen y texto (`image-text-to-text`) y está orientado a conversación, tool calling y razonamiento agéntico multi-paso.

Su relevancia actual radica en dos factores: por un lado, es un ejemplo de adaptación de un modelo fundacional a un agente concreto mediante RL (GRPO asíncrono) en lugar de SFT, con reducciones reportadas del 22% en llamadas a herramientas en Terminal-Bench 2.1 y del 33% en SWE-bench Pro; por otro, la variante abliterated elimina el comportamiento de rechazo, lo que cambia sustancialmente el perfil de seguridad respecto al checkpoint base. Las cifras de rendimiento citadas se midieron sobre el adaptador sin abliterar y no se han reevaluado en este checkpoint fusionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con MoE y Multi-Token Prediction (MTP); tag `inkling2_loop` |
| Parametros totales | 26.388.646.440 |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (según model card del adaptador) |
| Tokens de salida por turno | hasta 32.768 |
| Tipos de cuantizacion | Precisión mixta: NVFP4, MXFP8, 8-bit (modelopt); pesos principales en safetensors de 19,5 GB |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shard único + `mtp.safetensors` para decodificación especulativa) |
| Modalidades de entrada | texto e imagen |
| Decodificacion especulativa | Compatible con el drafter `Inkling-2-Mini-dspark` (framework dspark) |
| Tokenizer | tokenizer.json de 26,2 MB, plantilla de chat Jinja |
| Dataset de entrenamiento del adaptador | harness-hub/UltraTerminal (tareas de código y ciberseguridad) |
| Metodo de ajuste | LoRA (r=32, alpha=64, dropout=0) sobre proyecciones q, k, v, o; AsyncGRPO en TRL, 100 pasos |

## Arquitectura y entrenamiento

El modelo parte de `thinkingmachines/Inkling-2-Mini`, un transformer multimodal con mezcla de expertos (MoE) y cabezas de Multi-Token Prediction (MTP). La presencia de `mtp.safetensors` (636 MB) y del tag `dspark` indica que el modelo incorpora pesos específicos para decodificación especulativa, lo que permite acelerar la generación prediciendo varios tokens por paso y verificándolos contra el modelo principal. El checkpoint conserva los formatos numéricos NVFP4 y MXFP8 del original, lo que reduce el coste de memoria en GPUs Blackwell y Hopper respectivamente.

El adaptador `Inkling-2-Mini-pi-adapted` se entrenó con AsyncGRPO (una variante asíncrona de Group Relative Policy Optimization) en TRL durante 100 pasos, sobre entornos sandbox de Harbor con tareas de programación y ciberseguridad extraídas de `UltraTerminal`. El LoRA (r=32, alpha=64) se aplicó únicamente a las proyecciones de atención q, k, v y o del modelo de lenguaje, no a las capas de visión. El objetivo era que el modelo funcionase como backbone del agente **pi** a esfuerzo de razonamiento alto. La versión publicada aquí fusiona ese adaptador en los pesos base y aplica abliteration (ablación de la dirección de rechazo en el espacio de activaciones), de modo que el modelo ya no necesita cargar el LoRA en runtime.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de esfuerzo de razonamiento configurable (el adaptador se entrenó a esfuerzo `high`).
- Comprensión de imágenes y texto combinados (pipeline `image-text-to-text`).
- Generación de código y tareas de ingeniería de software: el adaptador se entrenó específicamente en tareas de programación y ciberseguridad.
- Tool calling y function calling, con reducción reportada de llamadas a herramientas frente al base.
- Comportamiento agéntico: razonamiento multi-paso en entornos sandbox (Harbor) y ejecución de comandos en terminal.
- Decodificación especulativa mediante el drafter `Inkling-2-Mini-dspark` y pesos MTP.
- Conversación multi-turno con ventana de 131k tokens.
- Capacidades multilingües: limitadas al inglés según la model card.
- Variante abliterated: el comportamiento de rechazo ante solicitudes sensibles está atenuado respecto al base.

## Casos de uso

- Agente de código autónomo en terminal: el modelo se diseñó como backbone de **pi**, por lo que puede ejecutar bucles de razonamiento-ejecución-observación sobre un sandbox, interpretar salidas de comandos y corregir errores. Su ventana de 131k tokens permite mantener el historial completo de una sesión de depuración larga.
- Resolución de issues en repositorios (estilo SWE-bench): con tool calling y contexto largo puede leer ficheros, aplicar parches y ejecutar tests dentro de un pipeline de CI/CD, reduciendo el número de llamadas a herramientas frente a un modelo sin ajuste agéntico.
- Auditoría de seguridad y análisis de código: el adaptador se entrenó con tareas de ciberseguridad de UltraTerminal, lo que lo hace adecuado para revisar configuraciones, detectar patrones inseguros y proponer mitigaciones en un entorno controlado.
- Asistente de operaciones sobre imágenes: al aceptar entradas de imagen puede interpretar capturas de pantalla de terminales, diagramas de arquitectura o paneles de monitorización y generar instrucciones o scripts a partir de ellas.
- Automatización de tareas de soporte técnico multi-turno: la ventana de 131k tokens y el formato conversacional permiten gestionar hilos largos con historial de incidencias e imágenes adjuntas.
- Generación de código en producción con latencia reducida: la combinación de MTP, dspark y cuantización NVFP4/MXFP8 permite desplegarlo en GPUs modernas con decodificación especulativa, útil en autocompletado o revisión de PRs.
- Investigación sobre alineación y abliteration: al ser una variante abliterated con base y adaptador públicos, sirve para estudiar cómo cambia el comportamiento de rechazo al eliminar direcciones de activación, comparando contra el checkpoint original.

## Benchmarks y rendimiento

Los datos disponibles corresponden al adaptador **sin abliterar** sobre el modelo base, según la model card del adaptador. No se han reevaluado en este checkpoint fusionado.

| Benchmark | Base bajo pi (high) | Adaptador pi (high) | Mejora reportada |
|---|---|---|---|
| Terminal-Bench 2.1, avg@3 (límite 1 h) | 44,2% | 56,9% | +12,7 puntos |
| Terminal-Bench 2.1, pass@3 (límite 1 h) | 56,2% | 70,8% | +14,6 puntos |
| Terminal-Bench 2.1, llamadas a herramientas | referencia | −22% | reducción |
| SWE-bench Pro (hard 51), llamadas a herramientas | referencia | −33% | reducción |
| Tokens de salida en tareas resueltas | referencia | −38% / −40% | reducción |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 19,5 GB en safetensors (precisión mixta 8-bit/NVFP4/MXFP8), por lo que se necesitan al menos ~20 GB de VRAM solo para pesos; con caché KV para 131k tokens el requisito sube notablemente (estimación no disponible en la información proporcionada).
- GPUs recomendadas: H100 o B200 para aprovechar MXFP8/NVFP4 y la decodificación especulativa; A100 80 GB como alternativa con cuantización de 8 bits.
- GPU de consumo: una RTX 4090 (24 GB) podría cargar los pesos en 8-bit, pero la ventana de 131k tokens y el modo de razonamiento alto hacen inviable un uso cómodo; una RTX 3090/4090 con cuantización más agresiva (no publicada) sería el mínimo práctico.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se mencionan integraciones con vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles. La decodificación especulativa vía dspark está soportada y debería reducir la latencia por token, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-pi-adapted-abliterated | 26,4B (MoE) | 131k | texto + imagen | Apache 2.0 | Variante abliterated del adaptador pi |
| Inkling-2-Mini (base) | no disponible | no disponible | texto + imagen | Apache 2.0 | Modelo fundacional sin ajuste agéntico |
| Inkling-2-Mini-pi-adapted | 26,4B | 131k | texto + imagen | Apache 2.0 | Adaptador LoRA sin fusionar; requiere runtime LoRA |

No se dispone de datos de benchmarks de modelos de terceros en la información proporcionada para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La abliteration elimina o atenúa la dirección de rechazo: el modelo puede generar contenido que el checkpoint base rechazaría. No es adecuado para despliegues públicos sin filtros externos de seguridad.
- Las métricas de Terminal-Bench y SWE-bench citadas se midieron sobre el adaptador sin abliterar; su validez en este checkpoint fusionado no está verificada.
- El modelo solo declara soporte de inglés (`en`); el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación en código y comandos de terminal: al ejecutarse en sandboxes, un comando incorrecto puede tener efectos destructivos si no se aísla adecuadamente.
- El adaptador se entrenó solo 100 pasos con GRPO sobre un dataset específico (UltraTerminal); puede sobreajustarse a ese dominio y degradarse en tareas generales.
- No se publican parámetros activos del MoE ni detalles de la composición del dataset de preentrenamiento, lo que dificulta estimar el coste real de inferencia.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo abliterated en producción.
- El checkpoint tiene 0 descargas y 1 like en el momento de la ficha: no hay evidencia comunitaria de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prithivMLmods/Inkling-2-Mini-pi-adapted-abliterated
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador original: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Dataset de entrenamiento: https://huggingface.co/datasets/harness-hub/UltraTerminal
- Licencia Apache 2.0: https://huggingface.co/datasets/choosealicense/licenses/blob/main/markdown/apache-2.0.md
