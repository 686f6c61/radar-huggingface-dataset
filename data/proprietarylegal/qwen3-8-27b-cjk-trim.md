# ProprietaryLegal/Qwen3.8-27B-CJK-Trim

## Resumen

Qwen3.8-27B-CJK-Trim es una variante de Qwen/Qwen3.8-27B publicada por PLI Labs, el brazo de investigación abierta de Proprietary Legal Intelligence. No es un modelo nuevo ni un fine-tuning especializado en derecho: es el modelo base con una cirugía de tokenizador que elimina todas las entradas de vocabulario estrictamente necesarias para escribir en chino, japonés y coreano (CJK). Se conservan intactas las 1.197 tensores no relacionados con el vocabulario y se reindexan las dos tablas de vocabulario.

La intervención reduce el vocabulario de 248.077 a 181.544 entradas (un 27 %), lo que elimina unos 681 millones de parámetros y 1,36 GB en BF16, aproximadamente el 2,5 % del modelo. El resultado sigue siendo un modelo visión-lenguaje de 27.099.853.552 parámetros totales según los metadatos del Hub (incluyendo la torre de visión), con arquitectura transformer original, contexto y capacidades heredadas de Qwen3.8-27B.

Es relevante ahora porque demuestra una técnica reproducible de recorte de vocabulario con verificación bit a bit y sin degradar la calidad en inglés sobre documentos legales reales, lo que reduce huella en disco, memoria de embeddings y coste de despliegue para equipos que operan únicamente en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con torre de visión (hereda la arquitectura de Qwen3.8-27B); dos tablas de vocabulario no atadas (`embed_tokens` y `lm_head`, cada una `[181760, 5120]`) |
| Parametros totales | 27.099.853.552 (según metadatos del Hub, incluye la torre de visión) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (`en`); se conservan otros scripts no CJK (cirílico, árabe, hebreo, tailandés, índic, latín acentuado, griego), pero el autores advierte de evitar el modelo para chino, japonés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (18 shards, BF16), 54,2 GB en el repositorio |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura del Qwen3.8-27B original: capas transformer para el modelo de lenguaje más una torre de visión, con el pipeline `image-text-to-text`. No se llevó a cabo ningún entrenamiento ni ajuste: según la model card, no hubo especialización legal ni actualización de pesos. El único cambio es de tokenizador y de las matrices de embeddings y `lm_head`.

La operación se ejecutó en una NVIDIA DGX Spark (GB10) con `torch 2.11.0+cu130`, `transformers 5.18.0` y `tokenizers 0.23.2`. Se eliminaron 66.533 entradas del vocabulario byte-level BPE: 54.715 caracteres Han, 6.807 Hangul, 2.487 hiragana, 1.678 katakana, aproximadamente 250 signos de puntuación y formas CJK/fullwidth, y 601 fragmentos de bytes que solo pueden completarse a caracteres CJK. Se verificó exhaustivamente la clausura de merges: 0 entradas restauradas y 0 errores de clausura, sin usar helpers que renumeren IDs. Se conservaron las 256 entradas de byte únicos, todos los tokens especiales, de control, chat, pensamiento, herramientas, imagen y vídeo, así como `§`, `¶`, comillas tipográficas, guiones en/em, letras latinas acentuadas, griego, símbolos matemáticos y dígitos. Se actualizaron `vocab_size` y todos los IDs especiales en `config.json` y `generation_config.json`; exactamente 7 claves difieren del base. La prueba de streaming comparó bit a bit 1.197 de 1.197 tensores no vocabulario: todos idénticos.

## Capacidades

- Generación de texto en inglés y conversación multi-turno (`conversational`).
- Procesamiento de imagen y texto (`image-text-to-text`), con tokens de imagen y vídeo en el procesador.
- Razonamiento y modo pensamiento: el vocabulario conserva los tokens de pensamiento y de chat de la familia Qwen3.
- Uso de herramientas y function calling, con los tokens de herramientas intactos.
- Codificación y matemáticas heredadas de Qwen3.8-27B (sin medición específica en la información disponible).
- Multilingüe no CJK: conserva cirílico, árabe, hebreo, tailandés e índic.
- Codificación garantizada de cualquier texto UTF-8 mediante las 256 entradas de byte únicos.

## Casos de uso

