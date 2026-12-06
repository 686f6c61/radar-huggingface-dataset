# SZLHOLDINGS/terra-r2

## Resumen

Llamk'aq terra-r2 es un adaptador LoRA (PEFT) publicado por SZL Holdings sobre el modelo base `unsloth/Qwen3.5-0.8B`. No se trata de un modelo completo, sino de un ajuste fino de bajo rango (rsLoRA, rango 8, alpha 16) aplicado sobre las proyecciones de atención y MLP del transformer subyacente. El repositorio contiene únicamente los pesos del adaptador (`adapter_model.safetensors`, `adapter_config.json`), no los pesos del modelo base.

El modelo se enmarca en la línea "E" de la familia Llamk'aq del autor y se entrenó sobre el dataset `SZLHOLDINGS/szl-1-doctrine-sft` junto con turnos verticales gobernados, según los recibos de entrenamiento incluidos. El caso de uso declarado es la generación de texto conversacional dentro de un dominio vertical ("estate-vertical"), con etiquetas que aluden a un comportamiento "fail-closed" y "track-measured".

Es relevante principalmente como artefacto de investigación reproducible: el autor publica recibos de entrenamiento verificables (esquema `szl.training_receipt.v2`, estado MEASURED, pérdida de entrenamiento 0,7501 sobre 59 filas y 120 pasos). El propio autor indica explícitamente que el modelo no está desplegado y que la finalización del entrenamiento no equivale a aprobación para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rsLoRA) sobre transformer decoder-only Qwen3.5-0.8B; rango 8, alpha 16, aplicado a q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Parametros totales | No disponible (adaptador PEFT; el modelo base tiene aproximadamente 0,8 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-0.8B, no especificada en la información) |
| Tipos de cuantizacion | No disponible (el autor menciona QLoRA en el proceso de entrenamiento, no cuantizaciones de inferencia publicadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT: `adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA con rsLoRA (rank-stabilized LoRA) de rango 8 y alpha 16, cubriendo la superficie completa de atención y MLP del modelo base: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento se realizó con Unsloth y empaquetado automático (auto packing), con semilla 20260721. El modelo base declarado es `Qwen/Qwen3.5-0.8B` en la revisión `2fc06364715b967f1860aea9cf38778875588b17`, y el dataset `SZLHOLDINGS/szl-1-doctrine-sft` en la revisión `903c5e9dd8c4c88b86cbeb8ea38ae36dfa42c7fb`.

Los recibos registran 59 filas de entrenamiento, 120 pasos y una pérdida de entrenamiento de 0,7501 (estado MEASURED). No se documentan en la información disponible el número total de tokens, la composición detallada del dataset, ni si hubo etapas de RLHF o DPO. El autor menciona una "smoke eval" (`evaluations/smoke-eval-r1.json`) que registra salidas medidas pero sin puntuaciones declaradas. No se describe ninguna innovación técnica adicional más allá del uso de rsLoRA y del empaquetado automático.

## Capacidades

- Generación de texto conversacional en el dominio vertical declarado ("estate-vertical"), heredando las capacidades del modelo base Qwen3.5-0.8B.
- Razonamiento y generación de código: no disponible de forma específica para este adaptador; depende del modelo base.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible; las etiquetas "fail-closed" y "track-measured" sugieren un comportamiento conservador ante incertidumbre, pero no se documenta formalmente.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación reproducible de ajuste fino: el adaptador sirve como ejemplo verificable de un pipeline QLoRA/rsLoRA con recibos de entrenamiento auditables, útil para equipos que quieran replicar la metodología.
- Experimentación en dominios verticales restringidos: el ajuste sobre turnos verticales gobernados permite probar cómo un modelo pequeño responde en un dominio acotado antes de escalar a modelos mayores.
- Prototipado de asistentes conversacionales de bajo coste: al partir de un base de 0,8B, el adaptador se puede cargar en hardware modesto para pruebas de concepto de diálogo.
- Evaluación de comportamiento "fail-closed": útil para estudiar cómo se comporta un modelo ajustado para rechazar o abstenerse ante entradas fuera de dominio, aunque no hay evaluación formal publicada.
- Base para comparativas de adaptadores: permite comparar el efecto de un ajuste rsLoRA rango 8 frente al modelo base en tareas concretas del dominio declarado.
- Docencia y formación: ejemplo didáctico de cómo se estructura un repositorio PEFT con recibos, configuración de adaptador y scripts de carga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor incluye una evaluación de humo (`smoke-eval-r1.json`) que registra salidas medidas pero declara explícitamente que no reclama puntuaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; al tratarse de un adaptador sobre un modelo base de aproximadamente 0,8B, la huella es reducida (del orden de unos pocos GB en precisión completa y menos de 1 GB en cuantización de 4 bits, estimación orientativa no confirmada por el autor).
- GPU recomendadas: no disponible; por el tamaño del base, cabría en GPUs de consumo como RTX 3060, RTX 4060 o superiores, así como en A100/H100 para despliegues por lotes.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del modelo base, aunque no se documenta oficialmente.
- Opciones de despliegue: `transformers` + `peft` (según el quickstart del autor); otras opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas para este adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SZLHOLDINGS/terra-r2 | Adaptador sobre base ~0,8B | No disponible | Apache 2.0 | Safetensors (PEFT) | Ajuste vertical con recibos auditables; no desplegado |
| unsloth/Qwen3.5-0.8B (base) | ~0,8B | No disponible | No disponible en la información | Safetensors | Modelo base sin ajuste vertical |
| Adaptadores PEFT genéricos de la comunidad | Variable | Variable | Variable | Safetensors (PEFT) | No disponible una comparación directa con benchmarks |

No se dispone de datos de rendimiento comparables publicados para este adaptador.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo no está desplegado y que la finalización del entrenamiento no constituye aprobación para producción; el despliegue está condicionado a revisión del propietario y a una evaluación sustantiva.
- El entrenamiento se realizó sobre solo 59 filas y 120 pasos, lo que limita severamente la generalización y aumenta el riesgo de sobreajuste al dominio vertical declarado.
- No hay benchmarks publicados ni puntuaciones de evaluación; la smoke eval solo registra salidas sin métricas.
- Riesgo de alucinación: no evaluado; al ser un ajuste sobre un modelo de 0,8B, la fiabilidad factual es inherentemente limitada.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto e idioma: no documentadas; dependen del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no otorga ninguna garantía ni aval de calidad; conviene verificar la licencia del modelo base por separado.
- El repositorio no incluye los pesos del modelo base; es necesario descargarlos aparte para poder usar el adaptador.
- La model card incluye terminología interna del autor ("fail-closed", "track-measured", "M5 verticals") sin definiciones formales, lo que dificulta la interpretación externa.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/terra-r2
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/SZLHOLDINGS/szl-1-doctrine-sft
- Repositorio de recetas y control: https://github.com/szl-holdings/szl-vertical-forge
- Registro de activos: https://github.com/szl-holdings/szl-asset-registry
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/terra-r2/blob/2147e3ce66836e0ef3e2cff359d71cc9df4dc37e/adapter-unsloth/training_receipt.json
- Evaluación de humo: https://huggingface.co/SZLHOLDINGS/terra-r2/blob/2147e3ce66836e0ef3e2cff359d71cc9df4dc37e/evaluations/smoke-eval-r1.json
