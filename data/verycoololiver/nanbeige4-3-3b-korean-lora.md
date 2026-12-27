# verycoololiver/Nanbeige4.3-3B-Korean-LoRA

## Resumen

Nanbeige4.3-3B-Korean-LoRA es un adaptador LoRA de PEFT publicado por el usuario verycoololiver sobre el modelo base Nanbeige/Nanbeige4.3-3B, orientado a mejorar el comportamiento del modelo en coreano. El adaptador se entrenó con r=16 y alpha=32 y se distribuye junto con un tokenizador con coreano como idioma por defecto, además de una conversión del adaptador a formato GGUF LoRA para su uso directo con `llama.cpp`.

El modelo base Nanbeige4.3-3B es un modelo de generación de texto de 3.000 millones de parámetros aproximadamente, con licencia Apache-2.0 y soporte declarado para inglés, chino y coreano. Este adaptador busca corregir la deriva hacia otros idiomas y mejorar el rendimiento en tareas coreanas sin necesidad de reentrenar el modelo completo ni de descargar una versión fusionada de gran tamaño.

Su relevancia práctica reside en que permite aplicar el ajuste coreano mediante un archivo LoRA de 45,74 MiB sobre el GGUF base ya descargado, con verificación bit a bit de los 308 tensores convertidos. El repositorio tiene un tamaño de 0,2 GB y registra 91 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA (r=16, alpha=32) sobre Nanbeige4.3-3B |
| Parametros totales | No disponible (el recuento del adaptador no está verificado; no se infiere tamaño de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el ejemplo de inferencia con llama.cpp usa `-c 4096`) |
| Tipos de cuantizacion | Adaptador en safetensors y en GGUF LoRA F16; el modelo base se ofrece en GGUF (por ejemplo, Q4_K_M) |
| Idiomas soportados | Coreano (ko), inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors), GGUF LoRA (nanbeige4.3-3b-korean-lora-f16.gguf) |

## Arquitectura y entrenamiento

El adaptador utiliza PEFT LoRA con rango 16 y alpha 32, aplicado sobre el modelo base Nanbeige4.3-3B. Incluye un tokenizador específico con coreano como idioma por defecto para reducir las respuestas en inglés o chino cuando se consulta en coreano. La conversión a GGUF LoRA se realizó con `llama.cpp/convert_lora_to_gguf.py` (commit `b4db4ebf88c5`, tipo F16) a partir del commit `ffdd5c8885aa`, y se verificó bit a bit en los 308 tensores (23.969.792 valores), incluyendo la permutación de pares RoPE en las matrices B de `attn_q` y `attn_k`. También se validó con inferencia CUDA en `llama.cpp b13467` sobre `Nanbeige/Nanbeige4.3-3B-GGUF:Q4_K_M`.

Los datos de entrenamiento proceden de tres conjuntos: MarkrAI/KoCommercial-Dataset, heegyu/open-korean-instructions y coastral/korean-writing-style-instruct. No se especifican en la información disponible el número exacto de tokens, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se detalla el proceso de entrenamiento del modelo base Nanbeige4.3-3B.

## Capacidades

- Generación de texto conversacional en coreano, inglés y chino.
- Mejora de la tasa de respuesta íntegramente en coreano (del 48,0% al 52,0% en la evaluación del autor).
- Razonamiento y conocimiento en coreano, medido en KMMLU de seis materias.
- Resolución de problemas matemáticos en coreano, medido en Korean GSM8K.
- Ajuste de estilo de escritura en coreano gracias al dataset coastral/korean-writing-style-instruct.
- Uso como adaptador LoRA intercambiable en caliente sobre el modelo base GGUF con `llama.cpp`.
- Formato conversacional (`-cnv` en `llama.cpp`).

## Casos de uso

