# SZLHOLDINGS/brain-navigator-r2-GGUF

## Resumen

brain-navigator-r2-GGUF es la versión cuantizada en formato GGUF (Q4_K_M) del modelo SZLHOLDINGS/brain-navigator-r2, un modelo de generación de texto de aproximadamente 752 millones de parámetros. Lo desarrolla SZLHOLDINGS y se distribuye bajo licencia Apache 2.0. El artefacto fue generado el 2 de diciembre de 2026 mediante un proceso de cuantización ejecutado en un clúster de GPUs A6000, según indica la model card.

El modelo resuelve el problema de despliegue de un modelo de ~752M de parámetros en entornos con recursos limitados: la cuantización Q4_K_M reduce el tamaño de los pesos aproximadamente 4 veces respecto a fp16, lo que permite ejecutarlo en llama.cpp y en cualquier runtime compatible con GGUF (LM Studio, Ollama, text-generation-webui, mlc-llm). El repositorio ocupa 0,5 GB.

La relevancia de esta ficha es acotada: la model card del autor es deliberadamente escueta y no publica datos sobre arquitectura, composición del entrenamiento, idiomas soportados ni resultados de benchmarks. El propio autor advierte que no existe un "eval receipt" por cuantización y que cualquier afirmación sobre calidad de despliegue debe validarse contra el adaptador original. Por tanto, esta ficha refleja únicamente lo que la información disponible permite afirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card no la especifica) |
| Parametros totales | 752.393.024 (dato real de safetensors del modelo origen) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible; el ejemplo de arranque usa `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (4-bit K-quant medium) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto cuantizado); el modelo origen se distribuye en safetensors |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo origen. Se sabe que el modelo base SZLHOLDINGS/brain-navigator-r2 tiene 752.393.024 parámetros (dato obtenido de los pesos en safetensors) y que esta versión es una cuantización Q4_K_M del mismo, producida el 2 de diciembre de 2026 en un clúster de GPUs A6000 dentro de la "estate acceleration campaign 1". No se publican detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO.

La única innovación técnica documentada es el propio proceso de cuantización: Q4_K_M es el punto de equilibrio estándar entre calidad y tamaño en el ecosistema llama.cpp, con una reducción de tamaño de aproximadamente 4 veces respecto a fp16. La model card no menciona decodificación especulativa, atención lineal ni otras técnicas de eficiencia en inferencia.

## Capacidades

- Generación de texto conversacional: la etiqueta `conversational` y el pipeline `text-generation` indican uso orientado a diálogo.
- Compatibilidad con endpoints OpenAI: la etiqueta `endpoints_compatible` sugiere que puede servirse a través de una API compatible con OpenAI.
- Ejecución en llama.cpp y runtimes GGUF: LM Studio, Ollama, text-generation-webui y mlc-llm, según la model card.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Despliegue local en estación de trabajo: el artefacto Q4_K_M de 0,5 GB puede cargarse en llama.cpp con `llama-server -m ./brain-navigator-r2-GGUF-Q4_K_M.gguf -c 8192` y servirse en localhost, adecuado para prototipos de generación de texto sin dependencia de la nube.
- Integración en aplicaciones con cliente OpenAI: al exponer un endpoint compatible en `/v1`, puede conectarse a clientes y SDKs que ya hablan el protocolo de OpenAI sin cambios de código.
- Pruebas de concepto conversacionales: el tamaño reducido permite iterar rápidamente en entornos de desarrollo con GPUs de consumo, evaluando el comportamiento conversacional antes de comprometerse con el modelo origen.
- Prototipado en Ollama o LM Studio: para equipos que prefieren interfaces gráficas o gestores de modelos, el formato GGUF permite importar el artefacto directamente y probarlo sin infraestructura adicional.
- Evaluación comparativa de cuantizaciones: útil como referencia para medir la degradación de calidad de Q4_K_M frente al adaptador original en las puertas de validación propias del equipo, tal como recomienda el autor.
- Experimentación educativa o de investigación: un modelo de ~752M de parámetros en 0,5 GB es manejable para estudiar el comportamiento de modelos pequeños cuantizados en tareas de generación de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no existe un "eval receipt" por cuantización para este artefacto y que debe compararse contra el adaptador origen en las puertas de validación propias antes de hacer cualquier afirmación sobre calidad de despliegue.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa aproximadamente 0,5 GB; la VRAM necesaria depende del contexto configurado y del backend, pero el peso de los pesos es muy reducido.
- GPU recomendadas: no hay recomendaciones publicadas. Por tamaño, cualquier GPU con al menos ~1-2 GB de VRAM libre debería poder cargar los pesos; el contexto de 8192 tokens incrementa el consumo de KV cache.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (por ejemplo, series RTX 30/40), aunque no se publican cifras verificadas.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Ollama, text-generation-webui, mlc-llm, y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada, ni de datos de rendimiento del propio modelo que permitan una comparación fundamentada. Los modelos de ~750M de parámetros cuantizados en Q4_K_M son una categoría común, pero sin benchmarks publicados no es posible establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| brain-navigator-r2-GGUF | 752.393.024 | no disponible | Apache 2.0 | GGUF Q4_K_M |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sin evaluación de la cuantización: el autor declara que no hay "eval receipt" para el artefacto Q4_K_M; la calidad tras cuantizar no está verificada públicamente.
- Degradación por cuantización: Q4_K_M sacrifica un margen de precisión a cambio de ~4x de reducción de tamaño; para casos críticos en precisión, el autor recomienda usar el adaptador origen.
- Sesgos conocidos: no disponible; la model card no documenta sesgos.
- Riesgo de alucinación: no cuantificado; al no haber benchmarks ni evaluación publicada, no puede estimarse.
- Limitaciones de contexto e idioma: no se declaran idiomas soportados ni longitud de contexto oficial; el ejemplo de arranque con `-c 8192` no debe interpretarse como contexto nativo garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar que la licencia se hereda correctamente del modelo origen, ya que la model card indica que se "arrastra" del banner original.
- Documentación incompleta: la ficha del autor es un "stub" según su propia auditoría de cobertura; faltan datos de arquitectura, entrenamiento y evaluación.
- Trazabilidad: los enlaces a recibos y registros apuntan a recursos del "estate" del autor; su contenido no se ha verificado en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/brain-navigator-r2-GGUF
- Modelo origen (adaptador): https://huggingface.co/SZLHOLDINGS/brain-navigator-r2
- Registro de recibos (wave-logs): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Recibos del estate (hub): https://huggingface.co/SZLHOLDINGS/salad-flagship54-v1/tree/main/receipts
