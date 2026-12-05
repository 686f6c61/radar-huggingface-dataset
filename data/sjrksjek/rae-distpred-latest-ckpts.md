# sjrksjek/RAE-distpred-latest-ckpts

## Resumen

RAE-distpred-latest-ckpts es un repositorio de checkpoints publicado por el usuario sjrksjek en Hugging Face. No contiene un modelo entrenado listo para inferencia, sino los ficheros `latest.pt` de estado final de epoch de una serie de ejecuciones del proyecto DistPred: un predictor de representaciones distribucionales (JEPA distribucional) entrenado con una funcion de energia sobre ImageNet-100 con backbones ViT-S/16 y ViT-B/16.

El repositorio se creo el 5 de diciembre de 2026 para liberar espacio de almacenamiento compartido y agrupa 109 ficheros que suman 96,5 GB. Cada fichero conserva el encoder de contexto (`enc`), el predictor (`pred`), el target encoder con EMA (`tgt`), el estado del optimizador (`opt`) y metadatos de la ejecucion (`epoch`, `it`, `arm`, `seed`, `hp`).

Su relevancia es acotada: sirve para reproducir o reanudar experimentos de investigacion del proyecto DistPred, no para uso en produccion. Los checkpoints evaluados (`final.pt`) permanecen en el almacenamiento original del proyecto, y para cargar el predictor hace falta el codigo del proyecto (`C1/c1_train.py` y las extensiones de brazo en `R2`/`R4`/`R6`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictor JEPA distribucional sobre ViT-S/16 y ViT-B/16 (encoder de contexto + predictor + target encoder EMA) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ficheros `.pt` de PyTorch (`torch.load`) |

## Arquitectura y entrenamiento

DistPred es un predictor de representaciones distribucionales entrenado con una funcion de energia (energy score). La arquitectura consta de tres componentes: un encoder de contexto (`enc`), un predictor (`pred`) y un target encoder actualizado por media movil exponencial (`tgt`). Los backbones empleados son ViT-S/16 y ViT-B/16, con variantes de resolucion o tamano de dataset indicadas en los nombres de grupo (ViT-S/100, ViT-B/400, ViT-B/100).

El repositorio agrupa las ejecuciones en seis grupos: `R2` (brazos ViT-S/100), `R3` (ViT-B/400), `R4` (brazos monosesion ViT-B/100), `R5` (celdas a nivel de semilla A, B30, D6, SB, C), `R6` (semillas de referencia ViT-S 3-4 y LTM4 semillas 0-2) y `C1` (baselines ViT-S/100). Cada checkpoint guarda el estado de la ultima epoca, incluido el estado del optimizador, lo que permite reanudar el entrenamiento. No se especifican en la informacion disponible el numero de tokens, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- No es un modelo de inferencia: no genera texto, codigo ni respuestas.
- Almacena estados de entrenamiento reanudables (encoder, predictor, target EMA, optimizador).
- Permite reproducir experimentos de prediccion de representaciones sobre ImageNet-100.
- Sirve como material de comparacion entre brazos y semillas del proyecto DistPred.
- No dispone de tool calling, capacidades de agente ni soporte multilingue.
- No incluye modo thinking, vision de inferencia ni audio.

## Casos de uso

- Reproduccion de experimentos: cargar un `latest.pt` con `torch.load(path, map_location="cpu")` y reanudar el entrenamiento desde la ultima epoca registrada.
- Analisis de convergencia: comparar el estado del optimizador y las metricas de epoca entre brazos del grupo `R5` para estudiar la estabilidad del entrenamiento.
- Estudio de sensibilidad a semilla: usar los checkpoints de `R6` (semillas 3-4 de ViT-S y semillas 0-2 de LTM4) para medir varianza entre inicializaciones.
- Auditoria de baselines: contrastar los estados de `C1` (baselines ViT-S/100) con los brazos experimentales de `R2`.
- Investigacion sobre JEPA distribucional: inspeccionar los pesos del predictor y del target EMA para analizar la dinamica de la funcion de energia.
- Archivado y trazabilidad: conservar los estados finales de ejecuciones finalizadas como referencia reproducible en publicaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; son checkpoints de entrenamiento, no un modelo desplegable.
- Almacenamiento: 96,5 GB en total para los 109 ficheros; cada `latest.pt` incluye pesos y estado del optimizador, por lo que su tamano individual es considerable.
- Carga en CPU: el autor indica `map_location="cpu"`, lo que permite inspeccionar los ficheros sin GPU.
- GPU recomendadas: no disponible; depende del backbone (ViT-S/16 o ViT-B/16) y del regimen de entrenamiento que se quiera reanudar.
- Opciones de despliegue: no aplica (vLLM, llama.cpp, Ollama o TGI no son compatibles con estos ficheros).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RAE-distpred-latest-ckpts | no disponible | no disponible | no disponible | Hugging Face (repo de checkpoints) |
| I-JEPA (checkpoints oficiales) | ViT-S/B/L | no aplica | no disponible en la informacion | no disponible |
| V-JEPA (checkpoints oficiales) | ViT-S/B/L | no aplica | no disponible en la informacion | no disponible |

No se dispone de datos de rendimiento comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo utilizable para inferencia; requiere el codigo del proyecto para instanciar la clase `Predictor`.
- Los checkpoints evaluados (`final.pt`) no estan en este repositorio, solo los `latest.pt` de ultima epoca.
- La licencia no esta declarada, lo que impide determinar condiciones de uso comercial.
- No se especifican sesgos, riesgos de alucinacion ni limitaciones de idioma porque el artefacto no genera lenguaje.
- El repositorio se creo como volcado de almacenamiento; no hay garantia de mantenimiento ni de documentacion adicional.
- Creado y actualizado en diciembre de 2026, con 0 descargas y 0 likes: sin validacion externa por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/sjrksjek/RAE-distpred-latest-ckpts
- Paper, blog, repositorio de codigo y demos: no disponibles en la informacion proporcionada.
