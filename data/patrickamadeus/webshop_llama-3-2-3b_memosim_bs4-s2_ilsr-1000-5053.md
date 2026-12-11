# patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4-s2_ILSR.1000.5053

## Resumen

webshop_Llama-3.2-3B_MemoSim_bs4-s2_ILSR.1000.5053 es un checkpoint intermedio de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. Se trata de los pesos correspondientes al paso 1.000 de un entrenamiento planificado de 5.053 pasos, dentro de una ejecución experimental denominada NR_RUN=srrwsmemoq_s2, con la variante de memoria "MemoSim" y la rama de codigo repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El nombre del modelo sugiere un entrenamiento orientado a tareas de tipo WebShop (agente de compras web), aunque la model card no lo confirma explicitamente.

El modelo conserva la arquitectura original de Llama 3.2 3B Instruct (transformer denso con 3.606.752.256 parametros segun los pesos en safetensors) y la licencia llama3.2. No se trata de un modelo listo para produccion, sino de un artefacto de investigacion: un checkpoint parcial cuyo estado del optimizador no se distribuye y cuya model card se limita a documentar la procedencia del entrenamiento. No se han publicado datos de evaluacion, idiomas soportados ni pipeline asociado.

Su relevancia es acotada y experimental: sirve para reproducir o auditar una ejecucion concreta de investigacion sobre aprendizaje por experiencia imaginada o simulada, no como sustituto del modelo base para aplicaciones reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2, decoder-only), heredada de meta-llama/Llama-3.2-3B-Instruct |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base soporta 128.000 tokens, pero no se confirma que el fine-tuning lo preserve) |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors; no hay versiones GGUF, AWQ ni GPTQ en el repositorio) |
| Idiomas soportados | No disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA) y normalizacion RMSNorm, disenado por Meta para instrucciones y conversacion. El checkpoint publicado no modifica esa arquitectura; solo aporta pesos ajustados tras 1.000 pasos de un total de 5.053.

El entrenamiento se realizo sobre la rama repro/srreal del repositorio imagined-experience, con la variante de memoria "MemoSim" y tamano de batch 4 (bs4) en el escenario s2. El nombre del modelo apunta a un entorno WebShop, tipico de los benchmarks de agentes que interactuan con una tienda online simulada. El repositorio incluye una carpeta resume/ con la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git, lo que permite reproducir la ejecucion. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o decodificacion especulativa. Tampoco se detalla ninguna innovacion arquitectonica adicional.

## Capacidades

- Generacion de texto e instrucciones conversacionales, heredadas del modelo base Llama-3.2-3B-Instruct.
- Razonamiento basico y respuesta a preguntas en formato chat.
- Generacion de codigo y matematicas simples, en la medida en que lo permite un modelo de 3B parametros.
- Posible especializacion en tareas de agente de compras web (WebShop), segun sugiere el nombre del checkpoint, aunque no confirmada en la model card.
- Soporte de tool calling y function calling: no confirmado para este checkpoint; el modelo base lo soporta, pero el fine-tuning puede haber alterado ese comportamiento.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Reproduccion de experimentos de investigacion: el checkpoint permite retomar o auditar la ejecucion srrwsmemoq_s2 en el paso 1.000, comparando la evolucion del modelo con los pesos finales del entrenamiento.
- Estudio de aprendizaje por experiencia simulada: util para analizar como evoluciona un modelo de 3B al entrenarse sobre trayectorias de un entorno tipo WebShop con la variante MemoSim.
- Evaluacion de checkpoints intermedios: sirve para medir si el rendimiento en tareas de agente mejora de forma monotona a lo largo del entrenamiento o si aparecen degradaciones.
- Base para ablaciones controladas: al compartir configuracion, dataset y commit, permite comparar contra otras variantes del mismo repositorio (por ejemplo, otras politicas de memoria o tamanos de batch).
- Analisis de olvido catastrofico: comparar las respuestas de este checkpoint con las del Llama-3.2-3B-Instruct original para cuantificar cuanto se ha perdido en capacidades generales tras 1.000 pasos de ajuste.
- Prototipado interno de agentes de compra: en un entorno controlado y sin expectativas de produccion, puede probarse como politica inicial en un simulador WebShop antes de invertir en un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB.
- Cuantizacion a 8 bits: alrededor de 4 GB de pesos; a 4 bits, alrededor de 2 GB.
- GPU recomendadas: A100, H100 o L40S para inferencia en precision completa con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para FP16 en contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 4-8 bits, y en tarjetas de 12-16 GB en FP16.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, siempre que se conviertan los pesos safetensors a los formatos correspondientes (no se distribuyen versiones GGUF en el repositorio).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSim_bs4-s2_ILSR.1000.5053 | 3.606.752.256 | No disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de investigacion, paso 1.000 de 5.053 |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 millones (aproximado, segun model card oficial) | 128.000 tokens | llama3.2 | Hugging Face, ampliamente adoptado | Modelo base oficial, listo para produccion |
| Qwen2.5-3B-Instruct | 3.090 millones (aproximado) | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face | Alternativa abierta de tamano similar, con licencia permisiva |
| Phi-3.5-mini-instruct | 3.800 millones (aproximado) | 128.000 tokens | MIT | Hugging Face | Alternativa de Microsoft, licencia permisiva |

La comparativa con los modelos oficiales se basa en datos publicos de sus model cards; el checkpoint de patrickamadeus no ofrece metricas propias que permitan una comparacion de rendimiento.

## Limitaciones y advertencias

- Checkpoint intermedio: solo se han completado 1.000 de los 5.053 pasos previstos, por lo que el modelo no representa el resultado final del entrenamiento.
- Ausencia total de evaluacion: no hay benchmarks, ni datos de idiomas, ni pipeline declarado; no se puede afirmar que supere o iguale al modelo base.
- Riesgo de degradacion: el ajuste sobre un entorno especifico (probablemente WebShop) puede haber reducido capacidades generales del Llama-3.2-3B-Instruct original.
- Riesgo de alucinacion: inherente a los modelos de 3B parametros y no mitigado de forma documentada en este checkpoint.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribucion; debe revisarse antes de cualquier despliegue.
- Sin estado del optimizador: no es posible reanudar el entrenamiento exactamente desde este checkpoint con el estado completo.
- Idiomas no documentados: no se puede garantizar un comportamiento multilingue correcto.
- Uso en produccion desaconsejado: es un artefacto de investigacion con cero descargas y sin garantias de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4-s2_ILSR.1000.5053
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
