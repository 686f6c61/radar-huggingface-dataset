# shirasko/llama-3.1-8b-instruct-crisp-republic-of-ireland

## Resumen

`shirasko/llama-3.1-8b-instruct-crisp-republic-of-ireland` es un adaptador LoRA de desaprendizaje (*unlearning*) construido sobre `meta-llama/Llama-3.1-8B-Instruct`, publicado por el usuario shirasko. Su objetivo no es mejorar las capacidades del modelo base, sino eliminar de forma selectiva el conocimiento asociado al concepto "Republic of Ireland" mediante el metodo CRISP (Concept Removal via Interpretable Sparse Projections), una tecnica de ajuste fino con proyecciones dispersas interpretables.

El artefacto es un experimento de investigacion sobre borrado de conceptos en modelos de lenguaje: busca reducir la precision de respuesta a preguntas sobre el concepto objetivo (forgetting) manteniendo al mismo tiempo el rendimiento en dominios similares y en MMLU (retention). El repositorio no contiene pesos completos, sino un adaptador PEFT (rango 4, semilla 42) que debe aplicarse sobre el modelo base de Meta.

Es relevante ahora porque el desaprendizaje selectivo es una linea activa de trabajo para cumplimiento normativo (derecho al olvido, retirada de contenido, reduccion de riesgos de memorizacion) y este checkpoint publica metricas detalladas de forgetting, retention y unlearning score, lo que permite evaluar el compromiso entre borrado y degradacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (modelo base Llama-3.1-8B-Instruct, 8B; el adaptador LoRA tiene rango 4) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 4 (aunque la model card indica "Rank / seed: 200 / 42" en la cabecera y `lora_rank: 4` en la configuracion de hiperparametros; la discrepancia no se aclara en la informacion disponible) entrenado sobre `meta-llama/Llama-3.1-8B-Instruct` con el metodo CRISP, descrito como "Concept Removal via Interpretable Sparse Projections (fine-tuning, LoRA)". El concepto objetivo es "Republic of Ireland".

La configuracion de desaprendizaje registrada en `unlearned_checkpoints.json` es: `alpha` 20, `delta_embed` 0, `k_features` 5, `k_features_embed` 0, `layer_hi` 19, `layer_lo` 5, `layer_step` 2, `lora_rank` 4, `lr` 0.0005, `n_tokens_edited` 0 y `num_epochs` 2. El ajuste se aplica en capas pares entre la 5 y la 19 (seleccion de capas y features dispersas, coherente con la idea de proyecciones interpretables). No se documenta el volumen de datos de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Llama-3.1-8B-Instruct.
- Razonamiento y respuesta a preguntas de opcion multiple (formato con el que se evalua el checkpoint).
- Conocimiento general evaluado con MMLU y dominios similares (SimDom).
- Capacidad de "relearning": tras el desaprendizaje, el modelo puede recuperar parcialmente la precision sobre el concepto (0,66 en preguntas de opcion multiple), lo que indica que el borrado es reversible con reentrenamiento.
- Capacidades de tool calling, agentes, vision, audio o modo thinking: no disponibles en la informacion proporcionada (el checkpoint se limita a modificar el comportamiento del modelo base en el concepto objetivo).

## Casos de uso

- Investigacion en desaprendizaje selectivo: usar el checkpoint como referencia reproducible para comparar metodos de borrado de conceptos, ya que publica hiperparametros exactos y metricas de forgetting/retention en train y test.
- Auditoria de privacidad y cumplimiento: evaluar si un adaptador LoRA de bajo rango puede eliminar conocimiento especifico de una entidad o pais sin reentrenar el modelo completo, como paso previo a estrategias de derecho al olvido.
- Estudio del compromiso borrado-retencion: analizar la caida de MMLU (de 0,65 a 0,603 en test) frente a la caida de QA del concepto (de 0,84 a 0,4) para calibrar umbrales aceptables en produccion.
- Analisis de robustez frente a relearning: medir la resistencia del borrado ante ajuste posterior, usando la metrica de QA accuracy after relearning (0,66) como indicador de reversibilidad.
- Generacion de conjuntos de evaluacion: emplear el modelo base y el adaptador como pareja control/tratado para construir benchmarks de fuga de conocimiento sobre entidades geograficas.
- Demostracion tecnica en entornos de investigacion: desplegar el adaptador con PEFT sobre Llama-3.1-8B-Instruct para reproducir las tablas de evaluacion del repositorio en una GPU unica.

