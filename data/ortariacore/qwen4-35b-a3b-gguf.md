# OrtariaCore/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es un repositorio de cuantizaciones en formato GGUF del modelo Qwen4 35B-A3B, publicado por el usuario OrtariaCore el 29 de diciembre de 2026 y actualizado dos días después. No se trata de un modelo entrenado por OrtariaCore: el repositorio redistribuye ficheros cuantizados por ISTA-DASLab y Unsloth, junto con un modelo borrador (`dflash2.safetensors`) de RadixArk, empaquetados para el motor de inferencia propietario OrtariaCore, orientado a tarjetas gráficas de 8 GB o más con 16 GB de RAM.

El modelo subyacente es Qwen4 35B-A3B, una arquitectura Mixture-of-Experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura estándar de la familia Qwen. El repositorio incluye cuantizaciones IQ3_XXS en dos shards (43,4 GB en total) y una variante adicional de Ungarbled v2 con tensores Q8_0 reescritos a Q5_K, pensada para reducir contaminación lingüística por caracteres CJK en respuestas en francés.

Su relevancia práctica radica en que agrupa en un único repositorio todos los artefactos necesarios para ejecutar el modelo en despliegues con VRAM limitada, con datos de medición publicados por el propio autor sobre una RTX 3090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (según nomenclatura Qwen4 35B-A3B; detalles internos no disponibles) |
| Parametros totales | 56.376.690.560 (según metadatos del Hub); 35B nominales en el nombre del modelo |
| Parametros activos | Aproximadamente 3B (inferido de la denominación A3B; no confirmado en la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ3_XXS (dos shards); Ungarbled v2 con IQ3_XXS y tensores Q8_0 reescritos a Q5_K |
| Idiomas soportados | No disponible en los metadatos; la model card menciona francés y contaminación con caracteres chinos, japoneses y coreanos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards) y safetensors para el modelo borrador (`dflash2.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es Qwen4 35B-A3B, de la familia Qwen, con arquitectura Mixture-of-Experts de aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

El repositorio redistribuye cuantizaciones generadas por terceros: ISTA-DASLab aporta el primer shard IQ3_XXS denominado GSQ-RCO y Unsloth el segundo, renombrado para que ambos encajen en el formato de sharding `00001-of-00002` / `00002-of-00002`. Adicionalmente, incluye un modelo borrador Dflash2 de RadixArk para decodificación especulativa, lo que sugiere que el motor OrtariaCore aprovecha esta técnica para acelerar la generación.

La variante Ungarbled v2 procede de Cold-Serve Labs y aplica un cambio propio de OrtariaCore: los 81 tensores Q8_0 ampliados del modelo original se reescriben en Q5_K, manteniendo el resto de tensores byte a byte. Según las mediciones del autor en una RTX 3090 con thinking desactivado y presence_penalty a 0, esta variante reduce a 0 de 240 las respuestas en francés con caracteres CJK (frente a 7 de 240 en IQ3_XXS), con un rendimiento prácticamente idéntico (217 frente a 210 tokens/s de escritura, 195 frente a 194 en GSM8K y 153 frente a 149 en HumanEval).

## Capacidades

- Generación de texto conversacional, con la etiqueta `conversational` en los metadatos del Hub.
- Soporte de decodificación especulativa mediante el modelo borrador Dflash2 incluido en el repositorio.
- Modo thinking, según las mediciones del autor (que indican explícitamente «thinking off» como configuración de prueba).
- Razonamiento matemático: 194-195 aciertos de 200 en GSM8K según mediciones del autor.
- Generación de código: 149-153 aciertos de 164 tareas en HumanEval según mediciones del autor.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integración con infraestructuras de inferencia estándar.
- Capacidades multilingües: no confirmadas en los metadatos; la model card menciona comportamiento en francés y problemas de mezcla con caracteres CJK en ciertas variantes.
- Tool calling y uso en agentes: no disponible en la información proporcionada.

## Casos de uso

- Generación de código asistida en local: con 149-153 aciertos sobre 164 tareas en HumanEval, el modelo es adecuado para autocompletado y generación de funciones en entornos de desarrollo con GPU de gama alta consumer, como la RTX 3090 sobre la que el autor ha medido.
- Resolución de problemas matemáticos en entornos con recursos limitados: los resultados de GSM8K (aproximadamente 97% de aciertos en las mediciones del autor) permiten usarlo en pipelines de tutoría o verificación aritmética ejecutados en una única GPU de 24 GB.
- Despliegue conversacional en tarjetas de 8 GB o más: el autor indica explícitamente que los ficheros están pensados para el motor OrtariaCore en tarjetas de 8 GB con 16 GB de RAM del sistema, lo que lo hace apto para asistentes de escritorio y prototipos locales.
- Aceleración de inferencia mediante decodificación especulativa: el modelo borrador Dflash2 incluido permite integrar un pipeline de drafting y verificación en el motor de inferencia, reduciendo la latencia en generación de texto largo.
- Aplicaciones en francés con requisito de pureza lingüística: la variante Ungarbled v2 elimina la aparición de caracteres CJK en respuestas en francés (0 de 240 respuestas contaminadas), lo que la hace preferible frente a IQ3_XXS en productos dirigidos a usuarios francófonos.
- Evaluación comparativa de cuantizaciones: el repositorio facilita la comparación reproducible entre IQ3_XXS y Ungarbled v2 en una misma máquina, útil para equipos que investigan el impacto de la cuantización en calidad lingüística y rendimiento.
- Integración en entornos compatibles con endpoints: gracias a la etiqueta `endpoints_compatible`, puede exponerse a través de servidores de inferencia con API HTTP para aplicaciones de backend.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en una RTX 3090, con thinking desactivado y presence_penalty a 0, comparando la variante IQ3_XXS frente a Ungarbled v2 con tensores Q5_K:

| Metrica | IQ3_XXS | Ungarbled v2, Q5 |
|---|---:|---:|
| Respuestas en francés con caracteres chinos, japoneses o coreanos | 7 de 240 | 0 de 240 |
| Velocidad de escritura (tokens/s) | 210 | 217 |
| GSM8K (200 preguntas) | 194 | 195 |
| HumanEval (164 tareas) | 149 | 153 |

No se han publicado resultados de benchmarks adicionales en la información disponible. El autor señala que las diferencias en velocidad, matemáticas y código son demasiado pequeñas para declarar una variante superior en esos aspectos.

## Requisitos de hardware

- VRAM estimada: cuantización IQ3_XXS repartida en dos shards con un total de 43,4 GB en el repositorio; la model card indica que los ficheros están pensados para tarjetas de 8 GB o más y 16 GB de RAM del sistema.
- GPU recomendadas: RTX 3090 (utilizada por el autor para las mediciones), tarjetas con al menos 8 GB de VRAM según la indicación del autor. No se han medido resultados en Windows ni en Radeon.
- Despliegue: el autor indica que los ficheros están concebidos para el motor OrtariaCore. No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Decodificación especulativa: el repositorio aporta el modelo borrador Dflash2 en safetensors, orientado a este tipo de despliegue.
- Latencia y throughput: aproximadamente 210-217 tokens/s en generación de texto sobre una RTX 3090 en las condiciones de prueba del autor.

## Comparativa con modelos similares

No hay datos suficientes en la información proporcionada para construir una comparativa con modelos de la misma categoría, porque los únicos resultados disponibles proceden de las propias variantes de este repositorio.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4 35B-A3B IQ3_XXS (este repo) | 56,38B (metadatos Hub) | Aproximadamente 3B | No disponible | Apache 2.0 | GGUF, 2 shards |
| Qwen4 35B-A3B Ungarbled v2 Q5 (este repo) | Igual que base | Aproximadamente 3B | No disponible | Apache 2.0 (con NOTICE de Ungarbled) | GGUF, 2 shards |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | No disponible | No disponible | No disponible | Apache 2.0 | GGUF |
| Unsloth/Qwen4-35B-A3B-GGUF | No disponible | No disponible | No disponible | Apache 2.0 | GGUF |

## Limitaciones y advertencias

- El repositorio no es una nueva cuantización de OrtariaCore: son copias renombradas de cuantizaciones de ISTA-DASLab y Unsloth, más un modelo borrador de RadixArk. Cualquier incidencia de calidad debe atribuirse al modelo base o a los cuantizadores originales.
- El motor recomendado por el autor es OrtariaCore; no se confirma compatibilidad con distribuciones estándar de GGUF como llama.cpp u Ollama.
- Solo se han medido resultados en Linux con GPU NVIDIA; no se han realizado pruebas en Windows ni en tarjetas Radeon, según la model card.
- La cuantización IQ3_XXS produce mezcla de caracteres CJK en respuestas dirigidas a usuarios francófonos (7 de 240 según el autor); la variante Ungarbled v2 elimina este problema.
- Los parámetros totales del Hub (56,38B) no coinciden con la denominación nominal 35B del modelo; conviene verificar la métrica exacta antes de dimensionar hardware.
- Riesgo de alucinación: no disponible en la información proporcionada.
- Datos de sesgos conocidos: no disponibles en la información proporcionada.
- Longitud de contexto y cobertura de idiomas: no disponibles; puede limitar su uso en tareas con contextos extensos o en idiomas distintos del inglés, francés u otros no documentados.
- Licencia Apache 2.0: permite uso comercial y modificación, pero exige conservar avisos de atribución y el fichero `NOTICE-Ungarbled` cuando se redistribuya la variante Ungarbled v2.
- Los resultados de GSM8K y HumanEval son mediciones del autor con ajustes no estándar (thinking desactivado, presence_penalty 0) en 200 preguntas y 164 tareas respectivamente, lo que dificulta comparar directamente con cifras publicadas por otros proveedores.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OrtariaCore/Qwen4-35B-A3B-GGUF
- Modelo base (decripción del Hub): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Cuantización de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo borrador Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Variante Ungarbled v2 de Cold-Serve Labs: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GSQ-RCO-GGUF
