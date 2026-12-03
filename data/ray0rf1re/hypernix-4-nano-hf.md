# ray0rf1re/hyperNix.4-nano-hf

## Resumen

hyperNix.4-nano-hf es la conversión a Transformers de hyperNix.4-nano, un modelo de lenguaje conversacional de 3,48 millones de parámetros entrenado desde cero por el desarrollador independiente ray0rf1re. Se trata de un modelo experimental de escala ultrapequeña, concebido como banco de pruebas para estudiar el diseño de arquitectura propietario HyperNix0xV3 y las técnicas de entrenamiento de modelos minúsculos, no como un sistema listo para producción.

La arquitectura HyperNix0xV3 combina cuatro bloques de tipo Tidepool (atención con ventana local de 128 tokens y resumen por fragmentos de 64) y Keel (memoria de 8 ranuras de 64 posiciones) con capas SwiGLU, un ancho de modelo (d_model) de 192 y 4 cabezas de consulta frente a 2 de clave/valor con dimensión de cabeza 48. El vocabulario es un BPE a nivel de byte de 8.192 tokens y la longitud de contexto de entrenamiento es de 1.664 tokens.

Este repositorio no aporta pesos nuevos: replica los del modelo original con un config de Transformers, un tokenizer con plantilla ChatML y un generation config, de modo que produce los mismos logits que la implementación nativa de HyperNix. Su relevancia es principalmente didáctica y de investigación: permite cargar y ejecutar el modelo con el ecosistema estándar de Transformers sin depender de código propio, aunque requiere una rama no publicada de la librería.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HyperNix0xV3: 4 bloques Tidepool (atención local ventana 128, resumen por chunks de 64) + Keel (8 slots × 64) + SwiGLU; d_model 192, 4 cabezas query / 2 KV, head_dim 48 |
| Parametros totales | 3.481.172 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.664 tokens (entrenado); comportamiento más allá no probado |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | other (derivada de datasets con términos distintos; ver limitaciones) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo sigue el diseño HyperNix0xV3, un transformer causal modificado de 4 bloques que intercala mecanismos Tidepool y Keel antes de las capas SwiGLU. Tidepool implementa atención con ventana local de 128 tokens complementada con resúmenes por fragmentos de 64 tokens, lo que reduce el coste computacional frente a la atención completa. Keel añade una memoria de 8 ranuras de 64 posiciones. El modelo usa 4 cabezas de consulta y 2 de clave/valor (head_dim 48) con d_model 192, y un vocabulario BPE a nivel de byte de 8.192 tokens. Una particularidad relevante es que HyperNix0xV3 no mantiene caché KV: en cada paso de generación recalcula la secuencia completa, algo asumible a este tamaño pero que limita el throughput en secuencias largas.

Los datos de entrenamiento citados en la model card incluyen fineweb-edu, el corpus de fanfiction AO3-2020, Stack v3 (código), Nemotron-Pretraining-SFT-v1 y smoltalk2 para el ajuste conversacional. No se especifica en la información disponible el número total de tokens de preentrenamiento ni la composición exacta del dataset, ni si se aplicaron fases de RLHF o DPO más allá del SFT con smoltalk2. El modelo se entrenó desde cero (from-scratch) y esta versión -hf es una conversión de pesos sin modificar, con renombrado de tensores por parte de Transformers para igualar los logits de la implementación original.

## Capacidades

- Generación de texto conversacional en inglés con plantilla ChatML y parada en los tokens `<|im_end|>` y `<|endoftext|>`.
- Razonamiento y conocimiento factual muy limitados: a 3,5M de parámetros el texto resulta fluido en apariencia pero con frecuencia incorrecto o incoherente.
- Generación de código y aritmética no fiable; el autor desaconseja explícitamente confiar en ellas.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- Sin modo de razonamiento explícito (thinking), visión ni audio.
- No mantiene caché KV: cada token generado implica recalcular la secuencia completa.

## Casos de uso

