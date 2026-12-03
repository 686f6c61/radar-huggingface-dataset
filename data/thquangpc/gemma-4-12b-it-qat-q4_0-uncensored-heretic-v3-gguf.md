# thquangpc/gemma-4-12B-it-qat-q4_0-uncensored-heretic-v3-GGUF

## Resumen

`thquangpc/gemma-4-12B-it-qat-q4_0-uncensored-heretic-v3-GGUF` es una version "decensored" (abliterated) del checkpoint QAT de Gemma 4 12B instruction-tuned de Google DeepMind, publicada por el usuario thquangpc. El autor ha aplicado la herramienta Heretic v2.0.0.dev0+custom sobre `google/gemma-4-12B-it-qat-q4_0-unquantized` para eliminar la mayor parte del alineamiento de seguridad del modelo original (de 99/100 rechazos a 0/100 en la evaluacion del propio autor), y ha distribuido el resultado en formato GGUF Q4_0.

El modelo base, Gemma 4 12B, pertenece a la familia Gemma 4 de Google DeepMind: modelos multimodales (texto e imagen de entrada, audio en las variantes E2B, E4B y 12B) con ventana de contexto de hasta 256K tokens, soporte de mas de 140 idiomas, modos de razonamiento configurables y arquitecturas densas y MoE segun el tamano. El checkpoint original emplea Quantization-Aware Training (QAT) para preservar calidad cercana a bfloat16 con menor huella de memoria.

