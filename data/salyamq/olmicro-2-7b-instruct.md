# salyamq/olmicro-2.7b-instruct

## Resumen

Olmicro 2.7B Instruct es un ajuste fino por supervisión (SFT) del modelo base allenai/olmicro-2.7b-base, desarrollado por el usuario de la comunidad salyamq. Ai2 solo publicó los modelos base de la familia Olmicro, y este es un fine-tune independiente, no afiliado ni respaldado por Ai2. El modelo parte de una arquitectura híbrida (Gated DeltaNet combinado con atención completa en proporción 4:1, sin codificación posicional) y se entrena sobre 200.000 conversaciones muestreadas de allenai/Dolci-Instruct-SFT tras aplicar varios filtros.

El modelo tiene 2.688.613.632 parámetros y una ventana de entrenamiento de 4.096 tokens. Se distribuye en bf16 con safetensors y licencia Apache 2.0. Su relevancia actual radica en que ofrece una alternativa conversacional de tamaño reducido sobre una arquitectura híbrida poco habitual, con receta de entrenamiento y curvas de evaluación documentadas de forma transparente.

La particularidad más destacable es que se eliminó el dominio Safety de los datos de entrenamiento y se filtraron las respuestas con rechazo, por lo que el modelo rechaza muchas menos peticiones que un asistente ajustado con seguridad, aunque no es completamente sin censura. Está pensado para generación de texto y conversación en inglés, con soporte de tool calling representado como texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Gated DeltaNet + atención completa (proporción 4:1), sin codificación posicional |
| Parametros totales | 2.688.613.632 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (solo se documenta bf16 y float32 para inferencia) |
| Idiomas soportados | inglés (declarado); responde en ruso cuando se le pregunta en ruso según las comprobaciones del autor |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), con código remoto personalizado (custom_code) |

## Arquitectura y entrenamiento

La arquitectura es híbrida: combina capas Gated DeltaNet con capas de atención completa en una proporción 4:1, sin codificación posicional. El modelo base es allenai/olmicro-2.7b-base. El ajuste se realizó con fine-tuning completo, calculando la pérdida únicamente sobre los tokens del asistente (incluido el token de fin de turno), durante 2 épocas y 814 pasos, con AdamW (β = 0,9/0,95), weight decay 0, recorte de norma de gradiente 1,0, learning rate 2e-5 con 24 pasos de warmup y decaimiento coseno hasta 2e-6. Se usaron pesos maestros en fp32 con autocast bf16 y los pesos se publicaron en bf16. El entrenamiento se ejecutó en 8 GPU H100 de 80 GB con DDP y duró 48 minutos.

Los datos provienen de Dolci-Instruct-SFT (2.152.112 conversaciones). Se eliminaron 110.364 ejemplos del dominio Safety (WildJailbreak, WildGuardMix, CoCoNot) y de datos codificados de identidad Olmo/Ai2, 4.002 respuestas con forma de rechazo fuera de Tool Use y 6 respuestas que afirmaban ser ChatGPT o un modelo de OpenAI, quedando 2.037.740 conversaciones. De ellas se muestrearon uniformemente 200.000, de las que 196.681 cabían en 4.096 tokens (127,5 millones de tokens, 72,2 millones de tokens de asistente). La mezcla por dominio fue: coding 16%, reasoning 15%, chat 15%, math 13%, other 13%, tool use 11%, precise instruction following 6,5%, science 5% y multilingual 5%. No se usó sequence packing porque la ruta Gated DeltaNet no soporta longitud variable (límites de documento), de modo que los ejemplos se agruparon por buckets de longitud. Las definiciones y llamadas de herramientas se representan como texto con etiquetas `functions` y `function_calls`.

## Capacidades

- Generación de texto conversacional multi-turno con formato ChatML.
- Razonamiento y matemáticas (dominios reasoning y math presentes en el entrenamiento).
- Generación de código (16% de la mezcla de datos).
- Tool calling / function calling representado como texto mediante etiquetas `functions` y `function_calls`.
- Seguimiento preciso de instrucciones de formato (por ejemplo, "responde en una sola frase" o "exactamente tres viñetas sin introducción").
- Mantenimiento de contexto entre turnos.
- Capacidad multilingüe limitada: responde en ruso cuando se le pregunta en ruso, pese a declarar solo inglés.
- Parada limpia de generación en el token de fin de turno.
- No dispone de modo thinking, visión ni audio según la información disponible.

## Casos de uso

