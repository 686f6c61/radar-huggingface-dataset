# silver-22/jambavan-hi-100m-hindi-gec-v8

## Resumen

jambavan-hi-100m-hindi-gec-v8 es un modelo de lenguaje causal de 100,1 millones de parámetros especializado en corrección gramatical del hindi (Hindi Grammatical Error Correction, GEC). Lo desarrolla el usuario silver-22 y deriva de un ajuste fino completo sobre el modelo base ashishpatel26/jambavan-hi-100m, un modelo hindi de tipo Llama. Su propósito es recibir una frase en hindi con errores y devolver la versión corregida, siguiendo un formato de prompt fijo y generando la salida hasta el token de fin de secuencia (id 3).

El modelo se entrenó combinando pares reales del corpus Hindi GEC (5.255 pares de HiWikiEdits) con pares sintéticos generados por corrupción controlada de 84.966 frases limpias, en una proporción de 30% real y 70% sintético por paso. Emplea una arquitectura transformer causal con pesos en fp32 y una ventana de contexto determinada por max_position_embeddings del modelo base, aunque la model card no explicita el valor numérico.

Es relevante porque aborda una tarea de nicho (GEC en hindi) con un modelo muy pequeño y una licencia permisiva Apache 2.0, lo que permite desplegarlo en hardware modesto. Incluye además un mecanismo opcional de filtrado de ediciones (LM-gain gate) que decide cuándo aceptar una corrección en función de la ganancia de verosimilitud frente a copiar la entrada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (LlamaForCausalLM) |
| Parámetros totales | 100.092.672 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (limitada por max_position_embeddings del modelo base) |
| Tipos de cuantización | no disponible (pesos publicados en fp32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (más SentencePiece spm.model y gate.json) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de la familia Llama, con 100,1 millones de parámetros y pesos almacenados en fp32 (la precisión mixta fp16 se usó solo en el paso forward/backward). No incluye tokenizer de Hugging Face: se usa directamente el modelo SentencePiece spm.model, y el token de fin de secuencia debe ser el id 3, no el texto. El prompt sigue la plantilla `<hi>हिंदी व्याकरण सुधारें।\n\nअशुद्ध: {source}\nशुद्ध:` y el modelo genera la frase corregida seguida del token 3. La pérdida se calcula solo sobre la frase corregida y el token de fin.

El entrenamiento combina datos reales y sintéticos. Los reales son 5.255 pares de entrenamiento del release Hindi GEC (tier all, derivados de HiWikiEdits a partir de revisiones de Wikipedia, con deduplicación y eliminación de pares que comparten frase con valid/dev/test). Los sintéticos se generan en cada paso: 30% pares reales y 70% pares sintéticos obtenidos corrompiendo 84.966 frases limpias (80.000 de Wikipedia en hindi, CC BY-SA) con 1-3 errores (concordancia, matras/ortografía, confusiones aprendidas de las ediciones reales, palabras funcionales eliminadas/duplicadas/insertadas, intercambios adyacentes), con cerca del 12% sin cambios y variantes aleatorias de espaciado de puntuación. La pérdida es entropía cruzada sobre el objetivo y el token de fin, con peso x3 para los tokens objetivo que difieren de la fuente.

El optimizador es AdamW con lr 8e-06, warm-up 150, decaimiento coseno a 0,1x, batch efectivo 64, weight decay 0,01, grad-clip 1,0, autocast fp16 y semilla 42. La selección de checkpoints se hizo con métricas de generación (edit F0.5 sobre 400 frases de valid y 300 de IndiGEC-dev, menos la tasa de ediciones sobre 120 frases ya correctas) cada 200 pasos, no por pérdida de validación. El entrenamiento se detuvo por early_stop tras 3.600 pasos (43 minutos); el modelo en la raíz del repo es el mejor según selección (paso 2400, puntuación +0,1116; copiar la entrada puntúa +0,0000). El mecanismo gate.json registra un LM-gain gate opcional: las ediciones se conservan solo si log p(edit) - log p(copy) > 1,0 nats, ajustado sobre los conjuntos de selección (+0,0410 de puntuación).

## Capacidades

- Corrección gramatical en hindi: recibe una frase con errores y devuelve la versión corregida, incluyendo concordancia, ortografía, matras y palabras funcionales.
- Generación de texto causal condicionada por prompt fijo (modelo de tipo causal-LM).
- Filtrado opcional de ediciones mediante LM-gain gate para reducir sobrecorrección.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo hindi.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Formato de salida controlado por token de fin (id 3) y decodificación determinista (do_sample=False en el ejemplo).

## Casos de uso

- Corrección de textos en hindi en producción editorial: el modelo puede integrarse en un pipeline que recibe frases de redactores y devuelve correcciones, usando el gate para aceptar solo ediciones con ganancia de verosimilitud suficiente y reducir cambios innecesarios.
- Preprocesado de corpus para entrenamiento de modelos en hindi: limpiar y normalizar frases de Wikipedia u otras fuentes antes de usarlas en datasets, aprovechando que el modelo se entrenó con datos de HiWikiEdits.
- Asistencia a la escritura en aplicaciones de teclado o correctores: dado su tamaño de 100M, puede desplegarse en servidores modestos para sugerir correcciones en tiempo real sobre frases cortas.
- Moderación y normalización de contenido generado por usuarios: corregir gramática y ortografía en comentarios o formularios antes de almacenarlos, con revisión humana posterior.
- Evaluación de sistemas GEC: servir como baseline pequeño y reproducible para comparar con modelos mayores en hindi, ya que publica checkpoints intermedios y logs completos.
- Investigación en GEC de bajo recurso: estudiar el efecto de datos sintéticos y del LM-gain gate en un modelo de 100M, reutilizando el código y los checkpoints incluidos en el repo.
- Filtrado de ediciones en herramientas de traducción o post-edición: usar el gate para decidir cuándo una corrección propuesta merece aplicarse frente a copiar la entrada.

## Benchmarks y rendimiento

Resultados retenidos (conjuntos nunca usados para ninguna decisión; referencia única, a nivel de palabra):

| Conjunto | Copiar la entrada | Este modelo | Con gate |
|---|---|---|---|
| HiWikiEdits valid remainder (n=409) | GLEU 72,1 / F0.5 0,000 | GLEU 73,4 / F0.5 0,272 | GLEU 73,9 / F0.5 0,280 |
| IndiGEC dev remainder (n=791) | GLEU 25,9 / F0.5 0,000 | GLEU 38,3 / F0.5 0,207 | GLEU 34,5 / F0.5 0,193 |

Porcentaje de las 120 frases de sonda ya correctas que el modelo modificó: 30,8%.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en fp32 ocupan aproximadamente 400 MB (100,1M parámetros x 4 bytes); con overhead de activaciones y contexto, cabe holgadamente en GPUs de 8 GB o menos.
- GPU recomendadas: cualquier GPU consumer con al menos 4-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090); también CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU modernas con 4 GB o más.
- Opciones de despliegue: transformers (LlamaForCausalLM) con SentencePiece; text-generation-inference y endpoints_compatible según los tags; no se documentan variantes GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el entrenamiento completo tardó 43 minutos en el hardware del autor, lo que sugiere inferencia muy rápida en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jambavan-hi-100m-hindi-gec-v8 | 100,1M | no disponible | GEC hindi | Apache 2.0 | Hugging Face |
| ashishpatel26/jambavan-hi-100m (base) | 100,1M | no disponible | LM hindi general | no disponible | Hugging Face |
| Modelos GEC hindi de mayor tamaño | no disponible | no disponible | GEC hindi | no disponible | no disponible |

