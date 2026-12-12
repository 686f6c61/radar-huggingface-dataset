# sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v5

## Resumen

Qwen3-4B-2507-Turkish-Legal-QA-v5 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario sinanelms y orientado a la respuesta de preguntas juridicas en turco. El modelo parte de la arquitectura Qwen3 de 4.022 millones de parametros y aplica un entrenamiento en dos fases: un SFT (supervised fine-tuning) sobre 10.000 ejemplos de legislacion turca, NLI juridico y preguntas de derecho laboral y de extranjeria, seguido de un DPO (direct preference optimization) con 1.200 pares de preferencia centrados en la prevencion de alucinaciones y en la coherencia con NLI.

El modelo se distribuye en formato safetensors en BF16, con licencia Apache 2.0, y esta disenado especificamente para el dominio del derecho turco. Su interes radica en que combina un modelo base pequeno (4B) con un entrenamiento especializado y una evaluacion publicada sobre benchmarks juridicos propios (Master-1000, Non-OSYM-649 y un conjunto held-out de 200 preguntas), lo que permite evaluar su rendimiento real en tareas de derecho turco con y sin recuperacion aumentada (RAG).

La relevancia actual del modelo esta en su enfoque de "dominio estrecho pero medido": frente a modelos generalistas, ofrece una alternativa ligera y desplegable en hardware de consumo para asistentes juridicos en turco, con resultados documentados que lo situan por encima del modelo base en varios de los benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | BF16 (pesos originales); GGUF Q8_0, Q5_K_M y Q4_K_M en el repositorio GGUF del autor |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3, con 4.022 millones de parametros, ajustado sobre Qwen/Qwen3-4B-Instruct-2507. El entrenamiento se realizo en una NVIDIA A100 en dos etapas. La primera, Stage 3 SFT, utilizo 10.000 ejemplos compuestos por legislacion turca, datos de NLI juridico y pares de pregunta-respuesta de derecho laboral y de extranjeria, con un diseno declarado de "cero fuga de test" (zero test leakage). Esta etapa se ejecuto durante 625 pasos y la perdida de entrenamiento descendio de 2,2756 a 1,0687.

La segunda etapa consistio en un DPO con TRL sobre 1.200 pares de preferencia orientados a la prevencion de alucinaciones y a la coherencia en NLI, con 75 pasos y una perdida final de 0,305196. Los pesos resultantes se fusionaron en BF16. Los conjuntos de datos empleados son sinanelms/hukukisorularV2, Turkish-NLI/legal_nli_TR_V1 y enes1863/turkish-foreigners-labor-law-benchmark. No se detalla en la informacion disponible la composicion exacta del corpus, el numero total de tokens de entrenamiento ni si se aplicaron tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y respuesta a preguntas en turco sobre materia juridica.
- Razonamiento sobre legislacion turca, incluyendo derecho laboral y derecho de extranjeria.
- Capacidad de NLI (inferencia de lenguaje natural) juridica, entrenada de forma explicita.
- Prevencion de alucinaciones mediante DPO, con un objetivo declarado de reducir respuestas inventadas.
- Funcionamiento en modo sin RAG y con RAG hibrido (BM25 + BGE-M3 + reranker bge-reranker-v2-m3), segun la evaluacion publicada.
- Soporte de conversacion multi-turno (etiqueta conversational en los tags del repositorio).
- Compatibilidad con text-generation-inference y endpoints compatibles (tags del repositorio).
- Capacidades multilingues: limitadas al turco segun el campo language del modelo.

## Casos de uso

- Asistencia juridica en turco para ciudadanos: el modelo puede responder consultas sobre legislacion turca y derecho laboral, apoyandose en su entrenamiento SFT sobre 10.000 ejemplos de mevzuat y QA juridico.
- Prevencion de alucinaciones en respuestas legales: gracias al DPO sobre 1.200 pares de preferencia, es adecuado en escenarios donde una respuesta inventada sobre normativa tiene consecuencias graves, como orientacion preliminar a clientes.
- Sistemas de RAG juridico: el modelo esta evaluado en modo hibrido (BM25 + BGE-M3 + reranker) y puede integrarse como generador final en un pipeline de recuperacion de articulos legales, donde alcanza un 22,80 % en LawChatAI con RAG hibrido v2.
- Clasificacion y NLI de textos juridicos: su entrenamiento en legal_nli_TR_V1 le permite tareas de inferencia y coherencia entre premisas y hipotesis legales, util en revision de contratos o expedientes.
- Atencion a extranjeros en materia laboral: el uso del dataset turkish-foreigners-labor-law-benchmark lo orienta a consultas de trabajadores extranjeros en Turquia, un nicho con normativa especifica.
- Despliegue en hardware de consumo: con cuantizaciones GGUF Q4_K_M o Q5_K_M puede ejecutarse en equipos con GPU de gama media o incluso en CPU, lo que facilita prototipos y demos de asistentes juridicos sin infraestructura dedicada.
- Evaluacion y comparacion de modelos juridicos: sirve como referencia en benchmarks propios del autor (Master-1000, Non-OSYM-649) para medir mejoras de versiones futuras.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Modalidad | Puntuacion | Notas |
|---|---|---|---|
| Turkish Legal QA held-out (200) | Hybrid RAG v2 | 78,33 % | BGE-M3 coseno 0,8131; recall de articulo 68,00 % |
| Turkish Legal QA held-out (200) | No-RAG | 65,94 % | BGE-M3 coseno 0,7790; recall de articulo 43,58 % |
| Master-1000 | No-RAG | 65,52 % | BGE-M3 coseno 0,7872; recall 40,05 %; adversarial 15,38 % (6/39) |
| Non-OSYM-649 | No-RAG | 58,71 % | LawChatAI 3,89 %; Enes Bilgi 76,00 %; Enes Vaka 94,00 %; Legal-NLI 56,67 %; MMLU 63,00 % |
| LawChatAI 72 | Hybrid RAG v2 | 22,80 % | Recall de articulo obligatorio 19,37 %; cero alucinacion 15,28 % |

