# skundu42/akshara-128k

## Resumen

Akshara 128K es un tokenizador byte-level BPE pan-indic e inglés desarrollado por skundu42, publicado en Hugging Face bajo licencia Apache-2.0. No es un modelo de lenguaje: es un componente de tokenización diseñado para cubrir las 22 lenguas programadas de la India (en 12 sistemas de escritura distintos: devanagari, bengalí-asamés, guyaratí, gurmukhi, odia, drávidas, perso-árabe, meitei mayek, ol chiki y latino) junto con inglés, code-mixing romanizado, números, JSON y código.

Su relevancia radica en la eficiencia de tokenización para lenguas índicas: con un vocabulario de 128.000 tokens, la mitad que `sarvamai/sarvam-105b` (262.144), obtiene una fertilidad media de 1,922 en FLORES-200 índico frente a 2,232 de Sarvam y 2,734 de Gemma-3, con una tasa de byte-fallback del 0,0331 % frente al 0,4784 % y 3,5298 % respectivamente. Además, garantiza un round-trip sin pérdida del 100 % (19/19 pruebas de tortura índicas superadas) y una utilización de vocabulario del 78,2 %, muy superior al 29,7 % de Sarvam y al 23,0 % de Gemma-3.

El paquete se distribuye como tokenizador compatible con `transformers` y como plugin nativo de `tiktoken` (`pip install akshara-indic`), con un rendimiento en CPU de 14,2 MB/s en un núcleo y 29,1 MB/s en cuatro núcleos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Byte-level BPE con cuota por escritura y sembrado de caracteres completos (Akshara-Aware) |
| Parametros totales | No disponible (no es un modelo de lenguaje; es un tokenizador) |
| Parametros activos | No disponible (no aplica) |
| Longitud de contexto | No disponible (no aplica a un tokenizador) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | 22 lenguas programadas de la India + inglés: en, hi, mr, ne, sa, kok, mai, doi, brx, bn, as, mni, gu, pa, or, ta, te, kn, ml, ur, ks, sd, sat |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (tokenizador: ficheros de vocabulario y configuración compatibles con `transformers` y `tiktoken`) |

Datos adicionales del tokenizador:

| Parametro | Valor |
|---|---|
| Tamano de vocabulario | 128.000 (1000 × 128, alineado a Tensor Core para `lm_head`) |
| Tokens especiales reservados | 256 (BOS/EOS/PAD/UNK, chat, razonamiento, tool-call, FIM, multimodal y slots de expansión) |
| Algoritmo | Byte-level BPE con cuota por escritura |
| Tasa de byte-fallback | 0,0331 % |
| Round-trip sin pérdida | 100,00 % (19/19 pruebas) |
| Utilización de vocabulario | 78,2 % |
| Throughput en CPU (`tiktoken`) | 14,2 MB/s (1 núcleo) / 29,1 MB/s (4 núcleos) |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

Akshara 128K es un tokenizador byte-level BPE con una innovación central: el sembrado de caracteres completos y una cuota por escritura. En lugar de aprender fusiones BPE sin restricciones, el entrenamiento parte de caracteres completos UTF-8 y aplica cuotas por sistema de escritura para evitar que las lenguas con más volumen de datos (hindi, bengalí, inglés) monopolicen el vocabulario en detrimento de lenguas de bajos recursos como santalí, meitei o cachemir. El vocabulario de 128.000 tokens está alineado a múltiplos de 128 para aprovechar los Tensor Cores en la capa `lm_head` de modelos que lo adopten.

El entrenamiento se realizó sobre un corpus compilado de conjuntos públicos: `ai4bharat/sangraha` (CC-BY-4.0), `ai4bharat/IndicCorpV2` (CC0-1.0), `HuggingFaceFW/fineweb-2` y `fineweb-edu` (ODC-BY), `bigcode/the-stack-smol-xl`, `bigcode/commitpackft` (MIT), `allenai/MADLAD-400` (ODC-BY) y `wikimedia/wikipedia` (CC-BY-SA-3.0). El pipeline de limpieza incluye normalización estricta NFC, filtrado de mojibake de KrutiDev/Shree-Lipi, deduplicación aproximada por SimHash y descontaminación en dos pasadas de n-gramas de 8 (intra e interlingüe), con 0 solapamientos verificados sobre 131.396 documentos de entrenamiento frente a FLORES-200 y los conjuntos de evaluación reservados.