No se dispone de datos de benchmarks de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo pequeño (100,1M) entrenado en parte con errores sintéticos: puede sobrecorregir, pasar por alto errores o cambiar el significado.
- Las puntuaciones basadas en referencia única subestiman correcciones alternativas válidas.
- El 30,8% de las frases ya correctas fueron modificadas, lo que indica riesgo de sobrecorrección sin el gate.
- Solo soporta hindi; no hay capacidades multilingües ni de otro tipo.
- La licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento incluyen HiWikiEdits (con términos upstream aplicables) y Wikipedia en hindi (CC BY-SA), lo que conviene revisar para producción.
- No hay tokenizer de Hugging Face: es obligatorio usar spm.model y el token id 3 como fin de secuencia; usar el texto `</s>` produciría resultados incorrectos.
- Riesgo de alucinación y de generar correcciones no solicitadas; se recomienda revisar las salidas antes de usarlas.
- La longitud de contexto no está documentada explícitamente; entradas largas pueden superar max_position_embeddings y provocar error.

## Enlaces

- Hugging Face: https://huggingface.co/silver-22/jambavan-hi-100m-hindi-gec-v8
- Modelo base: https://huggingface.co/ashishpatel26/jambavan-hi-100m
- Repositorio con checkpoints, logs y código: incluido en el propio repo (carpetas checkpoints/, logs/, code/)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