- Flujos de trabajo jurídicos en inglés: la model card validó la equivalencia con el base en un corpus privado de unas 3.500 documentos legales (alegaciones, mociones, declaraciones juradas, autos, acuerdos y correspondencia), además de tratados y estatutos. Es adecuado porque conserva signos como `§`, `¶` y comillas tipográficas que un recorte ASCII eliminaría.
- Despliegue en equipos con VRAM limitada: la reducción de 681 M de parámetros y 1,36 GB en BF16 aligera el peso de las tablas de vocabulario y la memoria dedicada a embeddings, útil en nodos de inferencia con presupuesto ajustado.
- Análisis de documentos escaneados con imagen: la torre de visión permite extraer texto y estructura de PDFs y facturas en inglés sin recurrir a un pipeline OCR separado.
- Cuantización para servidores de desarrollo: un vocabulario un 27 % menor reduce el tamaño de las matrices que se cuantizan a 4 u 8 bits, disminuyendo la huella final en disco y RAM.
- Agentes con function calling: los tokens de herramientas y de pensamiento se mantienen y el ID remapeado del chat template coincide exactamente con el del base, de modo que se puede integrar en orquestadores existentes.
- Distribución aislada en intranet: un único repositorio safetensors BF16 de 54,2 GB con licencia Apache 2.0 puede replicarse en un clúster sin exponer el modelo base completo.
- Educación e investigación: sirve como estudio de caso reproducible de cirugía de tokenizadores byte-level BPE con scripts de exportación y prueba incluidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card indica únicamente que las muestras en inglés coincidieron con el modelo base en decodificación greedy; se advierte de que los resultados pueden diferir en otras entradas o con muestreo.

## Requisitos de hardware

- VRAM estimada: con 27,1 B de parámetros en BF16, se necesitan aproximadamente 54 GB de VRAM para el modelo sin comprimir; la versión recortada ahorra 1,36 GB respecto al base.
- GPU recomendadas: NVIDIA A100 80 GB, H100 80 GB u H200; un par de GPUs de 40 GB mediante offload o tensor parallelism.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16 sin cuantización; sería necesario cuantizar a 4 bits (aproximadamente 14-16 GB) o repartir entre varias tarjetas.
- Despliegue: `transformers` (biblioteca declarada), con endpoints `endpoints_compatible`; no se declaran problemas de compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.
- Hardware usado en el procesamiento de la tokenizador: una NVIDIA DGX Spark (GB10), sin GPU adicional.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-CJK-Trim | 27,10 B (Hub, con visión) | 181.544 | en (y scripts no CJK) | Apache 2.0 | Modelo base recortado, sin entrenamiento |
| Qwen/Qwen3.8-27B (base) | 27,36 B (estimación del texto) | 248.077 | multilingüe, incluye CJK | Apache 2.0 | Referencia; mismo comportamiento en inglés en decodificación greedy |
| Recorte más amplio descartado | ~24,98 B equivalentes | 103.447 | solo inglés y Europa | no aplicable | 2,12 GB menos, pero el autor no lo publicó |
| Modelo 27B con licencia cerrada | no disponible | no disponible | no disponible | no disponible | Sin datos en la información disponible |

En contexto de la misma categoría, no se dispone de resultados de benchmarks para comparar rendimiento numérico frente a alternativas.

## Limitaciones y advertencias

- No apto para chino, japonés ni coreano: aunque los 256 tokens de byte permiten codificar cualquier texto UTF-8, la tokenización CJK se vuelve muy ineficiente (un carácter puede ocupar múltiples tokens) y la calidad puede degradarse.
- Sin especialización legal: el propio autor aclara que no hubo entrenamiento ni adaptación jurídica; quienes lo necesiten deben añadir prompts, RAG o ajuste propio.
- Cambio de calidad no medido: la equivalencia solo se comprobó con muestras en inglés en decodificación greedy; con muestreo u otras entradas pueden aparecer diferencias.
- Riesgo de alucinación: no se documenta ningún informe de mitigación o evaluación de alucinación en la información disponible.
- Sesgos: no disponibles en la información proporcionada.
- Contexto: la longitud máxima no se declara en la ficha ni en los metadatos disponibles.
- Licencia: Apache 2.0 permite uso comercial, pero conviene conservar el aviso de que el modelo deriva de Qwen3.8-27B, cuya licencia también coincide.
- Tokenizador obligatorio: usar el tokenizador incluido; un tokenizador del base con los pesos recortados produce resultados inválidos.
- Estabilidad del Hub: el repositorio tiene 18 descargas y 0 likes, sin señales de adoición en producción; verificar los SHAs de `provenance.json` antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ProprietaryLegal/Qwen3.8-27B-CJK-Trim
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Código de recorte, exportación y verificación: https://huggingface.co/ProprietaryLegal/Qwen3.8-27B-CJK-Trim/tree/main/trim-code
- Web de PLI Labs: https://proprietarylegal.ai/labs.html
- Web de Proprietary Legal Intelligence: https://proprietarylegal.ai
- Referencia arXiv citada en las etiquetas: https://arxiv.org/abs/2512.03989