Una diferencia técnica destacable frente a Qwen2.5/Qwen3 es que Akshara entrena con `normalizer=None` y sembrado de caracteres completos, de modo que preserva los codepoints precompuestos de nukta devanagari (`U+0958..U+095F`) que otros tokenizadores mutan al aplicar normalización NFC en `tokenizer.json`.

## Capacidades

- Tokenización y detokenización sin pérdida (round-trip bit-exacto del 100 %) en las 22 lenguas programadas de la India y en inglés, tanto en NFC como en entradas con nukta precompuesto.
- Cobertura de 12 sistemas de escritura: devanagari, bengalí-asamés, guyaratí, gurmukhi, odia, tamil, telugu, kannada, malayo, perso-árabe, meitei mayek, ol chiki y latino.
- Soporte de code-mixing romanizado índico-inglés y de dígitos (`\p{N}`), JSON/YAML y código fuente.
- 256 tokens especiales reservados para BOS/EOS/PAD/UNK, plantillas de chat, etiquetas think, tool-call, FIM (fill-in-the-middle), multimodal y slots de expansión futura.
- Compatibilidad con `transformers` (`AutoTokenizer`) y con `tiktoken` nativo mediante el paquete `akshara-indic`, con paridad bit-exacta entre ambos.
- Rendimiento en CPU de 14,2 MB/s (1 núcleo) y 29,1 MB/s (4 núcleos), 3,6 veces más rápido que la ruta de `transformers` según la model card.
- No es un modelo de lenguaje: no genera texto, no razona ni ejecuta tool calling por sí mismo; es la capa de tokenización sobre la que se construyen modelos.

## Casos de uso

- Entrenamiento de modelos de lenguaje pan-índicos: usar Akshara 128K como tokenizador base permite reducir la longitud de secuencia efectiva en lenguas índicas (fertilidad 1,922 frente a 2,232 de Sarvam y 2,734 de Gemma-3), lo que se traduce en menor coste de cómputo y mayor ventana efectiva para el mismo presupuesto de contexto.
- Pipelines de preprocesado de corpus multilingües: el tokenizador sirve para tokenizar y contar tokens en corpus de las 22 lenguas programadas, con una tasa de byte-fallback del 0,0331 % que evita la fragmentación en bytes que degrada la calidad de entrenamiento en lenguas de bajos recursos.
- Sistemas de búsqueda y recuperación (RAG) en lenguas índicas: al tokenizar de forma más compacta, los índices vectoriales y los recuentos de tokens por documento son más precisos y reducen el coste de almacenamiento y de inferencia en pipelines de recuperación multilingües.
- Integración en herramientas de desarrollo con requisitos de latencia: el plugin de `tiktoken` con 29,1 MB/s en 4 núcleos permite tokenizar en tiempo real en servicios de autocompletado, moderación o enrutado de consultas sin depender de GPU.
- Evaluación y benchmarking de modelos multilingües: la fertilidad y el round-trip sin pérdida del 100 % hacen de Akshara una referencia para medir la calidad de tokenización de otros modelos en lenguas índicas, incluidas las escrituras minoritarias (santalí, meitei, cachemir).
- Aplicaciones de OCR y transcripción de texto índico: el sembrado de caracteres completos y la preservación de nuktas precompuestos evitan la mutación de codepoints en la salida de sistemas que procesan texto devanagari, perso-árabe o de escrituras del noreste de la India.
- Modelos de código con soporte de FIM y tool-call: los 256 tokens especiales reservados (FIM, tool-call, chat, multimodal) permiten reutilizar el tokenizador en modelos de código y agentes sin reentrenar el vocabulario.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre FLORES-200 y un conjunto reservado de 22 lenguas:

