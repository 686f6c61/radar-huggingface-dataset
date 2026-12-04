# TreeLoys/MicroLLM-64M-ru-en

## Resumen

MicroLLM-64M-ru-en es un modelo de lenguaje bilingüe (ruso e inglés) de tipo decoder-only con arquitectura Transformer estilo Llama, desarrollado por TreeLoys. Con exactamente 67.108.864 parámetros (2²⁶), fue entrenado desde cero en una única GPU de consumo, una NVIDIA GeForce RTX 5070 con 12 GB de VRAM, empleando aproximadamente 14 horas de GPU en total. Es el tercer modelo de la micro-serie del autor, tras microRL-20M-TinyStories y microRL-20M-ru-en, y el primero de la serie capaz de responder preguntas en lugar de limitarse a continuar texto.

El modelo se presenta explícitamente como un artefacto de investigación y no como un asistente utilizable en producción. Habla ruso e inglés de forma gramatical, mantiene el formato de asistente y responde correctamente a preguntas simples en algunas ocasiones, pero carece de conocimiento factual fiable, no puede hacer aritmética y entra en bucles con decodificación greedy. Su interés radica en servir como línea base reproducible para experimentos con modelos pequeños y en demostrar que es posible entrenar un modelo bilingüe desde cero con recursos mínimos.

La relevancia actual del modelo es metodológica: documenta de forma transparente la mezcla de datos, el diseño del tokenizador y el proceso de entrenamiento completo en una sola GPU, lo que lo convierte en una referencia útil para investigadores que trabajan en el régimen de decenas de millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama |
| Parametros totales | 67.108.864 (2²⁶); 50,35 M sin embeddings |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | mixed-data-research-only (other) |
| Formato de pesos | safetensors (LlamaForCausalLM nativo) |

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only de 16 capas con tamaño oculto de 512, atención causal con RoPE (theta 10.000) y GQA con 8 cabezas de consulta de 64 dimensiones y 4 cabezas clave/valor. La FFN usa SwiGLU con dimensión intermedia de 1536, la normalización es RMSNorm (eps 1e-6) en configuración pre-norm, y los embeddings de entrada y salida están atados. El vocabulario es un BPE a nivel de byte de 32.735 tokens entrenado desde cero, con tokens especiales `<|endoftext|>` (0), `<|im_start|>` (1) y `<|im_end|>` (2). El tamaño se eligió para aterrizar exactamente en una potencia de dos: el vocabulario se dimensionó para que embeddings (16,76 M) más 16 bloques (3.146.752 cada uno) más la norma final sumen 2²⁶.

El entrenamiento se realizó desde cero con un bucle de PyTorch plano, sin frameworks de entrenamiento distribuido. Se tokenizaron localmente 44,1B tokens en total (37,7B de texto de preentrenamiento y 6,4B de diálogos), de los cuales el modelo vio 2,6B (un 6 %). El preentrenamiento consumió 2.000 millones de tokens con una mezcla de aproximadamente la mitad en ruso: Wikipedia rusa (20 %), FineWeb-2 ruso (20 %), FineWeb-Edu inglés (16 %), Cosmopedia sintético (14 %), Python de StarCoder (5+5 %), código de GitHub (4 %), Saiga (4 %), 4chan /pol/ (4 %), SmolTalk (3 %) y varios conjuntos de instrucciones rusas en texto plano (2+2+1 %). Las fuentes se muestrearon por peso en bloques barajados de 4M de tokens, manteniendo la mezcla constante. El ajuste por instrucciones consumió 0,62B tokens con la pérdida calculada solo sobre los tokens de asistente (máscara 1 en respuestas, 0 en turnos de sistema y usuario), descartando diálogos de más de 8192 tokens.

## Capacidades

