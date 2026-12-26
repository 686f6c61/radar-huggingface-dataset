# soumickmj/MIRTO-SCRD4AD

## Resumen

MIRTO-SCRD4AD es un modelo de segmentacion de anomalias cerebrales en resonancia magnetica (MRI) ponderada en T2, desarrollado por el usuario soumickmj como parte del proyecto MIRTO. Implementa el metodo SCRD4AD (Scale-Aware Contrastive Reverse Distillation for Unsupervised Medical Anomaly Detection), un enfoque de destilacion inversa que entrena un decodificador para reconstruir las caracteristicas de cortes sanos; el mapa de anomalias muestra donde falla esa reconstruccion. El modelo esta destinado a la deteccion no supervisada de patologias cerebrales sin necesidad de etiquetas de anomalia durante el entrenamiento.

El repositorio contiene 161.221.035 parametros en formato safetensors (645 MB). El modelo trabaja sobre MRI cerebral ponderada en T2, con el craneo eliminado (skull-stripped) y normalizada al espacio SRI24, y fue entrenado con el conjunto IXI (T2, 3 T, Hammersmith). Solo analiza el 60 % central de los cortes. Por cada exploracion produce un mapa de anomalias, una segmentacion y una decision verdadero/falso por corte y por volumen. Es relevante porque ofrece una implementacion reproducible (misma exploracion, mismo mapa) y un pipeline completo via CLI y contenedor, aunque su uso es exclusivamente de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Destilacion inversa con decodificador de caracteristicas (SCRD4AD); backbone concreto no disponible |
| Parametros totales | 161.221.035 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | CC BY-SA 4.0 (pesos); codigo de los autores con uso academico de investigacion |
| Formato de pesos | safetensors (model.safetensors, 645 MB, SHA-256 d35bcb0d2ca220a04471a83f3bc89b150760a5b6eb6d2642f82f8fd57b26fb01) |

## Arquitectura y entrenamiento

SCRD4AD se basa en destilacion inversa (reverse distillation) con un componente de contraste a escala: se aprende un decodificador que reconstruye las caracteristicas de los cortes sanos y la discrepancia entre caracteristicas reconstruidas y originales define el mapa de anomalias. El metodo incorpora un mecanismo de contraste sensible a la escala, segun la publicacion ICLR 2025 (arXiv:2503.13828). Los pesos incluidos en este repositorio fueron entrenados por el autor del proyecto MIRTO, no por los autores originales del metodo.

El entrenamiento se realizo sobre el conjunto IXI, modalidad T2, con scanner de 3 T (Hammersmith). La entrada esperada es MRI cerebral ponderada en T2, con craneo eliminado y en espacio SRI24; MIRTO se encarga de preparar las exploraciones brutas. El modelo solo procesa el 60 % central de los cortes y produce salidas deterministas: la misma exploracion genera siempre el mismo mapa. No se dispone de datos sobre numero total de tokens o iteraciones, composicion exacta del dataset ni uso de tecnicas de RLHF/DPO (no aplicables a este tipo de modelo).

## Capacidades

- Deteccion no supervisada de anomalias en MRI cerebral ponderada en T2.
- Generacion de mapa de anomalias por exploracion.
- Segmentacion de regiones anomalas.
- Clasificacion binaria (verdadero/falso) por corte y por volumen completo.
- Inferencia determinista y reproducible ante la misma entrada.
- Integracion mediante CLI (`mirto weights fetch`, `mirto upstream fetch`, `mirto infer`) y contenedor oficial.
- Preprocesado de exploraciones brutas via pipeline MIRTO (skull-strip y normalizacion a espacio SRI24).
- No dispone de capacidades de texto, codigo, tool calling, agentes ni multilingues, al ser un modelo exclusivamente de imagen medica.

## Casos de uso

