# QuantaBull/qfabric-tlp-conformal-gate

## Resumen

qfabric-tlp-conformal-gate es un modelo de QuantaBull orientado al descubrimiento de farmacos, concretamente a la prediccion de afinidad de union (binding affinity) con un componente de prediccion conforme (conformal prediction) que actua como puerta o filtro de fiabilidad. El modelo combina tecnicas de free-energy perturbation (FEP) y aprendizaje activo bajo un paraguas denominado qfabric, y su nombre sugiere un mecanismo de "gate" (compuerta) que decide cuando una prediccion es suficientemente fiable como para ser utilizada en un pipeline de descubrimiento.

Con 3.697.850 parametros (aproximadamente 3,7 millones, segun los pesos en safetensors), se trata de un modelo pequeno y especializado, no de un LLM de proposito general. Su relevancia radica en el nicho: aplicar garantias estadisticas de cobertura (conformal prediction) a la estimacion de afinidad molecular, un area donde los modelos suelen carecer de cuantificacion de incertidumbre calibrada.

La ficha se basa unicamente en los metadatos disponibles en Hugging Face. No hay model card publica accesible, ni resultados de benchmarks, ni documentacion tecnica adicional en la informacion proporcionada, por lo que numerosos campos se indican como "no disponible". El acceso al repositorio esta restringido (gated) y requiere aceptar condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el tag qfabric_tlp_conformal_gate sugiere un modulo de conformal prediction sobre un predictor de afinidad; no se detalla la topologia) |
| Parametros totales | 3.697.850 |
| Parametros activos | no aplica (no hay indicios de que sea MoE) |
| Longitud de contexto | no disponible (modelo no generativo de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | quantabull-partner-evaluation-license |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna. Los tags del repositorio (conformal-prediction, free-energy-perturbation, active-learning, drug-discovery, binding-affinity) indican que el modelo se enmarca en un pipeline de quimica computacional: probablemente un predictor de afinidad de union entrenado sobre datos de FEP, envuelto en un mecanismo de conformal prediction que produce conjuntos de prediccion con garantia de cobertura estadistica. El termino "gate" en el nombre sugiere que el componente conforme actua como filtro de aceptacion/rechazo de predicciones antes de pasarlas a etapas posteriores del pipeline.

El numero de parametros (3,7 M) es coherente con un modelo tabular o de grafos moleculares de pequena escala, no con un transformer de lenguaje. No se dispone de informacion sobre volumen de datos de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de RLHF/DPO (improcedentes en este dominio). Tampoco se documentan innovaciones tecnicas mas alla de la propia integracion de conformal prediction con FEP y aprendizaje activo, que es el rasgo distintivo declarado en los tags.

## Capacidades

- Prediccion de afinidad de union (binding affinity) en el contexto de descubrimiento de farmacos.
- Prediccion conforme: generacion de intervalos o conjuntos de prediccion con garantia de cobertura estadistica, segun el tag conformal-prediction.
- Integracion con free-energy perturbation (FEP) como fuente de datos o componente del pipeline.
- Aprendizaje activo (active-learning): el modelo esta disenado para seleccionar que moleculas evaluar a continuacion, segun el tag correspondiente.
- Mecanismo de compuerta (gate) para filtrar predicciones no fiables.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, audio, tool calling ni agentes; no es un modelo de lenguaje.
- Capacidades multilingues: no aplica / no disponible.

## Casos de uso

- Priorizacion de compuestos en cribado virtual: dado un conjunto de candidatos, el modelo estima afinidad y el componente conforme marca que predicciones tienen cobertura garantizada, permitiendo descartar candidatos con intervalos demasiado amplios antes de sintesis.
- Triaje previo a calculos FEP: usar el gate conforme para decidir que pares ligando-proteina merecen un calculo FEP completo (costoso), reduciendo el coste computacional del pipeline.
- Aprendizaje activo en campanas de descubrimiento: el modelo selecciona iterativamente las moleculas cuya evaluacion experimental reduce mas la incertidumbre, aprovechando el componente de active learning.
- Control de calidad en produccion farmacologica: el gate actua como filtro automatico que rechaza predicciones fuera de distribucion o con intervalos de confianza inaceptables, evitando decisiones aguas abajo basadas en estimaciones poco fiables.
- Estimacion de incertidumbre para revision regulatoria: los intervalos conformes proporcionan una cuantificacion formal de la incertidumbre que puede documentarse en informes internos de evaluacion de candidatos.
- Investigacion metodologica: servir como referencia reproducible para comparar estrategias de conformal prediction aplicadas a afinidad molecular frente a alternativas (p. ej., ensembles bayesianos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con los pesos en precision nativa (3,7 M de parametros en safetensors; el repo ocupa 0,1 GB incluyendo metadatos).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es sobradamente suficiente; tambien puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer y en la mayoria de entornos CPU-only, dado el reducido tamano.
- Opciones de despliegue: al ser un modelo PyTorch pequeno, se puede servir con PyTorch nativo, TorchServe o FastAPI; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles. Con 3,7 M de parametros, la latencia por inferencia en GPU sera del orden de milisegundos, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qfabric-tlp-conformal-gate | 3.697.850 | no aplica | Afinidad + conformal prediction + FEP + active learning | quantabull-partner-evaluation-license | Gated en Hugging Face |
| Alternativas publicas de prediccion de afinidad (p. ej., modelos de docking o scoring clasico) | no disponible | no aplica | Scoring empirico o ML supervisado | variable | publicas |
| Modelos de conformal prediction genericos | no disponible | no aplica | Envoltorio estadistico sobre cualquier predictor | variable | publicas |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas concretas; los modelos comparables del mismo nicho no estan identificados en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face; no es de descarga libre.
- Licencia quantabull-partner-evaluation-license: licencia propietaria orientada a evaluacion por socios; el uso comercial, la redistribucion y el despliegue en produccion requieren revision legal y probablemente autorizacion expresa. No es una licencia open source.
- Ausencia de model card publica: no hay documentacion sobre datos de entrenamiento, sesgos, validacion ni calibracion del componente conforme, lo que impide una evaluacion independiente.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de predicciones de afinidad erroneas; el gate conforme mitiga pero no elimina este riesgo si los datos de calibracion no son representativos del dominio de aplicacion.
- Limitacion de dominio: el modelo esta especializado en binding affinity y FEP; no es extrapolable a otras tareas.
- Sin informacion sobre sesgos: no se documentan sesgos conocidos ni cobertura por subpoblaciones de proteinas o quimiotipos.
- Sin datos de benchmarks: no es posible verificar el rendimiento declarado frente a alternativas.
- Fecha de creacion futura (2026-12-04): metadato anomalo que conviene verificar; puede indicar un repositorio de prueba o un error de registro.

## Enlaces

- Hugging Face: https://huggingface.co/QuantaBull/qfabric-tlp-conformal-gate
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
