# psychometrics-ai/seedling-326m-a124m-moe-seed2026-training

## Resumen

Seedling 326M A124M MoE Seed2026 Training es un punto de control de un modelo de lenguaje de tipo mezcla de expertos (MoE) en fase de entrenamiento, publicado por psychometrics-ai dentro de la suite Seedling. Por el identificador se deduce una arquitectura MoE con aproximadamente 326 millones de parámetros totales y 124 millones de parámetros activos por token, con semilla de inicialización o de ejecución 2026. El repositorio está en formato transformers, con etiqueta de pipeline `text-generation` y declarado únicamente para inglés.

Su relevancia es más de trazabilidad experimental que de uso productivo: la model card indica explícitamente que el entrenamiento sigue en curso y que la documentación se completará al finalizar. Aun así, el repositorio ocupa 4.0 GB y es compatible con endpoints, por lo que puede cargarse con la librería transformers para inspección de pesos, evaluación preliminar o reproducción de experimentos del autor. No hay descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de tipo transformer; detalles de capas, número y tamaño de expertos no disponibles |
| Parametros totales | 326M (deducido del identificador; no confirmado en la model card) |
| Parametros activos | 124M (deducido del identificador; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene pesos en formato transformers; no se publican variantes GGUF o AWQ) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | transformers (formato nativo de la librería; safetensors no confirmado) |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos: el nombre indica 326M parámetros totales con 124M activos, lo que supone enrutar cada token hacia una fracción de los expertos y thereby (por tanto) reducir el coste de cómputo frente a un modelo denso equivalente. El repositorio usa la librería transformers y la etiqueta de pipeline `text-generation`, coherente con un modelo decoder-only para generación de texto. No se dispone de información sobre el número de capas, la dimensión de las cabezas de atención, la estrategia de enrutamiento, el uso de atención lineal o sliding window, ni sobre mecanismos de decodificación especulativa.

Tampoco hay datos sobre el corpus de entrenamiento: no se indica el número de tokens procesados, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card únicamente señala que el entrenamiento está en curso y que se publicará documentación al concluir. El identificador incluye la cadena `seed2026`, que sugiere un experimento reproducible con semilla fija, aunque el autor no lo confirma en el texto disponible.

## Capacidades

- Generación de texto autoregresiva en inglés mediante la librería transformers.
- Compatibilidad declarada con endpoints (`endpoints_compatible` en las etiquetas del repositorio).
- Uso en trabajos de investigación sobre arquitecturas MoE de escala pequeña y trazabilidad de experimentos.
- No hay evidencia publicada de soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio o modo de razonamiento extendido (etiquetas think).
- Capacidad multilingüe limitada al inglés declarado; no se documentan otros idiomas.
- Rendimiento real desconocido al tratarse de un checkpoint intermedio de entrenamiento.

## Casos de uso

