# zils-ai/z3-mini-weekly

## Resumen

z3-mini-weekly (etiqueta 2026-w52) es un modelo de tipo "soup" publicado por zils-ai, obtenido como promedio simple de pesos de dos modelos entrenados por mineros de la red zils: `malkolm777/zils-mini-m24-teacher-mlp` (commit `6d12f2c`) y `joamCriff123/zils-mini-m1124a` (commit `aae5f87`). Su proposito no es el despliegue en produccion, sino servir como base semanal de mineria: los mineros parten de estos pesos para entrenar y publicar nuevos cuerpos, y el juez semanal del validador selecciona el soup sobre un conjunto privado sellado.

El modelo se distribuye en formato `safetensors` con codigo personalizado (`custom_code`) y arquitectura etiquetada como `qwen3_5`. Los metadatos del Hub indican 4.539.265.536 parametros totales y un repositorio de 9,1 GB. El pipeline declarado es `feature-extraction`, aunque la model card lo describe como `decision-model`; no se especifican capacidades generativas, contexto ni idiomas.

La relevancia de esta ficha radica en su naturaleza: es un artefacto de un proceso de mineria descentralizada con verificación de hash (`soup_hash` 8b4228b7...), no un modelo listo para uso general. Cualquier evaluacion debe tener en cuenta que los pesos son una media ponderada sin ajuste posterior y que la temperatura de muestreo asociada (1,1220184543019638) se fito sobre el conjunto sellado del juez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (segun tag del Hub); transformer no confirmado en la model card |
| Parametros totales | 4.539.265.536 (4,54 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (cada ingrediente mantiene su propia licencia permisiva: Apache-2.0, MIT o BSD) |
| Formato de pesos | safetensors |
| Pipeline declarado | feature-extraction |
| Tamano del repositorio | 9,1 GB |
| Hash del soup | 8b4228b7906f59afe851c607740f386f335f3f2ebd1a902fc387fafd21771335 |
| Temperatura asociada | 1,1220184543019638 (fijada en metadatos) |
| Ronda | d3-mini-2026-12-21 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna mas alla del tag `qwen3_5` y la libreria `transformers` con `custom_code`. No se documenta el numero de capas, dimensiones de atencion, mecanismo de atencion (estandar, lineal o hibrido), ni si existe una cabeza de clasificacion o de decision especifica. Tampoco se indica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

El proceso de construccion es un *model soup*: promedio aritmetico directo de los pesos de dos cuerpos entrenados por mineros (`malkolm777/zils-mini-m24-teacher-mlp` y `joamCriff123/zils-mini-m1124a`), seleccionados por el juez del validador sobre un conjunto privado sellado. La model card indica que el juez conservo el soup de 2026-w49 y que estos son los mismos pesos, lo que sugiere que la seleccion no cambio entre semanas. La temperatura de 1,1220 se ajusto sobre el conjunto sellado y se almacena en los metadatos. No se documenta decodificacion especulativa, atencion lineal ni otras innovaciones tecnicas.

## Capacidades

- No se documentan capacidades generativas de texto, razonamiento, codigo o matematicas en la informacion disponible.
- El pipeline declarado es `feature-extraction`, lo que sugiere extraccion de representaciones o embeddings, pero no se especifica el formato de salida.
- La etiqueta `decision-model` apunta a una funcion de decision o puntuacion, sin detalles sobre la tarea concreta.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Mineria semanal en la red zils: los mineros descargan esta etiqueta con `zils-miner weekly-base --pool d3-mini --week 2026-w52` y parten de estos pesos para entrenar nuevos cuerpos que publicaran en el pool. Es el uso principal declarado por el autor.
- Verificacion de integridad de pesos: el `soup_hash` permite comprobar que el promedio de pesos coincide con el publicado por el validador, util en pipelines de auditoria de modelos.
- Reproduccion de la seleccion del juez: con las referencias de commit de los dos ingredientes (`6d12f2c` y `aae5f87`) se puede reconstruir el promedio y contrastar con el hash declarado.
- Extraccion de caracteristicas: al declararse pipeline `feature-extraction`, puede emplearse para obtener representaciones vectoriales en tareas downstream, aunque no se documenta la dimension ni el formato de salida.
- Punto de partida para experimentos de model soup: sirve como referencia para estudiar el efecto de promediar pesos de cuerpos entrenados de forma independiente en la misma arquitectura.
- Evaluacion de la temperatura fijada: la temperatura de 1,1220 almacenada en metadatos permite reproducir el ajuste del juez sobre conjuntos sellados propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 18,2 GB solo para pesos (4.539.265.536 parametros x 4 bytes), mas overhead de activaciones y contexto.
- VRAM estimada en fp16/bf16: aproximadamente 9,1 GB para pesos, coherente con el tamano del repositorio (9,1 GB).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4,5 GB; en 4 bits, aproximadamente 2,3 GB (estimaciones teoricas, no verificadas en la model card).
- GPU recomendadas: no disponibles en la documentacion. Por tamano, cabria en GPUs consumer de 16-24 GB (RTX 4090, RTX 3090) en fp16, y en GPUs de 8 GB con cuantizacion de 4 bits, siempre que el `custom_code` sea compatible.
- Opciones de despliegue: la libreria declarada es `transformers` con `custom_code`; no se mencionan vLLM, llama.cpp, Ollama ni TGI. El tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados del Hub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El modelo pertenece a una categoria atipica (soup semanal de mineria con verificacion de hash) para la que no se han identificado alternativas equivalentes en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| z3-mini-weekly (2026-w52) | 4,54 mil millones | no disponible | Apache-2.0 | Hugging Face (zils-ai/z3-mini-weekly) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de produccion: la model card advierte explicitamente que "no es un release de z3-mini" y que el entrenamiento y servicio de clientes permanecen en el modelo publicado.
- Pesos sin ajuste posterior: al ser un promedio simple de dos cuerpos, no hay garantia de calibracion ni de coherencia funcional entre las partes promediadas.
- Seleccion sobre conjunto sellado privado: el juez eligio el soup sobre un conjunto que no es publico, por lo que el rendimiento fuera de ese conjunto no esta verificado.
- Repeticion de pesos: la model card indica que estos pesos son los mismos que los del soup de 2026-w49, lo que sugiere estancamiento en la seleccion semanal.
- Sin datos de idiomas, contexto ni cuantizaciones: no se puede planificar despliegue multilingue ni de contexto largo sin verificacion previa.
- Requiere `custom_code`: la carga en `transformers` depende de codigo personalizado del repositorio, con el riesgo de seguridad asociado a ejecutar codigo no auditado.
- Licencias de ingredientes: aunque el conjunto se declara Apache-2.0, cada ingrediente conserva su propia licencia (Apache-2.0, MIT o BSD); conviene revisar ambas antes de uso comercial.
- Riesgo de alucinacion: no evaluable, ya que no se documentan capacidades generativas.
- Sesgos conocidos: no disponibles.

## Enlaces

- Repositorio principal: https://huggingface.co/zils-ai/z3-mini-weekly
- Ingrediente 1: https://huggingface.co/malkolm777/zils-mini-m24-teacher-mlp/tree/6d12f2c7adfd868707000c650dca22b723613d91
- Ingrediente 2: https://huggingface.co/joamCriff123/zils-mini-m1124a/tree/aae5f87d7686546495f7fef09a8046bba2bab83f
- Papers, blogs, repos adicionales y demos: no disponibles en la informacion proporcionada.
