# RetentionLabs/PolyPlex-14B-Dense

## Resumen

PolyPlex-14B-Dense (el autor lo titula internamente como PolyPlex-16B-Dense) es un modelo experimental de RetentionLabs que fusiona el backbone full-duplex de voz de NVIDIA PersonaPlex-7B con las capas feed-forward del LLM de texto Qwen3-8B. El objetivo es dotar a un modelo de diálogo hablado full-duplex de conocimiento multilingüe (116 idiomas) sin necesidad de entrenar con miles de horas de habla conversacional por idioma, aprovechando el conocimiento textual ya presente en Qwen3-8B.

La arquitectura mantiene 36 capas (las 32 de PersonaPlex más 4 copias adicionales) y añade un segundo flujo residual que transporta las salidas de las capas feed-forward de Qwen3-8B, con coeficientes de mezcla aprendidos por dimensión y por token. El códec de audio es Mimi (8 codebooks, 12,5 fps) y el vocabulario textual combinado alcanza 223.973 tokens.

Es relevante porque explora una vía poco común para escalar modelos de voz full-duplex a nuevos idiomas: reutilizar un LLM de texto como fuente de conocimiento lingüístico en lugar de recolectar datos de habla masivos. No obstante, esta versión "Dense" es únicamente una etapa de alineamiento textual: no mantiene el turn-taking conversacional de PersonaPlex y está pensada como punto de partida para entrenamiento duplex posterior, no como modelo listo para producción conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido full-duplex (PersonaPlex) con doble flujo residual y capas feed-forward de Qwen3-8B; atención con ventana deslizante de 3.000 frames y RMSNorm por cabeza en query y key |
| Parametros totales | No disponible de forma verificada (el autor indica 14B en el ID y 16B en el título; el recuento de parámetros no está verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (ventana de atención deslizante de 3.000 frames en el dominio de audio) |
| Tipos de cuantizacion | Pesos del backbone en NVFP4 (4 bits); el tag de repo indica también 8-bit |
| Idiomas soportados | 116 idiomas, incluyendo en, ko, ja, zh, ru, ar, hi, fr, pt, de, es, it, nl, pl, tr, vi, th, etc. |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | safetensors (repo de 14,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de PersonaPlex-7B (32 capas, hidden size 4.096, atención con 32 cabezas y ventana deslizante de 3.000 frames) y le añade 4 capas adicionales (copia de las 4 últimas), totalizando 36 capas. En cada capa conviven dos bloques feed-forward: el MLP con compuerta de PersonaPlex y el MLP con compuerta de Qwen3-8B del mismo índice de capa. Las capas 32-35 emplean la atención de Qwen3-8B.

Cada capa mantiene dos flujos residuales: el flujo `h` de PersonaPlex y un segundo flujo `q` para la salida del feed-forward de Qwen3. El MLP de Qwen3 se pliega con una rotación ortogonal `R` ajustada una sola vez mediante Procrustes ortogonal entre los residuales de ambos modelos, de modo que lee y escribe en las coordenadas de PersonaPlex sin almacenar rotación adicional. Los coeficientes de mezcla que escriben la salida de Qwen3 en `h` se inicializaron a cero, por lo que el entrenamiento arranca exactamente desde PersonaPlex. El flujo `q` se inicializa solo desde el embedding de texto; la cabeza de texto y el decodificador de profundidad leen `h`.

El entrenamiento de esta etapa (Dense alignment) se realizó únicamente con texto en 116 idiomas para enseñar al modelo a leer las capas de Qwen3. Los MLP de Qwen3 se ajustaron durante el entrenamiento con una actualización de bajo rango en sus proyecciones gate y up (rango 1 común más rango 16 ortogonal) y una rotación de rango 16 en la salida; cada paso escribía la actualización sobre el peso NVFP4 y lo recuantizaba, de modo que los pesos liberados coinciden exactamente con los entrenados. El códec de audio es Mimi (8 codebooks por flujo, 12,5 frames por segundo) con el decodificador de profundidad de PersonaPlex sin cambios. El vocabulario textual combinado tiene 223.973 tokens con una LM head de 224.000 filas.

## Capacidades

- Generación de texto y extracción de características (pipeline `text-generation` y tag `feature-extraction`).
- Alineamiento textual multilingüe en 116 idiomas, incluyendo español, inglés, coreano, japonés, chino, ruso, árabe, hindi, francés, portugués, alemán, entre muchos otros.
- Backbone full-duplex de voz heredado de PersonaPlex (streams de audio con códec Mimi y decodificador de profundidad), aunque sin turn-taking conversacional en esta etapa.
- Fusión de conocimiento de un LLM de texto (Qwen3-8B) mediante segundo flujo residual, útil para estudiar cómo un modelo duplex lee el conocimiento de un LLM textual.
- Punto de partida para entrenamiento duplex en nuevos idiomas (la etapa siguiente, Duplex-KE, ya está publicada por el autor).
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Investigación sobre fusión de modelos de voz y texto: el modelo permite estudiar cómo un backbone duplex absorbe conocimiento de un LLM textual a través de un segundo flujo residual, con coeficientes de mezcla interpretables por dimensión y por token.
- Entrenamiento duplex en nuevos idiomas: sirve como checkpoint inicial para adaptar turn-taking conversacional en idiomas distintos del inglés, evitando recolectar miles de horas de habla por idioma.
- Extracción de características multilingües: los tags `feature-extraction` y `multilingual` permiten usar las representaciones internas en 116 idiomas para tareas downstream de clasificación o análisis lingüístico.
- Experimentos de alineamiento texto-audio: al mantener los streams de audio de PersonaPlex intactos, se puede evaluar la calidad de la alineación textual sin interferir con el códec Mimi.
- Base para modelos de diálogo hablado en español u otras lenguas europeas: el soporte de 116 idiomas y la licencia NVIDIA Open Model permiten partir de este checkpoint para etapas posteriores de adaptación al habla.
- Estudio académico de arquitecturas híbridas con doble flujo residual y rotaciones Procrustes ortogonales entre modelos de distinta procedencia.
- Prototipado de pipelines de evaluación comparativa entre PersonaPlex y Qwen3-8B sobre el mismo backbone, midiendo cuánto conocimiento textual transfiere cada capa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repo: 14,7 GB en safetensors; el backbone se distribuye en NVFP4 (4 bits), lo que reduce la huella frente a un modelo denso de 14-16B en BF16 (que rondaría los 28-32 GB).
- VRAM estimada para inferencia: no disponible de forma oficial; con pesos NVFP4 de ~14,7 GB más overhead de activaciones y KV cache, se puede estimar un rango orientativo de 16-24 GB, pero el autor no publica cifras.
- GPU recomendadas: no disponible. NVFP4 requiere hardware con soporte nativo (familia Blackwell de NVIDIA) para aprovechar la cuantización; en GPUs anteriores los pesos NVFP4 deben descomprimirse o convertirse.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) si se respeta el presupuesto de 16-24 GB, aunque no está confirmado por el autor.
- Opciones de despliegue: `transformers` ≥ 5.14 (requerido según la model card), con `custom_code`; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PolyPlex-14B-Dense | 14B (no verificado) | No disponible (ventana 3.000 frames) | Full-duplex voz + LLM texto fusionados, alineamiento textual | NVIDIA Open Model License | Hugging Face (28 descargas) |
| NVIDIA PersonaPlex-7B-v1 | 7B | No disponible | Full-duplex de voz conversacional | NVIDIA Open Model License | Hugging Face |
| Qwen3-8B | 8B | No disponible en esta ficha | LLM de texto multilingüe | No disponible en esta ficha | Hugging Face |
| PolyPlex-16B-Duplex-KE | No disponible | No disponible | Etapa duplex en coreano sobre esta base | NVIDIA Open Model License | Hugging Face |

PolyPlex-14B-Dense se diferencia de PersonaPlex-7B en que añade el conocimiento multilingüe de Qwen3-8B y 4 capas extra, pero pierde el turn-taking conversacional. Frente a Qwen3-8B, incorpora streams de audio y el backbone duplex, a costa de un pipeline más complejo y pesos NVFP4. La versión Duplex-KE del mismo autor es la etapa siguiente, con adaptación duplex en coreano.

## Limitaciones y advertencias

- Esta versión es la etapa de alineamiento textual, no un modelo conversacional: no mantiene el turn-taking de PersonaPlex y no debe usarse para diálogo hablado en producción.
- Entrenada únicamente con texto; los streams de audio y el decodificador de profundidad son los de PersonaPlex sin cambios, por lo que la calidad de audio no está validada en esta etapa.
- El recuento de parámetros no está verificado (el ID dice 14B, el título dice 16B); no se deben inferir tamaños de pesos ni VRAM a partir de esas cifras.
- Riesgo de alucinación no evaluado: no hay benchmarks publicados.
- Licencia NVIDIA Open Model License: restricciones específicas para uso comercial y redistribución; revisar los términos antes de desplegar.
- Pesos en NVFP4: requieren hardware compatible o conversión previa; el soporte en motores de inferencia distintos de `transformers` no está documentado.
- Modelo con muy poca tracción (28 descargas, 0 likes) y creado recientemente; no hay validación comunitaria ni informes de terceros.
- El pipeline declarado es `text-generation`, pero el modelo está diseñado para investigación sobre alineamiento texto-audio; su uso como LLM de texto puro no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/RetentionLabs/PolyPlex-14B-Dense
- Modelo base PersonaPlex: https://huggingface.co/nvidia/personaplex-7b-v1
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Etapa duplex coreana: https://huggingface.co/RetentionLabs/PolyPlex-16B-Duplex-KE
- Licencia NVIDIA Open Model: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Papers referenciados en los tags: arxiv:2509.25149, arxiv:1908.04319, arxiv:2410.00037, arxiv:2602.06053, arxiv:2505.09388
