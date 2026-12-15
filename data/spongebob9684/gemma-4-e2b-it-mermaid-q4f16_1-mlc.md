# SpongeBOB9684/gemma-4-E2B-it-mermaid-q4f16_1-MLC

## Resumen

`gemma-4-E2B-it-mermaid-q4f16_1-MLC` es un fine-tune con LoRA de `google/gemma-4-E2B` especializado en la generacion de diagramas Mermaid 12.4.1 a partir de peticiones en lenguaje natural. Lo publica el usuario SpongeBOB9684 y esta convertido al formato MLC-LLM para ejecutarse en el navegador mediante `@mlc-ai/web-llm` sobre WebGPU, sin necesidad de servidor de inferencia.

El modelo cubre las cuatro tareas de edicion de diagramas (crear, modificar, corregir y explicar) en 32 familias de Mermaid y en dos idiomas, ingles y frances. Su interes practico radica en que combina un modelo base pequeno con una cuantizacion q4f16_1 (unos 2.7 GB de pesos) y una libreria WebGPU precompilada, lo que permite desplegar generacion de diagramas directamente en el cliente.

La informacion disponible no detalla la arquitectura interna del modelo base ni el numero de parametros; los datos tecnicos proceden de la model card del autor y de los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `google/gemma-4-E2B`; detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (segun `mlc-chat-config.json`) |
| Tipos de cuantizacion | q4f16_1 (pesos de 4 bits con activaciones en fp16) |
| Idiomas soportados | en, fr |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | MLC-LLM: 86 shards `params_shard_*.bin`, `tensor-cache.json`, `tensor-cache-b16.json`, `mlc-chat-config.json`, `mlc-model-manifest.json`, `tokenizer.json`, `tokenizer_config.json` y libreria WebGPU `gemma4-q4f16_1-cs512-webgpu.wasm` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre `google/gemma-4-E2B` con rango `r=32`, `alpha=64`, dropout 0.05 y aplicado unicamente a las proyecciones de atencion. El entrenamiento uso el optimizador con learning rate 3.09e-4, weight decay 0.01, schedule coseno y warmup del 3 %, durante 3 300 pasos con batch efectivo 8 (micro 1 x acumulacion 8) y longitud de secuencia 1024.

El conjunto de datos consta de 40 547 filas (26 280 de entrenamiento) construidas para Mermaid 12.4.1, repartidas en 4 tareas y 32 familias de diagramas, con un 28 % en frances. Cada objetivo de entrenamiento fue validado con el parser real de Mermaid 12.4.1 antes de usarse, lo que reduce la presencia de sintaxis invalida en las etiquetas. El modelo resultante se convirtio a MLC-LLM con cuantizacion q4f16_1 y se empaqueto con la libreria WebGPU oficial `gemma4-q4f16_1-cs512-webgpu.wasm`, cuyos identificadores `parameter_schema_id` y `interface_id` coinciden con el manifiesto del paquete.

## Capacidades

- Generacion de codigo Mermaid 12.4.1 a partir de peticiones en lenguaje natural.
- Cuatro tareas de edicion: crear, modificar, corregir y explicar diagramas.
- Cobertura de 32 familias de diagramas Mermaid.
- Soporte bilingue: ingles y frances.
- Ejecucion en navegador mediante `@mlc-ai/web-llm` sobre WebGPU, con requisitos de `shader-f16` y `maxStorageBuffersPerShaderStage >= 10`.
- Plantilla de conversacion `gemma4_instruction` para el formato de instrucciones.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Generacion de diagramas en herramientas web de documentacion: el modelo se integra con `web-llm` y produce codigo Mermaid en el cliente, sin enviar el prompt a un servidor, lo que encaja en aplicaciones de edicion de documentacion tecnica.
- Asistentes de diagramacion en el navegador: con 4096 tokens de contexto y hasta 2048 tokens de salida, puede mantener conversaciones de edicion iterativa sobre un diagrama existente (cambiar etiquetas, anadir nodos, corregir errores de sintaxis).
- Correccion automatica de diagramas: dado un diagrama Mermaid que no compila, la tarea de "fix" del fine-tune permite devolver una version valida bajo Mermaid 12.4.1, util en editores que validan en tiempo real.
- Explicacion de diagramas: la tarea "explain" permite generar descripciones en ingles o frances de diagramas existentes para documentacion o revisiones de codigo.
- Educacion y formacion en Mermaid: el modelo puede servir de tutor en entornos sin conexion o con requisitos de privacidad, explicando la sintaxis de las 32 familias soportadas.
- Prototipado de arquitecturas y flujos: en aplicaciones de diseno de software se pueden pedir diagramas de clases, secuencia o flujo y refinarlos en conversacion, con la ventaja de que el modelo corre localmente en el navegador.
- Generacion de diagramas en entornos con restricciones de privacidad: al ejecutarse en WebGPU del cliente, los prompts no salen del dispositivo, lo que resulta adecuado para documentacion interna sensible.

## Benchmarks y rendimiento

Evaluacion con decodificacion greedy sobre 200 prompts `create` reservados (misma muestra para todos los checkpoints):

| Metrica | Valor |
|---|---|
| Diagramas validos bajo Mermaid 12.4.1 | 94.5 % (189/200) |
| Familia de diagrama correcta | 93.0 % (186/200) |
| Validez en ingles | 97.0 % |
| Validez en frances | 89.6 % |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos q4f16_1 ocupan aproximadamente 2.7 GB; el repositorio completo mide 2.8 GB. La memoria necesaria en GPU depende del backend y del contexto usado, pero el modelo esta pensado para ejecutarse en el navegador con WebGPU.
- GPU recomendadas: no se especifican modelos concretos; se requiere una GPU con soporte WebGPU, `shader-f16` y `maxStorageBuffersPerShaderStage >= 10`.
- Cabe en GPU de consumo: si, siempre que el navegador y la GPU soporten WebGPU con las extensiones indicadas.
- Opciones de despliegue: `@mlc-ai/web-llm` sobre WebGPU es el unico backend documentado en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `SpongeBOB9684/gemma-4-E2B-it-mermaid-q4f16_1-MLC` | no disponible (base `gemma-4-E2B`) | 4096 | Mermaid 12.4.1, en/fr | gemma | Hugging Face, formato MLC-LLM |
| `google/gemma-4-E2B` | no disponible | no disponible | Modelo base generalista | gemma | Hugging Face |
| Otros fine-tunes de Mermaid | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos frente a otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta optimizado para la gramatica de Mermaid 12.4.1; otras versiones pueden producir resultados distintos.
- El frances es mas debil que el ingles (89.6 % frente a 97.0 % de validez).
- Los diagramas largos pueden superar el presupuesto de tokens; la aplicacion permite hasta 2048 tokens de salida.
- Fallos residuales documentados: contaminacion de sintaxis entre familias, palabras clave inventadas, semantica de merges en gitGraph y truncado a 1024 tokens en diagramas muy grandes.
- El comportamiento de seguridad del modelo base se mantiene; el fine-tune solo apunta a la sintaxis de diagramas.
- Licencia Gemma Terms of Use: revisar las restricciones de uso comercial y las condiciones de redistribucion antes de desplegar en produccion.
- Requiere WebGPU con `shader-f16` y `maxStorageBuffersPerShaderStage >= 10`; no funcionara en navegadores o GPUs sin estas capacidades.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SpongeBOB9684/gemma-4-E2B-it-mermaid-q4f16_1-MLC
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Libreria web-llm: https://github.com/mlc-ai/web-llm
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