| Tokenizador | Vocab | Fertilidad FLORES índico | Paridad EN | Fertilidad 24 lenguas | Fertilidad drávida | EN (FLORES) | Byte-fallback % | Round-trip |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `skundu42/akshara-256k` | 256.000 | 1,746 | 1,30× | 1,705 | 1,908 | 1,254 | 0,0207 % | 100,0 % |
| `skundu42/akshara-unigram-256k` | 256.000 | 1,784 | 1,33× | 1,725 | 1,943 | 1,254 | 0,0363 % | 100,0 % |
| `skundu42/akshara-128k` | 128.000 | 1,922 | 1,36× | 1,876 | 2,139 | 1,321 | 0,0331 % | 100,0 % |
| `skundu42/akshara-unigram-128k` | 128.000 | 1,930 | 1,37× | 1,877 | 2,139 | 1,311 | 0,0401 % | 100,0 % |
| `sarvamai/sarvam-105b` | 262.144 | 2,232 | 1,68× | 2,308 | 2,593 | 1,238 | 0,4784 % | 100,0 % |
| `google/gemma-3` | 262.145 | 2,734 | 2,08× | 3,041 | 2,920 | 1,238 | 3,5298 % | 100,0 % |
| `tiktoken` `o200k_base` | 200.019 | 3,514 | 2,74× | 3,831 | 3,134 | 1,227 | 9,7284 % | 100,0 % |
| `sarvamai/sarvam-1` | 68.096 | 4,086 | 2,89× | 4,350 | 2,616 | 1,435 | 21,5891 % | 100,0 % |
| `mistralai` Tekken | 131.072 | 4,648 | 3,44× | 4,750 | 3,981 | 1,271 | 0,0047 % | 100,0 % |
| `Qwen/Qwen3` | 151.669 | 7,788 | 5,60× | 7,661 | 11,243 | 1,261 | 34,5014 % | 18/19 |
| `meta-llama/Meta-Llama-3` | 128.256 | 8,139 | 5,88× | 7,578 | 13,565 | 1,241 | 33,4961 % | 100,0 % |

Notas de la model card: Qwen2.5/Qwen3 aplican normalización NFC en `tokenizer.json` que muta los codepoints precompuestos de nukta devanagari (`U+0958..U+095F`) en el round-trip; Akshara evita esa mutación. Otros datos reportados: fertilidad media en 20 splits de FLORES-200 de 1,922 (1,36× paridad con inglés), fertilidad en 24 lenguas reservadas de 1,876 (drávida 2,139, meitei 1,961, santalí 1,835) y utilización de vocabulario del 78,2 %.

## Requisitos de hardware

- VRAM estimada: no aplica; es un tokenizador y se ejecuta en CPU. El repositorio ocupa 0,0 GB.
- GPU recomendadas: no aplica (no requiere GPU). El entrenamiento de modelos que lo adopten usará los Tensor Cores de la GPU por la alineación de `lm_head` a múltiplos de 128.
- Cabe en cualquier equipo: funciona en CPU de un solo núcleo con 14,2 MB/s (`tiktoken`) y escala a 29,1 MB/s con cuatro núcleos.
- Opciones de despliegue: `transformers` (`AutoTokenizer.from_pretrained("skundu42/akshara-128k")`), `tiktoken` nativo mediante `pip install akshara-indic` (`tiktoken.get_encoding("akshara_128k")`), y cualquier framework que consuma ficheros de tokenizador compatibles con `transformers`.
- Latencia y throughput: 14,2 MB/s en 1 núcleo y 29,1 MB/s en 4 núcleos con `tiktoken`, que la model card cifra en 3,6 veces más rápido que la ruta de `transformers` con paridad bit-exacta.

## Comparativa con modelos similares

