# swunicorn/Inkling-2-Mini-ugc-writer-v1

## Resumen

Inkling-2-Mini-ugc-writer-v1 es un adaptador LoRA entrenado sobre el modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario swunicorn en Hugging Face. Su objetivo es especializar al modelo en la redaccion de guiones publicitarios de contenido generado por usuarios (UGC) para TikTok, es decir, libretos de anuncios con formato nativo de la plataforma. El adaptador se entrena con un pipeline de rejection sampling sobre un corpus de guiones reales con recuentos de visualizaciones, y se distribuye junto con utilidades auxiliares: un juez de vistas (Views Judge), un filtro de gibberish, una puerta logica (logic gate) y la metodologia completa.

El modelo resuelve un problema concreto de marketing de rendimiento: generar variantes de guion que maximicen la probabilidad de superar en visualizaciones al guion viral de referencia. Segun la model card, el adaptador alcanza un 68,0 % de probabilidad media de batir al guion viral real frente al 53,5 % de Claude Opus 5.5 en 59 briefs reservados, con 53 victorias de 59 en comparacion directa. El entrenamiento se realizo integramente en la capa gratuita de Tinker, con coste cero de computo.

El repositorio tiene un tamano de 0,0 GB (solo pesos del adaptador, no del modelo base), licencia MIT e idioma declarado ingles. Es relevante para equipos de marketing y creadores que quieran automatizar la produccion de guiones UGC con un modelo pequeno y un adaptador ligero, aunque su alcance queda restringido al dominio publicitario de TikTok y al idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base thinkingmachines/Inkling-2-Mini |
| Parametros totales | no disponible (el repositorio solo contiene el adaptador; el tamano del base no se especifica) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio de 0,0 GB; se infiere adaptador LoRA, formato exacto no indicado) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre thinkingmachines/Inkling-2-Mini, entrenado mediante la plataforma Tinker. El pipeline combina rejection sampling con un juez de vistas entrenado tambien como LoRA sobre el mismo modelo base. El corpus de entrenamiento consta de 397 guiones reales de anuncios UGC de TikTok con 680 millones de visualizaciones combinadas (mediana de 788 000), extraidos de un analisis de 2958 anuncios de 332 marcas. Se reservaron 26 marcas para test, lo que permite evaluar la generalizacion a marcas no vistas.

El proceso de auto-mejora consistio en generar 1999 borradores, eliminar 130 por gibberish, descartar 160 que no pasaron la puerta logica y conservar 168 ganadores para reentrenar. El juez de vistas se entreno con 4000 pares reales de recuentos de visualizaciones y alcanza un 64,1 % de acierto y un Brier de 0,237 en 326 pares de la misma marca procedentes de marcas no vistas, frente al 53,4 % y 0,398 del modelo sin entrenar. No se detalla en la informacion proporcionada la composicion exacta del dataset, el numero de tokens de entrenamiento ni si se aplicaron tecnicas como RLHF o DPO mas alla del rejection sampling descrito.

## Capacidades

- Generacion de guiones publicitarios UGC para TikTok en ingles, con estructura y tono nativos de la plataforma.
- Generacion de variantes de guion a partir de un brief de marca.
- Prediccion de rendimiento relativo (Views Judge): estima que guion de un par obtendra mas visualizaciones.
- Filtrado de gibberish: descarta salidas incoherentes o degeneradas.
- Puerta logica: valida que el borrador cumple restricciones logicas antes de aceptarlo.
- Auto-mejora mediante rejection sampling: el propio pipeline selecciona ganadores para reentrenar.
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; solo se declara ingles.

## Casos de uso

