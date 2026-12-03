# noorfa/NorskMate-7B

## Resumen

NorskMate-7B es un modelo de lenguaje de tipo decoder-only con 7.104.444.416 parámetros, desarrollado por el equipo TNN (Noor Fatima, Andreas y Leander) en el marco del curso IN5640 (Developing Large Language Models) de la Universidad de Oslo. Se trata de un modelo base, es decir, preentrenado pero no ajustado por instrucciones, por lo que su función es continuar texto y no seguir órdenes directas.

El modelo emplea una arquitectura densa de estilo Qwen3 con 40 capas, tamaño oculto de 4096, FFN de 10240 con activación SwiGLU, 32 cabezas de atención y 8 grupos KV (GQA), con RoPE de base 100.000. Su vocabulario es de 96.000 tokens BPE a nivel de byte, con embeddings de entrada y salida atados. La longitud de contexto es de 4096 tokens.

Su relevancia radica en que es un modelo preentrenado desde cero sobre aproximadamente 80.000 millones de tokens de texto en noruego bokmål, noruego nynorsk e inglés, extraídos de HPLT 4.0. Esto lo convierte en una iniciativa académica poco habitual: un modelo de 7B entrenado íntegramente en la supercomputadora Olivia con Megatron-LM, orientado a una de las lenguas europeas con menor cobertura en el ecosistema de modelos abiertos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3-style dense decoder (transformer decoder-only denso) |
| Parámetros totales | 7.104.444.416 |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantización | no disponible (el autor no especifica cuantizaciones publicadas; los pesos se distribuyen en safetensors BF16) |
| Idiomas soportados | nb (noruego bokmål), nn (noruego nynorsk), en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers) |
| Capas | 40 |
| Tamaño oculto | 4096 |
| FFN | 10240 (SwiGLU) |
| Cabezas de atención | 32 |
| Grupos KV | 8 (GQA) |
| RoPE base | 100.000 |
| Vocabulario | 96.000 tokens, BPE a nivel de byte, embeddings atados |
| Tamaño del repo | 14,2 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso de estilo Qwen3, con 40 capas, hidden size de 4096, FFN de 10240 con SwiGLU, 32 cabezas de atención y 8 grupos KV (GQA), lo que reduce el coste de memoria del KV cache en inferencia. Usa RoPE con base 100.000 y un vocabulario de 96.000 tokens BPE a nivel de byte con embeddings de entrada y salida atados.

El entrenamiento se realizó con Megatron-LM (core v0.17.1) en precisión BF16, optimizador AdamW, learning rate máximo de 1e-3 y un schedule de warmup–stable–decay. Se ejecutaron 76.506 iteraciones de 1,05 millones de tokens cada una, lo que suma aproximadamente 80.000 millones de tokens. El corpus procede de HPLT 4.0, con una composición del 55 % de noruego y 45 % de inglés; los datos se enmascararon para PII y se descontaminaron frente a los benchmarks de evaluación mediante solapamiento de 13-gramas. El entrenamiento incluyó una fase estable extendida y un cooldown final de 6.000 iteraciones en el que el 20 % de los tokens noruegos provenían de un subconjunto de calidad educativa. No se aplicó RLHF ni DPO: es un modelo exclusivamente preentrenado.

## Capacidades

- Generación y continuación de texto en noruego bokmål, noruego nynorsk e inglés.
- Modelado de lenguaje base: útil para completar texto, no para seguir instrucciones directas.
- Capacidad multilingüe limitada a los tres idiomas del corpus (nb, nn, en).
- No dispone de soporte nativo de tool calling ni function calling (no se menciona en la model card).
- No dispone de modo de razonamiento explícito ni de etiquetas think.
- No dispone de capacidades de visión ni de audio.
- No está ajustado para agentes ni para razonamiento multi-paso.
- Puede servir como base para fine-tuning supervisado o para experimentos de continuación de texto en lenguas nórdicas.

## Casos de uso