- Estudio de arquitecturas alternativas de atención: sirve para analizar empíricamente el comportamiento de Tidepool (ventana local más resúmenes) y Keel (memoria por ranuras) en un modelo de juguete, comparando logits con la implementación nativa.
- Investigación sobre entrenamiento de modelos minúsculos: permite reproducir y experimentar con pipelines de preentrenamiento y SFT a escala de millones de parámetros en hardware muy modesto.
- Docencia y divulgación: ejemplo didáctico de un transformer completo, con tokenizer ChatML y generation config, que cabe en cualquier equipo y se ejecuta en segundos.
- Pruebas de integración del ecosistema Transformers: útil para validar la rama que añade el tipo de modelo `hypernix0x_v3` antes de su integración upstream.
- Generación de texto creativo de baja exigencia en inglés: borradores o experimentos de estilo donde la coherencia factual no sea un requisito.
- Benchmarking de técnicas de cuantización y de inferencia sin caché KV: modelo de referencia para medir latencia y coste de recálculo completo en secuencias de hasta 1.664 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (3,48M de parámetros equivalen a unos 14 MB de pesos); el cuello de botella es el contexto y el recálculo, no el modelo.
- GPU recomendadas: cualquier GPU moderna, incluida una GTX 1050 o una iGPU; también funciona en CPU sin problema.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) y en dispositivos de gama baja.
- Opciones de despliegue: transformers con la rama `add-hypernix0x-models` del repositorio de trail-b1az3r; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al no usar caché KV, el coste por token crece con la longitud de la secuencia y el throughput será bajo en secuencias cercanas al límite de 1.664 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hyperNix.4-nano-hf | 3,48M | 1.664 | other | Hugging Face, requiere rama de transformers | Experimental, from-scratch, sin benchmarks |
| Modelos tipo TinyStories / nanoGPT | ~1-10M | variable (256-1.024) | variable (MIT, Apache-2.0) | Hugging Face, código abierto | Referencias habituales para modelos de juguete; sin benchmarks comparables publicados aquí |
| SmolLM-135M | 135M | 2.048 | Apache-2.0 | Hugging Face, transformers estándar | Modelo pequeño de producción con benchmarks publicados; mucho mayor en parámetros |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa fiable con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo de investigación y experimentación; el autor lo declara explícitamente no apto para producción.
- A 3,5M de parámetros genera texto con apariencia fluida pero frecuentemente erróneo o incoherente; no debe usarse para hechos, código ni aritmética.
- Sin entrenamiento de seguridad ni alineación más allá de lo presente en smoltalk2; puede producir contenido adulto, sesgado u ofensivo.
- Contexto entrenado a 1.664 tokens; el comportamiento más allá no está probado.
- Idiomas: solo inglés.
- Licencia `other`: los pesos derivan de datasets con términos distintos. AO3-2020 es CC BY-NC 4.0 (solo uso no comercial); Stack v3 es ODC-By con licencias por fichero; Nemotron-Pretraining-SFT-v1 está bajo NVIDIA Open Data License y contiene datos sintéticos de Qwen y DeepSeek cuyos términos pueden aplicarse; fineweb-edu y smoltalk2 se rigen por sus propias fichas. Es necesario revisar cada término antes de cualquier reutilización.
- La carga con Transformers requiere instalar una rama no publicada (`git+https://github.com/trail-b1az3r/transformers@add-hypernix0x-models`) hasta que se integre upstream.
- Los lotes no deben rellenarse con padding, ya que los resúmenes por fragmentos agruparían el padding.
- Al no mantener caché KV, el coste de generación crece con la longitud de la secuencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ray0rf1re/hyperNix.4-nano-hf
- Modelo original: https://huggingface.co/ray0rf1re/hyperNix.4-nano
- Rama de Transformers con soporte HyperNix0xV3: https://github.com/trail-b1az3r/transformers/tree/add-hypernix0x-models
- Dataset AO3-2020: https://huggingface.co/datasets/ray0rf1re/AO3-2020
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Stack v3: https://huggingface.co/datasets/HuggingFaceCode/stack-v3-train
- Dataset Nemotron-Pretraining-SFT-v1: https://huggingface.co/datasets/nvidia/Nemotron-Pretraining-SFT-v1
- Dataset smoltalk2: https://huggingface.co/datasets/HuggingFaceTB/smoltalk2
