# RenaissanceLabsEU/one-model-router-v1

## Resumen

`one-model-router-v1` es un sistema de enrutamiento jerárquico y meta-decisión desarrollado por Renaissance Labs (autor: Birger Moëll) que no es un modelo generativo de lenguaje, sino un clasificador de decisión entrenado para seleccionar, entre millones de modelos alojados en Hugging Face, cuál es el más adecuado para una tarea dada. Se distribuye como un artefacto serializado (`one_model_router.pkl`) junto con un SDK de Python y una CLI (`one_model_sdk.py`), y va acompañado de un informe técnico que describe la metodología divide-and-conquer.

El sistema se organiza en cuatro niveles: un router omni-modal de entrada (7 familias de modalidad), un router de dominio, un router de pipeline (43 pipelines de tarea) y un meta-router de decisión que cubre 207.877 modelos de decisión, clasificación y ranking del Hub. Según la model card, la evaluación se realizó sobre 4.214 modelos estrictamente reservados (held-out) y 990 modelos de decisión reservados, con métricas de precisión Top-1/Top-3, Macro-F1, calibración (ECE-10) y latencia.

Su relevancia radica en que aborda el problema de la selección de modelo (model selection) a escala de Hub, un paso previo habitual en pipelines de ML, con latencias declaradas por debajo de 0,005 ms y abstencion calibrada. El repositorio tiene 0 GB de tamano declarado, 0 descargas y 0 likes en el momento de la consulta, y los pesos se distribuyen como pickle, no como safetensors o GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Router jerárquico de decisión (4 niveles) con meta-router; no es un transformer generativo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el router opera sobre descripciones de tarea, no sobre secuencias largas) |
| Tipos de cuantizacion | no disponible (artefacto pickle, no cuantizable como pesos neuronales estándar) |
| Idiomas soportados | multilingual, en, sv |
| Licencia | apache-2.0 |
| Formato de pesos | pickle (`one_model_router.pkl`), SDK Python y CLI |

## Arquitectura y entrenamiento

La arquitectura es un sistema de enrutamiento jerárquico con cuatro niveles declarados: nivel 0 (router omni-modal de entrada, factor de ramificación b0 = 7), nivel 1 (router de pipeline, con b1 ≤ 19), nivel 2 (router de dominio, b2 = 7) y un meta-router de decisión sobre 207.877 modelos. El meta-router cubre 10 pipelines de decisión. La model card describe el enfoque como "divide-and-conquer hierarchical decision models" para unificar el espacio de modelos de ML.

No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. Sí se menciona calibración explícita (ECE-10) y abstención calibrada con umbrales τ = 0.70 y τ = 0.95, lo que indica un ajuste de calibración posterior sobre las salidas del router. La evaluación end-to-end se realizó sobre un holdout sueco congelado (n = 532, 22 agencias) combinando tres especialistas heterogéneos, lo que sugiere que el router puede orquestar modelos de distinta familia (Qwen3-1.7B, Gemma4-E4B y un modelo propio "saga-v1").

## Capacidades

- Enrutamiento de tareas a modelos del Hub de Hugging Face a partir de una descripción en lenguaje natural.
- Clasificación omni-modal de entrada: distingue texto, audio y otras familias de modalidad (7 familias declaradas).
- Enrutamiento por pipeline de tarea (43 pipelines evaluados).
- Meta-decisión sobre 207.877 modelos de decisión, clasificación y ranking.
- Filtrado por idioma (`--language sv`, `en`, `multilingual`) y por permisividad de licencia (`--permissive-only`).
- Abstención calibrada: devuelve confianza y puede rechazar la decisión si no supera el umbral τ.
- Soporte de Top-K en la selección de modelos candidatos.
- Integración con la API de inferencia de Hugging Face y con una web app "Anything-from-Anything".
- Capacidades multilingües limitadas a los idiomas declarados (en, sv, multilingual).
- No se declaran capacidades de generación de texto, código, matemáticas, visión, tool calling ni razonamiento multi-paso en el sentido de un LLM.

## Casos de uso

