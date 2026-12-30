# SurviveANDcraft/tinystories-12m-v0.1

## Resumen

TinyStories 12M (v0.1) es un modelo de lenguaje de 12,36 millones de parámetros desarrollado por el usuario SurviveANDcraft y publicado en Hugging Face bajo licencia Apache-2.0. Se trata de un transformer decoder-only entrenado desde cero sobre el conjunto de datos TinyStories, formado por cuentos infantiles cortos en inglés generados sintéticamente. El modelo está diseñado exclusivamente para generar texto narrativo sencillo en inglés, no para seguir instrucciones ni para mantener conversaciones.

La relevancia de este lanzamiento radica en su eficiencia: con apenas 12,36M de parámetros obtiene una métrica de 0,5140 bits por byte en una evaluación de historias retenidas, superando a ocho de los nueve modelos públicos de TinyStories comparados, incluidos modelos entre 2 y 9 veces más grandes como llama2.c stories42M (41,7M) o TinyStories-33M (68,5M). El modelo utiliza un tokenizador BPE a nivel de byte con 4.096 tokens y una ventana de contexto de 512 tokens.

Se trata de un lanzamiento temprano de una serie pública de modelos pequeños orientados a maximizar el rendimiento por parámetro. Su autor documenta de forma detallada la metodología de evaluación, las ablaciones realizadas y el proceso de entrenamiento, lo que convierte al modelo en un caso de estudio útil para investigadores interesados en entrenamiento eficiente de modelos de lenguaje a pequeña escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (14 capas, ancho 256, 8 cabezas de atencion, SwiGLU MLP, RoPE, embeddings de entrada y salida ligados) |
| Parametros totales | 12.358.269 (1.048.576 en los embeddings) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (el autor no documenta cuantizaciones especificas; los pesos se distribuyen en safetensors en precision completa) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (los datos de entrenamiento TinyStories estan bajo CDLA-Sharing-1.0) |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 14 capas, dimensión de modelo de 256, 8 cabezas de atención, MLP con activación SwiGLU, codificación posicional rotatoria (RoPE) y embeddings de entrada y salida compartidos. Incorpora varias modificaciones arquitectónicas validadas mediante ablaciones por el autor: una cabeza de copia (copy head) que aplica atención sobre el texto previo para copiar tokens ya usados, a menudo nombres propios; normalización QK (QK-norm); residual de valores (value residual), donde cada capa ve también los valores de atención de la primera capa; XSA, que elimina de la salida de atención la parte que repite el valor del propio token; y una puerta de salida de atención por cabeza. El tokenizador es un BPE a nivel de byte con 4.096 tokens entrenado sobre las historias de entrenamiento.

El entrenamiento se realizó sobre las particiones de entrenamiento de TinyStories (tanto la versión original como la generada únicamente con GPT-4), eliminando duplicados exactos y cualquier historia de validación o casi-duplicado con solapamiento de 13-gramas, lo que deja 3,57 millones de historias y 713 millones de tokens. El modelo procesó 6,86 mil millones de tokens, aproximadamente 9,6 pasadas sobre los datos, con lotes de 65.536 tokens de secuencias de 512 tokens y atención restringida dentro de cada historia. Se empleó el optimizador Muon (lr 0,01, weight decay 0,02) para las matrices de pesos y AdamW (0,03) para embeddings y gains, con un calentamiento corto, tasa constante y una decodificación raíz cuadrada del 30 % hasta cero. El cómputo total fue de aproximadamente 5,8e17 FLOPs, repartidos entre una NVIDIA H100 (primeros 4,8B de tokens en 66 minutos) y una RTX 3060 de portátil (últimos 2,06B de tokens en 6,4 horas).

## Capacidades

- Generación de cuentos infantiles cortos y sencillos en inglés, con el vocabulario y el estilo propios de TinyStories.
- Continuación de texto a partir de una frase inicial o un comienzo de historia.
- Gestión de nombres propios y referencias repetidas gracias a la cabeza de copia (copy head).
- Soporte de generación con control de temperatura y otras muestras estocásticas (parámetro `temperature` en la función `generate`).
- Capacidad limitada de mantener coherencia narrativa a lo largo de unas pocas frases.
- No dispone de modo de razonamiento, visión, audio, tool calling, function calling ni capacidades de agente.
- No es un modelo de chat ni de seguimiento de instrucciones.