- Generación de texto bilingüe ruso-inglés con gramática correcta en ambos idiomas.
- Conversación con formato de asistente mediante plantilla de chat con etiquetas de turno `<|im_start|>` y `<|im_end|>`.
- Respuesta a preguntas simples de forma correcta en algunas ocasiones.
- Continuación de texto y finalización de documentos.
- Generación de código básico (el modelo vio Python y código de GitHub durante el preentrenamiento).
- Seguimiento de instrucciones sencillas y formato de diálogo multi-turno.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso.
- No dispone de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Línea base para experimentos con modelos pequeños: sirve como referencia reproducible para comparar técnicas de tokenización, mezclas de datos o recetas de ajuste fino en el régimen de decenas de millones de parámetros, gracias a que el autor documenta el proceso completo.
- Estudio de tokenizadores bilingües: el vocabulario BPE de 32.735 tokens entrenado desde cero con énfasis en ruso permite analizar la eficiencia de codificación (3,4 caracteres de ruso y 4,4 de inglés por token) frente a tokenizadores multilingües grandes.
- Investigación sobre mezclas de datos: la mezcla de preentrenamiento documentada al detalle (proporciones, tamaños de corpus, muestreo por bloques) permite reproducir o alterar la receta y medir el efecto en bits por byte sobre texto ruso retenido.
- Evaluación de técnicas de ajuste por instrucciones con máscara de pérdida: el modelo entrena con pérdida solo sobre tokens de asistente, lo que lo hace útil para estudiar el efecto de esta técnica en modelos muy pequeños.
- Demostración educativa de entrenamiento desde cero: el hecho de que se entrene en una sola RTX 5070 de 12 GB en unas 14 horas de GPU lo convierte en un ejemplo práctico para cursos y talleres sobre entrenamiento de modelos de lenguaje.
- Experimentos de decodificación: dado que el modelo entra en bucles con decodificación greedy, es un caso de estudio para comparar estrategias de muestreo (temperatura 0,2-0,3, top-k 40) y su efecto en la diversidad y coherencia de la salida.

## Benchmarks y rendimiento

El autor reporta una única métrica de calidad: bits por byte sobre texto web ruso retenido.

| Modelo | Bits/byte (texto web ruso retenido) |
|---|---|
| MicroLLM-64M-ru-en | 0,749 |
| microRL-20M-ru-en | 0,811 |
| Qwen2.5-0.5B-Instruct | 0,672 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en safetensors ocupa aproximadamente 0,3 GB, por lo que cabe holgadamente en cualquier GPU de consumo con 4 GB o más.
- GPU recomendadas: cualquier GPU moderna; el propio autor lo entrenó en una RTX 5070 de 12 GB, y para inferencia basta con una GTX 1650, RTX 3050 o superior.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 4 GB de VRAM; incluso es viable en CPU para inferencia puntual.
- Opciones de despliegue: transformers (nativo, sin `trust_remote_code`), text-generation-inference (etiqueta `text-generation-inference` en el repo) y endpoints compatibles. No se documenta soporte explícito de llama.cpp, Ollama o vLLM en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Rendimiento (bits/byte en ruso) |
|---|---|---|---|---|---|
| MicroLLM-64M-ru-en | 67,1 M | 1024 | ru, en | mixed-data-research-only | 0,749 |
| microRL-20M-ru-en | 20 M (aprox.) | no disponible | ru, en | no disponible | 0,811 |
| Qwen2.5-0.5B-Instruct | 500 M (aprox.) | no disponible | multilingüe | no disponible | 0,672 |

La comparativa se limita a los datos aportados por el autor. MicroLLM-64M-ru-en mejora a su predecesor de 20M en bits por byte (0,749 frente a 0,811) pero queda por detrás de Qwen2.5-0.5B-Instruct (0,672), un modelo ocho veces mayor. No se dispone de datos de benchmarks estándar para establecer comparaciones adicionales.

## Limitaciones y advertencias

- Conocimiento factual prácticamente nulo: el modelo no es fiable para responder preguntas que requieran hechos concretos.
- Incapacidad para la aritmética: no puede realizar operaciones matemáticas de forma fiable.
- Bucles con decodificación greedy: el autor recomienda usar muestreo con temperatura 0,2-0,3 y top-k 40; con `do_sample=False` tiende a repetir frases.
- Ventana de contexto muy limitada: 1024 tokens, insuficiente para documentos largos o conversaciones extensas.
- Sesgos potenciales: el corpus de preentrenamiento incluye 4chan /pol/ (4 % de los tokens), lo que puede introducir sesgos y lenguaje tóxico; el autor no documenta mitigaciones.
- Riesgo de alucinación elevado por el tamaño reducido y la escasa cobertura de conocimiento.
- Licencia restrictiva: `mixed-data-research-only` (other), que limita el uso a investigación; no se especifican los términos exactos para uso comercial, por lo que debe consultarse al autor antes de cualquier despliegue productivo.
- Estado declarado por el autor: artefacto de investigación, no un asistente utilizable.
- Idiomas limitados a ruso e inglés; no se documenta soporte de castellano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TreeLoys/MicroLLM-64M-ru-en
- Modelo predecesor microRL-20M-ru-en: https://huggingface.co/TreeLoys/microRL-20M-ru-en
- Modelo predecesor microRL-20M-TinyStories: https://huggingface.co/TreeLoys/microRL-20M-TinyStories
- Paper de referencia (arxiv:2406.17557): https://arxiv.org/abs/2406.17557
- Paper de referencia (arxiv:2402.03599): https://arxiv.org/abs/2402.03599
