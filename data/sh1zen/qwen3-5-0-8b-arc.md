# sh1zen/Qwen3.5-0.8B-ARC

## Resumen

Qwen3.5-0.8B-ARC es una variante experimental del modelo Qwen3.5-0.8B (Qwen Team) publicada por el usuario sh1zen en Hugging Face el 24 de diciembre de 2026. Introduce un mecanismo propietario denominado Adaptative Recurrent Cognition (ARC), un decodificador de profundidad adaptativa que decide, token a token, cuánta computación adicional aplicar cuando la predicción es incierta, reutilizando capas congeladas en lugar de ejecutar siempre la misma pasada.

Sobre los 24 bloques físicos del backbone original, el conversor LoopedARC asigna un segundo conjunto de ranuras de ejecución a las capas 8-19, de modo que el modelo queda descrito por 24 capas físicas y 36 ranuras lógicas con parámetros compartidos. Además se añade una memoria asociativa temporal en las capas 11, 15 y 19, se empaquetan las proyecciones de los bloques 20-23 y se conserva intacto el codificador de visión del modelo base, aunque la interfaz expuesta es únicamente de texto.

El interés de la ficha está en que ejemplifica una tendencia de 2026: modelos pequeños (873 millones de parámetros) que, en lugar de escalar en tamaño, incorporan cómputo condicional y rutas recurrentes para razonamiento a coste marginal bajo. No obstante, la información disponible procede íntegramente de la model card del autor y no incluye resultados de evaluación independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención lineal con compuertas + atención completa) con decodificador LoopARC; 24 capas físicas y 36 ranuras lógicas; depth adaptativo en 4 niveles |
| Parametros totales | 873.434.688 |
| Parametros activos | No es un MoE; el coste varía por token según el nivel de profundidad seleccionado |
| Longitud de contexto | no disponible (la model card indica que una respuesta incompleta o el agotamiento de contexto pueden truncar la contestación, pero no especifica el valor) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors bf16; no se publican GGUF ni cuantizaciones alternativas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, tamaño de repo 1,8 GB) |

## Arquitectura y entrenamiento

El punto de partida es el lanzamiento post-entrenado oficial de Qwen3.5-0.8B, cuyo decodificador tiene 24 capas organizadas en grupos de cuatro (tres capas de atención lineal con compuertas seguidas de una de atención completa), más un codificador de visión. El conversor offline de ARC verifica el SHA-256 del archivo de pesos de Qwen antes de cargarlo, mantiene sin cambios los pesos feed-forward de las capas 15 y 19 y conserva el codificador de visión completo, aunque el modelo resultante solo acepta prompts de texto.

Las modificaciones del decodificador son cuatro. Primero, el conversor LoopedARC duplica las ranuras de ejecución de las capas 8-19 con parámetros compartidos, permitiendo revistar sitios de atención concretos sin ejecutar la pasada completa de las 12 capas intermedias en cada token. Segundo, se empaquetan dos proyecciones de entrada en cada bloque feed-forward de las capas 20-23 y se integra la escala de normalización para resolverlas con una única operación matricial, con efectos de redondeo documentados por el autor. Tercero, se añade una memoria asociativa temporal en las capas 11, 15 y 19: cada sitio mantiene un historial causal propio que permite recuperar asociaciones previas durante la reproducción de atención y que expira al terminar la generación. Cuarto, la decodificación adaptativa elige entre cuatro niveles de trabajo; en los niveles superiores refina el último estado oculto con varias capas antes de seleccionar el token, y en los niveles 3 y 4 emplea CUDA graphs para reutilizar la secuencia de operaciones.

La generación es codiciosa y admite un prompt de texto sin padding por vez. El modo de pensamiento arranca en el nivel 4 de profundidad y la generación directa en el nivel 2; el controlador mide el margen entre los dos tokens mejor puntuados y el cambio relativo del estado oculto para decidir el nivel del siguiente token. La verificación opcional reintenta respuestas vacías, incompletas o con margen inferior a log(2), con un máximo de dos generaciones. Los pesos permanecen congelados durante toda la inferencia y la práctica offline: la adaptación se realiza en tablas de enrutamiento aprobadas, no mediante actualizaciones de pesos. No se documentan el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto autorregresiva con decodificación codiciosa y un único prompt de texto sin padding por llamada.
- Razonamiento opcional mediante el modo de pensamiento (`thinking=True`), que activa el nivel 4 de profundidad y cambia a refinamiento local al finalizar el razonamiento.
- Reintento verificado (`verify=True`) con control de margen logarítmico entre los dos tokens más probables.
- Memoria asociativa temporal en tres sitios de atención que permite recuperar asociaciones del historial de la generación en curso.
- Procesamiento de prompts conversacionales a través del método `model.chat(...)` del paquete personalizado.
- Capacidad de visión latente: el codificador de visión se conserva en los pesos, pero la interfaz expuesta solo acepta texto.
- No se documenta soporte de tool calling, function calling, agentes, capacidades multilingües ni modalidad de audio.

## Casos de uso