- Fine-tuning supervisado para noruego: al ser un modelo base con licencia Apache 2.0, se puede ajustar con SFT o DPO sobre datasets propios de bokmål y nynorsk para tareas de clasificación, resumen o generación controlada.
- Investigación lingüística en lenguas nórdicas: sirve para estudiar representaciones internas y comportamiento del modelo en noruego, un idioma con escasa cobertura en modelos abiertos de 7B.
- Generación de texto asistida en noruego: continuación de párrafos, redacción de borradores y autocompletado en herramientas editoriales, aprovechando su vocabulario de 96.000 tokens optimizado para estas lenguas.
- Creación de modelos instructivos derivados: el modelo base puede ser el punto de partida de un pipeline de instrucción con datos sintéticos generados por un modelo mayor y posteriormente destilados.
- Evaluación comparativa de corpus: al estar entrenado sobre HPLT 4.0 con descontaminación documentada, es útil para reproducir experimentos de scaling y composición de datos en un entorno académico.
- Traducción asistida nb/en y nn/en como tarea derivada: mediante fine-tuning, el modelo puede adaptarse a traducción automática entre noruego e inglés, aunque no está entrenado específicamente para ello.
- Prototipado de asistentes de bajo coste en noruego: con cuantización a 4 bits, puede desplegarse en GPUs de consumo para demos y pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los resultados de evaluación se reportan en el informe técnico del equipo, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 14-15 GB solo para pesos, más el KV cache; con contexto de 4096 tokens y GQA de 8 grupos, el KV cache adicional es moderado pero no despreciable.
- VRAM estimada en FP16/BF16: aproximadamente 15-16 GB en total para secuencias cortas.
- VRAM estimada en cuantización de 8 bits: alrededor de 8-9 GB.
- VRAM estimada en cuantización de 4 bits: alrededor de 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para producción en BF16; RTX 4090 (24 GB) para BF16 en una sola GPU con secuencias moderadas.
- GPU de consumo: cabe en RTX 4090 en BF16; en RTX 3090 (24 GB) también es viable; en GPUs de 12-16 GB requiere cuantización a 8 o 4 bits.
- Opciones de despliegue: transformers (referencia del autor), text-generation-inference (TGI, etiqueta endpoints_compatible), vLLM y llama.cpp/Ollama si se generan pesos GGUF (no publicados por el autor).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NorskMate-7B | 7,1B | 4096 | nb, nn, en | Apache 2.0 | Hugging Face (noorfa/NorskMate-7B) |
| Qwen3-8B | 8B (aprox.) | mayor que 4096 (no confirmado en esta ficha) | multilingüe amplio | Apache 2.0 | Hugging Face (Qwen) |
| Mistral-7B-v0.1 | 7,2B | 8192 | principalmente inglés | Apache 2.0 | Hugging Face (Mistral AI) |
| Llama-3.1-8B | 8B | 128.000 | multilingüe | Llama 3.1 Community License | Hugging Face (Meta) |

La comparación con Qwen3-8B y Llama-3.1-8B se ofrece como referencia de categoría (modelos densos de 7-8B); no se dispone de resultados de benchmarks de NorskMate-7B para comparar rendimiento de forma cuantitativa. La ventaja diferencial de NorskMate-7B es su especialización en noruego y su licencia Apache 2.0 sin restricciones adicionales, frente a la licencia comunitaria de Llama.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones y no debe usarse directamente como asistente conversacional sin fine-tuning.
- Entrenado sobre texto web: puede generar contenido incorrecto, desactualizado o sesgado.
- No ha recibido ajuste de seguridad (safety tuning), por lo que puede producir contenido inapropiado.
- Contexto limitado a 4096 tokens, inferior al de modelos contemporáneos de 7-8B que alcanzan 32.000 o 128.000 tokens.
- Cobertura lingüística restringida a nb, nn y en; el rendimiento en otras lenguas, incluido el español, no está garantizado.
- Riesgo de alucinación inherente a los modelos de lenguaje preentrenados sin alineación.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El repositorio tiene 148 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validación por parte de la comunidad.
- El código de entrenamiento está alojado en GitHub de la Universidad de Oslo (github.uio.no), de acceso potencialmente restringido fuera de la institución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noorfa/NorskMate-7B
- Código de entrenamiento y preparación de datos: https://github.uio.no/noorfa/NorskMate
- Corpus HPLT 4.0: no disponible en la información proporcionada
- Informe técnico del equipo: no disponible en la información proporcionada
