# zzzmahesh/Qwen3.5-0.8B-WSP-Naming-Exceptions-v3-experimental

## Resumen

Qwen3.5-0.8B-WSP-Naming-Exceptions-v3-experimental es un checkpoint experimental derivado de Qwen/Qwen3.5-0.8B mediante tecnicas de programacion en el espacio de pesos (weight-space programming, WSP) y edicion de modelos. Lo publica el usuario zzzmahesh en Hugging Face y su proposito es modificar el comportamiento del modelo base en dos tareas muy concretas: predecir el nombre de excepciones de Python a partir de codigo y clasificar intenciones del conjunto Banking77. No es un modelo de proposito general, sino un artefacto de investigacion para estudiar hasta que punto una edicion supervisada de pesos puede inyectar capacidades especificas sin reentrenamiento completo.

El checkpoint combina una edicion previa de seis tensores orientada a la prediccion de nombres con una nueva modificacion supervisada en una proyeccion de salida feed-forward de la capa final. Con 873.438.784 parametros y un repositorio de 1,8 GB en safetensors, mantiene la arquitectura y el contexto del modelo base Qwen3.5-0.8B, aunque la model card no detalla estos datos. Su relevancia es metodologica: documenta con mediciones locales que la composicion de ediciones WSP puede mejorar una tarea (excepciones de Python, de 6/120 a 71/120) mientras degrada otra (nombres decodificados, de 32/32 a 30/32) y altera ganadores de control (10/96), por lo que el propio autor declara que no supera los criterios exploratorios de composicion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B; detalles no disponibles) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se almacenan en su precision nativa) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y aplica una edicion en el espacio de pesos: se conserva la edicion previa de seis tensores para prediccion de nombres y se anade una nueva diferencia supervisada en una proyeccion de salida feed-forward de la capa final. Los pesos resultantes se guardan en su precision nativa. Segun la model card, los estados de la capa final del modelo WSP anterior se reutilizaron junto con cada nueva proyeccion, y se verificaron los ganadores residuales y de vocabulario sin editar, asi como los nuevos ganadores en un forward nativo de cuatro casos. El autor advierte explicitamente que esto no equivale a una pasada de inferencia completa sobre el export compuesto descargado.

No se documenta el volumen de datos de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La modificacion es supervisada y de alcance acotado. Los cambios y las sumas de comprobacion de los tensores se documentan en el archivo wsp.json del repositorio. La carga se realiza con Transformers en la precision original y en modo de evaluacion, sin hooks de inferencia adicionales ni codigo remoto. La model card incluye etiquetas think entre sus tags de investigacion, pero no describe un modo de razonamiento explicito.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3.5-0.8B.
- Prediccion del nombre de excepcion de Python a partir de un fragmento de codigo, tarea para la que fue editado (71/120 en precision de siguiente token).
- Clasificacion de intenciones del conjunto Banking77 con etiquetas cortas (44/320 en precision de siguiente token).
- Generacion de nombres de funciones o metodos a partir de un prefijo de codigo, capacidad heredada de la edicion WSP previa (30/32 en precision decodificada).
- Capacidad image-text-to-text declarada en los tags del repositorio, aunque no se detalla su uso en la model card.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues especificas.

## Casos de uso

- Analisis estatico de codigo Python: el modelo puede utilizarse como componente de un linter o asistente que, dado un fragmento de codigo, sugiere la excepcion que se lanzara en tiempo de ejecucion, aprovechando su precision de 71/120 en la tarea de excepciones.
- Clasificacion de intenciones en chatbots bancarios: con 44/320 en Banking77, puede servir como baseline experimental para etiquetado de consultas de clientes con etiquetas cortas, aunque su rendimiento es bajo.
- Investigacion sobre edicion de modelos: sirve como caso reproducible para estudiar la composicion de ediciones WSP, con trayectoria documentada en comparison.json y wsp.json.
- Generacion asistida de nombres de funciones: la edicion previa de nombres alcanza 30/32 en precision decodificada, por lo que puede emplearse en prototipos de autocompletado de firmas en editores.
- Evaluacion de riesgos de composicion: permite medir como una edicion supervisada afecta a tareas no relacionadas (10/96 ganadores de control alterados) antes de aplicar tecnicas similares en produccion.
- Docencia y divulgacion: ilustra de forma concreta las ventajas y limitaciones de modificar pesos de un LLM sin reentrenamiento completo, con metricas y criterios de aceptacion explicitos.

