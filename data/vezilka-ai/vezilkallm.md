# vezilka-ai/VezilkaLLM

## Resumen

VezilkaLLM es un modelo de lenguaje base de tipo fundacional adaptado al macedonio, desarrollado por el proyecto "Utilizing AI and National Large Language Models to Advance Macedonian Language Capabilities", coordinado por la Facultad de Informática (FCSE) de la Universidad Ss. Cyril and Methodius de Skopje. Se construye mediante preentrenamiento continuado de Gemma 3 4B sobre un corpus macedonio de 1.470 millones de palabras, lo que le permite mejorar la competencia del modelo original en ese idioma sin partir de cero.

El modelo conserva la arquitectura del decodificador de texto de Gemma 3 (`Gemma3ForCausalLM`), sin el codificador de visión del modelo base, y cuenta con 3.880 millones de parámetros almacenados en bfloat16. Es un modelo exclusivamente base: completa texto a partir de un prompt, pero no está ajustado para seguir instrucciones ni para conversar. Su relevancia radica en que cubre una laguna real en el ecosistema de modelos abiertos para lenguas de bajos recursos, ofreciendo una base sólida sobre la que construir modelos de instrucciones, chat o dominio específico en macedonio.

Se publicó en abril de 2025 bajo la licencia Gemma Terms of Use, heredada del modelo base, y su corpus de entrenamiento (LVSTCK/macedonian-corpus-cleaned-dedup) está disponible bajo CC BY 4.0, lo que facilita la reproducibilidad y la investigación posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 text decoder, `Gemma3ForCausalLM`), sin codificador de visión |
| Parametros totales | 3.880.263.168 (3,88 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (ventana usada en el preentrenamiento continuado) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en bfloat16) |
| Idiomas soportados | Macedonio (mk) |
| Licencia | Gemma Terms of Use (heredada de google/gemma-3-4b-pt) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

VezilkaLLM emplea la arquitectura del decodificador de texto de Gemma 3, un transformer decoder-only de 3.880 millones de parámetros, sin el codificador de visión que incorpora el modelo multimodal original. El preentrenamiento continuado se realizó con el `Trainer` de Hugging Face Transformers sobre una ventana de contexto de 8.192 tokens, partiendo de `google/gemma-3-4b-pt`.

El corpus de entrenamiento es LVSTCK/macedonian-corpus-cleaned-dedup, con 1.470 millones de palabras (16,78 GB), filtrado por calidad e idioma, deduplicado con MinHash y depurado de información personal identificable (correos, IP y teléfonos). La composición es mayoritariamente web: FineWeb-2 aporta el 49,55% (0,73 mil millones de palabras), HPLT-2 el 36,87% (0,54 mil millones), MaCoCu-mk 2.0 el 12,39% (0,18 mil millones), la Wikipedia macedonia el 0,83%, y el resto proviene de documentos parseados con MMORE y Common Voice. El entrenamiento se ejecutó en una única GPU NVIDIA H100. No se menciona en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación, lo que es coherente con su naturaleza de modelo base.

## Capacidades

- Generación y compleción de texto en macedonio a partir de un prompt.
- Modelado del lenguaje para investigación en lenguas de bajos recursos.
- Base para ajuste fino supervisado orientado a instrucciones, chat o dominio específico.
- Punto de partida para experimentos de adaptación lingüística y evaluación comparativa frente a Gemma 3 4B.
- No dispone de tool calling ni function calling de serie.
- No soporta agentes ni razonamiento multi-paso de forma nativa (requiere ajuste posterior).
- Capacidades multilingües limitadas al macedonio según la model card; el resto de idiomas heredados del modelo base no se documentan.
- No incluye modo de razonamiento, visión ni audio.

## Casos de uso

- Ajuste fino para asistentes conversacionales en macedonio: el modelo sirve como base sobre la que aplicar SFT y DPO para construir un chatbot instructivo, aprovechando que ya ha internalizado morfología y sintaxis macedonias tras el preentrenamiento continuado.
- Generación asistida de texto administrativo y periodístico: puede completar borradores, titulares o párrafos en macedonio, útil para redacciones que necesiten acelerar la producción de contenido y revisar después manualmente.
- Investigación en lingüística computacional: permite estudiar el comportamiento de un modelo de 3,88 mil millones de parámetros entrenado sobre un corpus macedonio controlado y compararlo con su base original en tareas de modelado del lenguaje.
- Construcción de modelos de dominio específico (legal, médico, educativo): al ser una base limpia y sin alineación, es un punto de partida adecuado para ajustes con corpus sectoriales en macedonio.
- Evaluación de técnicas de adaptación lingüística: sirve como referencia reproducible para medir el impacto del preentrenamiento continuado en lenguas de bajos recursos, dado que el corpus y la metodología están documentados.
- Generación de datos sintéticos en macedonio: puede emplearse para producir texto de entrenamiento o aumentación de datasets, siempre con revisión humana por su tendencia a la alucinación.
- Complemento en pipelines de traducción o normalización de texto: como modelo base puede integrarse en etapas de generación o reescritura en macedonio dentro de flujos más amplios.

