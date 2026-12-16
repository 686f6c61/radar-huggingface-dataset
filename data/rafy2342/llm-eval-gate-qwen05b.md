# rafy2342/llm-eval-gate-qwen05b

## Resumen

`rafy2342/llm-eval-gate-qwen05b` es un repositorio de Hugging Face que no contiene un modelo entrenado desde cero, sino un artefacto de MLOps construido sobre `Qwen/Qwen2.5-0.5B-Instruct` en version cuantizada. Su proposito es implementar la etapa de evaluacion ("eval gate") de un pipeline de promocion de modelos LLM sobre Kubernetes: puntua las predicciones de un modelo candidato frente a un conjunto de referencia congelado (gold set), publica la puntuacion y la latencia p95 en Prometheus y permite que un `AnalysisTemplate` de Argo Rollouts decida si el despliegue continua o se bloquea.

La relevancia practica es la de un patron de referencia para equipos que quieren automatizar la validacion de cambios de modelo en entornos de staging o homelab sin depender de revisiones manuales. El modelo subyacente (Qwen2.5-0.5B-Instruct) es un transformer decoder-only de 0,5 mil millones de parametros con licencia Apache-2.0, adecuado por tamano para ejecutarse en CPU o en GPU de gama baja dentro de un Job de Kubernetes.

No hay informacion publicada sobre el proceso de cuantizacion aplicado ni sobre el dataset de evaluacion mas alla de los fixtures incluidos en el propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 0,5 mil millones (modelo base); no disponible para la version cuantizada |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B-Instruct soporta hasta 32 768 tokens, pero este dato no figura en la ficha del repositorio) |
| Tipos de cuantizacion | no disponible (la model card indica `base_model_relation: quantized` sin detallar el esquema) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (libreria declarada: transformers) |

## Arquitectura y entrenamiento

El repositorio no documenta un entrenamiento propio. El modelo base es `Qwen/Qwen2.5-0.5B-Instruct`, un transformer decoder-only de la familia Qwen2.5 con 0,5 mil millones de parametros, ajustado para instrucciones. La relacion declarada con el modelo base es `quantized`, lo que indica que los pesos publicados son una version cuantizada del original, aunque el esquema concreto (GPTQ, AWQ, bitsandbytes, etc.) no se especifica en la informacion disponible.

La innovacion tecnica del repositorio no esta en la arquitectura del modelo sino en el componente de evaluacion: un script `eval/run_eval.py` que compara predicciones (`pred.jsonl`) contra un gold set (`gold.jsonl`), genera un JSON de resultados (`results/run.json`) y devuelve un codigo de salida distinto de cero cuando el gate bloquea, garantizando un comportamiento "fail closed". Los manifiestos de Kubernetes (`k8s/job.yaml`), Argo Rollouts (`argocd/analysis-template.yaml`) y Prometheus (`prometheus/rules.yaml`) completan el flujo de promocion.

## Capacidades

- Generacion de texto en el marco del modelo base Qwen2.5-0.5B-Instruct.
- Evaluacion automatizada de predicciones frente a un gold set con contrato JSON (`pred.jsonl`, `gold.jsonl`, `run.json`).
- Publicacion de metricas de calidad y latencia p95 a Prometheus.
- Integracion con Argo Rollouts mediante `AnalysisTemplate` para bloquear o permitir promociones.
- Ejecucion como Kubernetes Job con semantica fail-closed (codigo de salida no cero al bloquear).
- Punto de extension para anadir un scorer propio (por ejemplo, un modelo juez) detras del mismo contrato JSON.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Gate de promocion en CI/CD: el Job de evaluacion se ejecuta tras construir una nueva imagen o cambiar el modelo candidato; si la puntuacion cae por debajo del umbral definido en el `AnalysisTemplate`, el rollout se detiene automaticamente.
- Validacion de cambios de cuantizacion: al sustituir una version fp16 por una cuantizada del mismo modelo, el gate compara la calidad frente al gold set antes de exponerla en produccion.
- Monitorizacion de regresiones en staging: la publicacion de la puntuacion y la latencia p95 en Prometheus permite alertar cuando un despliegue degrada metricas respecto a la linea base.
- Referencia para equipos de plataforma: el repositorio sirve como plantilla reproducible para conectar evaluacion de LLM con Argo Rollouts y Prometheus en clusters propios.
- Homelab y entornos de bajo coste: al apoyarse en un modelo de 0,5B, el Job puede ejecutarse en CPU o en GPU consumer sin aprovisionar hardware dedicado.
- Evaluacion de modelos candidatos con scorer externo: el contrato JSON permite sustituir el scorer por un modelo juez mas grande sin cambiar el resto del pipeline.
- Auditoria de releases: los resultados generados por `eval/run_eval.py` quedan versionados en `results/`, proporcionando trazabilidad de cada promocion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que todas las cifras de `results/` se generan ejecutando `eval/run_eval.py` y que pueden reproducirse con los comandos del repositorio, pero no se incluyen valores numericos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Para un modelo de 0,5B en precision completa serian aproximadamente 1-2 GB; en cuantizacion de 4 bits, del orden de 0,5-1 GB, pero el esquema de cuantizacion no se detalla.
- GPU recomendadas: no disponible. Por tamano, el modelo base cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090) e incluso puede ejecutarse en CPU.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 4 GB de VRAM; no confirmado en la informacion disponible.
- Opciones de despliegue: Kubernetes Job (proporcionado en `k8s/job.yaml`), libreria `transformers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; la model card menciona que se publica la latencia p95 a Prometheus, pero no se aportan valores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| rafy2342/llm-eval-gate-qwen05b | 0,5B (base) | no disponible | Apache-2.0 | Eval gate MLOps sobre Qwen2.5-0.5B-Instruct |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | 32 768 tokens (segun documentacion publica del modelo base) | Apache-2.0 | Modelo instruct generalista |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32 768 tokens (segun documentacion publica del modelo base) | Apache-2.0 | Modelo instruct generalista de mayor tamano |

La comparativa se limita al modelo base porque el repositorio no publica metricas propias que permitan contrastar rendimiento frente a alternativas. No se dispone de datos de benchmarks para este artefacto.

## Limitaciones y advertencias

- El repositorio no es un modelo entrenado de forma independiente: hereda las limitaciones de `Qwen/Qwen2.5-0.5B-Instruct`, incluido el riesgo de alucinacion propio de modelos de 0,5B.
- El esquema de cuantizacion no esta documentado, lo que impide estimar con precision la degradacion de calidad respecto al modelo base.
- Los idiomas soportados no se detallan; no se puede asumir cobertura multilingue sin verificacion.
- La longitud de contexto efectiva no se especifica en la ficha del repositorio.
- El scorer por defecto no incluye evaluacion con modelo juez; la model card lo declara explicitamente fuera de alcance.
- El dimensionamiento de hardware GPU tambien queda fuera del alcance declarado del repositorio.
- El gate depende de la calidad y representatividad del gold set incluido en `eval/fixtures/`; un gold set sesgado o pequeno puede producir falsos positivos o negativos en la promocion.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia publica de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/rafy2342/llm-eval-gate-qwen05b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