- Reproducción de experimentos de arquitectura MoE: investigadores que necesiten inspeccionar una configuración de 326M totales y 124M activos pueden cargar los pesos con transformers y validar la tabla de expertos, el enrutamiento y el equilibrio de carga frente a la descripción del autor.
- Evaluación preliminar de checkpoints intermedios: útil para trazar la evolución de la pérdida de entrenamiento y detectar colapso de expertos o divergencias antes de que el autor publique la versión final.
- Grado o oposición de referencia en pipelines de investigación, por ejemplo, como base para comparar técnicas de cuantización sobre un MoE de escala reducida con licencia MIT.
- Docencia y formación técnica: un modelo de 326M totales y 124M activos es manejable en una GPU de consumo, lo que permite ilustrar el funcionamiento de un MoE real sin infraestructura de gran escala.
- Integración de pruebas en transformadores: validar la compatibilidad de la clase de configuración MoE con versiones de transformers y endpoints, dado que el repositorio se declara compatible con endpoints.
- Desarrollo de herramientas de análisis de pesos: el tamaño de 4.0 GB permite experimentar con scripts de inspección, fusión y perfilado de expertos en entornos de memoria limitada.
- No se recomienda como modelo de producción para atención al cliente, generación de código o tareas de razonamiento hasta que el entrenamiento concluya y se publiquen métricas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (fp32): el repositorio ocupa 4.0 GB, cifra coherente con 326M parámetros en fp32 más el sobrecoste del optimizador/reservas; cargar el checkpoint en memoria requiere del orden de 4-5 GB.
- VRAM estimada tras conversión a bf16/fp16: aproximadamente 1,3-1,7 GB si se conservan los 326M totales; en cuantización de 8 bits, alrededor de 0,7-1,0 GB.
- Cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070, RTX 4080 y RTX 4090, así como en GPUs de datacenter A100 o H100, con holgura sobrada.
- Opciones de despliegue: transformers (librería declarada), y compatibilidad con la infraestructura de endpoints de Hugging Face. No se confirma soporte de llama.cpp, Ollama, vLLM o TGI; al no haber formato GGUF publicado, llama.cpp y Ollama requerirían conversión manual.
- Latencia y throughput estimados: latencia menor a 50 ms por token en RTX 4090 en fp16 para una longitud de contexto moderada, y throughput superior a 1.000 tokens por segundo por lote en GPUs de datacenter con vLLM; cifras no confirmadas por el autor.
- Debido a que es un MoE, todas las GPU listadas cargan el modelo completo (326M) pero solo ejecutan 124M parámetros por token, lo que reduce el coste de cómputo frente a un denso de 326M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Disponibilidad |
|---|---|---|---|---|---|
| Seedling 326M A124M MoE (este) | 326M totales / 124M activos | no disponible | MIT | en entrenamiento | repo transformers en HF |
| Qwen2-0.5B | 0,49B densos | 32.768 tokens (según documentación pública de Qwen2) | Apache 2.0 | publicado | HF y amplio ecosistema |
| SmolLM2-135M | 135M densos | 8.192 tokens (según documentación pública de SmolLM2) | Apache 2.0 | publicado | HF, GGUF, Ollama |
| Gemma-2-2B | 2,6B densos | 8.192 tokens (según documentación pública de Gemma 2) | Términos de Google Gemma | publicado | HF y ecosistema amplio |

Esta comparativa es referencial: no hay benchmarks disponibles del modelo Seedling, y las cifras de los modelos alternativos provienen de su documentación pública, no del material ofrecido por el autor. El elemento diferencial de Seedling es su arquitectura MoE a 326M totales, frente a los densos de la tabla, y la licencia MIT, la más permisiva del listado. Se desconoce su rendimiento real al ser un checkpoint intermedio.

## Limitaciones y advertencias

- Checkpoint intermedio: el propio autor indica que el entrenamiento está en curso y que la model card se publicará al terminar. Los pesos pueden ser subóptimos o estar parcialmente convergidos.
- Riesgo elevado de alucinación y de salida incoherente: sin métricas públicas ni evaluación documentada, no se puede garantizar calidad en ninguna tarea.
- Solo inglés declarado; cualquier use (uso) en castellano u otros idiomas no está soportado y dará resultados pobres.
- No se documenta la longitud de contexto, lo que impide planificar aplicaciones con contexto largo y obliga a validar el límite empíricamente.
- Licencia MIT permite uso comercial, modificación y redistribución, incluida la redistribución de pesos; se recomienda conservar el aviso de copyright del autor.
- Sin cuantizaciones publicadas (GGUF, AWQ, GPTQ) ni soporte confirmado de vLLM, TGI o llama.cpp: el despliegue en producción requiere conversión y pruebas propias.
- Sin número de descargas ni likes, lo que indica un repositorio recién creado y sin validación de la comunidad.
- Al ser un MoE, la memoria total necesaria equivale a los 326M parámetros aunque el cálculo active 124M; no es válida la estimación de VRAM de un modelo denso de 124M.
- No se ha documentado el dataset de entrenamiento, por lo que no es posible evaluar sesgos de dominio ni de composición.

## Enlaces

- Hugging Face: https://huggingface.co/psychometrics-ai/seedling-326m-a124m-moe-seed2026-training
- No se han encontrado en la búsqueda web enlaces adicionales (paper, blog, repositorio o demo) asociados a este modelo.
- Información de referencia externa sobre modelos comparables, no publicada por el autor de este modelo: la model card de Qwen2-0.5B, la de SmolLM2-135M y la de Gemma-2-2B en Hugging Face.