Comparativa con el modelo base y otras variantes en Non-OSYM-649 (No-RAG): Qwen3-4B-Instruct-2507 base 54,20 %; v4 60,82 %; v5 58,71 %; v6 57,28 %; Domyn-Edge-4B v1 54,06 %. En el benchmark held-out de 200 preguntas con Hybrid RAG v2, v5 obtiene 78,33 %, frente a 81,89 % de v4 y 80,18 % de v6.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 8 GB solo para pesos (4.022 millones de parametros a 2 bytes), mas overhead de activaciones y KV cache; en la practica se recomiendan 10-12 GB.
- VRAM estimada en GGUF Q8_0: en torno a 4,5-5 GB de pesos.
- VRAM estimada en GGUF Q5_K_M: en torno a 3-3,5 GB.
- VRAM estimada en GGUF Q4_K_M: en torno a 2,5-3 GB.
- GPU recomendadas: A100 (usada en el entrenamiento), H100 para produccion de alta concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia comoda en BF16 o Q8_0.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en Q8_0, y en tarjetas con 4-6 GB en Q4_K_M; tambien es viable en CPU con llama.cpp.
- Opciones de despliegue: transformers, text-generation-inference (tag del repositorio), llama.cpp y Ollama mediante los GGUF publicados, y vLLM para servir en BF16.
- Latencia y throughput: el autor reporta 79,9 tok/s en la configuracion no-RAG del benchmark Master-1000 (entorno no especificado); no hay datos adicionales de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Non-OSYM-649 (No-RAG) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-2507-Turkish-Legal-QA-v5 | 4,02B | no disponible | 58,71 % | Apache 2.0 | HF (safetensors + GGUF) |
| Qwen3-4B-2507-Turkish-Legal-QA-v4 | 4,02B | no disponible | 60,82 % | Apache 2.0 | HF (GGUF) |
| Qwen3-4B-2507-Turkish-Legal-QA-v6 | 4,02B | no disponible | 57,28 % | Apache 2.0 | HF (GGUF) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,02B | no disponible | 54,20 % | Apache 2.0 | HF |
| Domyn-Edge-4B-Turkish-Legal-QA-v1 | 4B (aprox.) | no disponible | 54,06 % | no disponible | HF (GGUF) |

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente en turco; su uso en otros idiomas no esta soportado ni evaluado.
- Riesgo de alucinacion juridica: aunque el DPO busca reducirla, el benchmark reporta solo un 15,28 % de "cero alucinacion" en LawChatAI con RAG hibrido, lo que indica que la mayoria de respuestas pueden contener inexactitudes.
- Los benchmarks son propios del autor y no han sido verificados de forma independiente; deben interpretarse con cautela.
- El rendimiento en benchmarks generales (MMLU 63,00 %) es moderado y refleja el foco estrecho del ajuste.
- No se dispone de informacion sobre sesgos especificos, composicion del dataset de entrenamiento ni evaluaciones de robustez.
- La licencia Apache 2.0 permite uso comercial, pero el contenido juridico generado no constituye asesoramiento legal y requiere supervision profesional.
- La longitud de contexto no se detalla en la informacion disponible; conviene verificar la del modelo base antes de desplegarlo en produccion.
- El modelo tiene muy poca traccion (267 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que su mantenimiento futuro es incierto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v5
- Repositorio GGUF: https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v5-GGUF
- Version anterior v4 (GGUF): https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v4-GGUF
- Version v6 (GGUF): https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v6-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset hukukisorularV2: https://huggingface.co/datasets/sinanelms/hukukisorularV2
- Dataset legal_nli_TR_V1: https://huggingface.co/datasets/Turkish-NLI/legal_nli_TR_V1
- Dataset turkish-foreigners-labor-law-benchmark: https://huggingface.co/datasets/enes1863/turkish-foreigners-labor-law-benchmark
- Benchmark turkish-legal-tum-hukuk-bench: https://huggingface.co/datasets/sinanelms/turkish-legal-tum-hukuk-bench
- Benchmark turkish-legal-eval-master-1000: https://huggingface.co/datasets/sinanelms/turkish-legal-eval-master-1000
- Benchmark turkish-legal-non-osym-bench-649: https://huggingface.co/datasets/sinanelms/turkish-legal-non-osym-bench-649
- Modelo Domyn-Edge-4B v1: https://huggingface.co/sinanelms/Domyn-Edge-4B-Turkish-Legal-QA-v1-GGUF
- Modelo Qwen2.5-7B-DoRA: https://huggingface.co/sinanelms/Qwen2.5-7B-Instruct-Turkish-Legal-DoRA-GGUF
- Modelo Gemma4-E2B v4: https://huggingface.co/sinanelms/Gemma4-E2B-Turkish-Legal-QA-v4-GGUF
