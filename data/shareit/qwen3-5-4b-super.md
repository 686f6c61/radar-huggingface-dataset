# shareit/Qwen3.5-4B-Super

## Resumen

Qwen3.5-4B-Super es un ajuste fino (finetune) del modelo multimodal Qwen/Qwen3.5-4B, publicado por el usuario shareit en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de 4.539.265.536 parámetros (aproximadamente 4,54 mil millones) orientado a tareas de image-text-to-text, razonamiento, generación de código y conversación, con soporte para modo de pensamiento (etiquetas think) según el quickstart de la model card.

El modelo se presenta como una mejora del modelo base mediante una técnica de entrenamiento no especificada que, según el autor, incrementa la media de 11 benchmarks evaluados localmente de 65,52 % a 66,80 % (+1,28 puntos porcentuales), con mejoras destacadas en GPQA Diamond (+4,04 pp), LiveCodeBench v6 (+3,43 pp) y HMMT 2025 (+3,33 pp), manteniendo capacidades multimodales, multilingües y de seguimiento de instrucciones.

Su relevancia radica en que ofrece un modelo multimodal de tamaño compacto (4B) con licencia permisiva y mejoras medibles en razonamiento y código, aunque con ligeras regresiones en MMLU-Pro, MMLU-Redux, Coding Classic y AI2D_TEST. El repositorio ocupa 9,1 GB y los pesos están en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (clase `Qwen3_5ForConditionalGeneration`), multimodal image-text-to-text; detalles internos no disponibles |
| Parametros totales | 4.539.265.536 (~4,54B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el quickstart usa bfloat16) |
| Idiomas soportados | no disponible (la model card reporta evaluación en MMMLU con 14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 9,1 GB |
| Modelo base | Qwen/Qwen3.5-4B |
| Pipeline | image-text-to-text |
| Libreria | transformers |

## Arquitectura y entrenamiento

La información disponible indica que Qwen3.5-4B-Super deriva de Qwen/Qwen3.5-4B mediante una "nueva técnica de entrenamiento" no detallada en la model card. La clase de modelo es `Qwen3_5ForConditionalGeneration`, lo que confirma una arquitectura de generación condicional multimodal (procesa texto e imágenes y genera texto). No se especifican el número de capas, dimensiones ocultas, mecanismo de atención ni si emplea atención lineal o decodificación especulativa.

Tampoco se detallan el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO u otras. El autor afirma que el entrenamiento está diseñado para preservar las capacidades previas del modelo base (multimodalidad, multilingüismo y seguimiento de instrucciones) con "olvido mínimo", y que las evaluaciones se realizaron con prompts, plantillas de chat, ajustes de decodificación y evaluadores locales deterministas idénticos para base y finetune. El quickstart muestra el uso de `apply_chat_template` con `enable_thinking=True`, lo que confirma soporte de modo de razonamiento con etiquetas think.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo de pensamiento explícito (etiquetas think, activable mediante `enable_thinking=True`).
- Generación y resolución de código: el quickstart incluye un ejemplo de implementación del algoritmo de Tarjan para componentes fuertemente conexas.
- Matemáticas: evaluado en HMMT 2025 (38,33 % en el finetune frente a 35,00 % del base).
- Conocimiento general y razonamiento científico: evaluado en MMLU-Pro, MMLU-Redux 2.0, C-Eval, SuperGPQA y GPQA Diamond.
- Capacidades multimodales de visión: pipeline image-text-to-text, evaluado en AI2D_TEST (79,00 % en el finetune frente a 80,70 % del base).
- Multilingüismo: evaluado en MMMLU con 14 idiomas (67,00 % en el finetune frente a 65,64 % del base).
- Seguimiento de instrucciones: evaluado en IFEval Prompt-Strict (82,62 % en el finetune frente a 82,07 % del base).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente de programación en local: el modelo puede generar funciones y resolver problemas de código (LiveCodeBench v6: 41,14 %; HumanEval: 82,9 % Pass@1) y ejecutarse en GPUs de consumo con cuantización, lo que lo hace adecuado para entornos de desarrollo sin conexión o con requisitos de privacidad.
- Tutoría de matemáticas y ciencias: con modo de pensamiento activado, puede desglosar problemas de competición (HMMT 2025: 38,33 %) y preguntas científicas de nivel avanzado (GPQA Diamond: 67,17 %), útil en plataformas educativas que necesitan explicaciones paso a paso.
- Análisis de documentos con imágenes: al ser un modelo image-text-to-text, puede extraer información de diagramas, gráficos y figuras científicas; su rendimiento en AI2D_TEST (79,00 %) lo hace viable para tareas de comprensión de diagramas en contextos educativos o técnicos.
- Atención al cliente multilingüe: con evaluación en 14 idiomas (MMMLU: 67,00 %) y buen seguimiento de instrucciones (IFEval: 82,62 %), puede gestionar conversaciones multi-turno en varios idiomas, aunque la longitud de contexto no está documentada.
- Clasificación y respuesta a instrucciones estructuradas: su puntuación en IFEval Prompt-Strict permite usarlo en pipelines que requieren formatos de salida estrictos, como extracción de datos o generación de informes con plantillas.
- Prototipado de asistentes multimodales en investigación: al ser un finetune con licencia Apache 2.0 y tamaño 4B, es adecuado para experimentación académica en visión-lenguaje y razonamiento, con coste de cómputo moderado.
- Evaluación comparativa de técnicas de ajuste fino: el modelo documenta mejoras y regresiones frente al base en 11 benchmarks, lo que lo convierte en un caso de estudio útil para investigar métodos de entrenamiento que preserven capacidades.

## Benchmarks y rendimiento

Los resultados provienen de la evaluación local del autor con harness idéntico para base y finetune. La columna "Model Card (Ref)" recoge las cifras de referencia de la model card del modelo base Qwen/Qwen3.5-4B.

| Benchmark | Model Card (Ref) | Base Qwen3.5-4B | Qwen3.5-4B-Super | Mejora |
|---|---|---|---|---|
| MMLU-Pro | 79,1 % | 74,64 % | 74,21 % | -0,43 pp |
| MMLU-Redux 2.0 | 88,8 % | 85,67 % | 85,53 % | -0,14 pp |
| C-Eval (val) | 85,1 % | 75,41 % | 77,93 % | +2,52 pp |
| SuperGPQA | 52,9 % | 44,20 % | 45,40 % | +1,20 pp |
| GPQA Diamond (Full 198) | 76,2 % | 63,13 % | 67,17 % | +4,04 pp |
| IFEval Prompt-Strict (Full 541) | 89,8 % | 82,07 % | 82,62 % | +0,55 pp |
| LiveCodeBench v6 (sandbox local) | 55,8 % | 37,71 % | 41,14 % | +3,43 pp |
| Coding Classic (HumanEval + MBPP Pass@1) | — | 76,57 % | 76,48 % | -0,09 pp (HE: 82,3 %→82,9 %; MBPP: 70,8 %→70,0 %) |
| HMMT 2025 (Feb + Nov) | 75,4 % (74,0/76,8) | 35,00 % | 38,33 % | +3,33 pp (Feb: 36,7 %→31,7 %; Nov: 33,3 %→45,0 %) |
| MMMLU (14 idiomas) | 76,1 % | 65,64 % | 67,00 % | +1,36 pp |
| AI2D_TEST (visión multimodal) | 89,6 % | 80,70 % | 79,00 % | -1,70 pp |
| Media general (11 benchmarks) | — | 65,52 % | 66,80 % | +1,28 pp |

Mejora en 7 de 11 benchmarks; regresiones en MMLU-Pro, MMLU-Redux 2.0, Coding Classic y AI2D_TEST. No se han publicado resultados de benchmarks adicionales fuera de los indicados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Como referencia orientativa basada en el tamaño de parámetros (4,54B): en bfloat16 (el quickstart usa `torch_dtype=torch.bfloat16`) los pesos ocupan aproximadamente 9,1 GB, por lo que se necesitarían del orden de 10-12 GB de VRAM incluyendo overhead de activaciones y caché KV; en cuantización de 8 bits rondaría 5-6 GB y en 4 bits unos 3-4 GB. Estos valores son estimaciones y no cifras oficiales.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo? No confirmado por el autor; por tamaño, un modelo de 4,5B en bfloat16 requiere GPUs con 12 GB o más de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) según la estimación anterior.
- Opciones de despliegue: la model card solo documenta el uso con la librería `transformers` (`AutoTokenizer` y `Qwen3_5ForConditionalGeneration`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

La información disponible solo permite comparar con el modelo base del que deriva. No se dispone de datos de otros modelos comparables de la misma categoría.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Media 11 benchmarks |
|---|---|---|---|---|---|
| Qwen3.5-4B-Super | ~4,54B | no disponible | Apache 2.0 | Hugging Face (shareit) | 66,80 % |
| Qwen/Qwen3.5-4B (base) | ~4,54B (según derivación) | no disponible | Apache 2.0 | Hugging Face (Qwen) | 65,52 % |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Qwen3.5-4B, hereda los sesgos del modelo base, que no se documentan en la ficha.
- Riesgo de alucinación: no se reportan tasas de alucinación; como todo modelo de lenguaje, es susceptible de generar contenido incorrecto, especialmente en dominios no cubiertos por los benchmarks.
- Regresiones respecto al base: MMLU-Pro (-0,43 pp), MMLU-Redux 2.0 (-0,14 pp), Coding Classic (-0,09 pp) y AI2D_TEST (-1,70 pp), esta última relevante para tareas de visión. HMMT 2025 muestra alta varianza entre ediciones (Feb: -5,0 pp; Nov: +11,7 pp).
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada; los idiomas soportados no se enumeran, aunque se evalúa en 14 idiomas vía MMMLU.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no se indican restricciones adicionales.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, está publicado por un usuario no verificado (shareit) y la técnica de entrenamiento no se detalla; las evaluaciones son locales y autoinformadas, no verificadas de forma independiente. No se publican pesos cuantizados (GGUF) ni integración documentada con servidores de inferencia.
- La búsqueda web no devolvió información relacionada con el modelo: los resultados corresponden a la aplicación SHAREit de transferencia de archivos, sin relación con este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/shareit/Qwen3.5-4B-Super
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Resultados de búsqueda web: sin enlaces relevantes al modelo (los resultados corresponden a la aplicación SHAREit de transferencia de archivos: https://shareit.en.softonic.com/, https://web.ushareit.com/, https://pc.ushareit.com/, https://play.google.com/store/apps/details?id=com.lenovo.anyshare.gps).
