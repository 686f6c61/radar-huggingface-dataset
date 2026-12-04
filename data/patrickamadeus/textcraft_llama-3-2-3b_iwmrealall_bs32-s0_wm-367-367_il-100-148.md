# patrickamadeus/textcraft_Llama-3.2-3B_IWMrealall_bs32-s0_WM.367.367_IL.100.148

## Resumen

El modelo `textcraft_Llama-3.2-3B_IWMrealall_bs32-s0_WM.367.367_IL.100.148` es un ajuste fino (fine-tune) del modelo base `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario de Hugging Face `patrickamadeus`. Se trata de un checkpoint intermedio: los pesos corresponden al paso 100 de un calendario de entrenamiento de 148 pasos. El autor indica explícitamente que solo se incluyen los pesos, sin el estado del optimizador.

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B, con 3.606.752.256 parámetros reales según los tensores safetensors del repositorio. No se documenta ni el dataset de entrenamiento, ni el método de ajuste (SFT, DPO, RLHF u otro), ni los hiperparámetros más allá del tamaño de batch (bs32), la semilla (s0) y los identificadores del schedule (WM.367.367, IL.100.148).

La relevancia de esta ficha es limitada desde el punto de vista de producción: el modelo tiene cero descargas y cero likes, no incluye model card descriptiva más allá de metadatos mínimos y no se han publicado evaluaciones. Su interés es fundamentalmente como artefacto de investigación reproducible (un checkpoint intermedio de un experimento de fine-tuning) más que como modelo listo para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), heredada del modelo base |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128K tokens, pero no se confirma para este fine-tune) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | No disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Llama 3.2 3B Instruct: un transformer decoder-only denso con atención por grupos (GQA), activación SwiGLU, normalización RMSNorm por capa y RoPE para codificación posicional. El fine-tune no modifica la arquitectura, solo los pesos. El identificador del repositorio sugiere un entrenamiento con batch size 32 (`bs32`), semilla 0 (`s0`) y un schedule de 148 pasos, del cual se publica el checkpoint del paso 100. El sufijo `WM.367.367` e `IL.100.148` no se explica en la model card; probablemente codifica hiperparámetros internos del experimento (por ejemplo, warmup o intervalo de logging), pero no se puede confirmar.

No se documenta el corpus de entrenamiento, el número de tokens, la composición del dataset, ni si se aplicaron técnicas de alineación adicionales (RLHF, DPO, RLHF con preferencias). Tampoco se indica si hubo decodificación especulativa, atención lineal u otra innovación técnica. El prefijo `textcraft` sugiere un experimento de generación de texto o juego, pero es una inferencia no verificada. En resumen: no hay información técnica sobre el proceso de entrenamiento más allá de los metadatos del nombre del repositorio.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base Llama 3.2 3B Instruct.
- Razonamiento y respuesta a instrucciones (el modelo base está ajustado para seguir instrucciones).
- Generación de código y matemáticas básicas, en línea con las capacidades del modelo base.
- Soporte de tool calling / function calling: no confirmado para este fine-tune; el modelo base Llama 3.2 3B Instruct sí lo soporta, pero este checkpoint no lo documenta.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no disponibles; el modelo base soporta varios idiomas (inglés, alemán, francés, italiano, portugués, hindi, español, tailandés), pero no se confirma que el fine-tune las preserve.
- Capacidades especiales (modo thinking, visión, audio): no disponibles. El modelo base Llama 3.2 3B Instruct es solo texto.

## Casos de uso

- Investigación sobre fine-tuning de Llama 3.2 3B: el checkpoint intermedio (paso 100 de 148) permite estudiar la evolución del entrenamiento y comparar con el checkpoint final, si se publica.
- Reproducibilidad de experimentos: el nombre del repositorio codifica batch size, semilla y schedule, lo que facilita replicar el setup en un entorno controlado.
- Evaluación de olvido catastrófico: al ser un fine-tune sobre un modelo instruct, se puede medir cuánto se degradan las capacidades originales (instrucciones, código) tras 100 pasos de ajuste.
- Base para experimentos de alineación: si el fine-tune se hizo con SFT, sirve como punto de partida para aplicar DPO o RLHF y comparar curvas de aprendizaje.
- Generación de texto creativo en dominios específicos: si el dataset de fine-tune era de un dominio concreto (sugerido por `textcraft`), el modelo puede emplearse para generar texto en ese dominio, aunque sin garantías de calidad por falta de evaluación.
- Docencia y formación: como ejemplo práctico de cómo se publica un checkpoint intermedio en Hugging Face y cómo se interpretan los metadatos de un fine-tune.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomiendan 10-12 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: ~3,6 GB de pesos, más overhead; cabe en GPUs consumer de 8 GB con contexto corto.
- VRAM estimada en cuantización de 4 bits: ~1,8 GB de pesos; cabe en GPUs consumer de 6-8 GB, aunque no hay cuantizaciones oficiales publicadas.
- GPUs recomendadas: A100 40 GB, H100 80 GB para producción; RTX 4090 (24 GB), RTX 3090 (24 GB), RTX 4080 (16 GB) para inferencia en fp16; RTX 4060 Ti (16 GB) o RTX 3060 (12 GB) para cuantización 8 bits.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB o superior con cuantización, y en RTX 4090/3090 en fp16.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere convertir a GGUF, no publicado), Ollama (requiere GGUF), Transformers con `accelerate`.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y de la cuantización. Como referencia, Llama 3.2 3B en una RTX 4090 en fp16 suele generar decenas de tokens por segundo, pero no hay mediciones para este checkpoint concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| patrickamadeus/textcraft_Llama-3.2-3B_IWMrealall_bs32-s0_WM.367.367_IL.100.148 | 3,6B | No disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio, sin evaluación |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K | llama3.2 | Hugging Face (oficial) | Modelo base, evaluado y documentado |
| Qwen2.5-3B-Instruct | 3,1B | 32K (128K en variantes) | Apache 2.0 | Hugging Face | Alternativa open source con licencia permisiva |
| Gemma-2-2B-it | 2,6B | 8K | Gemma Terms | Hugging Face | Alternativa de Google, contexto más corto |

La comparación directa con el modelo base es la más relevante: este fine-tune no documenta mejoras sobre Llama 3.2 3B Instruct y, al ser un checkpoint intermedio, es probable que rinda por debajo del modelo base en tareas generales. Frente a Qwen2.5-3B-Instruct o Gemma-2-2B-it, la falta de evaluación y de licencia permisiva (llama3.2 tiene restricciones de uso comercial) lo sitúa en desventaja para producción.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el modelo base Llama 3.2 tiene sesgos sociales y culturales conocidos, pero no se ha evaluado su persistencia tras el fine-tune.
- Riesgo de alucinación: no evaluado; al ser un checkpoint intermedio, el riesgo puede ser mayor que en el modelo base.
- Limitaciones de contexto o idioma: no disponibles; no se confirma que el fine-tune preserve la ventana de 128K del modelo base ni el multilingüismo.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial (atribución, restricciones para empresas con más de 700 millones de usuarios mensuales, etc.); es necesario revisar los términos completos.
- Caveat para producción: al ser un checkpoint intermedio (paso 100 de 148), los pesos no representan el estado final del entrenamiento; no se recomienda su uso en producción sin una evaluación exhaustiva.
- Falta de model card: no hay información sobre el dataset, el método de entrenamiento ni las intenciones del autor, lo que impide evaluar su idoneidad para casos de uso concretos.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validación externa.
- Sin cuantizaciones oficiales: para desplegar en hardware limitado habría que convertir manualmente a GGUF o AWQ, con el riesgo de degradación asociado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IWMrealall_bs32-s0_WM.367.367_IL.100.148
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Documentación de Llama 3.2: https://ai.meta.com/blog/llama-3-2-connect-2024-vision-edge-mobile-devices/
