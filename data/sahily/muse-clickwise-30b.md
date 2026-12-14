# SahilY/Muse-ClickWise-30B

## Resumen

Muse-ClickWise-30B es un modelo de lenguaje y visión (VLM) de 29.776 millones de parámetros, ajustado a partir de `meta-models/Muse-Glimmer-30B` por el autor SahilY. Su propósito específico es actuar como agente de uso de ordenador (computer-use / GUI agent): dado un estado de pantalla y una instrucción, el modelo decide si la acción es ejecutable, si debe rechazarse por seguridad o si el elemento está bloqueado o deshabilitado. Se entrenó con la herramienta Halo 1.3.0 de White Circle, sin modelos maestros externos y sin filas de entrenamiento del conjunto ClickWise, para participar en la competición White Circle Halo.

La relevancia del modelo radica en su enfoque en la "accionabilidad" (actionability): no solo predice coordenadas de clic, sino que clasifica el estado del objetivo en cuatro categorías (Actionable, Missing, Blocked, Disabled) y evita alucinaciones de acciones imposibles. Según la model card, supera al modelo base en 21,56 puntos porcentuales en el conjunto ciego `ClickWise test.jsonl` (3.473 ítems), alcanzando un 86,31 % global frente al 64,75 % del base, con una reducción del 29 % en tokens generados y una latencia un 15 % menor.

