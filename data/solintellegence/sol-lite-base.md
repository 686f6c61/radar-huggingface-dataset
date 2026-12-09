# solintellegence/Sol-Lite-Base

## Resumen

Sol-Lite-Base es un modelo de lenguaje causal de tipo decoder-only desarrollado por solintellegence, un autor independiente que lo publica como artefacto de investigación. Se trata de un modelo extremadamente pequeño, con 14.995.843 parámetros, entrenado desde cero sobre 8.153.333.760 tokens de texto en inglés. Su interés no reside en el rendimiento bruto, sino en la exploración de técnicas de eficiencia arquitectónica: reutilización recurrente de bloques, atención con grouped-query attention y una memoria local de n-gramas denominada EngramLite.

La innovación principal es el esquema de profundidad recurrente: el modelo almacena diez bloques transformer pero aplica catorce, reutilizando cuatro bloques intermedios en una segunda pasada. Esto permite aumentar la profundidad efectiva sin incrementar el número de parámetros almacenados. El contexto es de 2.048 tokens y el tokenizador es un BPE a nivel de byte de 4.096 entradas, consciente de dígitos.

Es relevante ahora como banco de pruebas para investigadores interesados en recurrencia, destilación y modelos pequeños. No obstante, conviene subrayar que se distribuye únicamente como modelo base de completado de texto, sin ajuste por instrucciones ni alineación de seguridad, y que sus resultados en benchmarks estándar son propios de un modelo de esta escala tan reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con profundidad recurrente (1 bloque prelude, 4 bloques medios reutilizados dos veces, 5 bloques coda) |
| Parametros totales | 14.995.843 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32 safetensors) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (FP32) |

Otros datos técnicos: anchura oculta de 256, FFN con SiLU con puerta y anchura 1.465, atención con 8 cabezas de consulta y 2 cabezas KV (GQA) con dimensión de cabeza 32, normalización Q/K por cabeza con RMSNorm y RoPE, embeddings de token atados a la cabeza de salida, memoria local EngramLite de 2.048 entradas bigrama/trigrama, embeddings de pasada aprendidos y puertas de refresco por canal. Tokenizador BPE a nivel de byte de 4.096 entradas.

## Arquitectura y entrenamiento

El modelo sigue un diseño decoder-only con una disposición recurrente en tres tramos: un bloque de preludio, cuatro bloques medios que se aplican dos veces y cinco bloques de coda. En total, diez bloques almacenados producen catorce aplicaciones efectivas, lo que permite profundizar la red sin aumentar el recuento de parámetros. Para que la segunda pasada por los bloques medios no sea idéntica a la primera, se emplean embeddings de pasada aprendidos y puertas de refresco por canal que condicionan la representación en cada uso. La atención usa grouped-query attention (8 cabezas de consulta, 2 de clave-valor) y normalización Q/K por cabeza con RoPE. Además, se aplica XSA, que resta valores de atención, y EngramLite, una memoria local de bigramas y trigramas de 2.048 entradas.

El entrenamiento se realizó desde cero sobre 8.153.333.760 tokens de un currículo en inglés que combina FineWeb-Edu, DCLM, UltraFineWeb niveles 1-3, FineWeb-HQ, FineMath y FinePhrase. El flujo de datos se preparó con antelación y el tokenizador se mantuvo fijo. No se usaron ejemplos de benchmarks públicos para seleccionar el checkpoint. No se menciona en la información disponible el uso de RLHF, DPO ni ajuste por instrucciones; de hecho, el autor indica explícitamente que no hubo ajuste de instrucciones ni de seguridad.

## Capacidades

- Generación de texto por completado: el modelo está diseñado para continuar texto, no para seguir instrucciones.
- Razonamiento básico y respuesta a preguntas de opción múltiple, con rendimiento limitado propio de su escala (ver benchmarks).
- Aritmética elemental: evaluado en ArithMark-3, aunque con precisión baja.
- Capacidades multilingües: únicamente inglés; no se declaran otros idiomas.
- Tool calling / function calling: no disponible; no se menciona soporte.
- Agentes y razonamiento multi-paso: no disponible; no se menciona soporte.
- Modo de razonamiento (thinking): no disponible.
- Visión o audio: no disponible.
- Memoria local de n-gramas (EngramLite) integrada en la arquitectura, orientada a capturar dependencias locales.

## Casos de uso

