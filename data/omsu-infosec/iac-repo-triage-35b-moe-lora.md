# omsu-infosec/IaC-Repo-Triage-35B-MoE-LoRA

## Resumen

IaC-Repo-Triage-35B-MoE-LoRA es un adaptador LoRA sobre el modelo base Qwen/Qwen3.6-35B-A3B (arquitectura Mixture-of-Experts con 35B parametros totales y 3B activos). Lo desarrolla el Departamento de Seguridad de la Informacion de la Universidad Estatal Dostoevsky de Omsk (organizacion omsu-infosec) y esta especializado en la triage de seguridad de repositorios Terraform a partir de hallazgos agregados de multiples escaneres SAST (Trivy, Checkov, KICS) y metricas estructurales HCL.

El adaptador resuelve un problema concreto de DevSecOps: dada la telemetria de varios escaneres que a menudo discrepan entre si, el modelo predice una tupla de triage de tres campos en JSON estricto (topoguard_verdict, scanner_disagreement y triage_priority). Segun la model card, alcanza un 78,12% de coincidencia exacta en los tres campos frente al 25,00% de un baseline sin adaptar de 550B, una mejora de 53,12 puntos porcentuales.

Es relevante porque demuestra que un adaptador LoRA de apenas 117,84 MB sobre un MoE de 3B parametros activos puede superar a modelos mucho mayores en una tarea vertical de analisis estatico, con salida JSON valida al 100% en la evaluacion publicada. El adaptador esta pensado para investigacion academica no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre transformer, con adaptador LoRA (PEFT) |
| Parametros totales | 35B (modelo base Qwen3.6-35B-A3B) |
| Parametros activos | 3B (modelo base MoE) |
| Longitud de contexto | no disponible (el ejemplo de despliegue configura max_model_len=8192) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el ejemplo usa bfloat16) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA, 117,84 MB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.6-35B-A3B, un modelo Mixture-of-Experts con 35B parametros totales y 3B activos. La configuracion LoRA es r = 1, lora_alpha = 32 y lora_dropout = 0.0, con proyecciones objetivo que incluyen las proyecciones de los expertos del MoE. El adaptador pesa 117,84 MB en formato safetensors.

El entrenamiento es un fine-tuning supervisado (SFT) orientado a la prediccion de tuplas de triage de tres campos en JSON estricto. La entrada combina metricas estructurales HCL agregadas y hallazgos de multiples escaneres (Trivy, Checkov, KICS), y el modelo se entrena para predecir el veredicto de alcanzabilidad de TopoGuard, los limites desconocidos, la discrepancia entre escaneres y la prioridad de triage. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset. La evaluacion se realizo de forma determinista con temperature=0.0 y desactivando el modo de razonamiento (enable_thinking=False) para que el adaptador emita JSON estricto directamente.

## Capacidades

- Generacion de texto especializada en triage de seguridad de infraestructura como codigo (Terraform/HCL).
- Prediccion de tuplas de triage de tres campos en JSON estricto: topoguard_verdict, scanner_disagreement y triage_priority.
- Agregacion e interpretacion de hallazgos de multiples escaneres SAST (Trivy, Checkov, KICS).
- Razonamiento sobre metricas estructurales de grafos HCL y verificacion hibrida neuro-simbolica.
- Salida JSON valida al 100% en la evaluacion publicada (valid JSON = 1.0000).
- Soporte de modo sin razonamiento explicito (enable_thinking=False) para generar JSON directamente.
- Capacidad multilingue limitada al ingles (unico idioma declarado).
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Triage automatizado en pipelines de CI/CD: el adaptador recibe la telemetria agregada de Trivy, Checkov y KICS y devuelve una tupla JSON con veredicto y prioridad, que el pipeline puede usar para decidir si bloquea un merge o escala a revision manual.
- Priorizacion de hallazgos discrepantes: cuando varios escaneres no coinciden, el modelo estima scanner_disagreement y triage_priority para ordenar la cola de revision del equipo de seguridad.
- Filtrado de falsos positivos en verificacion de alcanzabilidad: el campo topoguard_verdict ayuda a descartar hallazgos no explotables antes de la verificacion determinista de grafo.
- Investigacion academica en verificacion neuro-simbolica de nube: sirve como componente neuronal de un sistema hibrido donde la decision final la respalda la verificacion determinista de alcanzabilidad.
- Enriquecimiento de informes de seguridad de repositorios Terraform: genera metadatos estructurados de triage que se pueden almacenar y consultar en dashboards de DevSecOps.
- Experimentacion educativa en analisis estatico: por su tamano reducido (117,84 MB de adaptador) y su licencia Apache 2.0, es adecuado para laboratorios y practicas sobre triage de IaC.
- Evaluacion comparativa de escaneres: el modelo puede usarse para estudiar patrones de discrepancia entre Trivy, Checkov y KICS sobre corpus reales.