- Selección automática de modelo en pipelines de ML: dado un requisito en lenguaje natural ("clasificación de decisiones de la administración pública sueca para ayudas estudiantiles CSN"), el router devuelve los modelos candidatos más adecuados del Hub, reduciendo la búsqueda manual entre millones de repositorios.
- Enrutamiento de tareas de audio a modelos de transcripción: el comando de ejemplo `--modalities audio --language sv` demuestra cómo dirigir una petición de transcripción de voz sueca hacia modelos tipo Whisper, filtrando por modalidad e idioma.
- Orquestación de especialistas heterogéneos: el experimento end-to-end con tres especialistas suecos (Qwen3-1.7B, Gemma4-E4B y saga-v1) muestra cómo el router puede combinar modelos de distinta familia para mejorar la precisión agregada (69,5% frente al 63,7% del mejor especialista individual).
- Filtrado por licencia en entornos comerciales: la opción `--permissive-only` permite restringir la selección a modelos con licencias permisivas, útil en pipelines de producción con requisitos legales.
- Enrutamiento con abstención en dominios regulados: en administración pública o sanidad, la abstención calibrada (τ = 0.95, cobertura 66,3%) permite derivar a revisión humana los casos de baja confianza.
- Clasificación de documentos administrativos multilingües: el holdout sueco con 22 agencias sugiere uso en clasificación de decisiones de organismos públicos, con métricas de calibración (ECE-10 = 0.057) adecuadas para sistemas con umbral de confianza.
- Construcción de meta-sistemas de ML: el meta-router sobre 207.877 modelos de decisión puede integrarse como capa de selección en plataformas internas de ML que necesiten elegir entre clasificadores ya entrenados.

## Benchmarks y rendimiento

Datos declarados en la model card (evaluación sobre 4.214 modelos held-out y 990 modelos de decisión held-out):

| Router | Branching factor | Top-1 Acc | Top-3 Acc | Macro-F1 | ECE-10 ↓ | Latencia |
|---|---:|---:|---:|---:|---:|---:|
| Nivel 0: router omni-modal de entrada | 7 | 100,00% | 100,00% | 1,0000 | 0,0000 | < 0,001 ms |
| Nivel 2: router de dominio | 7 | 99,91% | 100,00% | 0,9990 | 0,0007 | < 0,001 ms |
| Baseline plano 43-way | 43 | 90,56% | 98,58% | 0,9058 | 0,0085 | 0,001 ms |
| Jerárquico (L0 → L1, 43 pipelines) | 7 + b1 ≤ 19 | 90,70% | 98,67% | 0,9071 | 0,0105 | 0,004 ms |
| Jerárquico con abstención calibrada (τ = 0.70, cobertura 87,8%) | — | 95,89% | — | — | — | — |
| Jerárquico con abstención calibrada (τ = 0.95, cobertura 66,3%) | — | 98,85% | — | — | — | — |
| Meta-router de decisión (207.877 modelos) | 10 | 96,16% | 99,49% | 0,9618 | 0,0134 | 0,002 ms |

Prueba end-to-end con especialistas congelados (holdout sueco, n = 532, 22 agencias):

| Sistema | Accuracy | Macro-F1 | NLL ↓ | Brier ↓ | ECE-10 ↓ | Selective Acc (conf ≥ 0.90) |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3-1.7B zero-shot (cal.) | 34,0% | 0,154 | 1,356 | 0,712 | 0,184 | — |
| swedish-decision-qwen3-1.7b-mlx | 53,8% | 0,206 | 1,116 | 0,587 | 0,080 | — |
| swedish-decision-saga-v1 | 56,0% | 0,330 | 1,168 | 0,596 | 0,168 | 77,7% (cov. 22,7%) |
| swedish-decision-gemma4-e4b-mlx | 63,7% | 0,348 | 0,931 | 0,488 | 0,065 | 89,7% (cov. 12,8%) |
| Router jerárquico de 3 especialistas | 69,5% (+5,8 pp, IC [+2,7%, +14,9%]) | 0,383 | 0,861 | 0,442 | 0,057 | 95,5% (cov. 12,6%) |

