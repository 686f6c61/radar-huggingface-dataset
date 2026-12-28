# VGribAI/Tensor-1.6-silicon-GGUF

## Resumen

Tensor 1.6 Silicon es un modelo de lenguaje conversacional en ingles de 125.858.560 parametros desarrollado por VGribAI. Se trata de un modelo pequeno orientado a generacion de texto y conversacion, construido sobre la arquitectura Qwen3 con vocabulario BPE propio de 32.768 tokens. Su proposito declarado es ofrecer respuestas conversacionales breves y adecuadas, evitando que un saludo derive en una respuesta excesivamente larga, pero manteniendo capacidad para respuestas extensas cuando la pregunta lo requiere.

El modelo se distribuye en dos formatos: un checkpoint completo en FP32 con pesos Safetensors (480,1 MiB) y esta release en GGUF para su uso con llama.cpp. La ventana de contexto es de 4.096 posiciones, aunque el ultimo ajuste supervisado utilizo secuencias de hasta 2.048 tokens. Esta ficha corresponde a la variante GGUF del modelo base `VGribAI/Tensor-1.6-silicon`.

Su relevancia radica en su tamano reducido (aproximadamente 126 millones de parametros), que permite ejecucion en CPU y en GPU de consumo, lo que lo hace adecuado para pruebas locales, prototipado y despliegues con recursos muy limitados. No obstante, sus resultados en benchmarks de conocimiento estan practicamente en el nivel del azar, por lo que debe tratarse como un modelo conversacional de proposito general limitado y no como un modelo de conocimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura Qwen3), 16 capas, ancho 768, feed-forward 2.048 |
| Parametros totales | 125.858.560 (embeddings de entrada y salida compartidos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 posiciones (ultimo fine-tune con secuencias de hasta 2.048 tokens) |
| Tipos de cuantizacion | GGUF (esta release); checkpoint base en FP32 Safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (esta release); Safetensors FP32 en el modelo base |
| Atencion | 6 cabezas de query, 2 cabezas key/value, tamano de cabeza 128 |
| Vocabulario | 32.768 tokens (BPE a nivel de byte) |
| Tamano del repo | 0,5 GB |
| Modelo base | VGribAI/Tensor-1.6-silicon |

## Arquitectura y entrenamiento

Tensor 1.6 Silicon emplea la arquitectura Qwen3 en configuracion decoder-only, con 16 capas, dimension de modelo de 768, ancho de feed-forward de 2.048, 6 cabezas de atencion de query y 2 cabezas key/value con tamano de cabeza 128. Los embeddings de entrada y salida estan compartidos. El vocabulario es un BPE a nivel de byte propio del autor, de 32.768 tokens. El modelo usa una plantilla de chat propia distinta del formato estandar de Qwen, con el token `<|endoftext|>` (ID 0) como fin de turno y como token de padding.

El entrenamiento consistio en un primer ajuste supervisado (SFT) con ejemplos en ingles de UltraData-SFT-2605 y SmolTalk2, cubriendo seguimiento de instrucciones, conocimiento general y codigo. Posteriormente se continuo desde esos pesos durante una epoca sobre 5.331 conversaciones: 2.400 de UltraChat 200k (preguntas y seguimientos), 1.150 de SmolTalk de instrucciones con restricciones, 850 de reescritura, 600 de resumen, 280 de conversaciones cotidianas y 51 saludos, presentaciones y despedidas escritas a mano. Solo las respuestas del asistente contribuyeron a la funcion de perdida, promediando la perdida sobre los tokens de respuesta de cada conversacion antes de promediar sobre el lote, de modo que una respuesta larga tuviera el mismo peso que una corta. El proceso duro 334 pasos de optimizador con una tasa de aprendizaje maxima de 6e-6. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en ingles, con respuestas breves para saludos y capacidad de extender la respuesta cuando la pregunta lo requiere.
- Seguimiento de instrucciones basicas, incluyendo instrucciones con restricciones.
- Reescritura y simplificacion de texto (aunque con fallos documentados en prompts cortos).
- Resumen de texto.
- Conversaciones cotidianas y mantenimiento de turnos multi-turno mediante la plantilla de chat incluida.
- Conocimiento general y codigo a nivel basico, segun los datos de entrenamiento (UltraData-SFT-2605 y SmolTalk2), sin garantia de calidad.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento (etiquetas think), vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Prototipado local en CPU: el modelo puede ejecutarse con PyTorch y Transformers en CPU, lo que permite probar rapidamente una plantilla de chat y un flujo conversacional basico sin GPU.
- Asistentes conversacionales de baja latencia en dispositivos con recursos limitados: con aproximadamente 126 millones de parametros, cabe en memoria de un portatil y responde en milisegundos, adecuado para demos y pruebas de concepto.
- Generacion de respuestas breves a saludos y preguntas simples: el ajuste incluyo 51 ejemplos de saludos, presentaciones y despedidas, por lo que es util como base para un bot de bienvenida o FAQ muy acotado.
- Reescritura y resumen de textos cortos en ingles: el entrenamiento incluyo tareas de reescritura (850 ejemplos) y resumen (600 ejemplos), aunque debe validarse la calidad antes de usarlo en produccion.
- Evaluacion y comparacion de pipelines de inferencia GGUF: al ser un modelo pequeno, sirve como banco de pruebas para medir throughput y latencia en llama.cpp o en servidores compatibles con la API de OpenAI (etiqueta `endpoints_compatible`).
- Educacion y experimentacion en aprendizaje automatico: su tamano y su checkpoint FP32 permiten estudiar el efecto del SFT, la plantilla de chat y el token de padding en un modelo manejable.
- Generacion de codigo basica en entornos de prueba: los datos de entrenamiento incluyen codigo, pero no se recomienda su uso en produccion sin revision y ejecucion en entorno seguro.

## Benchmarks y rendimiento

Resultados publicados por el autor con `lm-eval` 0.4.9 en modo zero-shot sobre una RTX 3090. El propio autor advierte que deben interpretarse como linea base local y no como comparacion con leaderboards.

| Benchmark | Tensor 1.6 Silicon | Tensor 1.5 Small | Gemma 3 270M IT |
|---|---:|---:|---:|
| MMLU (completo, 14.042 preguntas) | 24,24 % | 23,98 % | no disponible |
| MMLU-STEM (subconjunto de 200 preguntas) | 23,20 % | no disponible | 23,68 % |
| ARC-Easy (subconjunto de 200 preguntas) | 49,80 % | no disponible | no disponible |
| HellaSwag (subconjunto de 200 preguntas) | 33,60 % | no disponible | no disponible |

La linea base de azar de MMLU en cuatro opciones es del 25 %. El resultado del modelo en MMLU completo esta practicamente en ese nivel de azar, por lo que no debe considerarse una medida de conocimiento. ARC-Easy y HellaSwag se evaluaron sobre subconjuntos reducidos unicamente en Tensor; Gemma 3 270M IT no completo esas ejecuciones en la misma sesion.

## Requisitos de hardware

- VRAM estimada: en FP32 el checkpoint ocupa 480,1 MiB, por lo que la inferencia requiere aproximadamente 1 GB de memoria incluyendo activaciones y overhead. En cuantizaciones GGUF (Q8, Q4) el peso se reduce a decenas o centenares de MB, con requisitos de memoria proporcionalmente menores.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el autor evaluo en una RTX 3090, pero el modelo es sobredimensionado para esa GPU.
- GPU de consumo: cabe holgadamente en cualquier GPU de consumo actual (RTX 3060, RTX 4090, etc.) y tambien en CPU.
- Opciones de despliegue: llama.cpp (esta release GGUF), Transformers con PyTorch (checkpoint FP32), y servidores compatibles con la API de OpenAI segun la etiqueta `endpoints_compatible`. No se documenta compatibilidad con vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no se publican cifras de latencia ni de throughput. El autor menciona que el ejemplo de Python se ejecuta en CPU y que la evaluacion se hizo en una RTX 3090, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tensor 1.6 Silicon | 125,8 M | 4.096 | 24,24 % | no disponible | Hugging Face (GGUF y FP32) |
| Tensor 1.5 Small | no disponible | no disponible | 23,98 % | no disponible | Hugging Face |
| Gemma 3 270M IT | 270 M (aproximado, segun nombre) | no disponible | no disponible (MMLU-STEM: 23,68 %) | no disponible en la informacion | Hugging Face |

La comparativa se limita a los modelos que el autor incluye en su tabla de evaluacion. Tensor 1.6 Silicon mejora ligeramente a Tensor 1.5 Small en MMLU completo (24,24 % frente a 23,98 %) y queda ligeramente por debajo de Gemma 3 270M IT en el subconjunto MMLU-STEM (23,20 % frente a 23,68 %). No se dispone de datos suficientes para comparar con otros modelos de tamano similar.

## Limitaciones y advertencias

- Riesgo de alucinacion: el autor documenta que el modelo puede inventar un nombre para si mismo, repetir un parrafo o dar una respuesta segura pero incorrecta. Deben verificarse las afirmaciones factuales.
- Conocimiento limitado: el resultado en MMLU completo (24,24 %) esta practicamente en el nivel del azar (25 %), por lo que no debe usarse como fuente de conocimiento.
- Fallos en prompts cortos: en una prueba local, el modelo repitio una frase que se le pidio simplificar.
- Idioma: solo soporta ingles; no hay evidencia de capacidades multilingues.
- Contexto: la ventana es de 4.096 posiciones, pero el ultimo fine-tune uso secuencias de hasta 2.048 tokens, por lo que el rendimiento mas alla de esa longitud no esta garantizado.
- Licencia: no disponible en la informacion proporcionada; debe consultarse el repositorio antes de cualquier uso comercial.
- Formato de chat no estandar: usa una plantilla propia distinta del formato de Qwen; debe usarse la plantilla incluida y no la plantilla estandar de Qwen.
- Token de padding: `<|endoftext|>` (ID 0) actua como fin de turno y como padding; al procesar lotes debe pasarse la mascara de atencion.
- Codigo: aunque el entrenamiento incluye codigo, debe ejecutarse en un entorno seguro y revisarse antes de usarlo.
- Produccion: no se documentan garantias de robustez, seguridad ni evaluaciones de sesgo; no se recomienda su uso en produccion sin validacion adicional.

## Enlaces

- Repositorio GGUF: https://huggingface.co/VGribAI/Tensor-1.6-silicon-GGUF
- Modelo base (FP32 Safetensors): https://huggingface.co/VGribAI/Tensor-1.6-silicon
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
