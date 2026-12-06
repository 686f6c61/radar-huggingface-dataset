# SZLHOLDINGS/sentra-r2

## Resumen

Llamk'aq sentra-r2 es un adaptador LoRA (PEFT) publicado por SZL Holdings sobre el modelo base Qwen3.5-0.8B. No se trata de un modelo completo, sino de un ajuste fino de bajo rango entrenado con QLoRA mediante la librería Unsloth, orientado a un dominio vertical propietario denominado "estate-vertical" dentro de la línea E de la familia Llamk'aq. El repositorio contiene únicamente los artefactos del adaptador (`adapter_model.safetensors` y `adapter_config.json`), no los pesos del modelo base.

El entrenamiento se realizó con rsLoRA de rango 8 y alpha 16 aplicado a las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`), sobre el dataset `SZLHOLDINGS/szl-1-doctrine-sft` más turnos verticales gobernados. Según los recibos de entrenamiento incluidos en el repositorio, el proceso constó de 120 pasos sobre 59 filas, con una pérdida de entrenamiento medida de 1,7377 y semilla 20260721. El autor indica explícitamente que la finalización del entrenamiento no equivale a aprobación de despliegue y que el modelo no está desplegado.

La relevancia de esta ficha es más metodológica que de rendimiento: el modelo destaca por su énfasis en trazabilidad (recibos de entrenamiento con hashes SHA-256, auditoría de afirmaciones y etiquetas de estado), no por capacidades medidas. No se han publicado evaluaciones sustantivas, benchmarks ni datos de idiomas, y el propio autor reconoce que falta una evaluación de fondo antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5-0.8B; rsLoRA rango 8, alpha 16 en q_proj, k_proj, v_proj, o_proj |
| Parametros totales | No disponible (el adaptador LoRA no declara recuento; el modelo base se etiqueta como 0.8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no declarada en la ficha) |
| Tipos de cuantizacion | No disponible (entrenado con QLoRA; no se documentan formatos de cuantización de inferencia) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT: `adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3.5-0.8B (revisión `2fc06364715b967f1860aea9cf38778875588b17`), un transformer decoder-only de la familia Qwen. El ajuste emplea QLoRA con rsLoRA (rank-stabilized LoRA) de rango 8 y alpha 16, inyectado exclusivamente en las cuatro proyecciones de atención. Esta elección restringe la superficie modificada al mecanismo de atención, lo que el autor describe como "policy kernel surface: attention-only, deny-by-default organ", una decisión de diseño orientada a minimizar el alcance del ajuste.

El dataset de entrenamiento combina `SZLHOLDINGS/szl-1-doctrine-sft` (revisión `903c5e9dd8c4c88b86cbeb8ea38ae36dfa42c7fb`) con turnos verticales gobernados. Los recibos registran 59 filas, 120 pasos y una pérdida de 1,7377, con semilla 20260721. No se documentan número de tokens, composición detallada del dataset, ni fases de RLHF o DPO. La innovación técnica declarada no es algorítmica sino de gobernanza: recibos de entrenamiento versionados (`szl.training_receipt.v2`) con estado MEASURED y auditoría de afirmaciones verificable mediante hashes.

## Capacidades

- Generación de texto conversacional, según la etiqueta `text-generation` y `conversational` del repositorio.
- Ajuste orientado a un dominio vertical propietario ("estate-vertical"), cuyas capacidades concretas no se detallan.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (el campo de idiomas no está declarado).
- No se declaran capacidades especiales como modo thinking, visión o audio.
- El modelo base Qwen3.5-0.8B podría aportar capacidades adicionales, pero la ficha no las atribuye al adaptador.

## Casos de uso

