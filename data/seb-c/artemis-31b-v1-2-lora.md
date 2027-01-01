# seb-c/Artemis-31B-v1.2-lora

## Resumen

Artemis-31B-v1.2-lora es un adaptador LoRA extraído mediante ExLORA a partir del ajuste fino TheDrummer/Artemis-31B-v1.2, que a su vez deriva del modelo base google/gemma-4-31B-it. El repositorio, publicado por el usuario seb-c, distribuye únicamente el delta de pesos (rank 32) en formato PEFT y como GGUF compatible con llama.cpp, lo que permite aplicar el ajuste sobre Gemma 4 31B sin duplicar el modelo completo.

La relevancia de esta ficha radica en que hace accesible el comportamiento del ajuste Artemis sobre el base de 31B en forma de adaptador ligero (0,5 GB de repositorio), con una captura del 88,4% de la energía de diferencia media en 205 capas lineales. El adaptador no define por sí mismo el contexto ni los idiomas finales: hereda las capacidades del modelo base Gemma 4 31B, por lo que cualquier evaluación debe hacerse siempre con el base cargado.

Al tratarse de una extracción recién publicada (0 descargas y 0 likes en el momento de la consulta), no existe información de la model card sobre datos de entrenamiento del ajuste original, licencia o benchmarks, y esta ficha lo marca explícitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank 32, alpha 32) sobre transformer google/gemma-4-31B-it, extraído con ExLORA mediante SVD |
| Parametros totales | No disponible para el adaptador; el modelo base google/gemma-4-31B-it es de 31B según su denominación (el recuento de parámetros del repo no está verificado) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | GGUF bf16 del adaptador (Artemis-31B-v1.2-r32-bf16.gguf); el base puede cuantizarse, el ejemplo de la card usa Q4_K_M |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo completo sino un adaptador de bajo rango extraído del ajuste fino TheDrummer/Artemis-31B-v1.2. La extracción se realizó con ExLORA, obteniendo un LoRA de rank 32 con alpha 32 que captura el 88,4% de la energía de la diferencia media entre el modelo ajustado y google/gemma-4-31B-it a lo largo de 205 capas lineales. No se especifica qué capas (atención, MLP, proyecciones de salida) cubre el adaptador ni si se aplicó a todas por igual.

La model card no documenta el proceso de entrenamiento del ajuste Artemis original: no hay número de tokens, composición del dataset, ni si se empleó RLHF o DPO. Tampoco se indica el método de extracción en detalle más allá del uso de SVD implícito en ExLORA. Toda la arquitectura base (transformer Gemma 4) y sus innovaciones son las del modelo google/gemma-4-31B-it, externas a este repositorio.

## Capacidades

- No hay capacidades documentadas específicamente para el adaptador en la información proporcionada.
- Hereda las capacidades de chat e instrucciones del base google/gemma-4-31B-it (la "it" indica ajuste a instrucciones), aunque no se detallan en la card.
- Aplicable como ajuste de estilo o comportamiento sobre el base; la card no describe qué comportamiento modifica Artemis.
- Compatible con llama.cpp mediante --lora y --lora-scaled, lo que permite modular la intensidad del adaptador en tiempo de inferencia.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento.
- No se documenta soporte multilingüe ni idiomas concretos.

## Casos de uso

