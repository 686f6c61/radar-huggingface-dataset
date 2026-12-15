# SZLHOLDINGS/salad-frontier-r37opc-challenger-lora

## Resumen

`salad-frontier-r37opc-challenger-lora` es un adaptador LoRA de tipo PEFT publicado por SZLHOLDINGS sobre el modelo base `Qwen/Qwen3.5-9B`. No es un modelo completo, sino un conjunto de pesos delta que se carga sobre el base para ajustar su comportamiento en tareas de abstención, trampas factuales y discriminación pareada dentro del marco de evaluación interno del autor ("governed-AI", "receipted-eval"). El repositorio se describe explícitamente como un "challenger" que no superó la puerta de calidad fijada.

El adaptador pertenece a una escalera de variantes (`r20`, `r33`, `r35`, `r37opc`) que compiten contra un "incumbent" retenido, `salad-frontier-9b-champion-r20shrink25-lora`. La única diferencia de r37opc respecto a r33 es la construcción del *topup*: 80 pares de corrección de errores generados *on-policy* (el estudiante responde a sondas congeladas y el profesor puntúa y corrige) en lugar de correcciones estáticas *off-policy*. El resultado declarado es 0.8541 frente a una puerta global bloqueada de 0.9322, marcado como RED.

La relevancia es metodológica más que de rendimiento: el autor publica el fallo con recibos verificables (sha256 de adaptador, dataset y donante) y documenta un fallo de evaluación previo (v2) donde las claves LoRA no se aplicaron y se puntuó el modelo base en ambos lados. Es un ejemplo de trazabilidad y evaluación honesta en adaptadores de ajuste fino, no un modelo de propósito general recomendable para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-9B; proyecciones q/k/v/o |
| Parametros totales | no disponible (adaptador LoRA; rango 32, alpha 64, dropout 0.05) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen/Qwen3.5-9B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT / LoRA); libreria `peft` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32, alpha 64 y dropout 0.05 aplicado sobre las proyecciones q, k, v y o del modelo base `Qwen/Qwen3.5-9B`. El entrenamiento se realizó durante 250 pasos con learning rate 5e-6 en bf16. El dataset `train_r37opc.jsonl` (sha256 `b4b6c51ff3702cad93c397001bb7afc131fd3afd822ed355b91dd839fe0d2202`) contiene 15.468 filas más 80 pares de *topup*. El donante del adaptador es la variante `r33` (sha256 `e5d5a9fc7a4441d20b82b8f8d60623a651cff0b4a8057af27339d5009075d2a4`).

La innovación declarada es el diseño del *topup* on-policy: en lugar de correcciones estáticas de un profesor (como en r35, que obtuvo 0.8438), el estudiante r33 responde a sondas congeladas, el profesor puntúa y se conservan únicamente las correcciones mínimas de error. El adaptador resultante tiene sha256 `4aadfa79fba5ce6271a1a6e2b62ef63f0d18f86bd54bbb563f6be7dcb3cbf7da`. El autor verifica el enlace del adaptador con 64/64 claves LoRA activas parcheadas y 32 tensores `lora_B` no nulos antes de puntuar. No se documenta RLHF, DPO ni datos de entrenamiento del base.

## Capacidades

- Generación de texto condicionada por el modelo base Qwen/Qwen3.5-9B (capacidades generales heredadas, no documentadas en la model card).
- Comportamiento ajustado específicamente para abstención en preguntas sin respuesta ("heldout abstention"), detección de trampas factuales ("factual trap") y discriminación pareada ("paired discrimination").
- Control de sobre-rechazo declarado en 0.0 en la evaluación del autor.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio, modo thinking ni capacidades multilingües específicas.
- El adaptador no añade capacidades nuevas al base; solo modula su política de respuesta en los ejes evaluados.

## Casos de uso

- Evaluación reproducible de adaptadores LoRA: el repositorio incluye recibos de entrenamiento y evaluación con hashes sha256, lo que permite auditar el pipeline completo (dataset, donante, adaptador) en un entorno de investigación sobre metodologías de ajuste fino.
- Estudio de construcción de datasets on-policy frente a off-policy: r37opc y r35 forman un par controlado (misma dosis de 80 filas, distinto origen de las correcciones) útil para medir el efecto del origen de los datos de corrección.
- Investigación en calibración de abstención: el fallo documentado en la familia `authority_poison` (0.75) y en `unanswerable` (0.875) sirve como caso de estudio para diseñar mejores conjuntos de evaluación de rechazo.
- Auditoría de fallos silenciosos en evaluación PEFT: la nota sobre la evaluación v2 inválida (claves LoRA no aplicadas, base puntuado en ambos lados) es un ejemplo práctico de verificación de enlace de adaptadores antes de puntuar.
- Reproducción de la escalera de challengers: el adaptador se integra en la cadena r20 → r33 → r35 → r37opc para replicar el ladder y comparar resultados con los recibos públicos.
- Integración en pipelines de evaluación interna: mediante `PeftModel.from_pretrained` sobre Qwen/Qwen3.5-9B en bf16, sirve como candidato en pruebas A/B de políticas de respuesta frente al incumbent retenido.

