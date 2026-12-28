# turkishai/ufakzeka-1-base

## Resumen

ufakzeka-1-base es un modelo de lenguaje en turco de 182,5 millones de parámetros (151 millones sin contar los embeddings) entrenado desde cero por ufak AI sobre 13.500 millones de tokens de texto con licencias abiertas. Se distribuye como un `Qwen3ForCausalLM` estándar, sin código personalizado, con una ventana de contexto de 4.096 tokens y vocabulario de 40.960 entradas entrenado específicamente en turco.

El modelo es un checkpoint base: no ha recibido ajuste por instrucciones, por lo que su comportamiento es de continuación de texto y no de seguimiento de peticiones. Está pensado como punto de partida para preentrenamiento continuado, ajuste fino e investigación. Para uso conversacional, el autor remite a la variante `ufakai/ufakzeka-1`.

Su relevancia radica en la eficiencia: con una quinta parte de los parámetros de los modelos turcos de referencia (kanarya-750m y turkish-gpt2-large), queda a menos de tres puntos en HellaSwag, ARC-easy y XCOPA, los supera en ARC-challenge y Belebele y supera a Qwen2.5-0.5B en todas las tareas salvo Belebele.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Qwen3ForCausalLM`), 24 capas, d_model 768, 12 cabezas de atención con 4 cabezas KV (GQA), MLP SwiGLU de 2048, RoPE theta 100k, QK-norm, embeddings atados, pre-RMSNorm |
| Parametros totales | 182.492.928 (151M sin embeddings, según la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors en precisión completa) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

La arquitectura sigue el diseño de Qwen3 para modelos pequeños: 24 capas con dimensión de modelo 768, 12 cabezas de atención y 4 cabezas KV mediante GQA, MLP SwiGLU con dimensión intermedia 2048, RoPE con theta 100k, normalización QK, embeddings atados y pre-RMSNorm. El vocabulario es de 40.960 entradas, con un tokenizador BPE a nivel de bytes entrenado en turco que rinde 1,77 tokens por palabra y separa los dígitos uno a uno.

El preentrenamiento se realizó en tres fases, cada una de ellas en una única H100:

1. 6.500 millones de tokens con Muon para matrices y AdamW para embeddings, planificación WSD, contexto de 2.000 tokens y mezcla del 25 % curado (Wikipedia, PDFs, sintético), 71 % web y 4 % matemáticas en inglés; annealing sobre una mezcla con más peso curado en el último 15 %.
2. Preentrenamiento continuado de 5.500 millones de tokens con Muon restringido a Hyperball, incluyendo un nivel de pares pregunta-respuesta renderizados y un annealing con más peso de conocimiento.
3. Annealing de 1.500 millones de tokens, eliminación del soft-cap de logits, extensión del contexto a 4.096 tokens y un 25 % de texto reciente (Wikipedia turca de agosto de 2026 y CommonCrawl 2026-30 y 2026-34).

Las fuentes de datos incluyen FineWeb2-HQ (turco), web turca de mogan, FinePDFs-edu, FineWiki, FineMath (inglés), historias, web y matemáticas sintéticas de BILGE (TÜBİTAK BİLGEM) y el corpus sintético COSMOS. Se aplicó deduplicación exacta y por URL, descontaminación de 13-gramas frente a todos los conjuntos de evaluación y enmascarado de PII (números de identidad turcos, IBAN, correo electrónico y teléfono). Todas las fuentes son Apache 2.0, CC BY u ODC-BY. La model card menciona una fase posterior de ajuste supervisado (SFT), aunque el texto disponible se corta en ese punto; el checkpoint publicado sigue siendo el base sin ajuste por instrucciones.

## Capacidades

- Generación y continuación de texto en turco fluido, con buen rendimiento gramatical (TurBLiMP 92,4).
- Conocimiento factual de nivel enciclopédico en la medida en que un modelo de 151M puede retenerlo, con datos turcos de web y Wikipedia hasta agosto de 2026.
- Razonamiento básico y resolución de tareas de opción múltiple en turco (ARC, HellaSwag, XCOPA, Belebele, TurkishMMLU).
- Seguimiento de referencias temporales en texto, como ilustra el ejemplo de la model card sobre el día de la semana al que se refiere "mañana" en una noticia.
- No dispone de ajuste por instrucciones: no sigue peticiones, no mantiene diálogo estructurado ni tiene modo de razonamiento o tool calling.
- No soporta visión, audio ni capacidades multimodales.
- Capacidad multilingüe limitada al turco; el inglés solo aparece como 4 % de datos de matemáticas en el preentrenamiento.

## Casos de uso

- Preentrenamiento continuado en turco: el checkpoint base sin código personalizado sirve como inicialización para añadir dominios (legal, sanitario, financiero) con presupuestos de cómputo reducidos, al caber en una sola GPU.
- Ajuste fino supervisado para asistentes conversacionales: al ser un `Qwen3ForCausalLM` estándar, se puede aplicar SFT con las herramientas habituales de `transformers` sin adaptadores ni capas personalizadas.
- Investigación sobre eficiencia de tokenizadores: el tokenizador BPE turco de 40.960 entradas con 1,77 tokens por palabra permite estudiar el impacto del vocabulario en modelos de menos de 200M de parámetros.
- Evaluación de modelos pequeños en turco: su rendimiento competitivo con modelos cinco veces mayores lo convierte en referencia para medir el coste/beneficio de escalar parámetros frente a escalar datos turcos.
- Generación de texto en dispositivos con recursos limitados: con 182M de parámetros y pesos en safetensors de 0,4 GB, puede ejecutarse en CPU o en GPU de gama de entrada para tareas de continuación y autocompletado.
- Filtrado y puntuación de corpus por log-verosimilitud: al ser un modelo de lenguaje puro, permite calcular probabilidades de secuencias turcas para detectar texto sintético o de baja calidad en pipelines de datos.
- Detección de incoherencias temporales en noticias: el comportamiento documentado de seguimiento de referencias temporales facilita construir evaluaciones automáticas de consistencia en titulares y entradillas.

## Benchmarks y rendimiento

Evaluación zero-shot por log-verosimilitud con lm-evaluation-harness 0.4.12 y ajustes idénticos para todos los modelos. Nivel de azar: HellaSwag, ARC y Belebele 25; XCOPA 50; TurBLiMP 50; TurkishMMLU 20.

| Modelo | Parámetros | HellaSwag-tr | ARC-c-tr | ARC-e-tr | XCOPA-tr | Belebele-tr | TurBLiMP | TurkishMMLU |
|---|---|---|---|---|---|---|---|---|
| asafaya/kanarya-750m | 750M | 37,8 | 26,5 | 41,4 | 61,2 | 23,4 | 95,3 | 16,2 |
| ytu-ce-cosmos/turkish-gpt2-large | 774M | 35,3 | 25,4 | 40,4 | 60,6 | 22,4 | 98,2 | 19,0 |
| Qwen/Qwen2.5-0.5B | 494M | 29,2 | 23,6 | 28,6 | 54,6 | 29,9 | 70,0 | 18,2 |
| ufakzeka-1-base | 151M | 35,3 | 27,6 | 39,1 | 60,0 | 27,6 | 92,4 | 19,2 |

ufakzeka-1-base supera a kanarya-750m y a turkish-gpt2-large en ARC-challenge y Belebele, queda a menos de tres puntos en HellaSwag, ARC-easy y XCOPA, y supera a Qwen2.5-0.5B en todas las tareas salvo Belebele. Su puntuación gramatical (TurBLiMP 92,4) queda por debajo de los dos modelos turcos más grandes, que vieron mucho más texto en turco.

## Requisitos de hardware

- Inferencia en precisión completa (fp32): aproximadamente 0,73 GB de VRAM solo para pesos, más estado de KV y activaciones; cómodo en cualquier GPU con 2 GB o más.
- En fp16/bf16: unos 0,37 GB de pesos, ejecutable en GPUs de gama de entrada (GTX 1650, RTX 3050) y en CPU con `transformers`.
- En cuantización de 8 o 4 bits (no publicada por el autor, pero aplicable con las herramientas estándar de `transformers`): cabría por debajo de 0,2 GB, apto para dispositivos de borde.
- GPU recomendadas para entrenamiento continuado o ajuste fino: una sola H100 fue suficiente para el preentrenamiento completo según la model card, por lo que para fine-tuning basta con una A100 40 GB, L40S o RTX 4090.
- Opciones de despliegue: `transformers`, `text-generation-inference` (etiqueta `text-generation-inference` en el Hub) y endpoints compatibles; no hay pesos GGUF publicados, por lo que llama.cpp u Ollama requerirían conversión propia.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | TurBLiMP | TurkishMMLU | HellaSwag-tr | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| ufakzeka-1-base | 151M (182M con embeddings) | 4.096 | 92,4 | 19,2 | 35,3 | Apache 2.0 | Hugging Face y réplica `turkishai/` |
| asafaya/kanarya-750m | 750M | No disponible | 95,3 | 16,2 | 37,8 | No disponible | Hugging Face |
| ytu-ce-cosmos/turkish-gpt2-large | 774M | No disponible | 98,2 | 19,0 | 35,3 | No disponible | Hugging Face |
| Qwen/Qwen2.5-0.5B | 494M | No disponible | 70,0 | 18,2 | 29,2 | No disponible | Hugging Face |

La ventaja principal de ufakzeka-1-base es la relación parámetros/rendimiento: iguala o supera a modelos de 500M a 774M en cuatro de las siete tareas evaluadas con una quinta parte de los parámetros. La desventaja es la gramática (TurBLiMP), donde los modelos más grandes con más exposición al turco obtienen puntuaciones entre 3 y 6 puntos superiores.

## Limitaciones y advertencias

- No está ajustado por instrucciones: responde con continuaciones de texto y no seguirá peticiones ni formatos de chat.
- Ventana de contexto reducida a 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Conocimiento factual limitado por el tamaño: 151M de parámetros no permiten retener de forma fiable datos enciclopédicos detallados, y existe riesgo notable de alucinación en preguntas factuales.
- Sesgos heredados de los corpus web turcos (FineWeb2-HQ, mogan, CommonCrawl), sin etapas de mitigación documentadas en la información disponible.
- Soporte exclusivamente en turco; cualquier prompt en otro idioma degrada la calidad.
- Datos de entrenamiento hasta agosto de 2026; no hay conocimiento posterior.
- Licencia Apache 2.0, permisiva para uso comercial, pero la model card exige atribuir al trabajo original (`ufakai/ufakzeka-1-base`) y no a la réplica de `turkishai`, que preserva los pesos sin cambios y solo añade ejemplos y materiales divulgativos.
- El truncamiento de la sección de post-entrenamiento en la model card impide confirmar si el checkpoint publicado tiene alguna capa adicional de SFT; el autor indica explícitamente que no.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turkishai/ufakzeka-1-base
- Modelo original: https://huggingface.co/ufakai/ufakzeka-1-base
- Revisión de pesos original: https://huggingface.co/ufakai/ufakzeka-1-base/tree/7802cea54b36ec50b2f49dfd2e4a70675b59a151
- Informe técnico: https://arxiv.org/abs/2609.25081
- Tarjeta de demostración: https://turkishai-blog.static.hf.space/kartlar/ufakzeka-1-base.html
- Artículo relacionado: https://turkishai-blog.static.hf.space/posts/turkce-test-secimi.html
- Listado de modelos: https://turkishai-blog.static.hf.space/modeller.html
- Dataset de evaluación Havadis: https://huggingface.co/datasets/turkish-nlp-suite/Havadis
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
