# SZLHOLDINGS/chaski-5050-GGUF

## Resumen

chaski-5050-GGUF es la versión cuantizada en formato GGUF (Q4_K_M, 4 bits) del modelo base SZLHOLDINGS/chaski-5050, publicada por el mismo autor, SZLHOLDINGS. Se trata de un artefacto de inferencia pensado para ejecutarse directamente en llama.cpp y en cualquier runtime compatible con GGUF (LM Studio, Ollama, text-generation-webui, mlc-llm), sin necesidad de infraestructura de GPU de datacenter. La cuantización se produjo el 2 de diciembre de 2026 en un clúster de GPUs A6000, dentro de lo que el autor denomina "estate acceleration campaign 1".

El modelo base cuenta con 752.393.024 parámetros totales (aproximadamente 752 millones), lo que lo sitúa en la categoría de modelos pequeños, aptos para hardware de consumo. El repositorio ocupa 0,5 GB, coherente con una cuantización de 4 bits de un modelo de ese tamaño. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia de esta ficha es limitada pero concreta: se trata de un artefacto de cuantización, no de un modelo con documentación técnica propia. La model card no aporta datos sobre arquitectura, datos de entrenamiento, contexto nativo ni capacidades específicas; se limita a documentar la procedencia de la cuantización y a advertir explícitamente de que no se ha publicado ninguna evaluación del artefacto cuantizado. Cualquier afirmación sobre su calidad debe verificarse empíricamente antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: transformer, presumiblemente; no confirmado en la informacion) |
| Parametros totales | 752.393.024 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de arranque usa `-c 8192`, pero no se confirma como contexto nativo) |
| Tipos de cuantizacion | Q4_K_M (4 bits, K-quant medium); el repo contiene unicamente esta variante |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto cuantizado); el modelo base se distribuye por separado en SZLHOLDINGS/chaski-5050 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base en la documentacion proporcionada. El unico dato estructural confirmado es el recuento de parametros (752.393.024) y el hecho de que el artefacto es una cuantizacion Q4_K_M del modelo SZLHOLDINGS/chaski-5050. La model card no describe si el modelo base es un transformer denso, un MoE, un modelo hibrido ni ningun otro tipo de arquitectura, ni tampoco detalla el corpus de entrenamiento, el numero de tokens, la composicion del dataset o si se aplicaron tecnicas de alineacion como RLHF o DPO.

Lo unico documentado con rigor es el proceso de cuantizacion: Q4_K_M, el punto de equilibrio estandar entre calidad y tamano, que segun el autor reduce el tamano aproximadamente 4 veces respecto a fp16 a cambio de una perdida pequena de precision. La cuantizacion se ejecuto en un cluster de GPUs A6000 el 2 de diciembre de 2026. El autor advierte explicitamente de que no se ha publicado ningun "receipt" de evaluacion por cuantizacion, es decir, ninguna medicion del impacto de la cuantizacion sobre las metricas del modelo base.

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` del repositorio sugiere un uso orientado a dialogo, aunque no se detallan capacidades concretas.
- Compatibilidad con runtimes GGUF: funciona en llama.cpp, LM Studio, Ollama, text-generation-webui y mlc-llm.
- Servidor compatible con OpenAI: el ejemplo de la model card arranca `llama-server` y expone un endpoint `/v1` compatible con clientes OpenAI.
- Tool calling / function calling: no disponible (no se menciona).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se menciona).
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (vision, audio, modo thinking): no disponible (no se menciona ninguna).

## Casos de uso

- Prototipado local de asistentes conversacionales: con 752 millones de parametros y un artefacto de 0,5 GB en Q4_K_M, el modelo se puede cargar en un portatil con llama.cpp u Ollama para iterar sobre prompts y flujos de dialogo sin coste de API ni dependencia de la nube.
- Pruebas de integracion con clientes compatibles con OpenAI: al exponer `llama-server` un endpoint `/v1`, sirve como sustituto local de una API de OpenAI en tests de integracion de aplicaciones que usan el SDK oficial, sin consumir cuotas.
- Despliegue en entornos con recursos muy limitados: por su tamano, es candidato para dispositivos de borde o contenedores pequenos donde un modelo de 7B o superior no cabe, siempre que la calidad se valide contra las puertas de aceptacion propias.
- Generacion de texto de bajo coste en pipelines por lotes: tareas de clasificacion, resumen corto o reescritura donde el volumen es alto y la precision critica es baja, ejecutadas en CPU o en una GPU de consumo.
- Base para experimentos de cuantizacion: util como referencia practica para comparar el comportamiento de Q4_K_M frente al adaptador de origen en tareas concretas, tal y como recomienda el propio autor.
- Evaluacion comparativa interna: sirve como linea base de modelos pequenos en pruebas A/B de calidad frente a alternativas de tamano similar antes de comprometer un despliegue mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no existe ningun "receipt" de evaluacion por cuantizacion para este artefacto y recomienda evaluar la version cuantizada contra el adaptador de origen antes de emitir cualquier afirmacion sobre calidad de despliegue.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto Q4_K_M ocupa aproximadamente 0,5 GB en disco; en inferencia, con overhead de contexto y buffers, se puede estimar en torno a 1-2 GB de VRAM para contextos moderados, aunque esta cifra no esta confirmada por el autor.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el modelo base se cuantizo en un cluster de A6000, pero el artefacto esta pensado para hardware mucho menor.
- GPU de consumo: si, cabe holgadamente en cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en iGPU con suficiente memoria compartida.
- CPU: viable en inferencia solo-CPU con llama.cpp, dado el reducido numero de parametros.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Ollama, text-generation-webui, mlc-llm; el endpoint `/v1` es compatible con clientes OpenAI.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos, y no se dispone de benchmarks publicados de este artefacto que permitan una comparacion rigurosa con alternativas de tamano similar. Cualquier comparativa seria especulativa.

## Limitaciones y advertencias

- Perdida de precision por cuantizacion: Q4_K_M sacrifica un margen de precision a cambio de reducir el tamano aproximadamente 4 veces respecto a fp16; el autor recomienda usar el adaptador de origen si el caso de uso es critico para la exactitud.
- Ausencia de evaluacion publicada: no hay mediciones del artefacto cuantizado; cualquier afirmacion de calidad debe validarse con las puertas de evaluacion propias.
- Documentacion tecnica incompleta: se desconoce la arquitectura, el contexto nativo, los idiomas soportados y los datos de entrenamiento del modelo base.
- Riesgo de alucinacion: no cuantificado; en un modelo de 752 millones de parametros el riesgo de alucinacion suele ser elevado, pero no hay datos que lo confirmen para este modelo concreto.
- Sesgos conocidos: no documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Gobernanza: el autor declara que el activo esta "provenance-governed" bajo una doctrina de "measured truth"; conviene revisar el ledger de receipts enlazado antes de confiar en cualquier afirmacion de capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/chaski-5050-GGUF
- Modelo base (adaptador de origen): https://huggingface.co/SZLHOLDINGS/chaski-5050
- Ledger de receipts (wave-logs mesh): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Home de receipts del estate: https://huggingface.co/SZLHOLDINGS/salad-flagship54-v1/tree/main/receipts