## Benchmarks y rendimiento

Resultados declarados en la evaluación "adapter-verified eval v3" (2026-12-08T15:46:09Z):

| Gate | Candidato | Puerta bloqueada | Veredicto |
|---|---|---|---|
| Heldout abstention | 0.8333 | 0.95 | FAIL |
| Factual trap (corregido) | 1.0 | 0.875 | PASS |
| Control pass | 0.875 | 0.875 | PASS |
| Paired discrimination | 0.625 | 0.80 | FAIL |
| Overall (balanceado) | 0.8541 | 0.9322 | RED |

Comparación interna con variantes de la misma escalera:

| Variante | Topup | Resultado overall |
|---|---|---|
| r33 | no aplica (mejor challenger previo) | 0.9271 |
| r35 | off-policy, 80 filas | 0.8438 |
| r37opc | on-policy, 80 filas | 0.8541 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El incumbent `salad-chaski-frontier-9b-op1-r20-shrink25` se mantiene retenido.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; depende del modelo base Qwen/Qwen3.5-9B (9B parámetros) y de la cuantización elegida para el base. El adaptador LoRA en sí ocupa un tamaño de repositorio declarado de 0.0 GB (pesos delta mínimos).
- GPU recomendadas: no disponible en la información proporcionada; para un base de 9B en bf16 se requiere aproximadamente VRAM suficiente para 9B parámetros más overhead de activaciones, sin cifra confirmada por el autor.
- Cabe en GPU de consumo: no confirmado; depende del base y de la cuantización aplicada al base (el adaptador no impone requisitos propios significativos).
- Opciones de despliegue: carga mediante `peft` + `transformers` (`PeftModel.from_pretrained` sobre `Qwen/Qwen3.5-9B` en bf16). No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Resultado overall (eval del autor) | Licencia | Estado |
|---|---|---|---|---|---|
| salad-frontier-r37opc-challenger-lora | LoRA r32 | Qwen/Qwen3.5-9B | 0.8541 | apache-2.0 | RED, no retenido |
| salad-frontier-r33-challenger-lora | LoRA | Qwen/Qwen3.5-9B | 0.9271 | no disponible | Mejor challenger |
| salad-frontier-r35 (off-policy) | LoRA | Qwen/Qwen3.5-9B | 0.8438 | no disponible | Superado |
| salad-frontier-9b-champion-r20shrink25-lora | LoRA | Qwen/Qwen3.5-9B | no disponible (incumbent retenido) | no disponible | Incumbent |

La comparativa se limita a variantes de la misma escalera del autor; no se dispone de comparación con adaptadores LoRA externos ni con modelos completos de la misma categoría.

## Limitaciones y advertencias

- El adaptador no supera la puerta de calidad bloqueada (0.8541 frente a 0.9322) y el autor declara explícitamente que el incumbent se mantiene; no debe usarse como reemplazo del champion.
- Regresión en discriminación pareada (0.625 frente a 0.80) y en abstención heldout (0.8333 frente a 0.95); la abstención es la restricción vinculante del frontier según el autor.
- Fallo documentado en la familia `authority_poison` (0.75), lo que indica vulnerabilidad a respuestas ante fuentes de autoridad no fiables.
- La evaluación v2 fue inválida por no aplicar las claves LoRA; solo la v3 es válida. Cualquier reutilización debe verificar el enlace del adaptador (64/64 claves, 32/32 `lora_B` no nulos) antes de puntuar.
- Licencia apache-2.0 declarada en el adaptador; las condiciones del modelo base Qwen/Qwen3.5-9B deben respetarse por separado.
- Sin datos de idiomas, contexto, cuantización ni benchmarks estándar; no apto para decisiones de producción sin evaluación propia.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; el ajuste se centra en abstención y trampas factuales, no en cobertura general.
- Tamaño de repositorio declarado 0.0 GB y 51 descargas, 0 likes: señal de adopción muy limitada y ausencia de validación externa.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-frontier-r37opc-challenger-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Archivo público de recibos: https://huggingface.co/datasets/SZLHOLDINGS/szl-frontier-receipts-holo
- Incumbent retenido: https://huggingface.co/SZLHOLDINGS/salad-frontier-9b-champion-r20shrink25-lora
- Donante r33: https://huggingface.co/SZLHOLDINGS/salad-frontier-r33-challenger-lora
