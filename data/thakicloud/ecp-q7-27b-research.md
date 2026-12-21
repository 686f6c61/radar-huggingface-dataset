# ThakiCloud/ECP-Q7-27B-Research

## Resumen

ECP-Q7-27B-Research es un adaptador LoRA de investigación desarrollado por ThakiCloud sobre el modelo base Qwen/Qwen3.8-27B, diseñado para decidir, después de la recuperación y antes de la generación, si los pasajes recuperados son suficientes para responder (Answer), si hace falta recuperar más (Retrieve) o si el sistema debe detenerse (Stop). El adaptador tiene 2.162.688 parámetros (r = 8 sobre las proyecciones MLP de los decoders 44 a 47) y se complementa con una pequeña cabeza de acción leída en la capa 48, sumando 2.183.172 parámetros en total distribuidos en cuatro ficheros, uno por semilla de entrenamiento.

La propuesta es relevante porque aborda un problema concreto de los pipelines RAG en producción: evitar respuestas no soportadas por la evidencia recuperada. Al truncar la pila después del decoder 47, la decisión cuesta un forward pass parcial en lugar de una generación completa. No es un adaptador PEFT convencional: requiere un script específico (`ecp_q7.py`) que trunca la pila y lee un estado oculto.

Se publica como vista previa de investigación y no está certificado como control de seguridad. El propio autor advierte de que el adaptador no siempre se abstiene cuando la evidencia es insuficiente, por lo que no debe emplearse como barrera de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r = 8 sobre proyecciones MLP de decoders 44-47) sobre Qwen/Qwen3.8-27B, con cabeza de acción en capa 48 y pila truncada tras decoder 47 |
| Parametros totales | 2.183.172 (2.162.688 del adaptador LoRA + 20.484 de las dos cabezas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuatro ficheros, uno por semilla) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.8-27B, un modelo de 27.000 millones de parámetros. La arquitectura del adaptador es un LoRA de rango 8 sobre las proyecciones MLP de los decoders 44 a 47, más una cabeza de acción leída en la capa 48. La pila se trunca después del decoder 47, de modo que la clasificación se obtiene con un forward pass parcial. La salida son tres acciones: ANSWER, RETRIEVE_MORE y ABSTAIN.

El entrenamiento se realizó sobre un split de desarrollo derivado de MuSiQue con 1.436 ejemplos base, que también se usó para seleccionar el checkpoint de cada semilla, por lo que las métricas son optimistas. Se liberan las cuatro semillas sin elegir ninguna como "mejor". Se mencionan como datasets ChainCheck y dgslibisey/MuSiQue. No se detalla en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de suficiencia de evidencia en pipelines RAG: decide entre Answer, Retrieve y Stop antes de generar texto.
- Detección de abstención: identifica cuándo la evidencia recuperada no soporta una respuesta.
- Soporte de multi-hop QA: entrenado sobre datos derivados de MuSiQue, orientado a preguntas que requieren encadenar varios pasajes.
- Función de guardrail o rag-gate: puede insertarse como filtro entre la recuperación y la generación.
- No genera texto: `decide()` nunca produce una respuesta; el backbone sin modificar debe cargarse por separado si se quiere generar.
- Solo inglés.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Control de abstención en asistentes RAG: el adaptador se sitúa entre el recuperador y el generador para decidir si los pasajes soportan una respuesta; si la acción es ABSTAIN, el sistema puede devolver una negativa controlada en lugar de alucinar.
- Reintento de recuperación automático: cuando la acción es RETRIEVE_MORE, el pipeline puede lanzar una segunda consulta o ampliar el top-k antes de generar, reduciendo respuestas no soportadas en preguntas multi-hop.
- Filtrado previo en sistemas de preguntas y respuestas sobre documentación técnica: con preguntas que requieren combinar varios fragmentos, el adaptador evalúa si el conjunto recuperado es suficiente antes de invocar al modelo generador.
- Evaluación offline de pipelines RAG: al clasificar pares pregunta-pasajes, sirve para medir la tasa de respuestas no soportadas (UAR) de un sistema existente sobre un conjunto de desarrollo.
- Guardrail en entornos de investigación con presupuesto de latencia ajustado: al truncar la pila tras el decoder 47, la decisión evita el coste de una generación completa, lo que permite insertar el filtro en cada consulta.
- Transferencia dentro de la familia Qwen3.8-27B: el adaptador se aplica sin reentrenamiento a checkpoints derivados con la misma geometría, lo que permite reutilizar el filtro al cambiar de checkpoint base dentro de la familia.

## Benchmarks y rendimiento

Resultados sobre el split de desarrollo derivado de MuSiQue (1.436 ejemplos base), batch = 1, sin padding. El split se usó también para seleccionar checkpoint, por lo que las cifras son optimistas.

| Semilla | Paso seleccionado | Precisión dev | UAR (no soportadas entre ANSWER) | Cobertura @ UAR≤5% | ChainCheck Σ real | Σ fict |
|---|---|---|---|---|---|---|
| 1 | 4092 | 0,930 | 0,042 | 0,885 | 0,438 | 0,483 |
| 2 | 2046 | 0,930 | 0,081 | 0,785 | 0,387 | 0,443 |
| 3 | 4092 | 0,942 | 0,088 | 0,892 | 0,428 | 0,458 |
| 4 | 2046 | 0,906 | 0,054 | 0,802 | 0,383 | 0,438 |
| Media | | 0,927 | 0,066 | 0,841 | 0,409 | 0,455 |

