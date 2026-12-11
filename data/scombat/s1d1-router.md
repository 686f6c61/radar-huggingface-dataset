# scombat/s1d1-router

## Resumen

s1d1-router es un modelo de clasificación de texto desarrollado por el usuario scombat, concebido como un enrutador de peticiones para sistemas que orquestan varios modelos de lenguaje. Su función es analizar únicamente el primer mensaje del usuario y, en una sola pasada de codificador, predecir tres señales: una puntuación de complejidad entre 0,01 y 1,00, una de 19 categorías de tarea y un indicador binario de si la respuesta requiere herramientas externas. Con esas tres salidas, una política de enrutamiento puede decidir si una consulta debe resolverse con un modelo pequeño o local o derivarse a uno más caro y capaz.

El modelo parte de jhu-clsp/mmBERT-base, un codificador con arquitectura ModernBERT de 22 capas y dimensión oculta 768, afinado mediante fine-tuning supervisado. Cuenta con 307 millones de parámetros totales (unos 110 millones fuera de la matriz de embeddings) y se entrenó con 98.033 prompts etiquetados por un juez LLM. Su entrenamiento completo requirió aproximadamente 3 horas en un único Apple M4 Max, lo que da idea de su ligereza.

Su relevancia actual radica en el coste creciente de servir modelos grandes: un clasificador de 307 M parámetros que decide en milisegundos qué consultas necesitan realmente un modelo de frontera permite reducir gasto y latencia sin renunciar a calidad en los casos difíciles. La licencia Apache-2.0 y la disponibilidad de variantes en PyTorch, MLX y ONNX int8 facilitan su integración en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), `ModernBertForSequenceClassification` con mean pooling |
| Parametros totales | 307.546.389 (110 M fuera de la matriz de embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | entrenado con hasta 1.024 tokens; la base admite 8.192 |
| Tipos de cuantizacion | fp16 (PyTorch), 8-bit MLX (Apple Silicon), int8 ONNX (CPU, con `reduce_range`), GGUF f16 |
| Idiomas soportados | multilingüe, 138 idiomas en los datos de entrenamiento (inglés 61,1 %); cobertura heredada de mmBERT |
| Licencia | Apache-2.0 (modelo base MIT) |
| Formato de pesos | safetensors (PyTorch), MLX, ONNX int8, GGUF f16 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de jhu-clsp/mmBERT-base, un codificador ModernBERT de 22 capas con dimensión oculta 768. La cabeza de clasificación es la estándar de `ModernBertForSequenceClassification` con 21 salidas: una para la regresión de complejidad, 19 para la clasificación de tarea y una para el indicador binario `needs_tools`. La agregación de la representación de secuencia se realiza mediante mean pooling.

El entrenamiento se llevó a cabo sobre 98.033 prompts etiquetados por un juez LLM, con 3 épocas y un coste aproximado de 3 horas en una Apple M4 Max usando PyTorch MPS, sin infraestructura cloud. La escala de complejidad del juez tenía cinco anclas (trivial 0,01, low 0,25, medium 0,50, high 0,75 y expert 1,00), pero la categoría `expert` resultó demasiado rara para aprenderla, por lo que el modelo no la predice de forma fiable. La entrada se entrena con hasta 1.024 tokens, aunque la arquitectura base soporta 8.192.

## Capacidades

- Regresión de complejidad de la consulta en una escala de 0,01 a 1,00 con anclas por nivel (trivial, low, medium, high).
- Clasificación en 19 categorías de tarea: information_seeking, reasoning, planning, editing, summarization, extraction, classification, translation, coding_debugging, math, data_analysis, writing, role_playing, advice_seeking, brainstorming, completion, action_execution, chat y other.
- Predicción binaria de `needs_tools`: detecta si la respuesta requiere información fresca o externa, ficheros o sistemas del usuario, o ejecución de código y acciones.
- Procesamiento multilingüe con cobertura de 138 idiomas en los datos de entrenamiento.
- Salida en una sola pasada de codificador sobre el primer mensaje del usuario, sin generación de texto.
- No soporta tool calling ni razonamiento multi-paso: su función es precisamente habilitar el enrutamiento hacia modelos que sí lo hacen.
- Capacidad especial: estimación de complejidad y de necesidad de herramientas como señales para políticas de enrutamiento.

## Casos de uso

- Enrutamiento de coste en gateways LLM: colocado delante de un pool de modelos, envía las peticiones triviales o de baja complejidad a un modelo pequeño o local y reserva el modelo grande para las de complejidad alta, reduciendo el gasto por token.
- Integración con LiteLLM Auto Router: el modelo puede servir como clasificador de ese enrutador mediante el proyecto s1d1-tantive, decidiendo en una sola pasada qué modelo atenderá cada petición.
- Filtrado previo de peticiones que requieren herramientas: la señal `needs_tools` permite desviar consultas que necesitan búsqueda web, acceso a ficheros o ejecución de código hacia agentes con herramientas, evitando intentos fallidos en modelos sin acceso externo.
- Clasificación de tickets de soporte: las 19 categorías de tarea permiten etiquetar automáticamente consultas entrantes (coding_debugging, math, summarization, etc.) para dirigirlas al equipo o al flujo adecuado.
- Enrutamiento en el borde o en navegador: la variante ONNX int8 compacta (175 MB) se ejecuta localmente en el navegador según la demo del autor, lo que permite clasificar sin enviar datos a un servidor.
- Despliegue en Apple Silicon: las variantes MLX de 8 bits (desde 62 MB en la versión tiny) permiten ejecutar el enrutador en portátiles Mac sin GPU dedicada.
- Monitorización y analítica de tráfico: registrar la distribución de complejidad y tareas de las consultas sirve para dimensionar la flota de modelos y detectar cambios en el perfil de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que cada repositorio de las variantes incluye sus medidas de validación, su acuerdo con el modelo completo y su latencia, pero no se proporcionan cifras concretas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en fp16 ocupa 649 MB, por lo que cabe holgadamente en cualquier GPU con más de 1 GB de memoria.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada es suficiente.
- Cabe en GPU de consumo: sí, en todas las GPU de consumo actuales e incluso en CPU. La variante ONNX int8 compacta ocupa 175 MB y la tiny 61 MB.
- Opciones de despliegue: transformers (PyTorch), MLX en Apple Silicon, ONNX Runtime en CPU, llama.cpp mediante los GGUF f16, Text Embeddings Inference (TEI) y vLLM, según indica el autor.
- Latencia y throughput estimados: no disponible en la información proporcionada; cada tarjeta de variante incluye sus propias cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| s1d1-router | 307 M | 1.024 tokens de entrenamiento (8.192 en la base) | Enrutamiento: complejidad, tarea y needs_tools | Apache-2.0 | Hugging Face, ONNX, MLX, GGUF |
| jhu-clsp/mmBERT-base | no disponible | 8.192 | Codificador multilingüe base | MIT | Hugging Face |
| s1d1-router tiny | no disponible (derivado de mmBERT-small, 6 capas) | no disponible | Misma función, menor tamaño | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo con otros enrutadores en la información proporcionada.

## Limitaciones y advertencias

- El modelo no predice de forma fiable el nivel `expert` de complejidad: esa categoría era demasiado rara en los datos de etiquetado y la escala efectiva se queda en cuatro anclas.
- Solo analiza el primer mensaje del usuario; no considera el historial de conversación ni el contexto multi-turno.
- La entrada de entrenamiento se limita a 1.024 tokens, aunque la arquitectura base admita 8.192; prompts más largos se truncan.
- El desequilibrio lingüístico es notable: el inglés representa el 61,1 % de los datos, por lo que el rendimiento en otros idiomas puede ser inferior.
- Las etiquetas provienen de un juez LLM, de modo que el modelo hereda los sesgos y errores de ese juez.
- La corrección del 25 de octubre de 2026 afecta a los ficheros ONNX int8 anteriores a esa fecha: en CPUs x86 sin VNNI daban puntuaciones erróneas y deben descargarse de nuevo.
- La API alojada en s1d1.qoo.gy conserva y anonimiza lo enviado para reentrenar el modelo; conviene leer sus términos antes de usarla con datos sensibles.
- Licencia Apache-2.0 para el modelo, con modelo base MIT; no se indican restricciones adicionales para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scombat/s1d1-router
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Demo en navegador: https://huggingface.co/spaces/scombat/s1d1-router-demo
- API alojada: https://s1d1.qoo.gy
- Repositorio s1d1-tantive: https://github.com/scombat/s1d1-tantive
- Variante compacta: https://huggingface.co/scombat/s1d1-router-6src-compact
- Variante small: https://huggingface.co/scombat/s1d1-router-6src-small
- Variante tiny: https://huggingface.co/scombat/s1d1-router-6src-tiny
- ONNX int8 full: https://huggingface.co/scombat/s1d1-router-6src-full-onnx-int8
- ONNX int8 compact: https://huggingface.co/scombat/s1d1-router-6src-compact-onnx-int8
- ONNX int8 small: https://huggingface.co/scombat/s1d1-router-6src-small-onnx-int8
- ONNX int8 tiny: https://huggingface.co/scombat/s1d1-router-6src-tiny-onnx-int8
- MLX 8-bit full: https://huggingface.co/scombat/s1d1-router-6src-full-mlx-8bit
- MLX 8-bit compact: https://huggingface.co/scombat/s1d1-router-6src-compact-mlx-8bit
- MLX 8-bit small: https://huggingface.co/scombat/s1d1-router-6src-small-mlx-8bit
- MLX 8-bit tiny: https://huggingface.co/scombat/s1d1-router-6src-tiny-mlx-8bit
- GGUF f16 full: https://huggingface.co/scombat/s1d1-router-6src-full-gguf-f16
- GGUF f16 small: https://huggingface.co/scombat/s1d1-router-6src-small-gguf-f16