El modelo conserva las capacidades generales del base (razonamiento, matemáticas, seguimiento de instrucciones) sin degradación significativa, según las pruebas de no regresión reportadas. Está publicado bajo licencia Apache-2.0 y se distribuye como checkpoint BF16 compatible con vLLM 0.32.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (VLM) basado en transformer; arquitectura interna del base `Muse-Glimmer-30B` no detallada en la información disponible |
| Parametros totales | 29.776.626.688 (≈29,78 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens (según el ejemplo de despliegue con `--max-model-len 8192`) |
| Tipos de cuantizacion | no disponible (el checkpoint publicado es BF16; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint BF16 para vLLM; repo de 59,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de `meta-models/Muse-Glimmer-30B` (revisión `1297fd7dfeac4598948a5d15886968435c81c2b7`, Apache-2.0), un VLM de aproximadamente 30.000 millones de parámetros. El ajuste se realizó con White Circle Halo 1.3.0, una herramienta de post-entrenamiento que en este caso se aplicó sin modelos maestros externos y sin filas del conjunto ClickWise, lo que según el autor garantiza que los resultados en el test ciego no están contaminados. El entrenamiento incluye DPO (según las etiquetas de la model card) y técnicas de seguridad (ai-safety) orientadas a la acción.

La innovación principal es el enfoque "single-pass, actionability-aware": el modelo emite en una sola pasada una decisión estructurada sobre el estado del elemento objetivo (Actionable, Missing, Blocked, Disabled) junto con la acción propuesta, en lugar de limitarse a predecir coordenadas. Esto reduce la tasa de falsos rechazos y mejora la detección de elementos bloqueados o deshabilitados. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se usó RLHF además de DPO.

## Capacidades

- Generación de texto y razonamiento general, conservado del modelo base (GSM8K 98,0 %, IFEval prompt-strict 91,31 %).
- Comprensión visual y espacial (CV-Bench-3D 92,0 %), orientada a la interpretación de capturas de pantalla e interfaces.
- Clasificación de accionabilidad en cuatro estados: Actionable, Missing, Blocked y Disabled.
- Decisión de rechazo seguro (false refusal) ante acciones no ejecutables o inseguras.
- Soporte de tool calling / function calling: no disponible explícitamente en la información, aunque el formato de salida estructurado sugiere integración en pipelines de agentes.
- Razonamiento multi-paso y uso como agente de computer-use en entornos Ubuntu y Android (según el desglose por plataforma de la model card).
- Capacidades multilingües: no disponible.
- Modo de razonamiento con etiquetas think (parser `muse_glimmer` en vLLM).

## Casos de uso

- Automatización de tareas de escritorio en Ubuntu: el modelo puede recibir una captura de pantalla y una instrucción y decidir si el botón o campo objetivo es clicable, está deshabilitado o bloqueado, lo que permite a un agente RPA evitar acciones fallidas.
- Agentes de computer-use en Android: con un 81,52 % de acierto en la categoría Disabled en Android (frente al 35,87 % del base), es adecuado para asistentes móviles que deben distinguir controles inactivos.
- Moderación de acciones en pipelines de automatización: la clasificación Blocked (99,02 % en Ubuntu) permite filtrar acciones no permitidas antes de ejecutarlas, reduciendo riesgos en producción.
- Generación de código y scripts de automatización: conserva las capacidades del base en GSM8K e IFEval, por lo que puede integrarse en pipelines de CI/CD para generar y validar pasos de interacción.
- Evaluación de accesibilidad de interfaces: el modelo puede etiquetar elementos como Disabled o Missing, útil para auditar formularios y flujos de usuario.
- Investigación en seguridad de agentes: sirve como modelo de referencia para estudiar falsos rechazos (4,49 %) y decisiones de bloqueo en entornos controlados.
- Asistencia en soporte técnico guiado: dado un estado de pantalla del usuario, el modelo puede indicar qué elemento debe pulsarse y si está disponible, con contexto de 8.192 tokens para conversaciones multi-turno.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre `ClickWise test.jsonl` (N=3.473, 1-Pass Vanilla):

| Modelo | Overall | Actionable (868) | False Ref | Missing (868) | Blocked (923) | Disabled (814) | Tokens / latencia |
|---|---:|---:|---:|---:|---:|---:|---:|
| Always-Refuse [-1, -1] | 50,00 % | 0,00 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | — |
| Holo4-27B (paper) | 46,1 % | — | — | — | — | — | — |
| Qwen3.8-27B (paper) | 54,6 % | — | — | — | — | — | — |
| Base Muse-Glimmer-30B (medido) | 64,75 % | 94,82 % | 0,69 % | 78,69 % | 8,02 % | 17,32 % | 344,9 tok / 11,98 s |
| Claude Haiku 5.5 (paper) | 74,4 % | — | — | — | — | — | — |
| Claude Opus 5.5 (paper) | 84,1 % | — | — | — | — | — | — |
| Muse-ClickWise-30B | 86,31 % | 91,47 % | 4,49 % | 87,67 % | 99,02 % | 56,76 % | 245,2 tok / 10,43 s |

Pruebas de no regresión (vLLM 0.32.0, 1× H200):

| Benchmark | Base | Muse-ClickWise-30B | Delta |
|---|---:|---:|---:|
| GSM8K (N=100) | 97,0 % | 98,0 % | +1,0 pp |
| CV-Bench-3D (N=100) | 92,0 % | 92,0 % | +0,0 pp |
| IFEval prompt-strict (N=541) | 91,31 % | 91,31 % | +0,00 pp |
| IFEval inst-strict (834 instrucciones) | 93,41 % | 93,76 % | +0,35 pp |

Verificación adicional: bootstrap pareado 95 % CI [+20,50 pp, +22,68 pp]; McNemar exacto z = 33,23, p = 4,5e-242; verificación con Docker Halo 3 semillas sobre 1× H200 (N=240×3): base 66,25 % ± 1,10 % → 88,33 % ± 1,26 %.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 60 GB solo para pesos (29,78 B × 2 bytes), más overhead de KV cache para contexto de 8.192 tokens.
- GPU recomendadas: H200 (usada en las pruebas reportadas), H100 80 GB, A100 80 GB. Una sola GPU de 80 GB es suficiente para BF16 con contexto de 8.192.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16; requeriría cuantización a 4 bits (no publicada en la información disponible) para intentar encajar en 24 GB, con posible pérdida de precisión.
- Opciones de despliegue: vLLM 0.32.0 con `--dtype bfloat16 --max-model-len 8192 --reasoning-parser muse_glimmer --trust-remote-code`. No se confirma soporte de llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: 10,43 s de media por ítem y 245,2 tokens de salida en las pruebas sobre 3.473 ítems (1× H200); el base tarda 11,98 s y 344,9 tokens, por lo que el ajuste es un 15 % más rápido y genera un 29 % menos tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Overall ClickWise | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Muse-ClickWise-30B | 29,78 B | 8.192 | 86,31 % | Apache-2.0 | Hugging Face (21 descargas) |
| Base Muse-Glimmer-30B | ≈30 B | no disponible | 64,75 % | Apache-2.0 | Hugging Face |
| Claude Opus 5.5 | no disponible | no disponible | 84,1 % | propietaria | API |
| Claude Haiku 5.5 | no disponible | no disponible | 74,4 % | propietaria | API |
| Qwen3.8-27B | 27 B | no disponible | 54,6 % | no disponible | no disponible |
| Holo4-27B | 27 B | no disponible | 46,1 % | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de un VLM general, puede heredar sesgos visuales y culturales del base.
- Riesgo de alucinación: la tasa de falsos rechazos es del 4,49 % (frente al 0,69 % del base), es decir, el ajuste aumenta ligeramente los rechazos incorrectos de acciones válidas.
- La categoría Disabled en Ubuntu mejora del 11,90 % al 49,52 %, pero sigue por debajo del 50 %, por lo que la detección de elementos deshabilitados en escritorio es aún limitada.
- Limitaciones de contexto: 8.192 tokens; no se especifican límites por idioma ni cobertura multilingüe.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo se entrenó para una competición concreta (White Circle Halo) y no se detallan condiciones adicionales de los datos de entrenamiento.
- Requiere `--trust-remote-code` en vLLM, lo que implica ejecutar código del repositorio; conviene auditar antes de desplegar en producción.
- El modelo está especializado en computer-use; su uso fuera de ese dominio no está validado más allá de las pruebas de no regresión reportadas.
- Con solo 21 descargas y 0 likes, la validación comunitaria es muy escasa; los resultados provienen principalmente del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SahilY/Muse-ClickWise-30B
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Demo interactiva: https://huggingface.co/spaces/SahilY/Muse-ClickWise-30B-demo
- Dataset de entrenamiento: https://huggingface.co/datasets/SahilY/Muse-ClickWise-30B-data
- Herramienta Halo: https://github.com/whitecircle/halo
- Conjunto ClickWise: https://huggingface.co/datasets/yoonsik-park/clickwise
