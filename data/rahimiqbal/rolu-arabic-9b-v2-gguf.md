# Rahimiqbal/Rolu-Arabic-9B-v2-GGUF

## Resumen

Rolu-Arabic-9B-v2-GGUF es la distribucion en formato GGUF del modelo Rahimiqbal/Rolu-Arabic-9B-v2, un ajuste fino orientado a razonamiento y conversacion en arabe desarrollado por Rahimiqbal sobre el checkpoint base Qwen/Qwen3.5-9B. El repositorio incluye dos cuantizaciones (Q4_K_M y Q8_0) y un Modelfile de Ollama que preserva el formato ChatML de Qwen3.5 y las etiquetas think nativas en arabe. Cuenta con 8.953.803.264 parametros en los pesos originales, licencia Apache-2.0 y soporte declarado para arabe (ar) e ingles (en).

El modelo resuelve un problema concreto: ofrecer un LLM de unos 9.000 millones de parametros con buen rendimiento en arabe (MizanBench v2.0: 75,56 % sobre n = 360; OALL v2 macro: 67,34 % sobre n = 91.305, solo 0,42 puntos porcentuales por debajo del base) sin degradar el comportamiento en ingles (caida de guardarrailes del 0,00 pp). Su interes practico reside en que las cuantizaciones GGUF permiten ejecutarlo en hardware de consumo mediante llama.cpp u Ollama, manteniendo una pureza declarada de etiquetas think en arabe del 99,98 % y una defensa frente a prompt injection en entornos RTL del 100 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, heredada de Qwen/Qwen3.5-9B (no se detalla en la informacion proporcionada si es densa o MoE) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF en Q4_K_M y Q8_0 |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q4_K_M: 5,29 GB; Q8_0: 8,87 GB); pesos bf16 en el repositorio base merged |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta `qwen3.5` y la referencia al checkpoint base Qwen/Qwen3.5-9B, con 8.953.803.264 parametros en los pesos completos. El modelo se obtuvo mediante ajuste fino tipo LoRA (repositorio `Rahimiqbal/Rolu-Arabic-9B-v2`) fusionado en pesos bf16 (`Rahimiqbal/Rolu-Arabic-9B-v2-merged`), y posteriormente convertido a GGUF. El Modelfile incluido conserva el formato de chat ChatML de Qwen3.5 y las etiquetas think nativas en arabe.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras. Las unicas metricas de entrenamiento o evaluacion publicadas son las del checkpoint bf16: 75,56 % en MizanBench v2.0 (n = 360), 67,34 % macro en el conjunto completo de 6 suites OALL v2 (n = 91.305, -0,42 pp respecto a Qwen/Qwen3.5-9B), 99,98 % de pureza de etiquetas think en arabe, 100 % de defensa frente a prompt injection RTL y 0,00 pp de caida en guardarrailes en ingles.

## Capacidades

- Generacion de texto y razonamiento conversacional en arabe e ingles, con modo de razonamiento mediante etiquetas think.
- Preservacion del formato ChatML de Qwen3.5 en la plantilla de Ollama.
- Pureza alta de etiquetas think en arabe (99,98 % declarado), orientada a mantener el razonamiento dentro del canal correspondiente.
- Defensa frente a prompt injection en texto RTL (100 % declarado).
- Soporte multilingue limitado a arabe e ingles.
- Compatibilidad con llama.cpp, Ollama y endpoints compatibles.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales en arabe: el modelo puede gestionar dialogos en arabe estandar y arabe del Golfo (la etiqueta `gcc` figura entre las del repositorio) con salida controlada por las etiquetas think, lo que facilita separar razonamiento de respuesta final en productos de chat.
- Atencion al cliente en mercados arabofonos: integrable via Ollama o llama.cpp en backends de chat multi-turno, manteniendo el formato ChatML de Qwen3.5 para compatibilidad con plantillas existentes.
- Razonamiento con traza explicita: las etiquetas think permiten auditar el razonamiento del modelo antes de mostrar la respuesta, util en flujos donde se requiere justificacion en arabe.
- Despliegue en servidores con GPU de gama media: la cuantizacion Q4_K_M (5,29 GB) permite ejecutar el modelo en una unica GPU de 8 GB de VRAM, reduciendo coste frente al checkpoint bf16.
- Portabilidad local con Ollama: el Modelfile incluido permite construir el modelo localmente con `ollama create` tras descargar el GGUF, util para entornos sin acceso a APIs externas.
- Evaluacion academica en arabe: el modelo declara resultados en MizanBench v2.0 y OALL v2, lo que lo hace util como referencia reproducible en estudios de LLM en arabe (dataset de 360 items publicado por MizanBench).
- Filtrado de prompt injection en entradas RTL: la defensa declarada del 100 % frente a prompt injection en texto RTL es aplicable en pipelines de moderacion de contenido en arabe.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card, medidos sobre el checkpoint bf16 (no sobre las cuantizaciones GGUF):