## Benchmarks y rendimiento

| Test | Base original | WSP previo | Composicion (este checkpoint) | Ganado / perdido vs previo |
|---|---:|---:|---:|---:|
| Excepcion Python, siguiente token | 5/120 | 6/120 | 71/120 | 71 / 6 |
| Bank8, siguiente token | 41/320 | 41/320 | 44/320 | 9 / 6 |
| Tokens exactos del nombre hasta parentesis | 0/32 | 0/32 | 0/32 | 0 / 0 |
| Nombre decodificado hasta parentesis | 15/32 | 32/32 | 30/32 | 0 / 2 |

El autor indica que el checkpoint no supera los criterios exploratorios de composicion: se exige una ganancia de al menos diez puntos porcentuales sobre el WSP previo en la tarea de etiquetas, mantener estable la precision de nombres y limitar los cambios de ganadores no relacionados al diez por ciento. El criterio de ganancia en etiquetas se cumple, pero los de nombres y canario no. Los paneles de prueba ya se habian usado en trabajos anteriores; los 32 elementos de nombres cubren 16 operaciones con dos grafias. Las puntuaciones de etiquetas son precision de siguiente token sin restricciones tras un prefijo crudo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 873 millones de parametros, en precision nativa (fp16/bf16) se situaria en torno a 1,8 GB de pesos mas overhead de activaciones, y en cuantizacion de 8 bits o 4 bits por debajo de 1 GB, aunque estos valores son estimaciones y no datos publicados.
- GPU recomendadas: no disponible; por tamano, cabria en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090, y en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: si, por el tamano del checkpoint (1,8 GB en el repositorio), aunque no hay mediciones publicadas.
- Opciones de despliegue: Transformers en la precision original y en modo de evaluacion, segun la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-WSP-Naming-Exceptions-v3-experimental | 873.438.784 | no disponible | 71/120 excepciones Python; 44/320 Bank8; 30/32 nombres decodificados | Apache 2.0 | Hugging Face, 39 descargas |
| Qwen/Qwen3.5-0.8B (base) | no disponible | no disponible | 5/120 excepciones Python; 41/320 Bank8; 15/32 nombres decodificados | no disponible | Hugging Face |
| Qwen3.5-0.8B-weight-edited (WSP previo) | no disponible | no disponible | 6/120 excepciones Python; 41/320 Bank8; 32/32 nombres decodificados | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor declara que el checkpoint no supera los criterios exploratorios de composicion: el criterio de nombres no se cumple y el de canario tampoco (10/96 ganadores alterados).
- Las mediciones son locales y bajo reglas de puntuacion especificas; no establecen habilidad general de programacion, fiabilidad financiera ni preservacion en otras cargas de trabajo.
- Los paneles de prueba ya se habian utilizado en trabajos previos, lo que reduce su valor como evaluacion independiente.
- No se evalua una funcion completa: solo se comprueban decisiones hasta la primera divergencia tras prellenar el bloque de codigo y `def`, y las puntuaciones de etiquetas son precision de siguiente token sin restricciones.
- El autor recomienda probar con entradas propias antes de desplegar y conservar el checkpoint original para revertir.
- La edicion modifica pesos de forma supervisada; los cambios y sumas de comprobacion estan en wsp.json, pero no se ha realizado una pasada de inferencia completa sobre el export compuesto descargado.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma o contexto.
- La licencia Apache 2.0 permite uso comercial, pero la modificacion independiente no implica respaldo de los autores originales.
- Los ejemplos de Banking77 se adaptaron de PolyAI Banking77 (Casanueva et al., 2020, CC BY 4.0) con filtrado de clases, eliminacion de duplicados, seleccion de subconjunto y etiquetas cortas; no se automatizan decisiones sobre clientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zzzmahesh/Qwen3.5-0.8B-WSP-Naming-Exceptions-v3-experimental
- Modelo base Qwen/Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Checkpoint WSP previo: https://huggingface.co/zzzmahesh/Qwen3.5-0.8B-weight-edited/tree/e347b276ba31cdd67e6f29bcb1413ed9dbc678ec
- Dataset PolyAI Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Archivos del repositorio: comparison.json, wsp.json, LICENSE