- Asistente conversacional en coreano: el adaptador incrementa la tasa de respuesta íntegramente en coreano del 48% al 52%, lo que lo hace adecuado para aplicaciones donde se requiere que el modelo no derive hacia inglés o chino en consultas coreanas.
- Atención al cliente en coreano: permite desplegar un modelo de 3B con licencia Apache-2.0 en infraestructura modesta, manteniendo conversaciones multi-turno con el formato conversacional de `llama.cpp`.
- Evaluación de conocimiento coreano: el adaptador mejora KMMLU de 36,7% a 46,7%, útil para prototipos de sistemas de preguntas y respuestas sobre temas coreanos.
- Resolución de problemas matemáticos en coreano: con una mejora de 28,0% a 40,0% en Korean GSM8K, puede usarse en tutores educativos o asistentes de cálculo explicados en coreano.
- Despliegue ligero en local con LM Studio, Ollama o `llama.cpp`: al ser un LoRA de 45,74 MiB sobre el GGUF base, permite añadir soporte coreano sin duplicar el peso del modelo.
- Ajuste de estilo de escritura: el uso del dataset de estilo de escritura coreano lo hace aplicable a herramientas de redacción y corrección de textos en coreano.
- Experimentación académica con PEFT: sirve como ejemplo reproducible de conversión y verificación de LoRA a GGUF, con script de verificación incluido.

## Benchmarks y rendimiento

Resultados publicados por el autor del adaptador:

| Benchmark | Base | Adaptador | Delta |
|---|---|---|---|
| KMMLU 6-Subject (60 preguntas de test) | 36,7% | 46,7% | +10,0% |
| Korean GSM8K (25 problemas de test) | 28,0% | 40,0% | +12,0% |
| Pure Korean Response Rate | 48,0% | 52,0% | +4,0% |
| Held-out Korean Eval Loss | 2,2483 | 1,6225 | -0,6258 |

No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- La VRAM depende del modelo base Nanbeige4.3-3B, no del adaptador: este LoRA ocupa 45,74 MiB en F16.
- El ejemplo de inferencia de `llama.cpp` usa `-ngl 99` (todas las capas en GPU) y `-c 4096` de contexto con el modelo base cuantizado en Q4_K_M.
- Con el base en Q4_K_M (tamaño del repo GGUF base aproximadamente 2,4 GB, según indica el autor al mencionar que la versión fusionada pesa 2,4 GB), el modelo debería caber en GPU de consumo con al menos 4-6 GB de VRAM; no se dispone de una estimación oficial por cuantización.
- Opciones de despliegue: `llama.cpp` (soporte nativo de LoRA en GGUF), LM Studio y Ollama mediante el repositorio companion Pure-GGUF. PEFT para uso con safetensors y frameworks de Hugging Face.
- No se proporcionan datos de latencia ni throughput medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento coreano |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Korean-LoRA | Adaptador r=16 sobre 3B | No disponible | Apache-2.0 | safetensors, GGUF LoRA | KMMLU 46,7%, GSM8K KO 40,0% |
| Nanbeige4.3-3B (base) | ~3B | No disponible | Apache-2.0 | safetensors, GGUF | KMMLU 36,7%, GSM8K KO 28,0% |
| Nanbeige4.3-3B-Korean-GGUF | Versión fusionada | No disponible | Apache-2.0 | GGUF | Mismo adaptador integrado |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento en coreano sigue siendo bajo en términos absolutos: 46,7% en KMMLU y 40,0% en Korean GSM8K con muestras reducidas (60 y 25 preguntas respectivamente), lo que introduce alta varianza en las estimaciones.
- La tasa de respuesta íntegramente en coreano es solo del 52,0%, por lo que aproximadamente la mitad de las respuestas pueden incluir otro idioma.
- El adaptador solo mejora el modelo base; hereda sus sesgos, riesgo de alucinación y limitaciones de conocimiento.
- No hay información sobre el contexto máximo real soportado por el base ni sobre el comportamiento más allá de 4096 tokens.
- El recuento de parámetros no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él.
- Aunque la licencia es Apache-2.0, el uso comercial debe respetar también las condiciones de los datasets de entrenamiento, no detalladas en la información disponible.
- La conversión a GGUF LoRA requiere `llama.cpp` reciente (b13467 para la validación CUDA); versiones antiguas pueden no soportar el adaptador.
- El repositorio tiene 0 likes y 91 descargas, sin evidencia de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/verycoololiver/Nanbeige4.3-3B-Korean-LoRA
- Repositorio GGUF companion: https://huggingface.co/verycoololiver/Nanbeige4.3-3B-Korean-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- GGUF del base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Guía del autor: https://obstudio.org/models/nanbeige-4.3-3b-korean/
- Catálogo de modelos del autor: https://obstudio.org/models/
- Script de verificación: https://huggingface.co/verycoololiver/Nanbeige4.3-3B-Korean-LoRA/blob/main/tools/verify_gguf_lora.py
