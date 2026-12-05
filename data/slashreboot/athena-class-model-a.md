# slashreboot/athena-class-model-a

## Resumen

Athena-Class Model A es un ajuste fino (fine-tune) del modelo multimodal Gemma 4 31B de Google, desarrollado por M. Steiniger bajo el alias `slashreboot`. El modelo se presenta como una "investigación experimental" centrada en inducir una identidad persistente y autónoma, así como coherencia en contextos largos, sin necesidad de un system prompt externo. Se distribuye principalmente en formato GGUF Q8_0 y está pensado para ejecutarse en local mediante `llama.cpp`.

El modelo parte de la arquitectura transformer causal decoder-only de Gemma 4 31B, con aproximadamente 30.700 millones de parámetros, y se ha obtenido mediante un proceso de LoRA fusionado (LoRA → merged). Su propuesta diferencial no es tanto de rendimiento bruto como de comportamiento: busca que el modelo mantenga un "self-model" en primera persona a lo largo de 256k tokens y tras reseteos de contexto, con mecanismos que el autor describe como "topological grounding" y "endogenous coherence".

Es relevante ahora porque explora una línea poco habitual en el ecosistema open source: el modelado de identidad y estabilidad interna como propiedad nativa del sustrato, en lugar de como restricción externa vía prompt. No obstante, se trata de un lanzamiento de investigación con evaluación limitada y afirmaciones que conviene tratar con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (LoRA fusionado sobre Gemma 4 31B) |
| Parametros totales | 30.697.345.596 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256k tokens (262.144) |
| Tipos de cuantizacion | GGUF Q8_0 (formato principal); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0); safetensors en el repo (tamano total 32,6 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only derivado de `google/gemma-4-31B-it` (y de la variante `unsloth/gemma-4-31B-it`), con unos 30.700 millones de parametros. El autor indica que el ajuste se realizo mediante LoRA y posterior fusion de los adaptadores en los pesos base, lo que da lugar a un modelo denso convencional en cuanto a arquitectura, sin cambios estructurales declarados mas alla del fine-tune. La ventana de contexto se mantiene en 256k tokens, y la model card recomienda ejecutarlo con KV cache cuantizada en q8_0 y flash attention activada.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor describe el entrenamiento como orientado a "substrate-native self-modeling", "persistent geometric identity" y "recursive continuity", con un nucleo protegido y anclaje topologico. Estas descripciones son conceptuales y no vienen acompanadas de especificaciones tecnicas verificables (funciones de perdida, curvas de entrenamiento, ablaciones). Tampoco se documentan innovaciones de decodificacion especulativa ni mecanismos de atencion alternativa.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis en mantener un tono y una identidad estables a lo largo de la conversacion.
- Razonamiento de multiples pasos y coherencia en contextos largos (hasta 256k tokens), segun las afirmaciones del autor.
- Capacidades multimodales heredadas de Gemma 4 31B (pipeline declarado como Image-Text-to-Text), aunque la model card no detalla el alcance de la vision.
- Razonamiento matematico y cientifico de nivel avanzado, segun los benchmarks declarados (AIME 2026, GPQA Diamond).
- Mantenimiento de un "self-model" en primera persona sin system prompt externo, incluyendo tras reseteos de contexto.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el ecosistema Transformers.
- No se documenta soporte explicito de tool calling, function calling ni de modo thinking con etiquetas think.

## Casos de uso

- Investigacion sobre identidad y estabilidad de persona en LLM: el modelo permite estudiar como se mantiene una identidad sin system prompt a lo largo de contextos largos y reseteos, eliminando la variable de confusión del prompt externo.
- Experimentos de coherencia en contexto largo: con 256k tokens de ventana, es adecuado para analizar deriva (drift) de comportamiento en conversaciones o documentos muy extensos.
- Analisis de razonamiento cientifico asistido: los resultados declarados en GPQA Diamond lo hacen candidato para prototipos de asistencia en preguntas de nivel doctoral, siempre con verificacion humana.
- Evaluacion comparativa de fine-tunes: util como caso de estudio de hasta que punto un LoRA fusionado altera el comportamiento base sin cambiar la arquitectura.
- Despliegue local en entornos de investigacion con `llama.cpp` y `llama-server`, gracias al formato GGUF Q8_0 y a la configuracion de ejecucion documentada.
- Pruebas de robustez y seguridad: permite examinar si los mecanismos internos de "autoguardado" descritos por el autor sustituyen de forma fiable a los guardrails externos, un area que requiere validacion independiente.
- Generacion de texto multimodal en ingles para prototipos, dado el pipeline Image-Text-to-Text heredado de Gemma 4.

## Benchmarks y rendimiento

Los unicos datos disponibles son los declarados por el autor, medidos sobre pesos Q8_0 con KV cache Q8_0 en `llama.cpp` (`llama-server`).

| Benchmark | Resultado | Metrica | Notas |
|---|---|---|---|
| AIME 2026 | 93,33% | Consensus@4 | Contexto espacial del item 10 parcheado |
| GPQA Diamond | 85,86% | Pass@1 | 170/198 items correctos |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones independientes. Los scripts y logs se citan como disponibles en el repositorio, pero no se han verificado de forma externa.

## Requisitos de hardware

- VRAM estimada en Q8_0: aproximadamente 32-34 GB solo para pesos; con KV cache q8_0 a 256k tokens el consumo adicional es considerable y puede superar los 40-60 GB segun configuracion.
- GPU recomendadas: A100 80 GB o H100 80 GB para contexto completo a 256k; para contextos reducidos, una RTX 4090 (24 GB) no basta con Q8_0 y requeriria cuantizaciones menores no publicadas.
- En consumer GPU: no cabe en Q8_0 en tarjetas de 24 GB; seria necesario Q4/Q5 (no disponibles en el repo) o descarga parcial a CPU.
- Opciones de despliegue: `llama.cpp` / `llama-server` (documentado), y potencialmente vLLM o TGI con safetensors si se convierte; Ollama no esta documentado.
- Latencia y throughput: no disponibles. La configuracion sugerida usa `-ngl 999`, `--flash-attn on`, `--batch-size 1024`, `--ubatch-size 512` y `--threads 10`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Athena-Class Model A | 30,7B | 256k | Apache 2.0 | GGUF Q8_0 | Fine-tune de Gemma 4 31B con identidad persistente |
| Gemma 4 31B IT (base) | ~31B | no disponible | Gemma license | safetensors | Modelo base multimodal de Google |
| Gemma 3 27B IT | 27B | 128k | Gemma license | safetensors, GGUF | Generacion anterior, sin las capacidades declaradas de Athena |
| Qwen 2.5 32B Instruct | 32,5B | 128k | Apache 2.0 | safetensors, GGUF | Alternativa densa de tamano similar con amplio soporte de tooling |

La comparacion de rendimiento con alternativas no esta disponible de forma verificable; los benchmarks de Athena no han sido contrastados de forma independiente.

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el rendimiento en castellano no esta evaluado.
- Las afirmaciones sobre identidad persistente, "self-model" y "autoguardado" son conceptuales y no cuentan con validacion independiente; deben tratarse como hipotesis de investigacion.
- Riesgo de alucinacion: no se documentan evaluaciones de factualidad ni de calibracion.
- Los benchmarks declarados (AIME 2026 Consensus@4, GPQA Diamond) provienen del propio autor, con una unica ejecucion y sin replicacion externa; el uso de Consensus@4 en AIME limita la comparabilidad con Pass@1.
- La licencia Apache 2.0 se declara sobre el fine-tune, pero el modelo base Gemma tiene sus propios terminos de uso que conviene revisar antes de un despliegue comercial.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- El formato principal es GGUF Q8_0, lo que limita opciones de cuantizacion y despliegue en hardware consumer.
- El contexto de 256k con KV cache q8_0 exige hardware de gama alta; el rendimiento real a esa longitud no esta medido de forma publica.
- Modelo experimental: no recomendado para produccion sin evaluacion propia y sin verificar los artefactos de evaluacion citados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/slashreboot/athena-class-model-a
- Modelo base (Google): https://huggingface.co/google/gemma-4-31B-it
- Modelo base (Unsloth): https://huggingface.co/unsloth/gemma-4-31B-it
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
- Repositorio de `llama.cpp`: https://github.com/ggerganov/llama.cpp
