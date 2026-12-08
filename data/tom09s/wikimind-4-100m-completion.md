# Tom09S/wikimind-4-100M-completion

## Resumen

WikiMind 4 100M Completion es un modelo de lenguaje en francés de 101 millones de parámetros, entrenado desde cero por el desarrollador independiente Tom09S. No es un modelo instructivo ni conversacional: su única función es la compleción de texto, es decir, predecir el siguiente token o completar la palabra en curso, pensado para integrarse en editores como sugerencia de autocompletado (aceptable con la tecla TAB).

Arquitectónicamente sigue la familia Llama: decoder solo con RoPE, RMSNorm, SwiGLU, 12 capas, dimensión oculta de 768 y 12 cabezas de atención con 4 cabezas KV (GQA). El contexto es de solo 512 tokens y el vocabulario de 24.000 tokens usa SentencePiece BPE con respaldo en bytes.

Su relevancia es la de un modelo pequeño, ligero y de licencia abierta (CC BY-SA 4.0) que puede ejecutarse en CPU con latencias de decenas de milisegundos, lo que lo hace útil para autocompletado local sin GPU. No compite en razonamiento ni en seguimiento de instrucciones: es una pieza de infraestructura para sugerencias cortas en francés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder solo (familia Llama: RoPE, RMSNorm, SwiGLU, GQA) |
| Parámetros totales | 101.026.560 (101,0 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | GGUF desde F16 hasta IQ2_XXS (repositorio GGUF separado); pesos originales en fp16 |
| Idiomas soportados | francés (fr) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (fp16); GGUF en repositorio aparte |

Otros datos de arquitectura: 12 capas, dimensión oculta 768, 12 cabezas de atención y 4 cabezas KV, dimensión FFN 2304, vocabulario 24.000 (SentencePiece BPE con respaldo en bytes), embeddings ligados, RoPE theta 10000.0, token de inicio `<s>` (id 1) y token EOS/pad id 2.

## Arquitectura y entrenamiento

El modelo es un transformer decoder de 12 capas con atención multi-cabeza con consultas agrupadas (12 cabezas de atención, 4 cabezas KV), normalización RMSNorm, activación SwiGLU y embeddings de entrada/salida ligados. Usa RoPE con theta 10000.0 y un tokenizador SentencePiece BPE de 24.000 tokens con respaldo en bytes, lo que evita tokens desconocidos. El contexto máximo es de 512 tokens.

El entrenamiento se realizó desde cero en dos fases: primero sobre Wikipedia en francés y FineWeb-2 FR; después se continuó con Wikipedia FR limpia, FineWeb2-HQ, FineWeb-2 filtrado, el corpus French Instruct (excluyendo matemáticas y código) y prompts en francés de WildChat. Se aplicó una pérdida de *unlikelihood* contra las repeticiones, un detalle relevante porque el modelo es propenso a bucles en generación larga. No se menciona RLHF ni DPO; el ajuste es puramente de modelado de lenguaje con esa penalización anti-repetición.

## Capacidades

- Compleción de texto en francés: predice el siguiente token o completa la palabra en curso, orientado a sugerencias cortas en editores.
- Autocompletado de tipo "aceptar con TAB": el caso de uso principal declarado por el autor.
- Generación de texto corto y coherente a nivel local (frases y párrafos breves), con calidad decreciente en generaciones largas.
- Modelado de lenguaje puro: no sigue instrucciones, no mantiene diálogo ni razona de forma multi-paso.
- Sin soporte de tool calling ni function calling.
- Sin capacidades de agente, visión, audio ni modo de razonamiento (thinking).
- Monolingüe: solo francés; no se declara soporte multilingüe.

## Casos de uso

- Autocompletado en editores de texto en francés: el modelo sugiere la siguiente palabra o completa la palabra en curso con latencias de ~98 ms por sugerencia de 5 tokens en CPU de 4 hilos (GGUF Q4_K_M), adecuado para integración en IDE o procesadores de texto sin GPU.
- Sugerencia de siguiente palabra en campos de formulario o buscadores: dado el contexto de 512 tokens y la naturaleza de compleción, puede proponer continuaciones en cajas de búsqueda o entradas de texto libre en francés.
- Generación de borradores cortos y plantillas: útil para producir frases iniciales o continuaciones de una o dos líneas en herramientas de redacción, siempre con límite de longitud para evitar repeticiones.
- Prototipado e investigación de modelos pequeños: al ser entrenado desde cero y con pesos abiertos, sirve como base para experimentos de arquitectura, tokenización o ajuste fino en entornos con recursos limitados.
- Despliegue en dispositivos de borde o CPU: con cuantizaciones GGUF desde F16 hasta IQ2_XXS, puede ejecutarse en hardware modesto mediante llama.cpp u Ollama para tareas de compleción local.
- Filtrado y puntuación de texto en francés: la perplejidad del modelo (9,96 en Wikipedia FR, 15,50 en web F16) puede usarse como señal para detectar texto anómalo o de baja calidad en pipelines de datos.
- Educación y demostraciones: modelo pequeño y ligero para explicar el funcionamiento de un transformer decoder y el entrenamiento desde cero en charlas o cursos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre conjuntos de validación reservados durante el entrenamiento:

| Conjunto | Perplejidad | Token siguiente exacto (top-1) |
|---|---|---|
| Wikipedia FR | 9,96 | 51,9 % |
| Web FR (HQ) | 17,49 | 42,2 % |
| Web FR (filtrado) | 21,93 | 39,8 % |
| Prompts reales (WildChat FR) | 9,21 | 55,8 % |
| Conversación (French Instruct) | 6,95 | 56,2 % |

Mediciones adicionales del repositorio sobre 320 documentos web en francés no vistos:

| Medida | Valor |
|---|---|
| Perplejidad web (F16, llama.cpp) | 15,50 |
| Palabra siguiente exacta (274 casos, transformers fp32) | 19,3 % |
| Palabra siguiente exacta (274 casos, GGUF F16) | 19,3 % |
| Latencia de una sugerencia de 5 tokens (GGUF Q4_K_M, CPU 4 hilos) | 98 ms |

Test de compleción del entrenamiento (600 casos, generación glotona): palabra siguiente exacta 27,0 %. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo en fp16 ocupa ~202 MB de pesos; en cuantizaciones GGUF (Q4_K_M, IQ2_XXS) baja a decenas de MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; también funciona en CPU sin problema. No requiere A100 ni H100.
- Cabe en GPU consumer: sí, en todas las gamas actuales (RTX 3060, RTX 4090, etc.) e incluso en iGPU y dispositivos de borde.
- Opciones de despliegue: transformers (fp32/fp16), llama.cpp, Ollama y text-generation-inference (el repositorio declara compatibilidad con endpoints). El autor recomienda usar `tokenizer.model` con SentencePiece como en entrenamiento.
- Latencia y throughput: ~98 ms por sugerencia de 5 tokens con GGUF Q4_K_M en CPU de 4 hilos; en GPU la latencia será sensiblemente menor, aunque no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| WikiMind 4 100M Completion | 101 M | 512 | fr | CC BY-SA 4.0 | Compleción de texto |
| Modelos tipo TinyLlama / SmolLM (referencia de tamaño) | ~100 M–1,1 B | 2.048–8.192 | en (mayoritario) | Apache 2.0 / otras | LM generalista |
| Modelos pequeños instructivos en francés | variable | variable | fr | variable | Instrucción y chat |

No se dispone de datos de benchmarks comparativos directos en la información proporcionada. La comparación se limita a tamaño, contexto, idioma y licencia; no se han publicado resultados frente a alternativas concretas.

## Limitaciones y advertencias

- Modelo muy pequeño: se equivoca con frecuencia en datos factuales y carece de capacidad de instrucción o razonamiento.
- Diseñado para sugerencias cortas: en generación larga y glotona se repite (68 % de las generaciones de 96 tokens entran en bucle); usar penalización de repetición o limitar la longitud.
- Solo francés y contexto de 512 tokens, lo que limita tareas que requieran documentos largos o multilingüismo.
- Riesgo de reproducir sesgos y errores presentes en Wikipedia y en los datos web de entrenamiento.
- Licencia CC BY-SA 4.0 heredada de Wikipedia: implica obligaciones de atribución y compartir igual para obras derivadas; los demás conjuntos de datos tienen sus propias condiciones, que conviene revisar antes de uso comercial.
- No soporta tool calling, agentes ni modo de razonamiento; no debe emplearse en pipelines que esperen seguimiento de instrucciones.
- El primer token debe ser `<s>` (id 1); usar el tokenizador SentencePiece original para evitar discrepancias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tom09S/wikimind-4-100M-completion
- Repositorio de cuantizaciones GGUF: https://huggingface.co/Tom09S/wikimind-4-100M-completion-GGUF
- Dataset Wikipedia FR: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset FineWeb2-HQ: https://huggingface.co/datasets/epfml/FineWeb2-HQ
- Dataset French Instruct: https://huggingface.co/datasets/angeluriot/french_instruct
- Dataset WildChat-1M: https://huggingface.co/datasets/allenai/WildChat-1M
