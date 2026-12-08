# richardyoung/Qwen2.5-14B-Instruct-heretic1x-code

## Resumen

Qwen2.5-14B-Instruct-heretic1x-code es un ajuste fino (fine-tune) del modelo Qwen2.5-14B-Instruct de Alibaba, publicado por el usuario richardyoung en Hugging Face. El modelo pertenece a la familia de variantes "heretic" / "abliterated", una tecnica de modificacion de pesos que busca eliminar o atenuar los mecanismos de rechazo y censura aprendidos durante el alineamiento, sin recurrir a un re-entrenamiento completo. El sufijo "code" sugiere un enfasis en tareas de programacion, aunque la model card no detalla la composicion exacta del dataset de ajuste.

El modelo conserva la arquitectura transformer decoder-only del Qwen2.5-14B-Instruct original, con 14.770.033.664 parametros totales y una ventana de contexto de 32.768 tokens (caracteristica de la familia Qwen2.5 de 14B). Esta pensado para investigadores que necesitan estudiar el comportamiento de modelos sin las capas de rechazo habituales, asi como para experimentos de generacion de codigo y texto en entornos controlados.

Es relevante en el contexto de la investigacion sobre abliteration y alineamiento, un area activa que estudia hasta que punto las negativas de un modelo son direcciones separables en el espacio de activaciones. El acceso esta restringido (gated) y la licencia declarada es Apache 2.0, aunque el modelo base Qwen2.5 tiene su propia licencia que conviene verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-14B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | en (segun la model card); el base soporta multiples idiomas pero la ficha declara solo ingles |
| Licencia | apache-2.0 (declarada); verificar la licencia del base Qwen2.5 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen2.5-14B-Instruct: un transformer decoder-only con atencion por causalidad, normalizacion RMSNorm, activacion SwiGLU y embeddings de tipo rotary (RoPE). El modelo base fue preentrenado por Alibaba con un corpus multilingue de varios billones de tokens y posteriormente ajustado con instrucciones y preferencias (SFT y optimizacion de preferencias). Sobre esa base, richardyoung aplica una modificacion de tipo "heretic 1.x" / abliterated, que consiste en identificar y restar direcciones de activacion asociadas a comportamientos de rechazo, sin re-entrenar todos los parametros.

El sufijo "code" indica que el ajuste se oriento a tareas de programacion, aunque la informacion disponible no especifica el volumen de tokens de codigo utilizados ni la mezcla del dataset. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal; el modelo mantiene el esquema de atencion estandar del base. La referencia arxiv:2612.06691 que aparece en los tags apunta a un articulo sobre comparaciones de metodos de abliteration, pero no se dispone del contenido para detallar el procedimiento exacto.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Generacion y completado de codigo, con enfasis declarado en programacion por el sufijo "code".
- Razonamiento y matematicas basicas heredadas del base Qwen2.5-14B-Instruct.
- Reduccion de rechazos y negativas gracias a la modificacion abliterated, lo que permite respuestas a peticiones que el modelo original rechazaria.
- Soporte de tool calling / function calling heredado del formato de chat de Qwen2.5 (no confirmado explicitamente en la model card de esta variante).
- Capacidades multilingues limitadas segun la ficha (solo "en" declarado), aunque el base es multilingue.
- No se declaran capacidades de vision, audio ni modo thinking explicito.

## Casos de uso

- Investigacion sobre alineamiento y abliteration: permite estudiar como cambia la distribucion de respuestas al eliminar direcciones de rechazo, comparando con el Qwen2.5-14B-Instruct original en el mismo conjunto de prompts.
- Generacion de codigo en entornos de investigacion: el enfasis "code" lo hace util para experimentos de sintesis de codigo y evaluacion de sesgos en tareas de programacion, sin las restricciones de rechazo del base.
- Analisis de robustez y seguridad: util para probar clasificadores de contenido y sistemas de moderacion frente a modelos menos restrictivos, midiendo tasas de falsos negativos.
- Generacion de texto creativo y role-play: la ausencia de capas de rechazo facilita escenarios narrativos que el modelo original bloquearia, en contextos de investigacion controlados.
- Destilacion y generacion de datos sinteticos: puede emplearse para producir datasets de instrucciones o pares pregunta-respuesta en dominios donde el base se muestra reacio, siempre con revision humana posterior.
- Experimentos de evaluacion comparativa de tecnicas de des-censura: sirve como punto de comparacion frente a otras variantes heretic y abliterated de la misma familia Qwen2.5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 29,5 GB solo para pesos, mas overhead de KV cache; se recomienda al menos 40 GB para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: en torno a 15-16 GB de pesos; viable en GPUs de 24 GB con contexto limitado.
- VRAM estimada en cuantizacion de 4 bits: en torno a 8-9 GB de pesos; cabe en RTX 3090/4090 (24 GB) y en GPUs de 12-16 GB con contexto reducido.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para FP16 con contexto largo; RTX 4090 o A6000 para cuantizaciones de 8 y 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y GPUs con 16 GB o mas usando cuantizacion de 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM; llama.cpp y Ollama requeririan conversion a GGUF, no confirmada en el repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen2.5-14B-Instruct-heretic1x-code | 14,77 B | 32.768 | apache-2.0 (declarada) | Variante abliterated con enfasis en codigo; acceso gated |
| Qwen2.5-14B-Instruct | 14,77 B | 32.768 | licencia Qwen2.5 | Modelo base con alineamiento estandar |
| Qwen2.5-Coder-14B-Instruct | 14,77 B | 32.768 | licencia Qwen2.5 | Base especializado en codigo de Alibaba |
| Otras variantes heretic/abliterated de Qwen2.5-14B | 14,77 B | 32.768 | variable | Multiples autores en Hugging Face; rendimiento no comparable sin benchmarks |

## Limitaciones y advertencias

- La modificacion abliterated elimina parte de los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido danino, ofensivo o ilegal; no es apto para produccion sin moderacion externa.
- Riesgo de alucinacion heredado del base, agravado potencialmente por el ajuste fino sobre un dataset no documentado.
- La ficha declara solo ingles como idioma soportado, aunque el base es multilingue; el rendimiento en castellano no esta verificado.
- Licencia Apache 2.0 declarada en los tags, pero el modelo base Qwen2.5 tiene su propia licencia con condiciones; conviene revisar ambas antes de uso comercial.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad y el despliegue automatizado.
- No se documentan los datos de entrenamiento del ajuste "code", por lo que no puede evaluarse la calidad ni los sesgos introducidos.
- Modelo orientado a investigacion; no se recomienda su uso en aplicaciones de cara al usuario sin auditoria de seguridad.
- La fecha de creacion (2026) y la referencia arxiv:2612.06691 no pueden verificarse con la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Qwen2.5-14B-Instruct-heretic1x-code
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Referencia arxiv citada en tags: arxiv:2612.06691 (no verificable con la informacion disponible)
- Articulo sobre reglas de seleccion y abliteration: http://go/v1/AW3Bv0LOVc7caxf_UAF5Gv5CnFMmkmJl-YA2oYwLgmTnr8uMFcrl2xNuiJMx86bJbWqjiQfhANb9cQXbGBeFK3y3_ZA10V1y85EttySwC7ZC_PLMc8VpqPmGOwFIFouKVtOud2bVgx3TyRc-7s-y3n46jX-SiRdUy4T4TGbbi5LqdaAK3KZ_7IVAf5rs7iDIa26fCA
