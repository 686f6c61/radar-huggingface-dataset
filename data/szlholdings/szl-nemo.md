# SZLHOLDINGS/szl-nemo

## Resumen

SZLHOLDINGS/szl-nemo es un listado de Hugging Face que, segun su propia model card auditada el 21 de diciembre de 2026, no contiene pesos de ningun modelo ni codigo ejecutable. El repositorio se describe como un espejo historico de scripts y recibos de conformidad de recetas ("recipe-conformance"), con 13 ficheros y unos 630 997 bytes en total. La etiqueta `not-a-checkpoint` y el campo `szl-kind:card-only` refuerzan que se trata de un artefacto documental, no de un modelo entrenado.

El nombre puede sugerir relacion con la familia Nemotron, pero la propia ficha lo desmiente explicitamente: no hay pesos de Nemotron, ni checkpoint cargable, ni ruta cualificada de carga de kernel. El unico componente historico descrito era un scorer TF-IDF con regresion logistica entrenado el 21 de julio de 2026 en un host Replit de 2 vCPU con scikit-learn 1.9.0, que hoy figura en cuarentena y cuyo artefacto `model.joblib` esta ausente del snapshot revisado.

Su relevancia actual es, por tanto, documental y de auditoria: sirve como ejemplo de trazabilidad de artefactos en el ecosistema open source (recibos de entrenamiento, digests, auditorias de preparacion de promocion) y como advertencia practica sobre listados de Hugging Face que no contienen modelos utilizables pese a su nombre y etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; el componente historico era un clasificador TF-IDF con regresion logistica) |
| Parametros totales | no disponible (sin pesos publicados) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (sin safetensors, GGUF ni joblib en el repositorio; artefacto `model.joblib` ausente) |

Datos adicionales del repositorio: 13 ficheros, 630 997 bytes, tamano de repo 0.0 GB, libreria declarada `sklearn`, 0 descargas y 0 likes en el momento de la consulta, creado el 26 de noviembre de 2026 y actualizado el 26 de diciembre de 2026.

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal publicada en este repositorio. El unico experimento de aprendizaje descrito en el recibo historico (`TRAINING_RECEIPT.json`) es un clasificador binario de conformidad de recetas basado en TF-IDF y regresion logistica, entrenado el 21 de julio de 2026 con scikit-learn 1.9.0 y semilla 20260721. El conjunto de datos consistia en 5620 filas etiquetadas por un verificador de reglas (2638 conformes y 2982 no conformes), con division estratificada 80/20. No se menciona RLHF, DPO ni datos de texto libre a gran escala.

El recibo reporta una fidelidad de 1.0 frente al verificador de reglas en el experimento y un 0.8333 sobre 12 parafrasis no vistas. La propia ficha advierte de que estas cifras son contexto historico: no constituyen evaluacion de un LLM, ni benchmark de Nemotron, ni garantia de seguridad, y no se pueden reproducir porque `model.joblib` (digest `d3f0cd7bebbb73fedbc9a0f098148f46f5834bf9184b43cd29b07f286a77ff5b`) no esta en el snapshot revisado. Tampoco hay `from_pretrained`, `joblib.load` recomendado ni retraining propuesto.

## Capacidades

- Inspeccion de registros historicos de conformidad de recetas (scripts, contexto de reglas, recibos y texto de prompt de un `Modelfile`).
- Consulta de recibos de entrenamiento y auditorias de preparacion de promocion conservados en el repositorio.
- Ninguna capacidad generativa: no hay checkpoint cargable, ni modelo de lenguaje, ni funcion de inferencia.
- No soporta tool calling, agentes, vision, audio ni razonamiento multilingue.
- Las API deterministicas mas recientes (comprobaciones de doctrina R1-R5 y testigos de envolvente E1-E10) se mencionan como existentes solo en el codigo fuente canonico, sin publicacion verificada en el Hub.
- Trazabilidad de auditoria: identificadores de revision del snapshot y del codigo fuente canonico, digests y resultados reportados por recibos.

## Casos de uso

- Auditoria de artefactos en Hugging Face: usar el repositorio como ejemplo real de listado que aparenta ser un modelo pero no lo es; util para disenar comprobaciones automaticas que detecten etiquetas como `not-a-checkpoint` o `card-only` antes de integrar un repositorio en un pipeline.
- Revision de trazabilidad y procedencia: consultar los recibos y el digests de revisiones (snapshot `56c429886bf5ea98826bf99b27313626d70f01cc` y fuente `szl-holdings/szl-nemo@3860c3cb92cf5dee7f7f15635e878713330b219c`) para estudiar como se documenta una auditoria de organizacion con 401 repositorios.
- Formacion sobre gobierno de modelos: el caso ilustra la diferencia entre un artefacto de registro y un modelo desplegable, y por que una licencia Apache 2.0 no implica disponibilidad de pesos.
- Diseno de politicas deterministas: la ficha recomienda mantener una decision de politica determinista como autoridad fuera de cualquier scorer aprendido historico; es un patron aplicable en sistemas de cumplimiento normativo.
- Analisis de experimentos de clasificacion binaria: el recibo describe un experimento TF-IDF con 5620 filas y division 80/20, util como referencia metodologica (y como advertencia sobre muestras pequenas de evaluacion con N=12).
- Verificacion de integridad de repositorios: los digests SHA-256 documentados permiten practicar comprobaciones de cadena de custodia de artefactos en organizaciones que publican recibos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas metricas presentes son las del recibo historico, que la propia ficha califica como no comparables con evaluaciones de modelos:

