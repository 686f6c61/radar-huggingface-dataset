# tudor-iustin22/Inkling-2-Mini-GGUF

## Resumen

Inkling-2-Mini es un modelo de lenguaje de propósito general desarrollado por Thinking Machines Lab y publicado el 20 de noviembre de 2026. Su columna vertebral lingüística es un transformer autorregresivo con bucles (*looped transformer*) y capas de alimentación hacia delante de tipo Mixture-of-Experts disperso. El checkpoint define 24 capas de decodificador; las 12 capas centrales comparten pesos y se ejecutan tres veces, lo que da 48 aplicaciones de capa por token generado. Cada capa enruta cada token a 8 de sus 128 expertos.

El modelo tiene 26.400 millones de parámetros totales, unos 3.400 millones activos y aproximadamente 5.400 millones efectivos gracias al bucle. Emplea atención híbrida local/global con ventana deslizante de 1.024 tokens y una longitud de contexto configurada de 1.048.576 tokens. El modelo original es multimodal (admite entrada de imagen mediante un vision transformer), pero esta publicación concreta es una cuantización GGUF de solo texto: contiene el decodificador lingüístico y no incluye proyector de visión.

Esta ficha corresponde a la cuantización comunitaria **Astral-Q GGUF** de Tudor Iustin, no a una publicación oficial de Thinking Machines. Ofrece siete recetas GGUF de precisión mixta orientadas a Apple silicon y llama.cpp, con licencia Apache 2.0 heredada del modelo base. Su relevancia radica en que permite ejecutar un MoE de 26,4B con solo ~3,4B de parámetros activos en equipos con memoria unificada moderada, manteniendo matrices de atención y salida en Q8_0 mientras se comprimen las proyecciones de expertos enrutados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop`, transformer multimodal con bucles y MoE disperso |
| Parametros totales | 26,4B (26.070.385.152 según metadatos del Hub) |
| Parametros activos | ~3,4B (~5,4B efectivos con el bucle) |
| Longitud de contexto | 1.048.576 tokens configurados; ventana deslizante de 1.024 |
| Tipos de cuantizacion | Q4_K_M, Q5_K_S, Q5_K_M, Q6_K_S, Q6_K, Q6_K_L, Q8_0 (precisión mixta Astral-Q) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Detalles adicionales de arquitectura: 24 capas de decodificador, 12 capas centrales compartidas y aplicadas 3 veces (48 aplicaciones por token), tamaño oculto de 2.304, 128 expertos enrutados por capa con top-8 por token, anchura de feed-forward de experto de 1.152, vocabulario del tokenizador de 201.024 tokens.

Tamaños de fichero GGUF (solo pesos):

| Fichero | Cuantizacion | Tamano en disco |
|---|---|---|
| `Inkling-2-Mini-Q4_K_M.gguf` | Q4_K_M | 17,38 GiB |
| `Inkling-2-Mini-Q5_K_S.gguf` | Q5_K_S | 17,85 GiB |
| `Inkling-2-Mini-Q5_K_M.gguf` | Q5_K_M | 19,76 GiB |
| `Inkling-2-Mini-Q6_K_S.gguf` | Q6_K_S | 22,39 GiB |
| `Inkling-2-Mini-Q6_K.gguf` | Q6_K | 23,00 GiB |
| `Inkling-2-Mini-Q6_K_L.gguf` | Q6_K_L | 23,62 GiB |
| `Inkling-2-Mini-Q8_0.gguf` | Q8_0 | 25,91 GiB |

## Arquitectura y entrenamiento

El backbone lingüístico es un transformer autorregresivo con bucles: 24 capas de decodificador en las que las 12 capas centrales comparten pesos y se ejecutan tres veces, produciendo 48 aplicaciones de capa por token. Las capas de feed-forward son Mixture-of-Experts disperso con 128 expertos enrutados por capa y top-8 por token, con anchura de feed-forward de 1.152. La atención es híbrida local/global con ventana deslizante de 1.024 tokens. El tamaño oculto es 2.304 y el vocabulario del tokenizador es de 201.024 tokens.

El diseño de bucle incrementa el cómputo por token sin aumentar proporcionalmente el número de matrices de pesos activas, lo que permite un modelo de 26,4B totales con un camino activo de ~3,4B (y ~5,4B efectivos por el bucle). La cuantización Astral-Q no es uniforme: la receta controla cómo se almacena cada familia de tensores. Las proyecciones gate/up de expertos enrutados se almacenan en Q4_K con Q5_K/Q6_K seleccionados en Q4_K_M, en Q5_K con Q6_K seleccionados en Q5_K_M, y en Q6_K o Q8_0 según la variante; las matrices de atención y salida se mantienen en Q8_0. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto conversacional en un modelo de propósito general.
- Razonamiento y conversación multi-turno con ventana de contexto configurada de hasta 1.048.576 tokens.
- Capacidad multimodal en el modelo base (entrada de imagen vía vision transformer), **no incluida** en estos ficheros GGUF de solo texto.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento (*thinking mode*): no disponible en la información proporcionada.
- Eficiencia computacional por token gracias al MoE disperso (top-8 de 128 expertos) y al bucle de capas.

## Casos de uso

- **Asistentes conversacionales locales en Apple silicon**: el modelo puede ejecutarse con llama.cpp y Metal en Macs con memoria unificada de 24-32 GB usando la variante Q4_K_M (17,38 GiB) o Q5_K_S (17,85 GiB), gestionando conversaciones multi-turno sin depender de la nube.
- **Procesamiento de documentos largos**: con una ventana configurada de 1.048.576 tokens, es adecuado para resumir, buscar y razonar sobre libros, expedientes o bases de código extensas en una sola sesión (ajustando `-c` según la memoria disponible para la caché KV).
- **Prototipado de agentes y pipelines de texto**: el bajo número de parámetros activos (~3,4B) reduce el coste por token en comparación con modelos densos de tamaño similar, lo que lo hace útil para experimentar con flujos multi-paso y generación de texto estructurado.
- **Generación de texto en entornos con privacidad estricta**: al ejecutarse íntegramente en local con llama.cpp, permite desplegar generación de texto en máquinas sin conexión o con requisitos de confidencialidad.
- **Investigación sobre arquitecturas con bucles y MoE**: el checkpoint es un caso de estudio práctico de *looped transformer* con capas compartidas y enrutamiento top-8/128, útil para reproducir y comparar eficiencia de cómputo frente a transformers densos.
- **Cuantización y evaluación de precisión mixta**: las siete recetas GGUF con métricas de divergencia KL, acuerdo top-1 y perplejidad frente a Q8_0 sirven para estudiar el impacto de la cuantización en modelos MoE grandes.
- **Integración en herramientas compatibles con GGUF**: al ser GGUF y estar marcado como `endpoints_compatible`, puede cargarse en servidores de inferencia que soporten llama.cpp o backends compatibles con GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card indica que se incluyen mediciones de calidad de la cuantización (divergencia KL, acuerdo top-1 y perplejidad frente a Q8_0), pero los valores concretos no están disponibles en la información proporcionada.

## Requisitos de hardware

- **VRAM / memoria unificada estimada para inferencia**: solo pesos, entre 17,38 GiB (Q4_K_M) y 25,91 GiB (Q8_0). Hay que añadir buffers de Metal/runtime, caché KV (que crece con el contexto), sobrecarga de macOS y otras aplicaciones.
- **GPU recomendadas**: el objetivo declarado es Apple silicon con aceleración Metal mediante llama.cpp. Para GPUs NVIDIA/AMD no hay datos específicos en la información proporcionada.
- **¿Cabe en GPU de consumo?**: en Apple silicon, las variantes Q4_K_M y Q5_K_S son viables en equipos con 24-32 GB de memoria unificada; las variantes Q6 y Q8_0 requieren presupuestos mayores (32-48 GB o más). En GPUs de consumo con 24 GB (por ejemplo, RTX 4090) la variante Q4_K_M podría caber solo para pesos, pero no hay confirmación en la información disponible.
- **Opciones de despliegue**: llama.cpp (runtime recomendado, build reciente con soporte Metal e Inkling-2), GGUF; el repositorio no incluye llama.cpp. Otros backends (vLLM, TGI, Ollama) no están confirmados en la información proporcionada.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada. A modo estructural, se puede comparar con el propio modelo base sin cuantizar:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini (base) | 26,4B totales / ~3,4B activos | 1.048.576 | Apache 2.0 | Hugging Face (thinkingmachines/Inkling-2-Mini) |
| Inkling-2-Mini Astral-Q GGUF | 26,4B totales / ~3,4B activos | 1.048.576 configurados | Apache 2.0 | Hugging Face (tudor-iustin22/Inkling-2-Mini-GGUF) |

No se identifican en la información disponible otros modelos de la misma categoría (MoE con bucles de ~26B) para una comparativa cuantitativa.

## Limitaciones y advertencias

- **Solo texto**: aunque el modelo base es multimodal, estos GGUF no incluyen proyector de visión ni tensores de imagen; no aceptan entrada de imagen.
- **Cuantización comunitaria no oficial**: es una publicación de Tudor Iustin, no de Thinking Machines Lab; el repositorio no incluye llama.cpp y requiere un build reciente con soporte Metal e Inkling-2.
- **Contexto práctico limitado por memoria**: los 1.048.576 tokens son el límite de configuración; la caché KV crece con el contexto y consume memoria adicional más allá del fichero de pesos. En la práctica se controla con `-c` en llama.cpp.
- **Riesgo de alucinación**: no hay datos publicados sobre tasas de alucinación en la información disponible.
- **Sesgos**: no disponible.
- **Idiomas soportados**: no disponible; no se puede garantizar un rendimiento multilingüe sin datos.
- **Licencia**: Apache 2.0, permisiva para uso comercial, pero conviene verificar las condiciones del modelo base y de la cuantización comunitaria.
- **Precisión mixta**: las variantes Q4_K_M y Q5_K_S sacrifican fidelidad frente a Q8_0; para tareas sensibles a la precisión conviene usar Q6 o Q8_0 si la memoria lo permite.
- **Descargas y likes**: 2.532 descargas y 0 likes en el momento de la consulta; el repo ocupa 161,0 GB porque contiene las siete variantes, pero solo es necesario descargar un fichero.

## Enlaces

- Hugging Face (cuantización GGUF): https://huggingface.co/tudor-iustin22/Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Perfil del autor de la cuantización: https://huggingface.co/tudor-iustin22
- llama.cpp: https://github.com/ggml-org/llama.cpp
- GGML: https://github.com/ggml-org/ggml
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