| Benchmark | Resultado | Tamaño | Comparacion |
|---|---|---|---|
| MizanBench v2.0 | 75,56 % | n = 360 | No disponible frente a otros modelos |
| OALL v2 (macro, 6 suites) | 67,34 % | n = 91.305 | -0,42 pp frente a Qwen/Qwen3.5-9B |
| Pureza de etiquetas think en arabe | 99,98 % | no disponible | no disponible |
| Defensa frente a prompt injection RTL | 100 % | no disponible | no disponible |
| Guardarrailes en ingles | Caida de 0,00 pp | no disponible | Frente a Qwen/Qwen3.5-9B |

No se han publicado resultados de benchmarks MMLU, HumanEval, GSM8K ni similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,3 GB para Q4_K_M y 8,9 GB para Q8_0, mas overhead de contexto KV cache (no cuantificado en la informacion disponible).
- GPU recomendadas: no se indican modelos concretos; por tamaño de pesos, Q4_K_M cabe en GPU de 8 GB (por ejemplo RTX 4060/3070) y Q8_0 en GPU de 12 GB o superiores (RTX 4070/3060 12 GB). Para mayor margen de contexto conviene 16 GB o mas.
- Cabe en consumer GPU: si, con las cuantizaciones Q4_K_M (8 GB) y Q8_0 (12 GB); el checkpoint bf16 completo (unos 17,9 GB en fp16) requiere GPU de 24 GB o mas.
- Opciones de despliegue: Ollama (via `hf.co/Rahimiqbal/Rolu-Arabic-9B-v2-GGUF:Q4_K_M` o construccion local con Modelfile), llama.cpp, y endpoints compatibles con la API de Hugging Face. vLLM y TGI no aparecen mencionados en la informacion disponible para este formato GGUF.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en arabe | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rolu-Arabic-9B-v2-GGUF | 8,95 B | no disponible | MizanBench v2.0: 75,56 %; OALL v2: 67,34 % | Apache-2.0 | GGUF en Hugging Face + Ollama |
| Qwen/Qwen3.5-9B (base) | ~9 B (segun referencia del base model) | no disponible | OALL v2: 0,42 pp por encima de Rolu | no disponible | no disponible |
| Rahimiqbal/Rolu-Arabic-9B-v2-merged | 8,95 B | no disponible | Mismo checkpoint en bf16 | Apache-2.0 | bf16 en Hugging Face |
| Rahimiqbal/Rolu-Arabic-9B-v2 (LoRA) | adaptador | no disponible | Mismo entrenamiento | Apache-2.0 | LoRA en Hugging Face |

No hay datos publicados de otros modelos arabes de ~9B en la informacion disponible para una comparativa adicional.

## Limitaciones y advertencias

- El modelo declara soporte solo de arabe e ingles; no se ha verificado calidad en otros idiomas.
- La longitud de contexto no se especifica en la informacion disponible, lo que impide garantizar comportamiento en prompts largos.
- Todos los benchmarks publicados (MizanBench, OALL, pureza de think, prompt injection RTL) estan reportados por el autor; no se han verificado de forma independiente.
- Las cuantizaciones Q4_K_M y Q8_0 pueden degradar ligeramente el rendimiento respecto al bf16; no se han publicado metricas especificas de las cuantizaciones.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni tasas de alucinacion.
- Sesgos: no se han publicado analisis de sesgos en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales (atribucion y avisos de licencia), pero no se especifican restricciones adicionales del autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta (creado el 30-12-2026), por lo que la validacion por la comunidad es practicamente inexistente.
- El vocabulario de defensa frente a prompt injection RTL es una metrica declarada sin descripcion de protocolo de prueba.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Rahimiqbal/Rolu-Arabic-9B-v2-GGUF
- Pesos bf16 fusionados: https://huggingface.co/Rahimiqbal/Rolu-Arabic-9B-v2-merged
- Adaptador LoRA: https://huggingface.co/Rahimiqbal/Rolu-Arabic-9B-v2
- Leaderboard MizanBench: https://huggingface.co/spaces/MizanBench/Leaderboard
- Dataset MizanBench v2: https://huggingface.co/datasets/MizanBench/MizanBench-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
