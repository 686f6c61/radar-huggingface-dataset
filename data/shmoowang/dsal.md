# shmooWang/DSAL

## Resumen

DSAL (Dynamics-Supervised Continuous Action Learning) es un metodo de aprendizaje por imitacion para control continuo en robotica publicado por investigadores de USTC, Shanghai AI Laboratory, SJTU, HKUST(GZ), ZJU y CUHK (arXiv:2612.14443). Propone supervisar la evolucion dinamica continua de las acciones mediante una ecuacion diferencial ordinaria (ODE) cuya solucion analitica cerrada actua como objetivo de supervision sin error de integracion, eliminando restricciones de base en la representacion y la integracion secuencial en la generacion.

El repositorio de Hugging Face (shmooWang/DSAL) distribuye 33 checkpoints finales de inferencia en simulacion para tres familias de politicas: redes visuomotoras (27 checkpoints, de 1,5M a 48M parametros), el VLA pi-0.5 (3 variantes: small, full-pretrained, full-random) e ImageWAM (3 variantes). Las politicas aprenden el mapa de solucion en tiempo continuo y generan chunks de acciones futuras en paralelo mediante un unico forward pass por lotes.

Es relevante porque traslada el sesgo inductivo de tiempo continuo al nivel de supervision, no al de arquitectura, y lo demuestra sobre LIBERO y LIBERO-Plus con resultados competitivos (hasta 99,60 % en LIBERO y 91,33 % en LIBERO-Plus). El tamano total del repositorio es de 66,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politicas visuomotoras, VLA (pi-0.5) e ImageWAM (world-action model); supervision por ODE con solucion analitica cerrada |
| Parametros totales | No disponible de forma agregada; variantes visuomotoras de 1,5M a 48M; VLA e ImageWAM small/full sin cifra en la model card |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 para el codigo DSAL; checkpoints pi-0.5 sujetos a Gemma Terms of Use y openpi license; ImageWAM sujeto a FLUX.2, Qwen3 e InternData-A1 |
| Formato de pesos | `.pt` (visuomotor, autocontenido con pesos, normalizacion y embeddings CLIP de 40 tareas); Orbax shards (VLA pi-0.5); pesos + config + references + text-cache (ImageWAM) |

## Arquitectura y entrenamiento

DSAL modela la evolucion continua de las acciones con una ODE y utiliza su solucion analitica cerrada como objetivo de supervision en cualquier instante de consulta. Esto permite que politicas generales (redes visuomotoras, VLA y WAM) aprendan el mapa de solucion en tiempo continuo y generen chunks de acciones en paralelo con un forward pass por lotes, evitando la integracion secuencial y las restricciones de base de representacion tipicas de enfoques de action chunking discretos.

El entrenamiento es de imitacion supervisada sobre LIBERO y LIBERO-Plus. La familia visuomotora incluye estudios de escalado de datos (5 a 50 demos por tarea), escalado de capacidad (1,5M a 48M) y 3 semillas (42, 0, 1), con punto final en la epoca 100. El VLA pi-0.5 se entrena hasta la epoca 3 (2.136 actualizaciones) en variantes small, full-pretrained y full-random. ImageWAM se entrena hasta la epoca 10 (23.150 actualizaciones) en variantes small, full y full-a1 (inicializada con InternData-A1). No se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni el uso de RLHF/DPO.

## Capacidades

- Generacion de chunks de acciones continuas para control robotico visuomotor.
- Aprendizaje por imitacion en entornos simulados LIBERO y LIBERO-Plus (40 tareas).
- Generacion paralela de acciones futuras mediante forward pass por lotes.
- Integracion con VLA (pi-0.5) y world-action models (ImageWAM).
- Soporte de inicializacion con pesos preentrenados (full-pretrained, InternData-A1).
- Uso de embeddings CLIP de 40 tareas en los checkpoints visuomotoros.
- No disponible: tool calling, function calling, agentes multi-paso, capacidades multilingues o modos de razonamiento.

## Casos de uso

