# prashillllllllllll/aethel-gaze-TIA

## Resumen

AethelGaze-TIA es un modelo de lenguaje experimental de tipo decoder-only Transformer, publicado por el usuario prashillllllllllll en Hugging Face bajo licencia Apache 2.0. Se trata de un baseline pequeno, con 17.037.312 parametros, 6 capas, tamano oculto de 384 y 6 cabezas de atencion, disenado para explorar el entrenamiento de un modelo bilingue ingles-marathi con un tokenizador Byte-Level BPE de 16.384 tokens.

El modelo se entreno durante 35.327 pasos en 2 GPU NVIDIA Tesla T4, procesando 570.605.568 tokens en una ejecucion extendida, con una mejor perdida de validacion de 2,7025 en el paso 31.000. Su ventana de contexto es muy reducida (256 tokens), lo que lo situa en la categoria de modelos de investigacion y prototipado, no de uso en produccion.

Su relevancia actual es limitada pero util como referencia reproducible: incluye tokenizador exacto, checkpoints, informes de entrenamiento y un manifiesto SHA-256 de integridad de ficheros, lo que facilita auditar el proceso. No obstante, el propio autor advierte de que no ha recibido ajuste por instrucciones y de que la procedencia y los permisos de redistribucion de los datos de entrenamiento estan pendientes de revision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parametros totales | 17.037.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles y marathi |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos PyTorch (carpetas `weights/` y `checkpoints/`); no se indica safetensors ni GGUF |
| Capas | 6 |
| Tamano oculto | 384 |
| Cabezas de atencion | 6 |
| Vocabulario | 16.384 |
| Tokenizador | Byte-Level BPE |
| Embeddings atados | Si |
| Pasos de entrenamiento | 35.327 |
| Tokens procesados | 570.605.568 |
| Mejor perdida de validacion | 2,702546864748001 (paso 31.000) |
| Hardware de entrenamiento | 2 x NVIDIA Tesla T4 |
| Tamano del repositorio | 5,0 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Transformer decoder-only clasica, con 6 capas, dimension oculta de 384, 6 cabezas de atencion y embeddings atados entre la capa de entrada y la de salida. El vocabulario es de 16.384 tokens generados mediante un tokenizador Byte-Level BPE, lo que permite cubrir texto en ingles y marathi sin un vocabulario excesivamente grande para un modelo de este tamano.

El entrenamiento se llevo a cabo en 2 GPU NVIDIA Tesla T4 durante 35.327 pasos, procesando 570.605.568 tokens en la ejecucion extendida. El mejor checkpoint se selecciono en el paso 31.000, con una perdida de validacion de 2,7025. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion por preferencias; se trata de un modelo base sin ajuste por instrucciones. Tampoco se detalla la composicion del dataset ni innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva en ingles y marathi, limitada a secuencias de hasta 256 tokens.
- Modelado de lenguaje base: continuacion de texto y estimacion de probabilidad de secuencias.
- Capacidad multilingue limitada a los dos idiomas indicados (ingles y marathi).
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso.
- No dispone de modo de pensamiento (thinking mode), vision, audio ni otras modalidades.
- No ha sido ajustado por instrucciones, por lo que no es fiable como asistente conversacional.

## Casos de uso

- Investigacion academica sobre modelos bilingues de bajo coste: el modelo sirve como baseline reproducible para comparar tecnicas de tokenizacion BPE en ingles y marathi con un presupuesto de 2 GPU T4.
- Experimentos de continuacion de texto en marathi: con 16.384 tokens de vocabulario y contexto de 256 tokens, es adecuado para probar generacion de frases cortas o completar titulares y parrafos breves en ese idioma.
- Validacion de pipelines de entrenamiento: los informes, checkpoints y el manifiesto SHA-256 permiten verificar la integridad de un flujo completo de entrenamiento desde cero.
- Docencia sobre arquitecturas Transformer: con 6 capas y 384 dimensiones ocultas, el modelo es lo bastante pequeno para inspeccionar pesos y activaciones en un curso practico.
- Pruebas de tokenizadores Byte-Level BPE: el `tokenizer.json` exacto permite evaluar la eficiencia de compresion en ingles y marathi frente a otros tokenizadores.
- Prototipado de sistemas de autocompletado muy acotados: en escenarios donde solo se necesitan sugerencias de hasta 256 tokens y no se requiere razonamiento ni codigo, puede integrarse como componente de prueba.
- Generacion de datos sinteticos de baja calidad para experimentos preliminares de destilacion o aumento de datos, siempre que se filtre y revise la salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato numerico de rendimiento es la perdida de validacion de 2,702546864748001 en el paso 31.000, que el propio autor indica que no constituye un benchmark final.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 68 MB solo para pesos (17 M de parametros x 4 bytes), mas overhead de activaciones; cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en fp16/bf16: aproximadamente 34 MB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; el modelo se entreno en 2 x Tesla T4, por lo que hardware muy inferior es suficiente para inferencia.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: al ser pesos PyTorch, es directamente cargable con la libreria `transformers`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y no se distribuyen pesos GGUF.
- Latencia y throughput estimados: no disponibles; con 17 M de parametros y contexto de 256 tokens se espera una latencia muy baja en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AethelGaze-TIA | 17,0 M | 256 | Ingles, marathi | Apache 2.0 | Hugging Face (repo publico) |
| GPT-2 small | 124 M | 1.024 | Ingles | MIT | Hugging Face |
| TinyLlama-1.1B | 1.100 M | 2.048 | Ingles (multilingue parcial) | Apache 2.0 | Hugging Face |
| SmolLM-135M | 135 M | 2.048 | Ingles | Apache 2.0 | Hugging Face |

La comparativa es orientativa: AethelGaze-TIA es entre 7 y 65 veces mas pequeno que los modelos de referencia, con un contexto 4 a 8 veces menor, pero cubre marathi de forma explicita, algo que GPT-2 small y SmolLM-135M no garantizan. No se dispone de benchmarks comparativos publicados para AethelGaze-TIA.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no debe usarse como asistente conversacional ni para responder preguntas de forma fiable.
- Ventana de contexto de solo 256 tokens: impide tareas que requieran documentos largos, historiales de conversacion extensos o razonamiento multi-paso.
- El autor declara explicitamente que no ha sido entrenado con repositorios de programacion aprobados y que no esta establecido como modelo fiable de QA, programacion o razonamiento.
- La perdida de validacion reportada no es un benchmark final y no permite inferir calidad en tareas downstream.
- Procedencia de los datos de entrenamiento y permisos de redistribucion pendientes de revision: existe riesgo legal si se usa en produccion sin auditar el dataset.
- Sesgos conocidos: no documentados; al entrenarse en un corpus no descrito, no se pueden evaluar sesgos de genero, etnicos o culturales.
- Riesgo de alucinacion: alto en un modelo de 17 M de parametros sin alineacion; las salidas deben tratarse como texto plausible, no como hechos verificados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la incertidumbre sobre los datos de entrenamiento puede afectar a la redistribucion del modelo.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validacion externa.
- No se distribuyen pesos en formatos optimizados (GGUF, safetensors declarado) ni cuantizaciones, lo que limita su despliegue en herramientas estandar de inferencia local.

## Enlaces

- Hugging Face: https://huggingface.co/prashillllllllllll/aethel-gaze-TIA
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
