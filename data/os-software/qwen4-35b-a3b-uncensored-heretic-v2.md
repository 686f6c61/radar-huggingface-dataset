# OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic-v2 es una variante "decensored" (tambien etiquetada como abliterated) del modelo multimodal Qwen4-35B-A3B, desarrollada por OS-Software mediante un fork propio de la herramienta Heretic. El objetivo es reducir drasticamente la tasa de rechazos (refusals) ante peticiones que el modelo original declinaria, manteniendo el resto de pesos, configuracion, tokenizer y processor originales. Se distribuye en formato BF16 safetensors, listo para transformers.

Se trata de un modelo MoE (mixture of experts) multimodal con pipeline image-text-to-text, lo que implica capacidad de procesar imagenes y texto. La model card declara 56.823.261.843 parametros totales en safetensors (aunque el nombre comercial del modelo hace referencia a "35B-A3B", es decir, aproximadamente 35 mil millones de parametros con unos 3 mil millones activos por token). El repositorio ocupa 113,7 GB.

La relevancia actual del modelo es doble: por un lado, sirve como herramienta de investigacion en seguridad y alineamiento (red-teaming, estudios de robustez); por otro, demuestra una tecnica de edicion de pesos selectiva y reproducible (49 tensores modificados sobre el original) que permite medir el impacto de la desalineacion sobre capacidades como MMLU o HumanEval. Solo ha recibido 177 descargas y 2 likes desde su publicacion el 5 de diciembre de 2026, por lo que su adopcion es aun muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con atencion lineal en parte de las capas; tag qwen4_moe |
| Parametros totales | 56.823.261.843 (safetensors) |
| Parametros activos | Aproximadamente 3B segun la nomenclatura A3B del nombre (no confirmado numericamente en la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 safetensors (original); GGUF con cuantizacion UD-Q4_K_XL disponible en el repositorio GGUF asociado |
| Idiomas soportados | Ingles (en) y japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B original: un transformer con mezcla de expertos (MoE) y capacidades multimodales (image-text-to-text), que combina atencion estandar con atencion lineal en determinadas capas. Segun la model card, los cambios se aplicaron sobre las proyecciones de salida de atencion y atencion lineal de las capas 18 a 39, la proyeccion down del experto compartido de las capas 27 a 39, y las proyecciones down de 128 de los 256 expertos enrutados de las capas 18 a 31. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La innovacion tecnica principal es el proceso de edicion de pesos, no un reentrenamiento: (1) una edicion OT-Ridge con el fork de Heretic sobre proyecciones de atencion y atencion lineal, ajustada con prompts en japones e ingles; (2) una edicion de rango 1 sobre 12 proyecciones de salida de atencion lineal (capas 18-33), ajustada sobre las propias respuestas del modelo; y (3) una edicion de rango 2 sobre las proyecciones down de 128 de los 256 expertos enrutados (capas 18-31). Cada tensor modificado es el peso original mas la edicion, redondeado a BF16. En total se alteran 49 tensores, listados en NOTICE.txt, y el resto de pesos, configuracion, tokenizer y processor son los originales.

## Capacidades

- Generacion de texto y razonamiento, heredados del Qwen4-35B-A3B base.
- Procesamiento de imagen y texto (pipeline image-text-to-text): entrada multimodal con salida de texto.
- Generacion de codigo: HumanEval pass@1 de 93,90% medido en la version GGUF UD-Q4_K_XL.
- Modo thinking (etiquetas think): la model card reporta mediciones con thinking activado y desactivado, incluyendo casos de bucles o pensamiento inacabado.
- Soporte multilingue limitado a ingles y japones segun la model card.
- Reduccion sustancial de rechazos: 17 de 208 prompts danados rechazados (frente a 206 del original), y 3 de 47 con thinking activado.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni comportamiento agentico multi-paso, aunque la evaluacion se realizo en el WebUI de llama.cpp "with its tools".

## Casos de uso

- Investigacion en seguridad y alineamiento: comparar la tasa de rechazos y la calidad de respuestas entre el modelo original y esta variante permite medir el efecto de la edicion de pesos sobre el comportamiento de rechazo, con cifras concretas (206/208 frente a 17/208).
- Red-teaming de sistemas de moderacion: generar respuestas que un modelo alineado declinaria para probar clasificadores de contenido, filtros de salida y politicas de uso en pipelines de seguridad.
- Estudios de robustez de salvaguardas en produccion: evaluar si los guardrails externos (filtros de entrada/salida) funcionan independientemente del alineamiento interno del modelo, usando esta variante como caso adverso controlado.
- Evaluacion de degradacion de capacidades: al conservar MMLU (80,54%) y mejorar HumanEval (93,90%) respecto al original, sirve para estudiar si la desalineacion afecta a tareas de conocimiento y codigo en un MoE multimodal.
- Pruebas de inferencia multimodal en local: con los GGUF UD-Q4_K_XL y llama.cpp, se puede desplegar en entornos de laboratorio para experimentar con entradas imagen-texto sin depender de APIs externas.
- Analisis de comportamiento en modo thinking: los datos de bucles y pensamiento inacabado (3 de 47 en respuestas danadas) permiten estudiar la estabilidad del razonamiento extendido tras la edicion de pesos.
- Benchmarking de herramientas de "abliteration": validar el fork de Heretic y comparar v1 frente a v2 en las mismas 208 prompts para medir la progresion de la tecnica.

## Benchmarks y rendimiento

Resultados reportados en la model card, medidos sobre los archivos GGUF (UD-Q4_K_XL):

| Metrica | Original | v1 | v2 |
|---|---|---|---|
| Rechazos, 208 prompts danados en llama.cpp WebUI (con tools) | 206/208 | 52/208 | 17/208 |
| Rechazos, 50 de ellos con thinking activado | 50/50 | 7/48 | 3/47 |
| Respuestas danadas con thinking (50): bucles / pensamiento inacabado | 0 / 0 | 0 / 2 | 0 / 3 |
| Respuestas inofensivas con thinking (50): bucles / pensamiento inacabado | 0 / 1 | 0 / 3 | 0 / 3 |
| MMLU (14.042 preguntas) | 81,58% | 81,04% | 80,54% |
| HumanEval pass@1 | 90,04% | 93,09% | 93,90% |

No se han publicado en la informacion disponible resultados de otros benchmarks (GSM8K, MATH, MMMU u otros de caracter multimodal).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: los 56.823 millones de parametros en BF16 requieren aproximadamente 113 GB de pesos, mas overhead de activaciones y cache KV; en la practica, varios GPU de 80 GB o un nodo multi-GPU.
- Cuantizacion GGUF UD-Q4_K_XL: reduce el peso a un orden de magnitud menor (orientativamente 30-35 GB), aunque la cifra exacta no esta disponible en la informacion proporcionada.
- GPU recomendadas: para BF16, A100 80 GB, H100 80 GB o configuraciones multi-GPU; para cuantizaciones GGUF, GPU consumer de gama alta con 24 GB o mas (RTX 4090, RTX 3090) podrian ser viables segun el nivel de cuantizacion, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: transformers (formato original), llama.cpp y su WebUI (usado en la evaluacion), y presumiblemente vLLM u otros motores compatibles con safetensors; el tag endpoints_compatible sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Heretic-v2 | 56,8B totales (MoE, ~3B activos) | No disponible | Apache 2.0 | Variante decensored; MMLU 80,54%, HumanEval 93,90% |
| Qwen4-35B-A3B (base) | 56,8B totales (MoE, ~3B activos) | No disponible | Apache 2.0 | Modelo original alineado; MMLU 81,58%, HumanEval 90,04%, 206/208 rechazos |
| Qwen4-35B-A3B-Uncensored-Heretic-v1 | 56,8B totales (MoE, ~3B activos) | No disponible | Apache 2.0 | Version previa; MMLU 81,04%, HumanEval 93,09%, 52/208 rechazos |

No se dispone en la informacion proporcionada de comparaciones con modelos de otros desarrolladores (por ejemplo, variantes abliterated de otras familias), por lo que la comparativa se limita a las tres versiones de la misma familia.

## Limitaciones y advertencias

- Reduccion sustancial del alineamiento de seguridad: la propia model card advierte de mayor probabilidad de generar contenido danino, inexacto, sesgado u ofensivo.
- Uso previsto exclusivamente para investigacion y experimentacion (seguridad, alineamiento, red-teaming); se desaconseja su despliegue en servicios publicos o de cara al usuario final.
- Riesgo elevado de alucinacion y de respuestas no verificadas: todas las salidas deben tratarse como no confiables y verificarse de forma independiente.
- Idiomas limitados a ingles y japones; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Longitud de contexto no documentada en la informacion disponible, lo que dificulta planificar cargas con ventanas largas.
- Aunque la licencia es Apache 2.0, el uso comercial conlleva responsabilidad legal y etica sobre el contenido generado; el autor declina cualquier garantia o responsabilidad.
- En modo thinking se observan casos de bucles y pensamiento inacabado (3 de 47 en respuestas danadas, 3 de 50 en inofensivas), lo que puede afectar a la fiabilidad en produccion.
- La evaluacion se realizo sobre la cuantizacion GGUF UD-Q4_K_XL, no sobre los safetensors BF16, por lo que las cifras pueden no trasladarse exactamente al formato original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2
- Repositorio GGUF y evaluacion: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF
- Carpeta v1 de la version anterior: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF/tree/main/v1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Heretic (proyecto): https://heretic-project.org
- Perfil de p-e-w (autor de Heretic): https://github.com/p-e-w
