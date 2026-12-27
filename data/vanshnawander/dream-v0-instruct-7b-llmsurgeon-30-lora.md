# vanshnawander/Dream-v0-Instruct-7B-LLMSurgeon-30-LoRA

## Resumen

Dream-v0-Instruct-7B-LLMSurgeon-30-LoRA es un adaptador LoRA entrenado por el usuario vanshnawander sobre el checkpoint podado con LLM Surgeon `Dream-v0-Instruct-7B-LLMSurgeon-30`, a su vez derivado de Dream-v0-Instruct-7B, un modelo de difusion para generacion de texto de 7.000 millones de parametros. El adaptador se entrena de forma secuencial sobre los splits de WikiText-2, C4 y Alpaca, y se fusiona con el checkpoint podado; los factores LoRA se enmascaran para que las filas y columnas eliminadas por la poda permanezcan exactamente a cero.

El objetivo es evaluar si un modelo de difusion para lenguaje que ha sido podado con LLM Surgeon puede recuperar calidad mediante un ajuste LoRA sin restaurar las dimensiones eliminadas. Es un artefacto de investigacion: el repositorio ocupa 15,5 GB, no tiene descargas ni likes, y su licencia, idiomas y benchmarks no estan documentados en la informacion disponible.

Su relevancia es experimental: muestra una metodologia reproducible (adaptadores intermedios y finales en `adapters/`, configuracion y revisiones de origen en `finetune_manifest.json`, verificacion de recarga y forward pass superada) para combinar poda estructurada y LoRA en un modelo basado en difusion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion para generacion de texto (Dream), transformer con atencion bidireccional; requiere `trust_remote_code=True` |
| Parametros totales | Nombre del checkpoint: 7B; recuento sin verificar, no disponible con exactitud |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (con codigo personalizado y factores LoRA en `adapters/`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Dream-v0-Instruct-7B, un modelo de difusion para texto que genera tokens de forma no autoregresiva mediante denoising iterativo. Sobre esa base se aplico una poda estructurada con LLM Surgeon (reduccion de dimensiones de pesos) y despues un ajuste con LoRA de forma secuencial: primero WikiText-2, luego C4 y finalmente Alpaca. El adaptador final se fusiona en el checkpoint podado, y los factores LoRA se enmascaran para que las filas y columnas eliminadas durante la poda sigan siendo exactamente cero, igual que en la implementacion de LoRA de LLM Surgeon.

El autor documenta que la verificacion de recarga y de forward pass paso correctamente, y que las puntuaciones de benchmarks se publican por separado. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO. El entrenamiento se realizo sobre el checkpoint `Dream-v0-Instruct-7B-LLMSurgeon-30`, con hiperparametros y revisiones de origen registrados en `finetune_manifest.json`.

## Capacidades

- Generacion de texto no autoregresiva mediante difusion, con capacidad de edicion global de la secuencia generada.
- Ajuste de instrucciones heredado de la linea Instruct, reforzado con el split Alpaca.
- Razonamiento y generacion de codigo: probablemente heredados del modelo base Dream-v0-Instruct-7B, aunque no se documentan en la informacion disponible.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: no documentadas; los idiomas soportados no estan disponibles.
- Capacidad especial: modelo de difusion para texto con poda estructurada compatible con LoRA enmascarado.

## Casos de uso

- Investigacion sobre poda y recuperacion de modelos: permite comparar la calidad de un checkpoint podado con LLM Surgeon antes y despues de aplicar LoRA secuencial, usando los adaptadores intermedios de `adapters/` y la configuracion de `finetune_manifest.json`.
- Estudio de difusion para texto frente a modelos autoregresivos: sirve como base para experimentos de generacion no autoregresiva de 7B con `trust_remote_code=True`.
- Reproduccion de pipelines de ajuste LoRA enmascarado: el repositorio documenta como construir LoRA sobre pesos podados manteniendo a cero las filas y columnas eliminadas.
- Experimentos de ajuste de instrucciones con Alpaca: la secuencia de entrenamiento WikiText-2, C4 y Alpaca permite analizar el efecto de cada dominio en el modelo final.
- Evaluacion academica de compresion de modelos: util para medir perdidas y recuperacion de rendimiento tras reducir dimensiones en un transformer de difusion.
- Prototipado de validacion de carga y forward pass: el autor confirma que la recarga y el forward funcionan, lo que sirve como prueba minima en entornos con `transformers`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las puntuaciones de benchmarks se publican por separado, pero no se proporcionan numeros en la informacion facilitada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 7B en fp16 el orden de magnitud esperado rondaria los 14-16 GB, pero el alcance del recuento de parametros no se ha verificado y no debe inferirse.
- GPU recomendadas: no disponibles; por tamano nominal de 7B serian plausibles GPUs de 24 GB o superiores, sin confirmacion en la informacion disponible.
- Capacidad en GPU consumer: no confirmada.
- Opciones de despliegue: carga mediante `transformers.AutoModel.from_pretrained(repo_id, trust_remote_code=True)`; no se documentan soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Tamano del repositorio: 15,5 GB, incluyendo el checkpoint podado y los adaptadores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dream-v0-Instruct-7B-LLMSurgeon-30-LoRA | 7B (sin verificar) | No disponible | No disponible | No disponible | Hugging Face, 0 descargas |
| Dream-v0-Instruct-7B-LLMSurgeon-30 | 7B (sin verificar) | No disponible | No disponible | No disponible | Hugging Face; checkpoint base de este adaptador |
| Dream-v0-Instruct-7B | 7B | No disponible | No disponible | No disponible | Modelo base original del linaje |
| Modelos autoregresivos de 7B | 7B | No disponible | No disponible | Variable | No aplica en la informacion disponible |

La comparativa detallada con alternativas de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; el ajuste con Alpaca introduce los sesgos tipicos de ese dataset, aunque no se detallan.
- Riesgo de alucinacion: no evaluado ni cuantificado en la informacion disponible.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles, lo que impide garantizar uso multilingue.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial.
- Requiere `trust_remote_code=True` con codigo personalizado, lo que implica ejecutar codigo remoto no auditado en este documento.
- El alcance del recuento de parametros no esta verificado; no se deben inferir requisitos de VRAM a partir de el.
- El repositorio no tiene descargas ni likes y fue creado el 26 de diciembre de 2026: es un artefacto reciente sin validacion comunitaria.
- Los benchmarks se publican por separado; no hay evidencia cuantitativa de recuperacion de calidad tras la poda en la informacion disponible.
- La poda con LLM Surgeon puede degradar capacidades que el LoRA enmascarado no recupera por completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-LLMSurgeon-30-LoRA
- Modelo base de este adaptador: https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-LLMSurgeon-30
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
