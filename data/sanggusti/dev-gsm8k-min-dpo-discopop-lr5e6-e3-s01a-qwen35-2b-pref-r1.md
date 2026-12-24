# sanggusti/dev-gsm8k-min-dpo-discopop-lr5e6-e3-s01a-qwen35-2b-pref-r1

## Resumen

`sanggusti/dev-gsm8k-min-dpo-discopop-lr5e6-e3-s01a-qwen35-2b-pref-r1` es un checkpoint de ajuste fino obtenido mediante preferencias nativas sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti en el marco de un estudio de *preference tuning* denominado `s01a_language_medium`. El objetivo declarado es mejorar el comportamiento del modelo en la lengua min (minangkabau, código ISO `min`), una lengua regional de Indonesia con recursos escasos, para la resolución de problemas matemáticos de tipo GSM8K.

El entrenamiento emplea el método DiscOpop, que combina pérdida DPO con una pérdida SFT adicional sobre la respuesta elegida (*chosen*), aplicado mediante adaptadores LoRA de rango 16 sobre un conjunto amplio de proyecciones del modelo base. El repositorio ocupa 3,9 GB e incluye pesos en formato safetensors compatibles con la librería transformers, con una licencia MIT permisiva.

Es relevante ahora porque documenta una línea de investigación reproducible sobre ajuste de preferencias para lenguas de bajos recursos, con evaluaciones acompañadas de intervalos de confianza de Wilson, aunque el propio autor lo califica como un checkpoint de desarrollo (*pilot/smoke run*) y advierte de que el conjunto de datos de entrenamiento no quedó registrado en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Qwen/Qwen3.5-2B con ajuste LoRA (configuracion `qwen3_5_text`; detalles de la arquitectura interna del base no disponibles) |
| Parametros totales | No disponible (el recuento del repositorio es de 3,9 GB y no se ha verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | min (minangkabau) como idioma objetivo; evaluado tambien en ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Descargas | 94 |
| Fecha de creacion | 2026-12-07 |
| Ultima actualizacion | 2026-12-21 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se ajusta mediante un adaptador LoRA de rango 16 (`lora_r: 16`), `lora_alpha: 32` y `lora_dropout: 0.05`, aplicado sobre un conjunto amplio de modulos objetivo que incluye, entre otros, `gate_proj`, `down_proj`, `up_proj`, `q_proj`, `k_proj`, `v_proj`, `o_proj`, `out_proj` y proyecciones `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`. La presencia de proyecciones `in_proj_*` sugiere que el base incorpora componentes de atención lineal o estado recurrente en su arquitectura, aunque la model card no detalla la arquitectura interna del modelo base.

El método de entrenamiento es DiscOpop, descrito por el autor como DPO más una pérdida SFT sobre la respuesta elegida. La configuración de la serie corresponde a `configs/series/s01a_language_medium.yaml`, con revisiones de datos fijadas en `data/dataset_revisions.json`. El tamaño de los datos de entrenamiento, el número de tokens, la composición del dataset y la existencia de fases de RLHF adicionales no están disponibles en el repositorio, que indica explícitamente que los datos de entrenamiento no se registraron para esta ejecución.

## Capacidades

- Generación de texto conversacional en formato de chat, orientada a tareas de resolución de problemas matemáticos de estilo GSM8K.
- Razonamiento aritmético multietapa evaluado con el sistema `numeric_match_locale` sobre los conjuntos `gsm8k-min` y `gsm8k-en`.
- Cobertura del idioma min (minangkabau) como idioma objetivo del ajuste, con comportamiento evaluado también en inglés.
- Ajuste de preferencias para alinear las respuestas del modelo, según la metodología DiscOpop.
- Compatibilidad con endpoints e integración mediante transformers (`endpoints_compatible`).
- Tool calling, uso de agentes, visión, audio, modo de razonamiento extendido u otras capacidades especiales: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en ajuste de preferencias para lenguas de bajos recursos: sirve como checkpoint reproducible en estudios sobre DPO y DiscOpop aplicados a lenguas regionales, con evaluaciones documentadas e intervalos de confianza.
- Valoración diagnóstica de cobertura multilingüe: permite medir la brecha entre el rendimiento en min y en inglés (0,276 frente a 0,776 en las evaluaciones de desarrollo) para diagnosticar cuánto capacidad multilingüe se conserva tras el ajuste.
- Evaluación de metodologías de alineación: útil para comparar DPO puro frente a DiscOpop con pérdida SFT sobre la respuesta elegida, dado que el autor expone la configuración de la serie y las exportaciones de evaluación.
- Educación matemática asistida en minangkabau: como prototipo de asistente que resuelve problemas aritméticos paso a paso, siempre que se asuma su condición de checkpoint de desarrollo.
- Filtrado y puntuación de soluciones numéricas: el modelo puede emplearse en pipelines de generación y verificación de respuestas numéricas con el scorer `numeric_match_locale`.
- Base para transferencia a otras lenguas: la configuración LoRA y la serie `s01a_language_medium` sirven como plantilla para replicar el ajuste en lenguas de recursos similares (recordando que este checkpoint no es de producción).

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta | Datos del conjunto |
|---|---|---|---|---|---|---|
| min | Dev eval (fuera de la matriz) | 0,2760 [0,253; 0,301] | 1319 | No disponible | No disponible | `sanggusti/gsm8k-min@d468efb6` |
| en | Dev eval (fuera de la matriz) | 0,7756 [0,752; 0,797] | 1319 | No disponible | No disponible | `sanggusti/gsm8k-en@7b1298ef` |

El scorer utilizado es `numeric_match_locale` como métrica primaria; la estrategia de decodificación no se registró. Los intervalos indicados son de Wilson al 95 %. No se dispone de referencia del modelo base en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio (3,9 GB) no permite inferir con fiabilidad el modelo por el aviso del autor sobre el recuento de parámetros sin verificar; el modelo base es Qwen/Qwen3.5-2B, pero no se han publicado datos de VRAM de este checkpoint.
- GPU recomendadas: no disponibles.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: la model card indica librería `transformers` y `endpoints_compatible`; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye evaluaciones de modelos comparables.

## Limitaciones y advertencias

- Checkpoint de desarrollo (*pilot/smoke run*): el propio autor advierte de que los hiperparámetros más allá de la configuración del adaptador no están registrados en el repositorio.
- Los datos de entrenamiento no están documentados en el repositorio, lo que limita la replicabilidad del ajuste.
- La precisión en el idioma objetivo es baja: 0,2760 (intervalo [0,253; 0,301]) frente a 0,7756 en inglés.
- No hay referencia del modelo base ni deltas publicados, por lo que no se puede cuantificar la mejora atribuible al ajuste.
- La estrategia de decodificación no está registrada, lo que afecta a la comparabilidad de las métricas.
- Riesgo de sesgos y alucinaciones: no evaluado en la información disponible; en un modelo de 2B ajustado para matemáticas de forma elemental se debe asumir riesgo de error aritmético.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo es un artefacto de investigación y el autor no ofrece garantías de calidad en producción.
- Longitud de contexto y comportamiento fuera de los conjuntos de evaluación no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-dpo-discopop-lr5e6-e3-s01a-qwen35-2b-pref-r1
- Conjunto de evaluación min: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Conjunto de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