- Produccion de variantes de anuncio para TikTok: dado un brief de producto, el adaptador genera multiples guiones UGC que se pueden testear en campanas reales; su entrenamiento sobre 397 guiones con 680 millones de visualizaciones lo hace adecuado para este dominio concreto.
- Priorizacion de creatividades antes de invertir en medios: el Views Judge permite ordenar pares de guiones por probabilidad de mayor visualizacion (64,1 % de acierto en marcas no vistas), reduciendo el coste de testeo a ciegas.
- Agencias de marketing con multiples marcas: el modelo se evaluo con 26 marcas reservadas, lo que respalda su uso en carteras de clientes distintos sin reentrenamiento por marca.
- Generacion de guiones para creadores UGC: creadores individuales pueden producir libretos con estructura nativa de TikTok a partir de una idea o producto, en ingles.
- Filtrado de calidad en pipelines de generacion masiva: el filtro de gibberish y la puerta logica permiten descartar automaticamente borradores defectuosos en lotes grandes (en la ronda de auto-mejora se descartaron 290 de 1999).
- Investigacion sobre rejection sampling aplicado a generacion creativa: el repositorio publica scripts de entrenamiento y metodologia, lo que permite reproducir el pipeline con Tinker en la capa gratuita.
- Evaluacion comparativa de modelos generativos en dominio publicitario: el dataset ugc-script-arena-v1 y los outputs publicados permiten replicar la comparacion frente a otros modelos.

## Benchmarks y rendimiento

| Metrica | Inkling-2-Mini-ugc-writer-v1 | Claude Opus 5.5 | Modelo sin entrenar |
|---|---|---|---|
| Probabilidad media de batir al guion viral real (59 briefs reservados) | 68,0 % | 53,5 % | no disponible |
| Victorias directas en el mismo brief | 53/59 | no disponible | no disponible |
| Acierto del Views Judge (326 pares, marcas no vistas) | 64,1 % | no disponible | 53,4 % |
| Brier del Views Judge | 0,237 | no disponible | 0,398 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base thinkingmachines/Inkling-2-Mini, cuyos parametros no se especifican en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador se entreno y distribuye en el ecosistema Tinker; no se indican opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-ugc-writer-v1 | LoRA sobre Inkling-2-Mini | no disponible | no disponible | 68,0 % de probabilidad de batir al viral; 53/59 victorias | MIT | Hugging Face |
| Claude Opus 5.5 | Modelo propietario | no disponible | no disponible | 53,5 % de probabilidad de batir al viral | propietaria | API comercial |
| thinkingmachines/Inkling-2-Mini (base sin adaptar) | Modelo base | no disponible | no disponible | 53,4 % de acierto en el juez de vistas (referencia sin entrenar) | no disponible | Hugging Face |

No se dispone de datos de otros adaptadores UGC comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente con guiones publicitarios UGC de TikTok en ingles; su rendimiento fuera de ese formato o idioma no esta documentado.
- Corpus de entrenamiento pequeno: 397 guiones de 332 marcas, con solo 26 marcas reservadas para test; el riesgo de sobreajuste a estilos de marca concretos no puede descartarse.
- Evaluacion basada en un juez entrenado con el mismo modelo base: el 64,1 % de acierto del Views Judge procede de un modelo que comparte arquitectura con el generador, lo que puede introducir sesgo de correlacion.
- Riesgo de alucinacion: no se documentan mecanismos de verificacion factual de afirmaciones sobre productos en los guiones generados.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: licencia MIT, permite uso comercial, pero el modelo base thinkingmachines/Inkling-2-Mini puede tener condiciones propias no detalladas en la informacion disponible; conviene verificar la licencia del base antes de desplegar en produccion.
- Dependencia de Tinker: el pipeline de entrenamiento y las utilidades asociadas estan ligados a la plataforma Tinker.
- Repositorio de 0,0 GB: solo contiene el adaptador y artefactos auxiliares, no los pesos completos del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/swunicorn/Inkling-2-Mini-ugc-writer-v1
- Dataset de evaluacion y outputs: https://huggingface.co/datasets/swunicorn/ugc-script-arena-v1
- Metodologia completa: https://huggingface.co/swunicorn/Inkling-2-Mini-ugc-writer-v1/blob/main/METHODOLOGY.md
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Plataforma de entrenamiento: Tinker (no se proporciona URL en la informacion disponible)