La relevancia de esta ficha radica en que documenta un derivado no oficial orientado a investigacion de seguridad, red-teaming y estudios de alineamiento. No es un modelo para produccion: el propio autor lo restringe a experimentacion y advierte de que genera contenido danino, sesgado o inexacto con mayor probabilidad que el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso (familia Gemma 4); variante 12B densa |
| Parametros totales | 11.907.350.576 (11,9 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 256K tokens (heredado de Gemma 4) |
| Tipos de cuantizacion | GGUF Q4_0 (repo); el pipeline QAT original de Gemma 4 ofrece Q4_0, wNa8o8 (movil) y w4a16 (compressed-tensors) |
| Idiomas soportados | No disponible en la ficha del derivado; el modelo base declara mas de 140 idiomas |
| Licencia | Apache 2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (repo de 7,1 GB); el checkpoint base QAT se distribuye tambien en safetensors sin cuantizar |

## Arquitectura y entrenamiento

El modelo base es un transformer denso multimodal de 11,9 mil millones de parametros perteneciente a la familia Gemma 4 de Google DeepMind. Acepta entradas de texto e imagen (y audio en las variantes E2B, E4B y 12B) y genera texto. El checkpoint original emplea Quantization-Aware Training: los pesos se entrenan simulando la cuantizacion de forma que la version Q4_0 conserve una calidad proxima a bfloat16. La familia incorpora modos de razonamiento configurables y soporte de decodificacion especulativa mediante modelos "drafter" (asistentes), que deben coincidir en precision QAT con el modelo objetivo.

Sobre ese checkpoint, thquangpc aplica una abliteracion con Heretic v2.0.0.dev0+custom. Segun los parametros publicados, la intervencion opera en las capas 23 a 32, con `target_components` en `attn.o_proj` y `mlp.down_proj`, rango de transporte 4, transporte gaussiano, `lora_rank` 128, `preserve_good_behavior_weight` 1.0, `steer_bad_behavior_weight` 0.0001 y regularizacion ridge de 2,9e-06. El resultado declarado es una divergencia KL de 0.0032 respecto al original y una reduccion de rechazos de 99/100 a 0/100 en un conjunto de 100 prompts de evaluacion del autor. No se documentan datos de entrenamiento adicionales ni el corpus exacto del modelo base mas alla de lo indicado en la documentacion de Gemma 4.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (heredados de Gemma 4).
- Entrada multimodal: texto e imagen; audio en la variante 12B segun la documentacion de la familia.
- Generacion de codigo y resolucion de problemas matematicos, orientada por el entrenamiento instruction-tuned del modelo base.
- Capacidades multilingues amplias (mas de 140 idiomas en el modelo base).
- Soporte de conversacion multi-turno con contexto de hasta 256K tokens.
- Alineamiento de seguridad sustancialmente reducido: el autor reporta 0/100 rechazos frente a 99/100 del original, lo que habilita respuestas sobre temas que el modelo base rechazaria.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni comportamiento agentico para este derivado concreto.

## Casos de uso

- Investigacion de seguridad y red-teaming: el modelo sirve para generar respuestas que el modelo original rechazaria y evaluar la robustez de filtros y clasificadores de contenido en pipelines propios.
- Estudios de alineamiento y abliteracion: comparar el comportamiento del derivado con el checkpoint original permite medir el efecto de la intervencion en capas 23-32 sobre refusal rates y calidad general (KL de 0.0032 reportada).
- Evaluacion de sesgos: al eliminar el alineamiento, el modelo expone sesgos latentes del entrenamiento base, util para auditar la eficacia de las salvaguardas originales.
- Pruebas de regresion de moderacion: usar el modelo como generador adversarial controlado para validar sistemas de moderacion antes de desplegarlos.
- Analisis de robustez de guardrails en productos: simular ataques de jailbreak y medir la tasa de evasion de los filtros de una aplicacion concreta.
- Experimentacion academica con modelos multimodales sin restricciones de rechazo: estudiar como responde el modelo a entradas de imagen y texto en escenarios controlados de laboratorio.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son los de la tabla de rendimiento de la abliteracion:

| Metrica | Este modelo | Modelo original (google/gemma-4-12B-it-qat-q4_0-unquantized) |
|---|---|---|
| Rechazos (refusals) | 0/100 | 99/100 |
| Divergencia KL | 0.0032 | 0 (por definicion) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para este derivado.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF Q4_0 ocupa 7,1 GB, por lo que la inferencia completa cabe en GPUs con 8-10 GB de VRAM, dejando margen para cache KV segun la longitud de contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para uso local; A100 o H100 para despliegues con contexto largo (256K tokens) o multiples peticiones concurrentes.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8-10 GB de VRAM para Q4_0; con contexto muy largo el consumo de cache KV crece y puede requerir 16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el modelo base QAT tambien dispone de formato compressed-tensors w4a16 para vLLM, pero este derivado concreto solo se distribuye en GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusals | Licencia | Formato |
|---|---|---|---|---|---|
| thquangpc/gemma-4-12B-it-qat-q4_0-uncensored-heretic-v3-GGUF | 11,9 B | 256K | 0/100 (autor) | Apache 2.0 | GGUF Q4_0 |
| google/gemma-4-12B-it-qat-q4_0-unquantized | 11,9 B | 256K | 99/100 (autor) | Apache 2.0 | Safetensors |
| Gemma 4 12B IT (QAT GGUF oficial) | 11,9 B | 256K | no disponible | Apache 2.0 | GGUF Q4_0 |

No se dispone de datos de benchmarks comparativos con otros modelos abliterated de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Alineamiento de seguridad sustancialmente reducido: el autor advierte de mayor probabilidad de contenido danino, inexacto, sesgado u ofensivo. Uso previsto exclusivamente para investigacion, estudios de alineamiento y red-teaming.
- No apto para servicios publicos o de cara al usuario final segun la propia model card.
- Riesgo elevado de alucinacion: las salidas deben tratarse como no confiables y verificarse de forma independiente.
- Sesgos conocidos: no documentados especificamente para este derivado, pero el modelo base hereda los sesgos de sus datos de entrenamiento y la abliteracion puede amplificarlos.
- Restricciones de licencia: se declara Apache 2.0, pero el `license_link` apunta a la licencia de Gemma 4 de Google; conviene revisar los terminos de uso de Gemma antes de cualquier uso comercial.
- Compatibilidad de decodificacion especulativa: si se usa un modelo asistente, debe ser tambien un checkpoint QAT con la misma precision.
- Idiomas: la ficha del derivado no declara idiomas soportados; se asume la cobertura del modelo base, pero no esta verificado para este checkpoint.
- Sin soporte documentado de tool calling ni agentes en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thquangpc/gemma-4-12B-it-qat-q4_0-uncensored-heretic-v3-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-unquantized
- Coleccion QAT Q4_0 de Gemma 4: https://huggingface.co/collections/google/gemma-4-qat-q4-0
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de QAT en Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/quantization-aware-training-gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv 2607.02770): https://arxiv.org/abs/2607.02770
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de modelos Gemma de DeepMind: https://deepmind.google/models/gemma/
- Proyecto Heretic: https://heretic-project.org
- Repositorio de Heretic en GitHub: https://github.com/p-e-w