- Investigación en profundidad recurrente: el modelo sirve como banco de pruebas controlado para estudiar cómo la reutilización de bloques afecta a la calidad frente a un transformer de profundidad equivalente, gracias a su implementación standalone y a su reducido tamaño.
- Experimentos de destilación: al ser un modelo de 15 millones de parámetros entrenado con 8.150 millones de tokens, es un candidato útil como alumno en pipelines de destilación desde modelos mayores, con coste computacional mínimo.
- Estudio de GQA en modelos pequeños: permite analizar el impacto de reducir cabezas KV (de 8 a 2) en un régimen de escala reducida, donde los efectos son más fáciles de aislar.
- Evaluación de memorias locales tipo EngramLite: investigadores interesados en n-gramas y memoria local pueden comparar su contribución desactivando o variando el componente en la implementación incluida.
- Prototipado rápido en CPU: con 15 millones de parámetros y pesos FP32 de unos 0,1 GB, se puede cargar y ejecutar en CPU para pruebas de integración de código de generación antes de escalar a modelos mayores.
- Docencia y divulgación: adecuado para explicar en un curso o taller el funcionamiento interno de un transformer decoder-only, la atención con GQA y la recurrencia, dado que el repositorio incluye el cargador y el helper de generación.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluación zero-shot con `lm-eval` 0.4.12 (ArithMark-3 con tokenización independiente y precisión normalizada):

| Benchmark | Ejemplos | Precisión normalizada |
|---|---:|---:|
| HellaSwag | 10.042 | 27,72% |
| ARC-Easy | 2.376 | 34,72% |
| ARC-Challenge | 1.172 | 22,87% |
| PIQA | 1.838 | 57,73% |
| ArithMark-3 | 1.000 | 34,20% |

El autor reporta además un "local Intelligence Index score" de 8,799. No se proporcionan comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (los pesos ocupan aproximadamente 60 MB, más el tokenizador y estados intermedios); en la práctica cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; no requiere A100 ni H100. Una RTX 4090 o similar está sobradamente capacitada.
- Cabe en GPU consumer: sí, en cualquier modelo con memoria suficiente para el contexto de 2.048 tokens, incluidas GPUs integradas.
- Opciones de despliegue: el repositorio incluye `modeling_sol_lite.py` con `load_model` y `generate`, pensado para PyTorch (torch>=2.5) y transformers>=5. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI; al tratarse de una arquitectura personalizada con recurrencia, la integración en esos motores requeriría trabajo adicional.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparaciones con otros modelos en la información disponible. Como referencia de categoría, podría compararse con modelos pequeños de investigación de escala similar (por ejemplo, variantes de TinyLlama o modelos de menos de 50 millones de parámetros), pero no se dispone de datos de rendimiento de esos modelos en esta ficha para establecer una comparación rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sol-Lite-Base | 14.995.843 | 2.048 | CC BY 4.0 | Hugging Face |
| Alternativas de escala similar | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo ajustado por instrucciones: no sigue instrucciones ni mantiene conversaciones de asistente; solo completa texto.
- Sin alineación de seguridad: no ha recibido ajuste de seguridad, por lo que puede generar contenido inapropiado.
- Calidad limitada: el autor advierte que el texto generado puede repetirse, perder coherencia o dar respuestas incorrectas.
- Riesgo de alucinación elevado, acentuado por la escala reducida y por la ausencia de ajuste.
- Contexto corto: 2.048 tokens, insuficiente para tareas de contexto largo.
- Solo inglés: no se declara soporte para otros idiomas.
- Sesgos: no se documentan sesgos específicos, pero los datos de entrenamiento (FineWeb-Edu, DCLM, UltraFineWeb, etc.) pueden introducir sesgos propios de la web en inglés.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero los datasets de origen conservan sus propios términos, que deben respetarse.
- Arquitectura personalizada: requiere el código del repositorio; no es directamente compatible con herramientas estándar de inferencia sin adaptación.
- Escaso soporte de la comunidad: 38 descargas y 2 likes en el momento de la consulta, lo que implica poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/solintellegence/Sol-Lite-Base
- Licencia CC BY 4.0: https://huggingface.co/solintellegence/Sol-Lite-Base/blob/main/LICENSE
- Repositorio de archivos (model.safetensors, modeling_sol_lite.py, config.json, tokenizer.json, training_state.json, evals/): https://huggingface.co/solintellegence/Sol-Lite-Base/tree/main