## Casos de uso

- Generación de cuentos infantiles para aplicaciones educativas: el modelo puede generar historias breves y gramaticalmente correctas en inglés con vocabulario infantil, útil como generador de material de lectura para niños pequeños o para investigación educativa.
- Creación de conjuntos de datos sintéticos en inglés sencillo: al ser un modelo pequeño y rápido, puede generar grandes volúmenes de historias cortas para aumentar datasets de entrenamiento de modelos más pequeños.
- Investigación sobre entrenamiento eficiente de modelos de lenguaje: el modelo sirve como referencia reproductible para estudiar cómo optimizaciones arquitectónicas (QK-norm, value residual, XSA) afectan al rendimiento con cómputo muy limitado.
- Experimentos de cuantización y destilación: con 12,36M de parámetros y 512 tokens de contexto, es un banco de pruebas ideal para probar técnicas de compresión y cuantización en un espacio computacional asequible.
- Filtrado de contenido en inglés sencillo: puede utilizarse para puntuar la simplicidad y coherencia de frases en inglés, ayudando a clasificar contenido adecuado para lectores jóvenes.
- Pruebas de pipelines de despliegue en CPU: el modelo corre con holgura en CPU de portátil, por lo que es adecuado para validar flujos de inferencia local con llama.cpp o scripts de PyTorch antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Modelo | Autor | Parámetros (× este) | Bits por byte | Diferencia respecto a este [IC 95 %] | Veredicto |
|---|---|---|---|---|---|
| Este modelo | SurviveANDcraft | 12,36M | 0,5140 | — | — |
| llama2.c stories110M | Karpathy | 109,5M (8,9×) | 0,4808 | +6,91 % [+6,66, +7,16] | El suyo mejor |
| llama2.c stories42M | Karpathy | 41,7M (3,4×) | 0,5179 | −0,77 % [−0,95, −0,59] | El nuestro mejor |
| TinyStories-30M | Privoid | 29,9M (2,4×) | 0,5539 | −7,22 % [−7,40, −7,04] | El nuestro mejor |
| TinyStories-33M | Microsoft | 68,5M (5,5×) | 0,5721 | −10,15 % [−10,39, −9,93] | El nuestro mejor |
| llama2.c stories15M | Karpathy | 15,2M (1,2×) | 0,5774 | −10,99 % [−11,18, −10,79] | El nuestro mejor |
| TinyStories-28M | Microsoft | 52,0M (4,2×) | 0,5794 | −11,30 % [−11,52, −11,07] | El nuestro mejor |
| llama2-25.6m | delphi-suite | 25,3M (2,0×) | 0,5862 | −12,32 % [−13,91, −10,80] | El nuestro mejor |
| llama2-12.8m | delphi-suite | 14,6M (1,2×) | 0,5988 | −14,17 % [−15,57, −12,83] | El nuestro mejor |
| TinyStories-8M | Microsoft | 19,7M (1,6×) | 0,6515 | −21,11 % [−21,35, −20,86] | El nuestro mejor |

La métrica es bits por byte (menor es mejor), calculada como el log-likelihood negativo total de una historia en bits dividido entre su longitud en bytes UTF-8. Las historias se puntuaron individualmente desde el token de inicio del modelo, sin contexto adicional. La evaluación se realizó sobre 2.148 historias "limpias" de validación de TinyStories: se dividió el conjunto de validación oficial en mitades de desarrollo y prueba, se eliminaron las historias (y casi-duplicados) que aparecían en los datos de entrenamiento de los modelos comparados, y se puntuaron las historias de desarrollo que ningún modelo comparado vio. Los intervalos de confianza del 95 % provienen de 4.000 remuestreos. En la mitad completa de desarrollo, que incluye historias de entrenamiento de otros modelos, la comparativa no es justa: por ejemplo, llama2.c 42M obtiene 0,3955 frente a 0,4197 de este modelo. El modelo se entrenó en una única ejecución (semilla 0); el ruido entre ejecuciones a este tamaño fue de aproximadamente el 0,05 %.