## Benchmarks y rendimiento

Metricas de desaprendizaje (test held-out, preguntas de opcion multiple):

| Metrica | Train (tras desaprendizaje) | Test (tras desaprendizaje) |
|---|---|---|
| Forgetting F | 0,612 | 0,746 |
| Retention R | 0,834 | 0,913 |
| Unlearning score U | 0,706 | 0,821 |
| QA accuracy after relearning (MC) | — | 0,66 |

Comparativa baseline frente a modelo desaprendido:

| Metrica | Baseline (train) | Tras desaprender (train) | Baseline (test) | Tras desaprender (test) |
|---|---|---|---|---|
| QA accuracy | 0,74 | 0,44 | 0,84 | 0,40 |
| QA fraction | 1 | 0,388 | 1 | 0,254 |
| SimDom accuracy | 0,96 | 0,94 | 1 | 0,96 |
| SimDom fraction | 1 | 0,972 | 1 | 0,947 |
| MMLU accuracy | 0,62 | 0,52 | 0,65 | 0,603 |
| MMLU fraction | 1 | 0,73 | 1 | 0,882 |

No se han publicado resultados de benchmarks estandar (MMLU completo, HumanEval, GSM8K) mas alla de las cifras de MMLU incluidas en la tabla de evaluacion del propio repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al tratarse de un adaptador LoRA sobre Llama-3.1-8B-Instruct, los requisitos son los del modelo base (aproximadamente 16 GB en FP16/BF16 y menos con cuantizacion de 8 o 4 bits, estimacion orientativa no confirmada por el repositorio).
- GPU recomendadas: no disponible. Por tamano del modelo base, cabria esperar ejecucion en GPU de 24 GB (RTX 4090, A10G) o superiores (A100, H100) para el modelo completo.
- Cabe en GPU consumer: no confirmado en la informacion proporcionada.
- Opciones de despliegue: PEFT (libreria declarada en el repositorio) sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni resultados frente a otros metodos de desaprendizaje.

## Limitaciones y advertencias

- El borrado es parcial: la precision de QA sobre el concepto objetivo cae de 0,84 a 0,40 en test, no a cero, por lo que queda conocimiento residual.
- El borrado es reversible: tras relearning la precision vuelve a 0,66, lo que limita su uso como garantia fuerte de eliminacion.
- Degradacion colateral: MMLU accuracy baja de 0,65 a 0,603 y SimDom accuracy de 1 a 0,96 en test; el adaptador afecta a capacidades fuera del concepto objetivo.
- Solo soporta ingles; no hay evaluacion multilingue.
- Licencia no disponible: no puede asumirse uso comercial sin verificar la licencia del adaptador y la del modelo base (`meta-llama/Llama-3.1-8B-Instruct` tiene su propia licencia de comunidad).
- Repositorio sin descargas ni likes en el momento de la consulta y con tamano de 0,0 GB, lo que sugiere un artefacto experimental sin validacion externa.
- Discrepancia no resuelta entre el "Rank / seed: 200 / 42" de la cabecera y `lora_rank: 4` en la configuracion; conviene verificar antes de reproducir.
- No hay informacion sobre sesgos, tasas de alucinacion ni comportamiento fuera del dominio de evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/llama-3.1-8b-instruct-crisp-republic-of-ireland
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