- Despliegue de un ajuste Artemis con huella mínima en disco: cargar google/gemma-4-31B-it cuantizado (por ejemplo Q4_K_M) y aplicar el LoRA de 0,5 GB en llama-server permite probar el ajuste sin almacenar una copia completa fusionada del modelo.
- A/B testing de comportamiento entre base y ajustado: manteniendo el mismo GGUF base y variando --lora-scaled entre 0 y 1, se puede medir cómo cambia la salida en tareas concretas antes de adoptar el ajuste en producción.
- Servicio de chat experimental con llama.cpp: el ejemplo de la card (llama-server con base Q4_K_M + adaptador bf16) es directamente desplegable en un endpoint local para pruebas de laboratorio con Gemma 4 31B y el estilo de Artemis.
- Investigación sobre extracción de LoRAs: el repositorio sirve como caso reproducible de ExLORA con métricas publicadas (rank 32, 88,4% de energía capturada en 205 capas) para evaluar la fidelidad de la extracción frente al modelo original TheDrummer/Artemis-31B-v1.2.
- Integración en pipelines de evaluación de modelos abiertos: al ser un delta pequeño en safetensors PEFT, se puede cargar con peft sobre el base en scripts de evaluación automática y comparar métricas con y sin adaptador.
- Experimentación de escalado de intensidad del ajuste: usar valores intermedios de --lora-scaled (por ejemplo 0,8) para calibrar cuánto del comportamiento Artemis se necesita en una tarea, evitando sobreajuste al estilo del ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 0,5 GB en el repositorio (safetensors PEFT + GGUF bf16); los requisitos reales vienen determinados por el modelo base google/gemma-4-31B-it.
- VRAM estimada para inferencia: no disponible en la información proporcionada para el base; como referencia orientativa para un modelo denso de 31B, bf16 suele requerir del orden de 62 GB de pesos más estados de KV, y cuantizaciones de 4 bits del orden de 16-20 GB, pero estos valores no están verificados en la card.
- GPU recomendadas: no disponibles en la información proporcionada; dependerán de la cuantización elegida para el base.
- Cabe en GPU de consumo: no disponible de forma verificada; el ejemplo de la card usa Q4_K_M, típico de configuraciones con VRAM limitada, pero no se confirma hardware concreto.
- Opciones de despliegue: llama.cpp (llama-server con --lora o --lora-scaled), y en general cualquier runtime que soporte PEFT/LoRA sobre el base (peft, vLLM o TGI si admiten adaptadores para Gemma 4, no confirmado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| seb-c/Artemis-31B-v1.2-lora | Adaptador LoRA rank 32 sobre base 31B | No disponible | Sin benchmarks; 88,4% de energía de diferencia capturada en 205 capas | No disponible | Hugging Face (0 descargas, 0 likes) |
| TheDrummer/Artemis-31B-v1.2 | Modelo ajustado completo sobre Gemma 4 31B | No disponible | Sin datos en esta búsqueda | No disponible | Hugging Face (repositorio origen) |
| google/gemma-4-31B-it | 31B (denominación) | No disponible | Sin datos en esta búsqueda | No disponible | Hugging Face (modelo base) |

## Limitaciones y advertencias

- El adaptador no es un modelo autónomo: requiere cargar google/gemma-4-31B-it; su calidad final depende del base y de la cuantización de este.
- La extracción captura el 88,4% de la energía de la diferencia, no el 100%; parte del ajuste original se pierde en la reconstrucción de bajo rango.
- No se especifica licencia del adaptador, lo que impide confirmar si el uso comercial está permitido; habría que consultar también la licencia del modelo base y la del ajuste origen.
- Sin información sobre datos de entrenamiento del ajuste, no se pueden evaluar sesgos ni composición del corpus; se heredan los sesgos del base y del ajuste Artemis.
- Riesgo de alucinación no caracterizado: no hay benchmarks ni evaluaciones publicadas.
- No se documenta el comportamiento con herramientas, agentes, visión ni multilingüismo; asumir solo las capacidades confirmadas del base.
- Repositorio recién creado (0 descargas, 0 likes): sin validación comunitaria ni verificación independiente de la extracción.
- El tamaño de parámetros del repo no está verificado según la propia plataforma; no usar como base para estimar recursos.

## Enlaces

- Hugging Face: https://huggingface.co/seb-c/Artemis-31B-v1.2-lora
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Repositorio origen del ajuste: https://huggingface.co/TheDrummer/Artemis-31B-v1.2
- llama.cpp (runtime mencionado en la card): repositorio no enlazado en la información proporcionada
- ExLORA (herramienta de extracción mencionada): enlace no disponible en la información proporcionada
- Papers, blogs o demos adicionales: no disponibles