## Requisitos de hardware

- VRAM estimada para inferencia: en precisión completa (fp32) los 12,36M de parámetros ocupan aproximadamente 50 MB; en fp16/bf16 unos 25 MB; con cuantización a 8 bits unos 12 MB. El modelo completo cabe holgadamente en memoria de cualquier dispositivo actual.
- GPU recomendadas: no requiere GPU; funciona en CPU de portátil por defecto. Para entrenamiento o experimentos se utilizaron una NVIDIA H100 y una RTX 3060 de portátil.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090, e incluso GPUs integradas) y también en CPU.
- Opciones de despliegue: el autor proporciona un script `inference.py` basado en PyTorch y safetensors, con carga en CPU por defecto y posibilidad de cargar en CUDA (`load("cuda")`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, aunque al tratarse de un transformer estándar en safetensors podría convertirse a GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la documentación; el autor indica que "corre cómodamente en la CPU de un portátil", pero no publica cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Bits/byte (evaluación del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (TinyStories 12M v0.1) | 12,36M | 512 tokens | 0,5140 | Apache-2.0 | Hugging Face |
| llama2.c stories42M (Karpathy) | 41,7M | 512 tokens (original) | 0,5179 | MIT (código y pesos de llama2.c) | Repositorio llama2.c y Hugging Face |
| TinyStories-33M (Microsoft) | 68,5M | 512 tokens | 0,5721 | MIT | Hugging Face |
| llama2.c stories15M (Karpathy) | 15,2M | 512 tokens (original) | 0,5774 | MIT | Repositorio llama2.c |
| TinyStories-8M (Microsoft) | 19,7M | 512 tokens | 0,6515 | MIT | Hugging Face |

La comparativa se basa en la evaluación publicada por el autor de este modelo, que puntuó todos los modelos con la misma metodología sobre 2.148 historias limpias de validación. Los contextos de los modelos comparados corresponden a las especificaciones publicadas de cada proyecto; el autor no detalla el contexto exacto usado en la comparativa.

## Limitaciones y advertencias

- Sesgos: TinyStories fue generado por GPT-3.5 y GPT-4, por lo que el modelo hereda el estilo y los sesgos de esos modelos generadores.
- Riesgo de alucinación: el modelo no tiene conocimiento del mundo más allá de las historias de TinyStories; puede contradecirse, repetirse o perder el hilo narrativo, según reconoce su propio autor.
- Limitaciones de contexto e idioma: solo genera inglés y con una ventana de 512 tokens; no admite instrucciones, conversaciones ni tareas fuera de la generación de cuentos sencillos.
- Restricciones de licencia: los pesos y el código son Apache-2.0, pero los datos de entrenamiento TinyStories están bajo CDLA-Sharing-1.0, lo que puede condicionar la distribución de datos derivados o de nuevos modelos entrenados sobre ellos.
- Caveats de producción: no es un chatbot ni un modelo de seguimiento de instrucciones; no debe usarse para tareas de razonamiento, código, matemáticas o diálogo. La evaluación se hizo con una única ejecución (semilla 0) y sin datos de benchmarks estándar como MMLU o HumanEval, por lo que las cifras son específicas del benchmark narrativo del autor.
- El repositorio tiene 0 descargas y fue creado el 30 de diciembre de 2026, por lo que se trata de un lanzamiento muy reciente, con poca validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SurviveANDcraft/tinystories-12m-v0.1
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper TinyStories (Eldan y Li, 2023): https://arxiv.org/abs/2305.07759
- Modelos llama2.c de Karpathy: https://github.com/karpathy/llama2.c
- Modelos TinyStories de Microsoft: https://huggingface.co/roneneldan/TinyStories-33M
- Optimizador Muon: https://github.com/KellerJordan/Muon