## Benchmarks y rendimiento

Evaluacion determinista (temperature=0.0, enable_thinking=False) sobre repositorios reales reservados, N = 64:

| Modelo | Configuracion | JSON valido | Precision veredicto | Macro-F1 veredicto | Coincidencia exacta 3 campos |
|---|---|---:|---:|---:|---:|
| Llama-3.1-8B-Instruct | 3-shot | 1,0000 | 0,2656 | 0,1748 | 0,0469 |
| Qwen3.8-27B | Schema 0-shot | 0,3594 | 0,1562 | 0,1067 | 0,1406 |
| Qwen3.6-35B-A3B | 3-shot | 1,0000 | 0,2969 | 0,2329 | 0,2031 |
| Nemotron-3-Ultra-550B-A55B | 3-shot | 0,9219 | 0,3125 | 0,2560 | 0,2500 |
| omsu-infosec/IaC-Repo-Triage-35B-MoE-LoRA | 0-shot (SFT) | 1,0000 | 0,7812 | 0,4185 | 0,7812 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 35B parametros totales y 3B activos; en bfloat16 el peso completo ronda los 70 GB, por lo que requiere GPU de clase数据中心 (A100 80 GB, H100 80 GB) o cuantizacion para reducir huella. El adaptador LoRA anade solo 117,84 MB.
- GPU recomendadas: A100 80 GB o H100 para bfloat16 sin cuantizar; con cuantizacion podria ajustarse a GPUs de 48 GB o menos, aunque la model card no publica configuraciones cuantizadas verificadas.
- Consumer GPU: no se documenta soporte verificado en GPUs de consumo (RTX 4090 de 24 GB no bastaria para el modelo base completo en bfloat16); se requiere cuantizacion agresiva no validada por el autor.
- Opciones de despliegue: vLLM con enable_lora=True y max_lora_rank=16 (ejemplo oficial), o transformers + peft con device_map="auto". No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Coincidencia exacta 3 campos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IaC-Repo-Triage-35B-MoE-LoRA | 35B totales / 3B activos (LoRA) | no disponible (ejemplo a 8192) | 0,7812 | Apache 2.0 | Hugging Face |
| Qwen3.6-35B-A3B (base sin adaptar) | 35B totales / 3B activos | no disponible | 0,2031 | Apache 2.0 | Hugging Face |
| Nemotron-3-Ultra-550B-A55B | 550B totales / 55B activos | no disponible | 0,2500 | no disponible | no disponible |
| Llama-3.1-8B-Instruct | 8B | no disponible | 0,0469 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Uso previsto exclusivamente para investigacion academica no comercial y experimentacion educativa; aunque la licencia es Apache 2.0, el autor restringe el uso previsto a ese ambito.
- Las decisiones finales de admision en pipelines de seguridad deben respaldarse con verificacion determinista de alcanzabilidad de grafo; el modelo no sustituye esa comprobacion.
- Entrenado y evaluado solo en ingles; no se declara soporte de otros idiomas.
- Evaluacion limitada a N = 64 repositorios reservados; el tamano muestral es reducido y puede no generalizar a otros ecosistemas de IaC.
- Riesgo de alucinacion en la salida JSON si no se desactiva el modo de razonamiento; la model card insiste en usar enable_thinking=False para evitar trazas de razonamiento que agoten el limite de generacion.
- Especifico del dominio Terraform/HCL y de los escaneres Trivy, Checkov y KICS; su rendimiento fuera de ese dominio no esta documentado.
- No se publican datos sobre sesgos, cuantizaciones verificadas ni latencia en produccion.
- El adaptador tiene r = 1, un rango muy bajo; puede limitar la capacidad de ajuste fino adicional o la composicion con otros adaptadores.

## Enlaces

- Hugging Face: https://huggingface.co/omsu-infosec/IaC-Repo-Triage-35B-MoE-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Perfil del autor (ORCID): https://orcid.org/0000-0002-7348-9287