| Metrica | Valor reportado | Ambito |
|---|---|---|
| Fidelidad frente al verificador de reglas | 1.0 | Experimento historico de conformidad de recetas |
| Parafrasis no vistas | 0.8333 (N=12) | Muestra pequena historica |
| Filas etiquetadas | 5620 (2638 conformes, 2982 no conformes) | Division estratificada 80/20 |
| Host de entrenamiento | Replit 2 vCPU, scikit-learn 1.9.0 | Semilla 20260721 |

No hay MMLU, HumanEval, GSM8K ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el repositorio no contiene pesos que cargar.
- GPU recomendadas: no aplica.
- Cabe en GPU de consumo: no aplica (no hay checkpoint).
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles. La ficha menciona una observacion historica de etiqueta de Ollama en `BASE_MODEL_MANIFEST.json`, pero aclara que no es un artefacto de pesos ni un vinculo inmutable a un modelo base.
- Latencia y throughput: no se reclama ninguna latencia (la ficha niega explicitamente afirmaciones de 10 ms).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Contenido | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| SZLHOLDINGS/szl-nemo | no disponible | no disponible | Documentacion y recibos; 13 ficheros, 630 997 bytes | apache-2.0 | No; artefacto `model.joblib` ausente |
| Nemotron (familia mencionada en la ficha) | no disponible | no disponible | no disponible | no disponible | no disponible en este repositorio |
| Alternativas comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay modelos de la misma categoria (listados de solo documentacion con auditoria publicada) que se puedan comparar con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- No hay pesos de modelo cargables ni codigo ejecutable; el repositorio no sirve para inferencia ni entrenamiento.
- El scorer TF-IDF historico y su generador estan en cuarentena; no se recomienda `joblib.load` ni reentrenamiento.
- El artefacto `model.joblib` no esta presente en el snapshot revisado, por lo que los resultados historicos (1.0 y 0.8333 sobre N=12) no son reproducibles.
- La muestra de evaluacion de parafrasis es de 12 elementos: cualquier generalizacion es estadisticamente debil.
- El repositorio no establece paridad con el paquete canonico actual; las API de comprobaciones R1-R5 y testigos E1-E10 son solo codigo fuente hasta que exista publicacion verificada.
- La licencia Apache 2.0 aplica al contenido del repositorio, pero no habilita ni implica disponibilidad de un modelo.
- Riesgo practico: un consumidor automatizado puede confundir el nombre y las etiquetas con un modelo Nemotron funcional; conviene filtrar por `not-a-checkpoint`, `card-only` y el prefijo `szl-kind:`.
- Idiomas soportados: no disponibles; no debe asumirse soporte multilingue.
- El nombre `szl-nemo` puede inducir a error: la ficha aclara que no contiene pesos de Nemotron.

## Enlaces

- Listado en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-nemo
- Snapshot revisado: https://huggingface.co/SZLHOLDINGS/szl-nemo/tree/56c429886bf5ea98826bf99b27313626d70f01cc
- Recibo de entrenamiento (no firmado): https://huggingface.co/SZLHOLDINGS/szl-nemo/blob/56c429886bf5ea98826bf99b27313626d70f01cc/TRAINING_RECEIPT.json
- Auditoria de preparacion de promocion: https://huggingface.co/SZLHOLDINGS/szl-nemo/blob/56c429886bf5ea98826bf99b27313626d70f01cc/PROMOTION_READINESS_AUDIT.json
- Repositorio canonico en GitHub: https://github.com/szl-holdings/szl-nemo
- Fuente canonica revisada: https://github.com/szl-holdings/szl-nemo/blob/3860c3cb92cf5dee7f7f15635e878713330b219c/README.md
- Evidencia de la card en Forge: https://github.com/szl-holdings/szl-forge/blob/2b4d7a0f69e68d60cb0f35f09c9bac837d66acdc/nemo/card/README.md
- Space Command Lab: https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Auditoria de organizacion referenciada (SZLHOLDINGS/wave-logs, ruta `mesh/2026-12-21/org-model-audit/`): no se ha proporcionado URL directa verificable en la informacion disponible.