- Investigación sobre gobernanza de modelos: el repositorio sirve como ejemplo de trazabilidad de entrenamiento con recibos versionados y auditoría de afirmaciones, útil para equipos que diseñan pipelines de cumplimiento.
- Prototipado de asistentes verticales: al ser un adaptador sobre un modelo de 0,8B, permite experimentar con ajuste de dominio en hardware modesto antes de escalar a modelos mayores.
- Evaluación de técnicas PEFT: sirve para estudiar el efecto de rsLoRA de rango 8 restringido a proyecciones de atención en modelos pequeños.
- Reproducción de experimentos: los recibos con semilla, revisión de dataset y pasos permiten replicar el entrenamiento en entornos controlados.
- Docencia y formación: útil para ilustrar buenas prácticas de documentación de modelos (recibos, hashes, estados de despliegue) en cursos de IA aplicada.
- Integración en pipelines de CI/CD de modelos: el esquema de recibos y la separación entre entrenamiento y aprobación de despliegue encajan en flujos de validación automatizada.
- Advertencia: ninguno de estos casos debe llevarse a producción sin una evaluación sustantiva previa, dado que el autor no ha publicado métricas de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye únicamente una evaluación de humo (`evaluations/smoke-eval-r1.json`) que registra salidas medidas sin puntuaciones declaradas. La pérdida de entrenamiento reportada es de 1,7377 sobre 59 filas y 120 pasos, un dato insuficiente para inferir calidad.

## Requisitos de hardware

- Al ser un adaptador sobre un modelo base de 0,8B, la VRAM necesaria depende casi por completo del modelo base y de su cuantización, no del adaptador (que ocupa unos pocos megabytes).
- Un modelo de 0,8B en precisión completa (FP16) requiere aproximadamente 1,6 GB de VRAM solo para pesos, más overhead de activaciones y KV cache.
- Cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090, así como en GPUs de datacenter (A100, H100) sin problema.
- Opciones de despliegue: transformers + peft (según el quickstart del autor), y potencialmente vLLM, llama.cpp u Ollama si se fusiona el adaptador con el base y se convierte a los formatos correspondientes; no se documentan procedimientos oficiales para estas rutas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SZLHOLDINGS/sentra-r2 (adaptador) | Base 0.8B | No disponible | Apache 2.0 | Adaptador LoRA vertical, sin benchmarks publicados |
| Qwen3.5-0.8B (base) | 0.8B | No disponible | No disponible en esta ficha | Modelo base sin ajuste vertical |
| Adaptadores LoRA genéricos de la comunidad | Variable | Heredado del base | Variable | Sin dominio vertical ni esquema de recibos comparable |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones sustantivas; el propio autor indica que el despliegue está bloqueado a la espera de una evaluación de fondo.
- El modelo no está desplegado y el entrenamiento completado no constituye aprobación de despliegue.
- El dataset de entrenamiento es muy reducido (59 filas, 120 pasos), lo que limita la generalización y aumenta el riesgo de sobreajuste.
- Riesgo de alucinación no cuantificado; sin evaluación no puede descartarse.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no declarados; no puede asumirse cobertura multilingüe del adaptador.
- Longitud de contexto efectiva no declarada.
- Aunque la licencia es Apache 2.0, el uso comercial debería condicionarse a una evaluación propia, dado que el autor no certifica calidad ni idoneidad.
- La nomenclatura y estructura de la ficha (familia Llamk'aq, línea E, "estate-vertical") es propietaria y no está estandarizada, lo que dificulta la interoperabilidad y la comparación con otros modelos.
- El modelo base declarado en el YAML (`unsloth/Qwen3.5-0.8B`) difiere del citado en los recibos (`Qwen/Qwen3.5-0.8B`); conviene verificar la revisión exacta antes de cargar el adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/sentra-r2
- Repositorio GitHub (wiring canónico): https://github.com/szl-holdings/sentra
- Registro de activos: https://github.com/szl-holdings/szl-asset-registry
- Dataset de entrenamiento: https://huggingface.co/datasets/SZLHOLDINGS/szl-1-doctrine-sft
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/sentra-r2/blob/468db65b53094b25d4733042272928d1c3e3359f/adapter-unsloth/training_receipt.json
- Evaluación de humo: https://huggingface.co/SZLHOLDINGS/sentra-r2/blob/468db65b53094b25d4733042272928d1c3e3359f/evaluations/smoke-eval-r1.json
