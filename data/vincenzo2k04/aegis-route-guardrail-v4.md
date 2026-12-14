# Vincenzo2K04/aegis-route-guardrail-v4

## Resumen

AegisRoute Guardrail Router v4 es un clasificador de texto orientado a guardrails de seguridad y enrutado por idioma, desarrollado por Vincenzo2K04 en el contexto del proyecto Footballia / AegisRoute. Se trata de un sistema de doble backbone: un `ModernBERT-large` ajustado para ingles y un `mmBERT-base` ajustado para idiomas distintos del ingles, coordinados mediante un router con calibracion por temperatura y una politica de escalado (`ESCALATE`-only).

El modelo resuelve el problema de clasificar peticiones en un pipeline de seguridad de nivel Tier-3, decidiendo si una entrada debe escalarse a revision humana o a un nivel superior de moderacion. Su relevancia radica en que combina deteccion de seguridad con enrutado linguistico, algo poco comun en clasificadores de guardrail, y en que emplea arquitecturas BERT modernas (ModernBERT y mmBERT) en lugar de clasificadores basados en modelos generativos.

El repositorio ocupa 2,8 GB y se distribuye en formato safetensors bajo licencia Apache 2.0. No se dispone de informacion sobre el numero de parametros, la longitud de contexto ni los idiomas exactos soportados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Doble backbone transformer encoder: ModernBERT-large (ingles) + mmBERT-base (no ingles) con router de calibracion |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (backbone ModernBERT-large) y no ingles (backbone mmBERT-base); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un clasificador de texto basado en dos encoders transformer especializados. El backbone para ingles es un `ModernBERT-large` ajustado (fine-tuned) y el backbone para idiomas distintos del ingles es un `mmBERT-base` ajustado. Un componente de enrutado (`guardrail-router-v4/router_config.json`) decide que backbone procesa cada entrada segun el idioma detectado y aplica una calibracion por temperatura con umbrales especificos: `t_low_en=0.25` para ingles, `t_low_non_en=0.185` para no ingles y `t_high=1.0`.

La politica del router es `ESCALATE`-only, es decir, el sistema solo emite la decision de escalar cuando la confianza supera los umbrales calibrados, y ademas incorpora cabeceras auxiliares de tolerancia cero (zero-tolerance auxiliary heads) para categorias criticas de seguridad. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detalla el procedimiento de ajuste fino ni los datos de calibracion de temperatura.

## Capacidades

- Clasificacion de texto para guardrails de seguridad en pipelines de moderacion.
- Enrutado linguistico automatico entre backbone en ingles y backbone multilingue.
- Calibracion de confianza mediante escalado por temperatura con umbrales diferenciados por idioma.
- Politica de escalado `ESCALATE`-only para derivar casos de riesgo a revision superior.
- Cabeceras auxiliares de tolerancia cero para deteccion de categorias criticas.
- Clasificacion de complejidad de peticiones (segun la descripcion del autor: "safety & complexity classifier").
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision ni audio.

## Casos de uso

- Moderacion de contenido en produccion: el modelo clasifica cada peticion entrante y, si supera los umbrales calibrados (`t_low_en=0.25` o `t_low_non_en=0.185`), emite `ESCALATE` para que un sistema o revisor humano la inspeccione. Es adecuado porque la calibracion por temperatura reduce falsos positivos en la frontera de decision.
- Enrutado de peticiones multilingues: en un servicio con usuarios de varios idiomas, el router selecciona automaticamente el backbone ModernBERT-large para ingles y mmBERT-base para el resto, evitando degradacion de precision en idiomas no ingleses.
- Filtro previo en pipelines de LLM: colocado antes de un modelo generativo, el clasificador descarta o escala peticiones peligrosas antes de que lleguen al modelo principal, reduciendo coste y superficie de riesgo.
- Deteccion de categorias criticas con tolerancia cero: las cabeceras auxiliares permiten marcar contenido de riesgo alto sin depender del umbral general, util en flujos donde ciertas categorias no admiten margen de error.
- Clasificacion de complejidad para enrutado de modelos: al etiquetar la complejidad de una peticion, el sistema puede derivar consultas simples a modelos pequenos y consultas complejas a modelos mayores.
- Integracion en el proyecto Footballia: el modelo se descarga directamente en `v4/artifacts/` mediante `hf download` y se consume desde el router configurado en `guardrail-router-v4/router_config.json`, lo que facilita su despliegue en el pipeline existente.
- Auditoria y trazabilidad de decisiones: al separar la decision de escalado del backbone que la produce, es posible registrar que idioma y que umbral dispararon cada escalado, util para revisiones de cumplimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 2,8 GB en disco, lo que da una cota inferior aproximada del espacio necesario en memoria para cargar los pesos en precision nativa, pero no se especifica la precision ni el desglose por backbone.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no disponible; por el tamano del repositorio (2,8 GB) es plausible que quepa en GPUs consumer con suficiente VRAM, pero no hay dato confirmado.
- Opciones de despliegue: no disponible. El autor solo documenta la descarga con `hf download` y el uso dentro del pipeline Footballia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de parametros que permitan una comparativa cuantitativa fiable con alternativas. Como referencia cualitativa de la categoria (clasificadores de guardrail basados en encoders), se podrian considerar modelos como Llama Guard o clasificadores de seguridad basados en BERT, pero no hay informacion proporcionada sobre ellos en esta ficha, por lo que la comparativa queda como no disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AegisRoute Guardrail Router v4 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de la categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo ni sobre la composicion del dataset de entrenamiento.
- Riesgo de alucinacion no aplica en sentido generativo (es un clasificador), pero si existe riesgo de clasificacion erronea en la frontera de los umbrales calibrados.
- Los umbrales (`t_low_en=0.25`, `t_low_non_en=0.185`, `t_high=1.0`) estan calibrados para el contexto de Footballia; reutilizarlos fuera de ese dominio puede degradar la precision.
- La lista concreta de idiomas soportados por el backbone no ingles (mmBERT-base) no esta documentada en la informacion disponible.
- No se especifica la longitud maxima de contexto, lo que impide saber como se comporta con entradas largas.
- El modelo tiene 0 descargas y 0 likes en Hugging Face y fue creado en diciembre de 2026, por lo que no cuenta con validacion de la comunidad ni con reportes independientes de rendimiento.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), no hay documentacion sobre condiciones adicionales del proyecto Footballia que puedan afectar al despliegue.
- No se documentan requisitos de hardware ni latencias, lo que dificulta estimar el coste de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Vincenzo2K04/aegis-route-guardrail-v4
- Repositorio del proyecto Footballia / AegisRoute: https://github.com/tanishqpatil2004/Footballia
