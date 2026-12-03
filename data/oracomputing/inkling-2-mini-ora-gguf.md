# oracomputing/Inkling-2-Mini-Ora-GGUF

## Resumen

Inkling-2-Mini-Ora-GGUF es una cuantización en formato GGUF del modelo multimodal Inkling-2-Mini, desarrollado originalmente por Thinking Machines y cuantizado por Ora Computing para su uso con llama.cpp. Se trata de un modelo de arquitectura MoE (mixture of experts) orientado a razonamiento, uso de herramientas y comprensión de imágenes, con 26.070.385.280 parámetros totales en su parte de lenguaje. Esta ficha cubre específicamente la versión cuantizada publicada por Ora Computing, que reduce el peso del modelo a 8,45 GB (2,59 bits por peso) o 7,76 GB (2,38 bits por peso) manteniendo entre el 96,3 % y el 97,9 % de la precisión del original.

La relevancia de esta publicación radica en la agresividad de la compresión: el modelo original ocupa 18,89 GB en una mezcla de NVFP4, MXFP8 y BF16, y estas cuantizaciones lo reducen aproximadamente a la mitad sin degradar de forma significativa las capacidades de razonamiento matemático y de tool calling. Según la model card, el modelo de 2,6 bpw iguala al original en BFCL single-turn y conserva el 97 % de la puntuación en BFCL multi-turn.

