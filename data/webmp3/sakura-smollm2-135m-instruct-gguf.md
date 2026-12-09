# webmp3/Sakura-SmolLM2-135M-Instruct-GGUF

## Resumen

Sakura-SmolLM2-135M-Instruct-GGUF es una cuantización comunitaria en formato GGUF del modelo HuggingFaceTB/SmolLM2-135M-Instruct, publicada por el usuario webmp3. No se trata de un modelo nuevo ni de un fine-tuning: es una re-cuantización del checkpoint original en BF16 GGUF (0,3 GB) a un único fichero Q4_K_M de 105.454.656 bytes (aproximadamente 0,1 GB), lo que supone una reducción del 61 % respecto al origen. El modelo base es un transformer de arquitectura llama con 134.515.008 parámetros, desarrollado por Hugging Face dentro de la familia SmolLM2 y orientado a inferencia en dispositivos con recursos muy limitados.

La relevancia de esta publicación es práctica: ofrece un artefacto listo para ejecutar con llama.cpp, Ollama y LM Studio en hardware de gama muy baja, manteniendo la licencia Apache 2.0 del modelo original. El autor declara idiomas inglés y chino, y el repositorio incluye verificación de estructura GGUF válida y una prueba real de inferencia con llama.cpp build b11669-620d2225c.

Conviene subrayar que la model card no aporta métricas de calidad, perplejidad ni benchmarks de código, y que la cuantización se realizó sin calibración con matriz de importancia (imatrix). Por tanto, la ficha debe leerse como documentación de un artefacto de despliegue, no como la evaluación de un modelo con capacidades verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | llama (transformer decoder-only) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama-server usa `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (origen BF16 GGUF; el checkpoint upstream es safetensors) |

## Arquitectura y entrenamiento

El modelo subyacente es SmolLM2-135M-Instruct, un transformer decoder-only de arquitectura llama con 134,5 millones de parámetros. Esta publicación no entrena ni afina nada: parte del fichero `Sakura-SmolLM2-135M-Instruct-BF16.gguf` (SHA-256 `e8dbe545492a548832dbfd8fc178fa61724aaadd9916115da636871a84f1ee46`, procedencia verificada) y aplica una re-cuantización de GGUF existente con el preset Q4_K_M de llama.cpp.

No se ejecutó calibración con matriz de importancia. El fichero resultante no es homogéneo en tipos: contiene 61 tensores F32, 16 Q4_K, 166 Q5_0, 14 Q6_K y 15 Q8_0, porque llama.cpp mantiene ciertos tensores (por ejemplo, pesos de normalización) en mayor precisión. Los detalles de entrenamiento del modelo original (número de tokens, composición del dataset, RLHF/DPO) no se recogen en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés y chino, heredada del modelo Instruct original.
- Instrucciones de un solo turno y conversaciones cortas; el tamaño de 135M limita el razonamiento multi-paso.
- No hay evidencia en la model card de soporte de tool calling, function calling ni de modo de razonamiento extendido.
- No se declaran capacidades de visión, audio ni decodificación especulativa.
- Ejecución local completa en CPU mediante llama.cpp, con API compatible con OpenAI a través de `llama-server`.

## Casos de uso

- Prototipado rápido de pipelines de inferencia: sirve para validar integraciones con llama.cpp, Ollama o LM Studio antes de invertir en modelos mayores, dado su tamaño de 0,1 GB y su carga casi instantánea.
- Pruebas de integración continua: al pesar 105 MB, se puede incluir en imágenes de contenedor o artefactos de test para verificar que un servidor compatible con OpenAI arranca y responde correctamente.
- Aplicaciones embebidas y de borde: cabe en dispositivos con poca memoria (Raspberry Pi, routers, entornos sin GPU) y permite generar texto corto sin conexión.
- Generación de texto auxiliar de baja latencia: completado de plantillas, respuestas cortas predefinidas o etiquetado simple donde no se requiere precisión alta.
- Demostraciones educativas: útil para explicar cuantización GGUF, tipos de tensor y despliegue local con un fichero pequeño y verificable.
- Filtrado o clasificación ligera en inglés y chino: con prompts muy acotados y validación posterior, puede servir como primera pasada de bajo coste en lugar de llamar a un modelo grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reclama ningún benchmark de código, perplejidad ni puntuación de calidad, y solo documenta la validez estructural del GGUF y una prueba de inferencia real con llama.cpp.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para el fichero Q4_K_M (105 MB de pesos más overhead de contexto y runtime); funciona íntegramente en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU con más de 1 GB de memoria puede alojarlo, incluidas iGPU y GPUs de gama de entrada.
- Cabe en cualquier GPU de consumo, y también en sistemas sin GPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (`ollama run hf.co/webmp3/Sakura-SmolLM2-135M-Instruct-GGUF:Q4_K_M`) y LM Studio. Requiere una versión de llama.cpp que soporte la arquitectura `llama`; la verificada es b11669-620d2225c.
- Latencia y throughput: no disponibles. Por el tamaño, se espera generación en tiempo real en CPU moderna, pero no hay cifras medidas publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Sakura-SmolLM2-135M-Instruct-GGUF (Q4_K_M) | 134,5 M | no disponible (ejemplo con 8192) | GGUF | Apache 2.0 | Re-cuantización comunitaria sin imatrix |
| HuggingFaceTB/SmolLM2-135M-Instruct | 134,5 M | no disponible en esta ficha | safetensors | Apache 2.0 | Modelo original, precision completa |
| webmp3/Sakura-SmolLM2-135M-Instruct-BF16-GGUF | 134,5 M | no disponible | GGUF BF16 | Apache 2.0 | Fuente directa de esta cuantización (0,3 GB) |

No se dispone de datos de rendimiento comparado con otras alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Con 135M parámetros, la calidad de generación, el razonamiento y el seguimiento de instrucciones complejas son muy limitados; no es adecuado para tareas de producción que exijan precisión.
- Riesgo elevado de alucinación y de respuestas incoherentes en contextos largos o prompts ambiguos.
- La cuantización se hizo sin calibración imatrix, lo que puede degradar más la calidad que una cuantización calibrada del mismo tipo.
- Solo se declaran inglés y chino; el rendimiento en castellano no está verificado.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad.
- Es una publicación comunitaria, no oficial de Hugging Face; el autor no garantiza resultados en LM Studio ni en Ollama (no probados por él).
- La licencia Apache 2.0 permite uso comercial con atribución, pero se debe conservar la atribución al modelo original y a sus autores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-SmolLM2-135M-Instruct-GGUF
- Modelo original: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Repositorio fuente BF16 GGUF: https://huggingface.co/webmp3/Sakura-SmolLM2-135M-Instruct-BF16-GGUF
- Model card del commit de origen: https://huggingface.co/webmp3/Sakura-SmolLM2-135M-Instruct-BF16-GGUF/blob/671ad66db42a400967d6efc49ea74888ccf68936/README.md