| Tokenizador | Vocab | Fertilidad FLORES índico | Byte-fallback % | Round-trip | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| `skundu42/akshara-128k` | 128.000 | 1,922 | 0,0331 % | 100,0 % | Apache-2.0 | Hugging Face + PyPI (`akshara-indic`) |
| `sarvamai/sarvam-105b` | 262.144 | 2,232 | 0,4784 % | 100,0 % | No disponible en la información proporcionada | Hugging Face |
| `google/gemma-3` | 262.145 | 2,734 | 3,5298 % | 100,0 % | No disponible en la información proporcionada | Hugging Face |
| `mistralai` Tekken | 131.072 | 4,648 | 0,0047 % | 100,0 % | No disponible en la información proporcionada | Hugging Face |
| `meta-llama/Meta-Llama-3` | 128.256 | 8,139 | 33,4961 % | 100,0 % | No disponible en la información proporcionada | Hugging Face |

Frente a `sarvam-105b`, Akshara 128K logra menor fertilidad (1,922 frente a 2,232) con la mitad de vocabulario y una tasa de byte-fallback 14 veces menor. Frente a Gemma-3, la mejora en fertilidad es de 1,922 frente a 2,734 y la tasa de byte-fallback es 106 veces menor. Frente a Tekken y Llama-3, la diferencia en fertilidad es de más del doble y, en el caso de Llama-3, con una tasa de byte-fallback mil veces superior.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no ejecuta tool calling ni mantiene conversaciones. Cualquier uso como "modelo" requiere emparejarlo con una arquitectura de LM entrenada sobre este vocabulario.
- Los benchmarks publicados son del propio autor y se centran en métricas de tokenización (fertilidad, byte-fallback, round-trip); no hay evaluación independiente ni resultados de tareas downstream en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repositorio se reporta como 0,0 GB, lo que sugiere que los artefactos de tokenizador pueden no estar completamente subidos o que el dato es incorrecto; conviene verificar la integridad de los ficheros antes de usarlo en producción.
- La licencia Apache-2.0 cubre el código y el empaquetado del tokenizador, pero los corpus de entrenamiento tienen licencias heterogéneas (CC-BY-4.0, CC0-1.0, ODC-BY, MIT, CC-BY-SA-3.0); el uso comercial de modelos derivados debe revisar las atribuciones y obligaciones de cada conjunto.
- La cobertura declarada se limita a las 22 lenguas programadas de la India y al inglés; no hay datos de rendimiento en otras lenguas (chino, árabe estándar, lenguas europeas, etc.) más allá de la paridad con inglés en FLORES.
- La fertilidad en lenguas drávidas (2,139) y en escrituras minoritarias como meitei (1,961) y santalí (1,835) sigue siendo superior a la del inglés (1,321), aunque mejor que la de los tokenizadores comparados.
- El rendimiento en CPU reportado (14,2 MB/s en 1 núcleo) es para el plugin de `tiktoken`; la ruta de `transformers` es aproximadamente 3,6 veces más lenta según la model card.
- No se han publicado datos de sesgo, toxicidad ni evaluación de seguridad, dado que el artefacto es un tokenizador y no un modelo generativo.

## Enlaces

- Hugging Face: https://huggingface.co/skundu42/akshara-128k
- Repositorio GitHub (código, ablaciones y benchmarks reproducibles): https://github.com/skundu42/akshara
- Paquete PyPI: `pip install akshara-indic` (plugin de `tiktoken` y utilidades Python)
- Conjuntos de datos citados: `ai4bharat/sangraha`, `ai4bharat/IndicCorpV2`, `HuggingFaceFW/fineweb-2`, `HuggingFaceFW/fineweb-edu`, `bigcode/the-stack-smol-xl`, `bigcode/commitpackft`, `allenai/MADLAD-400`, `wikimedia/wikipedia`
- Modelos comparados citados en la model card: `sarvamai/sarvam-105b`, `sarvamai/sarvam-1`, `google/gemma-3`, `Qwen/Qwen3`, `meta-llama/Meta-Llama-3`, `mistralai` Tekken
- Gráficas incluidas en la model card: `plots/flores_parity_comparison.png`, `plots/fertility_22_languages.png`