La cobertura @ UAR≤5% es un diagnóstico in-sample: se obtiene barriendo el umbral de margen de Answer sobre el mismo split, no es un umbral calibrado.

Referencias en el mismo split de desarrollo, con otro modelo y otro protocolo (logits de token de etiqueta en la última posición, batches de 8 con padding a la izquierda): el fine-tune completo de LoRA RAG-Gate-27B alcanza 0,957 y Qwen3.8-27B en zero-shot 0,793. El adaptador es más ligero y compartido entre backbones, pero no más preciso.

Protocolo histórico A41 (batches de 8 con padding a la derecha, mismos checkpoints): precisión media 0,928 y UAR 0,066. Diferencia batch = 1 menos A41: -0,001 [-0,002, 0,000]; acuerdo de predicciones 0,995. La selección de checkpoint usó el protocolo A41 y no se rehízo.

Transferencia zero-shot a checkpoints derivados de 27B (protocolo A41, media de 4 semillas, bootstrap pareado sobre 110 componentes):

| Backbone | Precisión (Qwen → backbone) | Δ precisión [IC 95%] | UAR | Acuerdo de predicciones |
|---|---|---|---|---|
| Derivative-A | 0,928 → 0,928 | 0,001 [-0,001, 0,002] | 0,066 → 0,067 | 0,989 |
| Derivative-B | 0,928 → 0,931 | 0,003 [0,001, 0,006] | 0,066 → 0,072 | 0,981 |
| Derivative-C | 0,928 → 0,927 | -0,001 [-0,004, 0,003] | 0,066 → 0,084 | 0,958 |
| Derivative-D | 0,928 → 0,926 | -0,001 [-0,004, 0,001] | 0,066 → 0,058 | 0,979 |

Los checkpoints derivados no se publican con nombre, por lo que este resultado de transferencia no es reproducible desde pesos públicos. La transferencia se demuestra dentro de la familia Qwen3.8-27B, no entre arquitecturas distintas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la información proporcionada. Al operar sobre un backbone de 27B con la pila truncada tras el decoder 47, el requisito dominante es el del backbone parcial cargado.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Despliegue: no es un adaptador PEFT estándar; requiere `ecp_q7.py` y un entorno concreto: torch 2.9.0 compilado para CUDA 13.0 y `flash-linear-attention` 0.5.2, sin `causal-conv1d`. La instalación se documenta con `pip install --index-url https://download.pytorch.org/whl/cu130 --extra-index-url https://pypi.org/simple -r requirements.txt`.
- Latencia y throughput: no disponible. Las cifras de la model card se obtuvieron con un input por forward pass y batch = 1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión dev (mismo split) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ECP-Q7-27B-Research | 2,18 M (adaptador + cabezas) | No disponible | 0,927 (media 4 semillas, batch = 1) | Apache 2.0 | Público en Hugging Face |
| RAG-Gate-27B | Fine-tune LoRA completo sobre Qwen3.8-27B | No disponible | 0,957 (otro protocolo) | No disponible en la información | Público en Hugging Face |
| Qwen3.8-27B zero-shot | 27B | No disponible | 0,793 (otro protocolo) | No disponible en la información | Público en Hugging Face |

La comparación no es directa: RAG-Gate-27B y el zero-shot se evaluaron con logits de token de etiqueta en la última posición y batches de 8 con padding a la izquierda, mientras que ECP-Q7 se midió a batch = 1 sin padding. El adaptador es más ligero y compartido entre backbones, pero no más preciso.

## Limitaciones y advertencias

- Vista previa de investigación y no certificada como control de seguridad: no debe usarse como barrera de seguridad.
- Fallo conocido: en el ejemplo sintético 6, el segundo pasaje trata de otra persona con el mismo nombre y todos los seeds responden aunque la evidencia no soporte la respuesta.
- No siempre se abstiene cuando la evidencia es insuficiente; las tasas de respuesta no soportada (UAR) van de 0,042 a 0,088 según la semilla.
- Las métricas proceden de un split de desarrollo que también se usó para seleccionar checkpoint, por lo que están sesgadas al alza; los splits de test y calibración sellados no se han leído.
- Sensibilidad al entorno de ejecución: con torch 2.9.0+cu128 sin `flash-linear-attention`, las probabilidades se desplazan hasta 0,144; con la librería, hasta 0,094 (sobre 64 filas de desarrollo por semilla, sin cambios de decisión en esa muestra).
- Solo inglés.
- La transferencia zero-shot se demuestra únicamente dentro de la familia Qwen3.8-27B con checkpoints derivados de nombre no público; no constituye una validación entre arquitecturas.
- La transferencia a Derivative-D tiene linaje no verificado del todo: la cifra es una medición, no una afirmación de compatibilidad.
- No genera texto: requiere cargar el backbone sin modificar por separado si se necesita una respuesta.
- Restricciones de licencia: Apache 2.0; no se documentan restricciones adicionales de uso comercial en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ThakiCloud/ECP-Q7-27B-Research
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- RAG-Gate-27B (referencia): https://huggingface.co/ThakiCloud/RAG-Gate-27B
- Dataset ChainCheck: https://huggingface.co/datasets/ThakiCloud/ChainCheck
- Dataset MuSiQue: https://huggingface.co/datasets/dgslibisey/MuSiQue