La licencia es Apache 2.0 tanto para el modelo base como para la cuantización, lo que permite uso comercial sin restricciones adicionales conocidas. El pipeline declarado es image-text-to-text, e incluye etiquetas de razonamiento, tool-use y MoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer multimodal (image-text-to-text) |
| Parametros totales | 26.070.385.280 (parte de lenguaje, según conteo de llama.cpp) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF a 2,59 bpw (8,45 GB) y 2,38 bpw (7,76 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura MoE con capacidades multimodales (image-text-to-text), según las etiquetas del repositorio. La parte de lenguaje cuenta con 26.070.385.280 parámetros según el recuento de llama.cpp. El modelo original se distribuye en safetensors con una mezcla de precisión NVFP4, MXFP8 y BF16, e incluye un codificador de visión y una cabeza de predicción multi-token que no forman parte de los pesos GGUF cuantizados. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación principal de esta publicación es el proceso de cuantización de Ora Computing, que logra 2,59 y 2,38 bits por peso manteniendo una retención de precisión del 97,9 % y 96,3 % respectivamente, medida como media sobre seis categorías de benchmark (IFEval, MATH-500, AIME25, MBPP+, BFCL single-turn y BFCL multi-turn). La model card reporta además una divergencia KL más baja frente al modelo original por respuesta en comparación con las cuantizaciones de Unsloth del mismo tamaño.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento matemático (MATH-500, AIME25) y resolución de problemas.
- Generación y evaluación de código (MBPP+).
- Tool calling y function calling, con soporte single-turn y multi-turn (BFCL).
- Capacidades multimodales de entrada imagen-texto (pipeline image-text-to-text).
- Seguimiento de instrucciones estrictas (IFEval prompt-level strict).
- Razonamiento multi-paso orientado a agentes, según las etiquetas del repositorio.
- Capacidades multilingües: no disponible.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de atención al cliente con tool calling: el modelo puede invocar funciones para consultar pedidos, gestionar devoluciones o escalar incidencias, con una retención del 97 % en BFCL multi-turn que lo hace fiable en flujos con varias llamadas encadenadas.
- Generación de código en pipelines de CI/CD: con 78,8 puntos en MBPP+ pass@1, puede integrarse en herramientas de revisión automática, generación de tests o sugerencias de parches dentro de un flujo de integración continua.
- Razonamiento matemático asistido: sus puntuaciones en MATH-500 (85,6) y AIME25 (93,3) lo hacen adecuado para tutores automáticos, verificación de cálculos o generación de problemas resueltos paso a paso.
- Agentes autónomos con múltiples herramientas: la combinación de tool calling multi-turn y razonamiento lo habilita para orquestar APIs, consultar bases de datos y encadenar acciones en tareas de automatización de oficina.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, puede extraer información de capturas, formularios o gráficos y responder preguntas sobre ellos en un mismo flujo conversacional.
- Despliegue en hardware de consumo: con 7,76-8,45 GB en GGUF, cabe en GPU de gama alta para consumidores y en equipos con 12-16 GB de VRAM, lo que permite prototipado local de asistentes con razonamiento y herramientas sin infraestructura de servidor.
- Evaluación de instrucciones y validación de formatos: su alto IFEval (85,2) lo hace útil para tareas que exigen respuestas con formato estricto, como generación de JSON o plantillas de informes.

## Benchmarks y rendimiento

Datos publicados en la model card del repositorio, comparando el modelo original con las cuantizaciones de Ora y las de Unsloth del mismo tamaño. Mayor es mejor.

| Benchmark | Inkling-2-Mini (original) | Unsloth UD-IQ2_XXS | Ora 2.6bpw | Unsloth UD-IQ1_S | Ora 2.4bpw |
|---|---|---|---|---|---|
| IFEval (prompt-level strict) | 86,9 | 83,5 | 85,2 | 81,3 | 85,0 |
| MATH-500 | 88,0 | 82,4 | 85,6 | 80,6 | 86,0 |
| AIME25 (avg@8, 64K cap) | 95,8 | 92,1 | 93,3 | 87,1 | 88,8 |
| MBPP+ (pass@1, 16K cap) | 80,7 | 81,0 | 78,8 | 79,9 | 78,6 |
| BFCL single-turn | 75,1 | 72,4 | 75,1 | 71,8 | 75,4 |
| BFCL multi-turn | 34,1 | 27,2 | 33,0 | 28,6 | 29,7 |
| Retención de precisión | 100 % | 95,2 % | 97,9 % | 93,2 % | 96,3 % |

Según la model card, las ganancias frente a Unsloth al mismo tamaño son claras en BFCL single-turn en ambos tamaños, en BFCL multi-turn a 2,6 bpw, y en MATH-500 e IFEval a 2,4 bpw (todas superiores a 1,5 errores estándar). Las diferencias en AIME25 en ambos tamaños y en MBPP+ (1-2 puntos por debajo de Unsloth) se consideran dentro del ruido.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8,45 GB para la cuantización de 2,6 bpw y 7,76 GB para la de 2,4 bpw, solo pesos; hay que añadir el espacio para el contexto KV cache.
- GPU recomendadas: A100, H100 o L40S para despliegue en servidor; RTX 4090, RTX 4080 o RTX 3090 para uso local con holgura.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más de VRAM para la variante de 2,4 bpw; 16 GB o más para trabajar con contexto amplio.
- Opciones de despliegue: llama.cpp (formato nativo), y herramientas compatibles con GGUF como Ollama o servidores basados en llama.cpp. El repositorio incluye la etiqueta endpoints_compatible.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Ora 2.6bpw | 26,07 B (lenguaje) | no disponible | GGUF | Apache 2.0 | 97,9 % de retención de precisión, 8,45 GB |
| Inkling-2-Mini-Ora 2.4bpw | 26,07 B (lenguaje) | no disponible | GGUF | Apache 2.0 | 96,3 % de retención de precisión, 7,76 GB |
| Unsloth UD-IQ2_XXS (Inkling-2-Mini) | 26,07 B (lenguaje) | no disponible | GGUF | Apache 2.0 | 95,2 % de retención, peor en BFCL multi-turn |
| Unsloth UD-IQ1_S (Inkling-2-Mini) | 26,07 B (lenguaje) | no disponible | GGUF | Apache 2.0 | 93,2 % de retención, peor en MATH-500 e IFEval |
| Inkling-2-Mini (original) | 26,07 B (lenguaje) | no disponible | safetensors (NVFP4/MXFP8/BF16) | Apache 2.0 | 18,89 GB, referencia de precisión |

No se dispone de datos de benchmarks de modelos de otros fabricantes comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2,4-2,6 bits por peso introduce degradación medible: la retención de precisión es del 96,3-97,9 %, no del 100 %, y la caída es mayor en tareas de código (MBPP+).
- El rendimiento en BFCL multi-turn del modelo de 2,4 bpw (29,7) queda notablemente por debajo del original (34,1), lo que puede afectar a agentes con cadenas largas de llamadas a herramientas.
- Los pesos GGUF no incluyen el codificador de visión ni la cabeza de predicción multi-token del modelo original; las capacidades multimodales pueden verse limitadas o no estar disponibles según el runtime de llama.cpp utilizado.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación específico ni cobertura de idiomas; debe evaluarse empíricamente antes de producción.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base en el repositorio de Thinking Machines por si hubiera términos adicionales.
- El contexto máximo no está documentado en la información disponible; los benchmarks usan límites de 64K en AIME25 y 16K en MBPP+, lo que sugiere soporte de contextos largos, pero no se confirma la ventana oficial.
- Al ser una cuantización de terceros, la responsabilidad de validación en producción recae en el integrador; se recomienda comparar contra el modelo original en el dominio concreto de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oracomputing/Inkling-2-Mini-Ora-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Web de Ora Computing: https://www.oracomputing.com/en
- Blog de Ora Computing: https://www.oracomputing.com/en/blog
- Contacto de Ora Computing: https://www.oracomputing.com/en/contact