- Razonamiento de un solo turno con presupuesto computacional acotado: el modo de pensamiento arranca en nivel 4 y los niveles 3 y 4 aprovechan CUDA graphs, útil para tareas donde se quiere más cómputo en tokens difíciles sin pagar el coste en los fáciles.
- Extracción de características y clasificación de texto: el repositorio está etiquetado como `feature-extraction`, de modo que los estados ocultos de las 24 capas físicas pueden alimentar modelos de cabecera para etiquetado o recuperación.
- Despliegue en GPU de consumo: con 873 millones de parámetros en bf16 el peso ocupa aproximadamente 1,8 GB, lo que permite inferencia en tarjetas de 4-8 GB de VRAM y abre la puerta a prototipado local.
- Investigación sobre cómputo condicional: la arquitectura LoopARC de 36 ranuras lógicas sobre 24 capas físicas sirve como banco de pruebas para estudiar el equilibrio entre profundidad efectiva y latencia por token.
- Evaluación de recuperación de contexto en tareas de asociación: la memoria temporal en las capas 11, 15 y 19 está pensada para reutilizar asociaciones dentro de una misma generación, un escenario típico de tareas de copia o seguimiento de entidades.
- Integración como pieza conversacional ligera: el método `chat` y el formato de turnos permiten montar un asistente de turno único o de pocos turnos con verificación de respuestas incompletas, siempre que el contexto no sature.
- Pruebas comparativas de robustez: el reintento condicionado al margen logarítmico es un mecanismo medible, por lo que resulta útil para estudiar cómo afecta la verificación a la tasa de respuestas incompletas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GB en bf16 para los 873.434.688 parámetros, más estado de atención, memorias asociativas temporales y CUDA graphs. No se publica una estimación oficial ni valores de cuantización.
- GPU recomendadas: la model card exige CUDA para los niveles 3 y 4 de profundidad (CUDA graphs), por lo que se infiere una GPU NVIDIA; no se especifican modelos concretos ni si funciona en A100, H100 o RTX 4090.
- Cabe en GPU de consumo: por el tamaño del repo (1,8 GB) y el paradigma de ejecución, es razonable esperar que quepa en tarjetas de gama media (8 GB o superiores), pero no hay confirmación en la información disponible.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es el único download documentado; el repositorio no publica GGUF, ni soporte declarado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El autor afirma que los niveles 1 y 2 son más baratos que los superiores y que los niveles 3 y 4 reutilizan la secuencia de operaciones mediante CUDA graphs, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Arquitectura | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-ARC (sh1zen) | 873 M | no disponible | Apache 2.0 | LoopARC sobre Qwen3.5-0.8B, depth adaptativo | Hugging Face, 104 descargas, 0 likes |
| Qwen/Qwen3.5-0.8B | no disponible | no disponible | no disponible en la información | Transformer con atención lineal con compuertas + codificador de visión | Hugging Face (referenciado en la model card) |
| Otras variantes derivadas de Qwen3.5-0.8B | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación con datos es la documentada por el autor frente a su modelo base: ARC conserva el codificador de visión y los pesos feed-forward de las capas 15 y 19, duplica las ranuras de ejecución de las capas 8-19 con parámetros compartidos y añade memoria temporal y depth adaptativo. No hay mediciones comparativas publicadas.

## Limitaciones y advertencias

- Sin resultados de benchmarks ni evaluación independiente: las afirmaciones sobre ahorro computacional no están verificadas.
- Sesgos conocidos: no disponibles; no se documenta el dataset de entrenamiento ni ninguna evaluación de sesgos.
- Riesgo de alucinación: el modo de pensamiento y la decodificación adaptativa no incluyen un mecanismo explícito de verificación factual; el propio autor advierte de que la confianza puede favorecer una respuesta incorrecta.
- Longitud de contexto: no especificada; la documentación advierte de que una respuesta incompleta o el agotamiento de contexto pueden dejar la contestación sin cerrar.
- Restricciones de la interfaz: solo acepta un prompt de texto sin padding cada vez y usa decodificación codiciosa, sin muestreo configurable documentado.
- Código personalizado: exige `trust_remote_code=True` y revisar los archivos Python incluidos; el autor recomienda explícitamente revisar esos archivos antes de habilitarlo.
- Idiomas: no disponibles; no hay lista de idiomas soportados pese a derivar de un modelo de Qwen.
- Licencia: Apache 2.0, permisiva para uso comercial, pero el modelo hereda el régimen legal del modelo base Qwen3.5-0.8B, cuya licencia no figura en la información proporcionada.
- Madurez: fecha de creación 24 de diciembre de 2026, 104 descargas y 0 likes; el proyecto se presenta como una adaptación de investigación con conversor offline y rutas de práctica offline, no como un artefacto con soporte de producción.
- Redondeo por empaquetado: el autor documenta que las proyecciones combinadas de las capas 20-23 introducen efectos de redondeo numérico que deben consultarse en la sección correspondiente de la model card.
- Cabeza del repositorio: el repositorio mezcla las etiquetas `feature-extraction` y `text-generation` y el pipeline declarado es `text-generation`; conviene verificar qué cabecera de salida se expone realmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sh1zen/Qwen3.5-0.8B-ARC
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Página del autor: https://huggingface.co/sh1zen
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la búsqueda realizo.