- Manipulacion robotica en simulacion LIBERO: ejecutar tareas de pick-and-place y manipulacion con la politica visuomotora de 24M y 50 demos por tarea, que alcanza 94,08 % en LIBERO y 61,44 % en LIBERO-Plus.
- Evaluacion comparativa de metodos de action chunking: usar las 3 semillas (42, 0, 1) y el barrido de capacidad (1,5M a 48M) para medir varianza y escalado frente a lineas base discretas.
- Politicas de proposito general con VLA: desplegar pi-0.5 full-pretrained para tareas complejas con 95,75 % en LIBERO y 80,78 % en LIBERO-Plus, aprovechando el preentrenamiento de Gemma.
- World-action modeling: emplear ImageWAM full-a1 (99,60 % en LIBERO) o small (91,33 % en LIBERO-Plus) para escenarios que requieren prediccion de dinamica visual y accion.
- Estudio de escalado de datos: usar las variantes de 5 a 50 demos para analizar curvas de rendimiento con pocas demostraciones.
- Investigacion en sesgo inductivo de tiempo continuo: reproducir el paradigma de supervision ODE comparando arquitecturas visuomotoras, VLA y WAM bajo el mismo marco.
- Integracion en pipelines de investigacion: cargar los `.pt` autocontenidos con `python -m visuomotor.infer` para rollouts reproducibles en LIBERO.

## Benchmarks y rendimiento

| Familia de politica | Configuracion | LIBERO (%) | LIBERO-Plus (%) |
|---|---|---:|---:|
| Visuomotor | 24M, 50 demos/tarea (3 semillas) | 94,08 ± 1,04 | 61,44 ± 1,00 |
| pi-0.5 (VLA) | full-pretrained | 95,75 | 80,78 |
| ImageWAM (WAM) | full-a1 (init InternData-A1) | 99,60 | 86,35 |
| ImageWAM (WAM) | small | 98,20 | 91,33 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparativas con lineas base externas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repo ocupa 66,4 GB en total, pero corresponde a 33 checkpoints; los `.pt` visuomotoros (1,5M a 48M parametros) son ligeros y caben en GPU consumer.
- GPU recomendadas: no disponible. Las variantes VLA pi-0.5 e ImageWAM, por su tamano y dependencias (Gemma, FLUX.2, Qwen3), requieren presumiblemente GPU de datacenter (A100/H100), aunque la model card no lo especifica.
- Cabe en consumer GPU: las variantes visuomotoras de 1,5M a 48M parametros si; VLA e ImageWAM no confirmado.
- Opciones de despliegue: scripts de inferencia del repositorio GitHub (`python -m visuomotor.infer`), descarga via `hf download`; VLA en formato Orbax; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LIBERO (%) | LIBERO-Plus (%) | Licencia |
|---|---|---|---|---|---|
| DSAL Visuomotor 24M | 24M | No disponible | 94,08 ± 1,04 | 61,44 ± 1,00 | Apache-2.0 |
| DSAL pi-0.5 full-pretrained | No disponible | No disponible | 95,75 | 80,78 | Gemma Terms / openpi |
| DSAL ImageWAM small | No disponible | No disponible | 98,20 | 91,33 | FLUX.2 / Qwen3 / InternData-A1 |
| Alternativas externas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos de modelos comparables de otras familias para contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Los resultados son exclusivamente de simulacion (LIBERO y LIBERO-Plus); no hay validacion en robot real en la informacion disponible.
- Las variantes VLA pi-0.5 incorporan parametros derivados de Gemma y estan sujetas a Gemma Terms of Use, Prohibited Use Policy y openpi license, con restricciones adicionales a Apache-2.0.
- Los checkpoints ImageWAM dependen de FLUX.2, Qwen3 e InternData-A1, con terminos de componentes que deben consultarse en `imagewam/NOTICE.md`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni mantenimiento continuado.
- No se especifican sesgos, tasas de alucinacion ni limitaciones de contexto o idioma; el unico idioma declarado es ingles.
- El despliegue de VLA e ImageWAM exige descargar directorios completos (shards Orbax, assets de normalizacion, referencias, text-cache) y modelos base upstream, lo que incrementa la complejidad operativa.
- La fecha de creacion (2026-12-06) y el identificador arXiv:2612.14443 son posteriores a la mayoria de referencias conocidas; conviene verificar la disponibilidad y vigencia del paper y del codigo.

## Enlaces

- Hugging Face: https://huggingface.co/shmooWang/DSAL
- Paper: https://arxiv.org/abs/2612.14443
- Codigo: https://github.com/Wang-qishen/DSAL
- Licencia del codigo: https://github.com/Wang-qishen/DSAL/blob/main/LICENSE
- Manifiesto de checkpoints: manifest.json (en el repositorio de Hugging Face)
- README de visuomotor: visuomotor/README.md
- README de VLA: vla/README.md
- README de ImageWAM: imagewam/README.md
- Aviso de componentes ImageWAM: imagewam/NOTICE.md