- Investigacion en deteccion no supervisada de anomalias cerebrales: permite reproducir el metodo SCRD4AD con pesos listos sobre IXI/T2, sin reentrenar, para validar resultados de la publicacion y comparar con otros metodos en el mismo pipeline.
- Screening asistido en estudios de neuroimagen: el modelo genera un mapa de anomalias y una decision por corte y volumen que pueden servir como segunda lectura para los radiologos en investigacion.
- Control de calidad de datasets de MRI: al ser determinista, permite marcar exploraciones con patrones atipicos antes de incluirlas en un conjunto de entrenamiento de otros modelos.
- Benchmarking de metodos de anomalia medica: sirve como linea base reproducible para comparar variantes de SCRD4AD u otros enfoques sobre el mismo espacio SRI24 y el mismo preprocesado MIRTO.
- Analisis poblacional a escala: la inferencia por CLI y el contenedor permiten procesar lotes de exploraciones NIfTI de forma automatizada en un servidor de investigacion.
- Validacion cruzada de pipelines hospitalarios: puede integrarse en un flujo que recibe NIfTI T2, aplica preprocesado MIRTO y devuelve mapa, segmentacion y etiqueta binaria por volumen para revision posterior.
- Educacion y formacion en IA medica: el paquete MIRTO y sus contenedores facilitan demostrar un pipeline completo de anomalia no supervisada sin infraestructura propietaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la pagina de resultados del repositorio MIRTO (`docs/results.md`) y a los articulos arXiv:2610.02136 y arXiv:2503.13828, pero no se incluyen cifras concretas en los metadatos analizados.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Con 161,2 M de parametros y pesos safetensors de 645 MB (aprox. 32 bits/parametro), una estimacion razonable de inferencia en FP32 ronda los 2-3 GB de VRAM incluyendo activaciones, aunque no hay dato confirmado.
- GPU recomendadas: no disponible. Al tratarse de un modelo de tamano moderado, cabria esperar ejecucion en GPUs consumer, pero la informacion no lo confirma.
- Compatibilidad con GPU consumer: no disponible de forma explicita; por numero de parametros es plausible, pero no hay confirmacion.
- Opciones de despliegue: CLI de MIRTO (`mirto infer --method scrd4ad`) y contenedor oficial en `soumickmj/MIRTO-containers`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de imagen medica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MIRTO-SCRD4AD | Segmentacion de anomalias en MRI (T2, cerebro) | 161,2 M | No aplica (imagen) | CC BY-SA 4.0 (pesos) | Hugging Face, CLI MIRTO, contenedor |
| SCRD4AD original (MedAITech) | Metodo de anomalia medica no supervisada | No disponible | No aplica | Uso academico de investigacion (codigo) | GitHub |
| Otros metodos MIRTO | No disponible | No disponible | No aplica | No disponible | Repositorio MIRTO |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: la model card indica "Research use only" y el codigo de los autores se restringe a uso academico de investigacion. No debe emplearse en diagnostico clinico ni en decisiones medicas.
- Dominio muy restringido: solo MRI cerebral ponderada en T2, skull-stripped y en espacio SRI24. Otras modalidades (T1, FLAIR), otros organos o exploraciones no preprocesadas no son compatibles.
- Cobertura parcial: el modelo solo analiza el 60 % central de los cortes, por lo que las anomalias en los extremos superior o inferior pueden quedar fuera del analisis.
- Sesgos potenciales: entrenado unicamente con IXI (Hammersmith, 3 T), lo que puede limitar la generalizacion a otras poblaciones, adquiridores o intensidades de campo.
- Riesgo de falsos positivos y negativos en la deteccion de anomalias; no se han publicado metricas que permitan cuantificarlo en la informacion disponible.
- Licencia CC BY-SA 4.0 en los pesos implica obligacion de compartir bajo la misma licencia las obras derivadas; revisar compatibilidad en usos derivados.
- Algoritmo no desarrollado por el autor del repositorio: los pesos son una reproduccion del metodo original y los resultados pueden diferir de los reportados en el articulo de los autores.
- No hay datos sobre cuantizacion, requisitos de memoria o latencia, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/soumickmj/MIRTO-SCRD4AD
- Repositorio MIRTO (codigo y documentacion): https://github.com/soumickmj/MIRTO
- Resultados MIRTO: https://github.com/soumickmj/MIRTO/blob/HEAD/docs/results.md
- Contenedor oficial: https://huggingface.co/soumickmj/MIRTO-containers
- Codigo original de SCRD4AD: https://github.com/MedAITech/SCRD4AD
- Articulo MIRTO: https://arxiv.org/abs/2610.02136
- Articulo SCRD4AD (ICLR 2025): https://arxiv.org/abs/2503.13828
