# tanechan/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF

## Resumen

Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF es una cuantización GGUF de un modelo de lenguaje de gran escala de tipo mixture-of-experts (MoE), publicada por el usuario tanechan sobre el trabajo de cuantización de ISTA-DASLab. El modelo base pertenece a la familia Qwen3.8-Flash-Next y este repositorio aplica una modificación de tipo "abliterated" (eliminación de la dirección de rechazo) sobre los pesos ya cuantizados, sustituyendo 144 tensores de proyección en las 48 capas del modelo por los correspondientes de una versión abliterated preexistente, sin recalcular los valores ni las escalas aprendidas por GSQ.

El modelo cuenta con 176.943.899.520 parámetros totales (unos 177 mil millones) y una ventana de contexto declarada de 262.144 tokens, lo que lo sitúa en la categoría de modelos de contexto largo. El pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales de entrada, y los idiomas soportados son inglés y chino. La licencia es Apache 2.0.

La relevancia de esta ficha radica en que combina tres técnicas poco habituales juntas: cuantización aprendida GSQ (con asignación de tipos por tensor RCO), modificación abliterated para eliminar el comportamiento de rechazo, y empaquetado en GGUF para inferencia con llama.cpp. El resultado es un modelo "uncensored" de gran tamaño orientado a red-teaming y evaluación de seguridad, distribuido en cuantizaciones de 38,0 GB (Q2_0) a 55,1 GB (IQ3_S).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; 48 capas |
| Parametros totales | 176.943.899.520 (~177 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | IQ3_S, IQ3_XXS, IQ2_XS, Q2_0 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama-cpp) |
| Tamano del repo | 217,9 GB |
| Tamano por cuantizacion | 38,0 GB (Q2_0) a 55,1 GB (IQ3_S) |
| Pipeline | image-text-to-text |
| Modelo base | ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo mixture-of-experts con 48 capas, según se deduce de la descripción del proceso de sustitución de tensores ("144 tensors across all 48 layers"). Los 144 tensores sustituidos corresponden a proyecciones de "write-to-residual-stream", es decir, las proyecciones de salida de atención y de las capas MoE que escriben en el flujo residual. El modelo base emplea cuantización aprendida GSQ (presumiblemente "Gradient-Scaled Quantization" o similar) combinada con RCO (asignación de tipos por tensor con restricción de presupuesto), una técnica que decide qué precisión asignar a cada tensor para minimizar el error bajo un presupuesto de tamaño.

El proceso de abliteration en este repositorio es un "tensor transplant": no se reentrena ni se recalcula nada, sino que se toman los tensores ya abliterated de otra release y se injertan en el modelo cuantizado, preservando exactamente los valores y escalas que GSQ aprendió y restaurando la asignación de tipos por tensor del upstream. La model card indica verificación tensor a tensor mediante blake2b para el build IQ3_S. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta 262K tokens).
- Razonamiento y razonamiento multi-paso (tag "reasoning" en el repositorio).
- Procesamiento de entrada imagen-texto (pipeline image-text-to-text declarado).
- Comportamiento "uncensored" / abliterated: se ha eliminado la dirección de rechazo, por lo que el modelo no aplica las negativas típicas de alineamiento.
- Soporte multilingüe limitado a inglés y chino.
- Uso previsto en red-teaming y evaluación de seguridad (tag "red-teaming").
- Compatibilidad con llama.cpp y endpoints compatibles (tag "endpoints_compatible").
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo, al estar abliterated, permite generar respuestas que un modelo alineado rechazaría, lo que lo hace útil para probar la robustez de filtros y clasificadores de contenido en pipelines de moderación.
- Investigación sobre alineamiento y direcciones de rechazo: sirve para estudiar empíricamente el efecto de eliminar la dirección de rechazo en un modelo MoE de 177B, comparando su comportamiento con el modelo base no abliterated.
- Procesamiento de documentos largos en inglés o chino: con 262K tokens de contexto puede ingerir contratos, informes o expedientes completos y responder preguntas sobre ellos en una sola pasada.
- Análisis de imágenes con descripción textual: al declarar pipeline image-text-to-text, puede emplearse para tareas de captioning o VQA en entornos de investigación, aunque la información sobre la calidad de esta capacidad es escasa.
- Generación de datos sintéticos para entrenamiento: un modelo uncensored de gran tamaño puede producir corpus diversos y no filtrados para experimentos de destilación o aumento de datos.
- Despliegue local con llama.cpp en estaciones de trabajo con suficiente VRAM o RAM: las cuantizaciones Q2_0 (38 GB) e IQ3_S (55,1 GB) permiten ejecutar el modelo en hardware de gama alta sin depender de APIs externas.
- Estudio de técnicas de cuantización: el repositorio documenta el proceso GSQ-RCO y la verificación blake2b, por lo que es un caso de referencia para investigar cuantización aprendida con asignación de tipos por tensor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: al menos 38 GB para Q2_0 y 55,1 GB para IQ3_S; los pesos deben caber en memoria junto con la caché KV, que con 262K de contexto puede ser muy voluminosa.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para las cuantizaciones mayores; una RTX 4090 (24 GB) no puede alojar el modelo completo en VRAM.
- ¿Cabe en GPU de consumo? No de forma completa. Podría ejecutarse parcialmente con offloading a RAM del sistema mediante llama.cpp, a costa de latencia elevada.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama si se importa el GGUF, y servidores compatibles con endpoints según el tag "endpoints_compatible".
- Latencia y throughput: no disponibles. Con un MoE de 177B y cuantización de 2-3 bits, se espera un throughput bajo en hardware de consumo y aceptable en A100/H100, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-GSQ-RCO-abliterated (este) | ~177 B (MoE) | 262K | Apache 2.0 | GGUF | Abliterated, cuantización GSQ-RCO |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF | ~177 B (MoE) | 262K | Apache 2.0 | GGUF | Modelo base alineado, sin abliteration |
| Otros modelos Qwen de la familia | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

La comparación con alternativas de la misma categoría no puede completarse con datos verificables a partir de la información disponible; los modelos citados comparten arquitectura y tamaño con el descrito, pero no se han proporcionado cifras de rendimiento comparables.

## Limitaciones y advertencias

- Al estar abliterated, el modelo carece de las negativas de alineamiento del modelo base; puede generar contenido dañino, ofensivo o ilegal, y no debe desplegarse en producción orientada a usuarios finales sin filtros externos.
- Riesgo elevado de alucinación, agravado por la cuantización agresiva (Q2_0 e IQ2_XS son cuantizaciones de muy baja precisión que degradan la calidad respecto al modelo original).
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- La licencia Apache 2.0 permite uso comercial, pero el carácter uncensored traslada al desplegador toda la responsabilidad legal y ética sobre el contenido generado.
- El proceso de tensor transplant sobre pesos ya cuantizados puede introducir inconsistencias numéricas no detectadas por la verificación blake2b, que solo comprueba integridad de ficheros, no calidad de salida.
- El contexto de 262K tokens exige una caché KV muy grande; en la práctica, la ventana efectiva puede verse limitada por la memoria disponible.
- No hay información sobre parámetros activos del MoE, lo que impide estimar con precisión los requisitos de cómputo por token.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria del funcionamiento del build.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tanechan/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF
- Modelo base (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- README en chino simplificado: https://huggingface.co/SC117/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF/blob/main/README.zh-CN.md
- Paper referenciado (arXiv 2604.18556): https://arxiv.org/abs/2604.18556
- Paper referenciado (arXiv 2605.00649): https://arxiv.org/abs/2605.00649