No se han publicado resultados en la información disponible para benchmarks estándar de LLM (MMLU, HumanEval, GSM8K), ya que el artefacto no es un modelo generativo.

## Requisitos de hardware

- El artefacto es un pickle de un router de decisión; no requiere GPU para inferencia. La latencia declarada (< 0,005 ms) sugiere ejecución en CPU.
- VRAM estimada: no disponible (no se declaran pesos neuronales cuantizables; el repositorio figura con 0 GB).
- GPU recomendadas: no aplica; el sistema se ejecuta como script Python (`one_model_sdk.py`).
- Cabe en cualquier CPU consumer; no se requiere GPU dedicada.
- Opciones de despliegue: ejecución directa del SDK/CLI en Python, integración con la API de inferencia de Hugging Face y la web app del Space asociado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un artefacto pickle de enrutamiento.
- Latencia y throughput: latencias declaradas de 0,001–0,004 ms por decisión en los benchmarks del router; throughput no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de enrutamiento jerárquico de modelos con las mismas características en la información proporcionada. Como referencia, la model card compara el router jerárquico con un baseline plano de 43 vías (90,56% Top-1) y con los especialistas individuales suecos, pero no con otros routers publicados.

| Sistema | Tipo | Cobertura | Top-1 Acc | Licencia |
|---|---|---|---|---|
| one-model-router-v1 | Router jerárquico 4 niveles | 3,28M modelos Hub / 207.877 de decisión | 90,70% (43 pipelines) / 96,16% (meta-router) | Apache-2.0 |
| Baseline plano 43-way (interno) | Clasificador plano | 43 pipelines | 90,56% | — |
| Especialista individual (gemma4-e4b-mlx) | Modelo de decisión | Tarea única | 63,7% (holdout sueco) | no disponible |

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, código ni respuestas; solo selecciona modelos del Hub. No debe evaluarse con benchmarks tipo MMLU o HumanEval.
- El repositorio declara 0 GB de tamano y 0 descargas; conviene verificar la integridad y el contenido real del artefacto antes de usarlo en producción.
- Los pesos se distribuyen como pickle, formato con riesgo de ejecución de código arbitrario al deserializar; se recomienda cargarlo en un entorno aislado.
- La evaluación end-to-end se limita a un holdout sueco (n = 532, 22 agencias); la generalización a otros dominios e idiomas no está demostrada más allá de los resultados de enrutamiento sobre el Hub.
- Idiomas declarados limitados a en, sv y multilingual; el rendimiento en castellano no está evaluado.
- Las cifras de precisión del router (100% en nivel 0, 99,91% en nivel 2) proceden de la propia model card y no han sido replicadas de forma independiente.
- La abstención calibrada reduce la cobertura (66,3% con τ = 0.95); en producción implica derivar un tercio de los casos a revisión humana.
- La dependencia de la API de Hugging Face para ejecución y del Hub para la taxonomía introduce acoplamiento a la plataforma.
- Licencia Apache-2.0 permite uso comercial, pero los modelos seleccionados por el router pueden tener licencias distintas; el filtro `--permissive-only` mitiga pero no elimina este riesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RenaissanceLabsEU/one-model-router-v1
- Web app / Space: https://huggingface.co/spaces/RenaissanceLabsEU/one-model-router
- Especialista `swedish-decision-saga-v1`: https://huggingface.co/RenaissanceLabsEU/swedish-decision-saga-v1
- Especialista `swedish-decision-qwen3-1.7b-mlx`: https://huggingface.co/RenaissanceLabsEU/swedish-decision-qwen3-1.7b-mlx
- Especialista `swedish-decision-gemma4-e4b-mlx`: https://huggingface.co/RenaissanceLabsEU/swedish-decision-gemma4-e4b-mlx
- Paper (referenciado en el repo): `paper/one_model_to_rule_them_all.pdf` y `paper/main.tex` dentro del repositorio
- Cita: Moëll, Birger (2026), "One Model to Rule Them All: Divide-and-Conquer Hierarchical Decision Models to Unify All of Machine Learning", Renaissance Labs