## Benchmarks y rendimiento

Evaluación zero-shot sobre la suite de evaluación macedonia (LVSTCK/macedonian-llm-eval), traducida automáticamente desde la suite serbia. Se reporta precisión con error estándar.

| Benchmark | gemma-3-4b-pt | VezilkaLLM |
|---|---|---|
| ARC Easy | 0,4747 ± 0,0102 | **0,5324** ± 0,0102 |
| ARC Challenge | 0,2858 ± 0,0132 | **0,3072** ± 0,0135 |
| BoolQ | **0,7471** ± 0,0076 | 0,7333 ± 0,0077 |
| HellaSwag | 0,3859 ± 0,0049 | **0,4139** ± 0,0049 |
| OpenBookQA | 0,2540 ± 0,0195 | **0,2660** ± 0,0198 |
| PIQA | 0,6224 ± 0,0113 | **0,6529** ± 0,0111 |
| WinoGrande | 0,5919 ± 0,0138 | **0,5975** ± 0,0138 |

VezilkaLLM mejora a su base en seis de las siete pruebas, con la excepción de BoolQ, donde retrocede ligeramente. Las mejoras son modestas pero consistentes en tareas de razonamiento común y sentido físico.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 7,8 GB solo para los pesos, más overhead de activaciones y caché KV; se recomienda al menos 10-12 GB para contexto moderado.
- En cuantización de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, alrededor de 2 GB, más overhead.
- GPU recomendadas: NVIDIA A100, H100 o L40S para producción; RTX 4090, RTX 3090 o RTX 4080 para desarrollo y pruebas.
- Cabe en GPU de consumo con 8 GB o más en cuantizaciones de 4-8 bits; en bfloat16 completo requiere GPU de 10 GB o superior.
- Opciones de despliegue: transformers (soporte nativo), vLLM, TGI (text-generation-inference), llama.cpp y Ollama mediante conversión a GGUF. El repositorio está marcado como compatible con endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VezilkaLLM | 3,88 mil millones | 8.192 tokens | Macedonio | Gemma Terms of Use | Hugging Face (vezilka-ai/VezilkaLLM) |
| google/gemma-3-4b-pt | 4 mil millones aprox. | 8.192 tokens (texto) | Multilingüe (incluye macedonio limitado) | Gemma Terms of Use | Hugging Face |
| Modelos base macedonios de la misma suite | No disponible | No disponible | Macedonio | No disponible | No disponible |

La comparación más directa es con su modelo base, Gemma 3 4B, sobre el que mejora en la mayoría de benchmarks macedonios a costa de perder capacidades multimodales (visión) y de un alcance lingüístico más amplio. No se dispone de información sobre otros modelos base específicamente macedonios con los que comparar parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- No está ajustado para instrucciones ni para chat; su uso como asistente conversacional sin ajuste fino produce resultados deficientes.
- No tiene ajuste de seguridad: puede generar texto falso, ofensivo o dañino.
- Riesgo de alucinación: puede afirmar hechos incorrectos con fluidez, por lo que sus salidas requieren verificación humana antes de usarse.
- Sesgos: más del 86% del corpus proviene de rastreo web (FineWeb-2 y HPLT-2), por lo que puede reproducir estereotipos e inexactitudes sobre género, etnia, religión y política presentes en el texto macedonio de la web.
- La suite de evaluación fue traducida automáticamente, por lo que las puntuaciones incluyen ruido de traducción y no miden generación abierta.
- Licencia Gemma Terms of Use: el uso comercial está sujeto a las condiciones y a la política de usos prohibidos de Google (Gemma Prohibited Use Policy).
- No debe emplearse para decisiones que afecten a la salud, situación legal, finanzas o acceso a servicios de personas sin revisión humana.
- El alcance lingüístico documentado es únicamente el macedonio; el comportamiento en otros idiomas no está evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vezilka-ai/VezilkaLLM
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
- Dataset de entrenamiento: https://huggingface.co/datasets/LVSTCK/macedonian-corpus-cleaned-dedup
- Suite de evaluación: https://huggingface.co/datasets/LVSTCK/macedonian-llm-eval
- Paper del corpus (Krsteski et al., 2025): https://huggingface.co/papers/2506.09560
- Licencia Gemma: https://ai.google.dev/gemma/terms
- Política de usos prohibidos de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Licencia CC BY 4.0 del corpus: https://creativecommons.org/licenses/by/4.0/
- Contacto del proyecto: contact@finki.ukim.mk