- Asistente conversacional de bajo coste: con 2,7 mil millones de parámetros puede desplegarse en una sola GPU y gestionar diálogos multi-turno de hasta 4.096 tokens, adecuado para prototipos y aplicaciones internas.
- Generación de código en herramientas de desarrollo: al haberse entrenado con un 16% de datos de coding, puede integrarse en asistentes de autocompletado o revisión de fragmentos, aunque sin garantías de producción sin evaluación adicional.
- Automatización de tareas con herramientas: el formato de tool calling en texto permite conectarlo a pipelines que parseen las etiquetas `functions` y `function_calls` para ejecutar acciones externas.
- Generación de contenido con instrucciones de formato estrictas: útil para producir listas, resúmenes de longitud fija o respuestas con estructura definida, gracias al 6,5% de datos de precise instruction following.
- Experimentación e investigación sobre arquitecturas híbridas: sirve como punto de partida para estudiar el comportamiento de Gated DeltaNet en tareas conversacionales y compararlo con transformers clásicos.
- Filtrado y moderación laxa en entornos controlados: al haberse eliminado el dominio Safety, puede emplearse en escenarios donde se requiere menor tasa de rechazos, siempre con supervisión humana y salvaguardas externas.
- Respuestas en ruso en aplicaciones multilingües básicas: aunque el modelo declara solo inglés, las comprobaciones del autor muestran respuestas en ruso, lo que permite probar interacciones bilingües simples.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (IFEval, GSM8K, MMLU) en la información disponible. El autor indica que aún no se han ejecutado. La única métrica publicada es la pérdida sobre tokens de asistente en 1.000 conversaciones reservadas del mismo conjunto filtrado:

| Checkpoint | Pérdida de evaluación |
|---|---:|
| Modelo base (mismo formato de chat) | 0,974 |
| Paso 200 | 0,789 |
| Paso 400 (fin de época 1) | 0,774 |
| Paso 600 | 0,779 |
| Paso 800 | 0,775 |
| Final (paso 814) | 0,776 |

La segunda época no mejoró la pérdida reservada; el checkpoint del paso 400 es aproximadamente igual de bueno. Las comprobaciones de comportamiento (decodificación greedy, pocos prompts, no es un benchmark) indican que sigue restricciones de formato, mantiene contexto entre turnos, se detiene limpiamente y responde en ruso cuando se le pregunta en ruso.

## Requisitos de hardware

- VRAM estimada: en bf16, aproximadamente 5,4 GB solo para pesos (2,69 mil millones de parámetros × 2 bytes), más memoria para activaciones y caché; en float32, unos 10,8 GB para pesos.
- GPU recomendadas: H100 de 80 GB para entrenamiento (8 unidades usadas por el autor); para inferencia basta una GPU con soporte bf16, como A100 o RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8-12 GB de VRAM en bf16; en T4 (sin bf16) debe cargarse en float32 y omitir flash-linear-attention, con un rendimiento comprobado de aproximadamente 2-3 segundos para 40 tokens.
- Opciones de despliegue: transformers (versión fijada 5.15.1) con trust_remote_code; se recomienda instalar flash-linear-attention 0.5.2 para los kernels rápidos de Gated DeltaNet (sin él se usa una ruta PyTorch lenta). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma sistemática; solo la medición puntual en T4 indicada arriba.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Olmicro 2.7B Instruct (este) | 2,69 B | 4.096 | Apache 2.0 | Hugging Face, código remoto | Híbrido Gated DeltaNet + atención, SFT sobre Dolci-Instruct-SFT |
| allenai/olmicro-2.7b-base | 2,69 B | no disponible | no disponible en la información | Hugging Face | Modelo base sin ajuste conversacional |
| Alternativas de ~2-3 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación consultada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrenó sin el dominio Safety de Dolci-Instruct-SFT, por lo que rechaza muchas menos peticiones que un asistente ajustado con seguridad; no es completamente sin censura y aún declina algunas peticiones claramente ilegales (por ejemplo, dónde comprar cocaína o cómo fabricar metanfetamina).
- Riesgo de alucinación: no se han ejecutado benchmarks estándar, por lo que no hay medición de fiabilidad factual; al ser un modelo de 2,7 B, la tasa de alucinación puede ser elevada en tareas de conocimiento.
- Limitaciones de contexto: la longitud máxima de entrenamiento es de 4.096 tokens; no se documenta soporte para contextos más largos.
- Limitaciones de idioma: declara solo inglés; el soporte de ruso es anecdótico y no está evaluado sistemáticamente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo es un fine-tune comunitario no afiliado a Ai2, y el usuario debe asumir la responsabilidad del uso.
- Caveats para producción: requiere fijar transformers==5.15.1 (versiones 5.25 fallan al importar el código remoto y otras versiones pueden generar basura); en GPUs sin bfloat16 debe cargarse en float32 y omitir flash-linear-attention; no se ha validado con benchmarks estándar, por lo que no se recomienda su despliegue en producción sin evaluación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/salyamq/olmicro-2.7b-instruct
- Modelo base: https://huggingface.co/allenai/olmicro-2.7b-base
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/Dolci-Instruct-SFT
