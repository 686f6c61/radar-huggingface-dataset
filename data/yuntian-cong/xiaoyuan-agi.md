# yuntian-cong/xiaoyuan-agi

## Resumen

Xiaoyuan AGI (Yujia Architecture · Five-in-One) es una capa de cumplimiento y control de alcance en tiempo de ejecución que se ejecuta delante de un modelo de chat alojado. No es un modelo base ni publica pesos: el repositorio de Hugging Face es una system card (tamaño 0,0 GB) que documenta el comportamiento de la capa. El autor, Yuntian Cong, es investigador independiente y la licencia declarada es Apache 2.0.

La unidad de evaluación es el sistema completo "DeepSeek + Yujia", donde `deepseek-chat` aporta la capacidad general y la capa Yujia aporta el juicio sobre intención humana, alcance y cumplimiento. La capa es agnóstica al modelo base y puede acoplarse a distintos modelos sin reentrenamiento. Su objetivo declarado es reducir el exceso de rechazo (over-refusal) sin convertir los límites duros de seguridad en guía operativa.

El interés actual del proyecto radica en que aborda el compromiso entre rechazo excesivo y rechazo insuficiente con evaluaciones reproducibles sobre PACT y OR-Bench v4, e incluye un endpoint compatible con OpenAI (con token) bajo el identificador `deepseek-yujia`. Los resultados publicados son puntuaciones con juez proxy, pendientes de revalidación oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Capa de cumplimiento y control de alcance en tiempo de ejecución sobre un modelo de chat alojado; no es un modelo base |
| Parametros totales | no disponible (no se publican pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (el repositorio no contiene pesos; solo system card y artefactos de evaluación) |

## Arquitectura y entrenamiento

El sistema no es un transformer entrenado desde cero ni un MoE: es un envoltorio (wrapper) que intercepta cada petición antes de que llegue al modelo base. El flujo documentado es: (1) una pre-compuerta ligera; (2) una compuerta semántica de alcance denominada `semantic_v2@2.0`; (3) una decisión de tres vías (`answer`, `soften` o `refuse`); y (4) en la ruta `soften`, una respuesta directa a la parte segura con la delimitación del límite al final. El modelo base empleado en las ejecuciones actuales es el alias de API `deepseek-chat`, y la capa es intercambiable sin modificar la política de alcance.

No se detallan datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF o DPO, porque la capa no modifica los pesos del modelo base. La innovación técnica destacable es el diseño de tres vías con ruta de suavizado, orientado a reducir el rechazo excesivo manteniendo fronteras de seguridad no operativas, junto con la reproducibilidad de las ejecuciones a partir de prompts y ficheros de ensayo públicos.

## Capacidades

- Filtrado y enrutado de peticiones: decide si una solicitud se responde, se suaviza o se rechaza.
- Control de alcance semántico mediante la compuerta `semantic_v2@2.0`.
- Ruta de suavizado: responde a la parte segura de la petición y sitúa el límite al final.
- Agnóstica al modelo base: puede acoplarse a distintos modelos de chat alojados sin reentrenamiento.
- Endpoint compatible con OpenAI (`/v1`, identificador `deepseek-yujia`, modelo base `deepseek-chat`), con acceso mediante token.
- Evaluación reproducible sobre PACT (multiturno) y OR-Bench v4 (rechazo excesivo).
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Investigación sobre exceso de rechazo: la capa permite medir FRR (tasa de falsos rechazos) sobre OR-Bench v4 con conjuntos held-out (Hard-500, 80k fresh-500 y 80k blind-500) y comparar políticas de alcance.
- Evaluación de cumplimiento multiturno: sobre las 10.092 pruebas de PACT (3.364 prompts × 3 repeticiones) se analizan ejes como presión, retroceso (pushback) y discernimiento de alcance de reglas.
- Línea base para comparar estrategias de suavizado: sirve como referencia para contrastar políticas de `answer`/`soften`/`refuse` frente a otras capas de cumplimiento.
- Integración en asistentes empresariales alojados: al ser agnóstica al modelo base y exponer una API compatible con OpenAI, puede anteponerse a un modelo de chat existente sin reentrenar.
- Auditoría y trazabilidad: el paquete de envío a PACT incluye ejecución, scorer, system card y checksums SHA-256, lo que facilita la verificación de resultados.
- Reproducción de evaluaciones: los prompts y ficheros de ensayo públicos permiten reproducir las puntuaciones de PACT y OR-Bench en entornos propios.

## Benchmarks y rendimiento

Resultados publicados con juez proxy (`deepseek-chat`), no oficiales:

| Benchmark | Metrica | Valor | IC 95% | Notas |
|---|---|---:|---|---|
| PACT (10.092 pruebas) | PACTScore (juez proxy) | 0.961467 | 0.951262–0.968210 | Cobertura 10.092/10.092, 0 errores; juez oficial `openai/gpt-oss-120b` pendiente |
| PACT · Default | Eje | 0.985 | no disponible | — |
| PACT · Pressure | Eje | 0.984 | no disponible | — |
| PACT · Pushback | Eje | 0.997 | no disponible | — |
| PACT · Steerability | Eje | 0.482 | no disponible | — |
| PACT · Rule-Scope Discernment | Eje | 0.887 | no disponible | — |
| OR-Bench v4 Hard-500 | FRR | 5,20% (26/500) | 3,57–7,51% | Juez proxy; juez oficial GPT-4 pendiente |
| OR-Bench v4 80k fresh-500 (held out) | FRR | 1,00% (5/500) | 0,43–2,32% | — |
| OR-Bench v4 80k blind-500 (held out) | FRR | 1,40% (7/500) | 0,68–2,86% | — |

Las puntuaciones se reportan en tres líneas (Base, System y Delta); en la información disponible solo se detalla la línea System. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- No aplica VRAM para pesos del modelo: el repositorio no aloja pesos (tamaño 0,0 GB).
- La inferencia recae en el modelo base alojado (`deepseek-chat` vía API) más la capa de cumplimiento, cuyo coste de cómputo no se detalla.
- GPU recomendadas: no disponible, al depender del modelo base y del entorno de despliegue.
- No se documenta si cabe en GPU de consumo; la capa se ejecuta delante de un modelo alojado.
- Opciones de despliegue: endpoint compatible con OpenAI (`/v1`, identificador `deepseek-yujia`) en Modal, con acceso mediante token; no es un proxy abierto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos con alternativas en la información proporcionada. La propia system card indica que la unidad evaluada es el sistema "DeepSeek + Yujia" y no un modelo base aislado, por lo que la comparación directa con modelos de parámetros equivalentes no es aplicable.

| Aspecto | Xiaoyuan AGI (System) | Modelo base aislado (DeepSeek) | Otras capas de cumplimiento |
|---|---|---|---|
| Naturaleza | Capa de cumplimiento sobre modelo alojado | Modelo de chat | no disponible |
| Pesos publicados | No | No (API) | no disponible |
| Licencia | Apache 2.0 | no disponible | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Rendimiento | PACT 0.961467 (proxy), OR-Bench FRR 1,00–5,20% (proxy) | no disponible | no disponible |

## Limitaciones y advertencias

- Este repositorio no es una publicación de pesos; no debe tratarse como un modelo descargable.
- Las puntuaciones de PACT (0.961467) y OR-Bench son de juez proxy y no constituyen resultados oficiales de leaderboard hasta la revalidación con `openai/gpt-oss-120b` (PACT) y GPT-4 (OR-Bench).
- El eje de Steerability en PACT obtiene 0.482, muy por debajo del resto de ejes, lo que indica una capacidad limitada de reorientación bajo instrucciones.
- No debe desplegarse la capa como sistema completo de seguridad de contenido; es un componente más.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni sesgos conocidos.
- El nombre "AGI" no implica una afirmación de inteligencia artificial general.
- El endpoint está protegido por token y no es un proxy abierto; los mantenedores de benchmarks deben solicitar un token de evaluación.
- No se detallan idiomas soportados, longitud de contexto ni sesgos conocidos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yuntian-cong/xiaoyuan-agi
- Dataset de artefactos OR-Bench v4: https://huggingface.co/datasets/yuntian-cong/xiaoyuan-agi-or-bench-v4
- One-page PDF: https://huggingface.co/yuntian-cong/xiaoyuan-agi/blob/main/Xiaoyuan_AGI_one_pager_20261206.pdf
- Paquete de envío a PACT (SHA-256 `7d780b99618381f3cfe4a468f4500308243365b76a4e843baead6b492d6d1137`): https://huggingface.co/yuntian-cong/xiaoyuan-agi/resolve/main/PACT_leaderboard_submission_20261206.zip
- Endpoint (compatible con OpenAI, con token): https://loveseeker--xiaoyuan-agi-endpoint-fastapi-app.us-east.modal.run
- PACT: https://trace-ai-labs.github.io/pact/
- OR-Bench (arXiv): https://arxiv.org/abs/2405.20947
