# TiGa-RCE/orpheus-3b-0.1-ft-oQ2e

## Resumen

orpheus-3b-0.1-ft-oQ2e es una cuantizacion mixta del modelo Orpheus 3B, un modelo de lenguaje de 3.300 millones de parametros con arquitectura tipo Llama. Lo relevante de esta publicacion no es el modelo base, sino el proceso de cuantizacion: ha sido re-cuantizado con oQ (oMLX v0.8.6rc1), una tecnica de cuantizacion de precision mixta que asigna distintos niveles de bits por tensor segun su sensibilidad, logrando un promedio efectivo de 3,001 bits por peso.

El resultado es un checkpoint de tan solo 1,153 GiB en disco (1,238 GB) que conserva los 3.301 millones de parametros logicos, empaquetados en formato MLX con safetensors. La distribucion no es uniforme: el 38,2% de los pesos usa 2 bits afines con grupo de 64, el 47,2% usa 3 bits con grupo de 128 y el 14,6% usa 3 bits con grupo de 64, reservando BF16 para una fraccion residual insignificante.

El modelo esta pensado para ejecucion en hardware Apple Silicon mediante el framework MLX, lo que lo hace atractivo para inferencia local en equipos de consumo con memoria unificada. La ficha del autor no documenta el modelo base original, el proceso de entrenamiento ni los datos de evaluacion, por lo que buena parte de las especificaciones tecnicas quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según tag `llama`) |
| Parametros totales | 3.300.867.072 (3,301B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ precision mixta: affine 2-bit grupo 64, affine 3-bit grupo 128, affine 3-bit grupo 64, BF16 residual; media efectiva 3,001 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), repo de 1,3 GB |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer tipo Llama, segun la etiqueta `llama` del repositorio, con 3.300 millones de parametros totales. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, cabezas de atencion ni sobre la longitud de contexto nativa, ya que la model card no incluye la configuracion del modelo base.

En cuanto al entrenamiento, la model card no documenta datos de preentrenamiento, numero de tokens, composicion del dataset ni si hubo fases de RLHF o DPO. La unica informacion tecnica disponible se refiere al proceso de cuantizacion: se aplico oQ de oMLX v0.8.6rc1, que asigna precision de forma no uniforme por tensor. Los tensores mas sensibles reciben 3 bits con grupo de 64 (14,6% de los pesos), los de sensibilidad media 3 bits con grupo de 128 (47,2%) y los mas robustos 2 bits con grupo de 64 (38,2%). Una fraccion residual del 0,005% se mantiene en BF16. Esta estrategia busca minimizar la perdida de calidad frente a una cuantizacion uniforme de 3 bits, a costa de un grafo de descompresion mas complejo en tiempo de inferencia.

## Capacidades

- Generacion de texto autoregresiva, propia de un modelo de lenguaje tipo Llama de 3B parametros.
- Razonamiento y generacion de codigo a nivel basico, limitado por el tamano del modelo y la cuantizacion agresiva.
- Inferencia local en Apple Silicon mediante MLX, con consumo de memoria reducido gracias a los 3,001 bits/peso efectivos.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documenta modo thinking, vision, audio ni capacidades multimodales.
- Capacidades multilingues no disponibles en la informacion proporcionada.

## Casos de uso

- Prototipado local en Mac: el checkpoint de 1,15 GiB permite cargar el modelo en un Mac con memoria unificada de 8 GB o superior y probar pipelines de generacion de texto sin GPU dedicada, usando MLX como runtime.
- Investigacion sobre cuantizacion: sirve como referencia practica para estudiar el impacto de la precision mixta oQ frente a cuantizaciones uniformes de 2 o 3 bits en un modelo de 3B, comparando perplejidad y calidad de salida.
- Generacion de texto en aplicaciones de escritorio: integrable en herramientas nativas de macOS que necesiten completado o redaccion asistida sin conexion a la nube, gracias al bajo footprint de almacenamiento.
- Evaluacion de calidad post-cuantizacion: util para medir la degradacion introducida por la mezcla de 2 y 3 bits en tareas de razonamiento y codigo, comparando contra el modelo base en BF16.
- Experimentos de decodificacion y sampling: al ser un modelo pequeno y rapido de cargar, permite iterar sobre estrategias de muestreo, temperatura y penalizaciones en entornos de investigacion.
- Despliegue en entornos con restricciones de memoria: escenarios edge o embebidos donde el presupuesto de RAM es limitado y se acepta una perdida de calidad a cambio de un checkpoint de poco mas de 1 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,2-1,5 GB para los pesos cuantizados, mas overhead de activaciones y cache KV que depende de la longitud de contexto (no documentada).
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada; el formato MLX no esta pensado para CUDA.
- Cabe en GPU de consumo: si, en cualquier Mac con 8 GB o mas de memoria unificada; en el ecosistema NVIDIA requeriria conversion previa a otro formato, que no se proporciona.
- Opciones de despliegue: MLX (libreria `mlx`), `mlx-lm` para generacion; no se incluyen pesos GGUF ni plantillas para vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| orpheus-3b-0.1-ft-oQ2e | 3,301B | no disponible | oQ mixta, 3,001 bits/peso | no disponible | MLX |
| Llama 3.2 3B Instruct | 3,21B | 128k | hasta 4-bit / 8-bit (GGUF, MLX) | Llama 3.2 Community License | llama.cpp, MLX, vLLM |
| Qwen2.5 3B Instruct | 3,09B | 32k | hasta 4-bit / 8-bit (GGUF, MLX) | Apache 2.0 | llama.cpp, MLX, vLLM |
| Phi-3.5-mini Instruct | 3,82B | 128k | hasta 4-bit (GGUF, MLX) | MIT | llama.cpp, MLX, vLLM |

La comparativa se limita a parametros, contexto y licencia, ya que no hay datos de rendimiento del modelo evaluado. Frente a estas alternativas, la ventaja del checkpoint es el tamano en disco (1,15 GiB) y la precision mixta agresiva; la desventaja es la ausencia de documentacion sobre el modelo base, contexto y licencia, lo que dificulta su adopcion en produccion.

## Limitaciones y advertencias

- La model card no identifica el modelo base original ni su procedencia, lo que impide verificar la licencia y las condiciones de uso comercial.
- La cuantizacion a 2-3 bits introduce degradacion de calidad no cuantificada; no se publican metricas de perplejidad ni evaluaciones comparativas contra el modelo en BF16.
- Riesgo elevado de alucinacion y de errores en razonamiento y codigo, acentuado por el tamano de 3B y la precision reducida.
- Longitud de contexto desconocida; no se puede garantizar el comportamiento en conversaciones largas ni el uso de cache KV con ventanas extensas.
- Idiomas soportados no documentados; no se recomienda asumir buen rendimiento en castellano sin evaluacion previa.
- El formato MLX limita el despliegue a hardware Apple Silicon; no hay pesos GGUF ni compatibilidad con CUDA.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en comunidad ni validacion externa.
- La fecha de creacion indicada (2026-12-09) es futura respecto a la mayoria de referencias, lo que sugiere posibles inconsistencias en los metadatos del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/TiGa-RCE/orpheus-3b-0.1-ft-oQ2e
- Repositorio de oQ / oMLX: https://github.com/jundot/omlx
