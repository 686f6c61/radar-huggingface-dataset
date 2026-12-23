# ridloabelian/nusamed-qwen3-8b-mlx-4bit

## Resumen

NusaMed-8B v1.0 (MLX 4-bit) es una version cuantizada para Apple Silicon del modelo NusaMed-8B v1.0, un LLM especializado en triaje de urgencias de atencion primaria en Indonesia, tramites de BPJS FKTP y calculo de dosis. Lo desarrolla el autor independiente Ridlo Abelian dentro del ecosistema NusaStack, y se obtiene fusionando el modelo base Qwen/Qwen3-8B (licencia Apache-2.0) con el adaptador PEFT LoRA ridloabelian/nusamed-qwen3-8b-lora mediante `merge_and_unload`, seguido de una conversion a formato MLX 4-bit con `mlx_lm.convert`.

El modelo resuelve un nicho muy concreto: asistencia clinica en indonesio para atencion primaria, con enfasis en la identificacion de signos de alarma (red flags) que requieren derivacion inmediata, la navegacion del sistema de seguro publico BPJS y el calculo de dosis. Su relevancia actual radica en que permite ejecutar un modelo de 8 mil millones de parametros en un Mac con memoria unificada moderada (~6 GB minimos, 16 GB recomendados) sin depender de GPU dedicada ni de servicios en la nube, algo critico en entornos sanitarios con requisitos de privacidad.

La cuantizacion es de 4 bits con grupo de 64 (`q-bits=4, q-group-size=64`) en safetensors afines de MLX, y el repositorio ocupa 4,6 GB. El modelo soporta indonesio e ingles, y su licencia heredada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-8B), no disponible el detalle exacto de capas y atencion |
| Parametros totales | 8B (segun el nombre del modelo base Qwen/Qwen3-8B; no verificado en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 4-bit affine safetensors (`q-bits=4`, `q-group-size=64`); existe tambien una version GGUF `Q4_K_M` en otro repositorio |
| Idiomas soportados | Indonesio (id) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors en formato MLX (afine 4-bit); libreria `mlx` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/Qwen3-8B, un transformer de 8 mil millones de parametros, sobre el que se aplico un ajuste fino con un adaptador PEFT LoRA (ridloabelian/nusamed-qwen3-8b-lora) orientado al dominio medico indonesio. Posteriormente, el adaptador se fusiono con el modelo base mediante `merge_and_unload` y el resultado se convirtio a MLX 4-bit con `mlx_lm.convert`, usando cuantizacion afine de 4 bits con grupo de 64.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El autor referencia un informe tecnico en arXiv (2612.31735) titulado "NusaStack: An Open Zero-PyTorch Sovereign Indonesian AI Suite and NusaBench 1.0 Zero-Leakage Benchmarks", que describe el ecosistema y los benchmarks, pero los detalles de entrenamiento no aparecen en la model card. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en indonesio e ingles, con especializacion en terminologia clinica y administrativa sanitaria indonesia.
- Triaje de urgencias de atencion primaria (IGD FKTP): identificacion de signos de alarma y recomendacion de derivacion.
- Soporte para tramites y flujos de BPJS FKTP (seguro publico de salud indonesio).
- Calculo de dosis y orientacion farmacologica basica en el contexto de atencion primaria.
- Razonamiento conversacional multi-turno (pipeline `text-generation` / `conversational`).
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta modo de razonamiento explicito (etiquetas think) ni capacidades de vision o audio en la informacion disponible.
- Capacidades multilingues limitadas a indonesio e ingles.

## Casos de uso

- Triaje de urgencias en centros de atencion primaria (FKTP): el modelo puede recibir la descripcion de sintomas de un paciente en indonesio y devolver una evaluacion de signos de alarma con recomendacion de derivacion inmediata, gracias a su ajuste especifico en este dominio.
- Asistencia administrativa con BPJS: ayuda a interpretar requisitos, flujos de referencia y cobertura del seguro publico indonesio en conversaciones multi-turno, reduciendo la carga del personal administrativo.
- Apoyo al calculo de dosis: como asistente de consulta para profesionales sanitarios que necesitan verificar dosis orientativas antes de prescribir, siempre con supervision humana.
- Despliegue local en entornos con privacidad estricta: al ejecutarse en Apple Silicon con MLX y unos 6 GB de memoria unificada, permite procesar datos de pacientes sin salida a la nube, algo relevante para cumplimiento normativo sanitario.
- Formacion y simulacion clinica: generacion de escenarios de triaje y preguntas de evaluacion para personal sanitario en indonesio, usando el modelo en modo chat (`mlx_lm.chat`).
- Prototipado rapido en Mac: investigadores que quieran evaluar el comportamiento del modelo en tareas medicas indonesias pueden lanzarlo con `mlx_lm.generate` sin infraestructura GPU.
- Integracion en aplicaciones de escritorio para macOS: el formato MLX y la libreria `mlx-lm` facilitan incrustar el modelo en herramientas locales de consulta clinica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor referencia el dataset de evaluacion ridloabelian/nusamed-bench y el informe tecnico arXiv:2612.31735, pero la model card no incluye cifras concretas de MMLU, HumanEval, GSM8K ni de benchmarks clinicos.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~6 GB minimos segun la model card; se recomienda un Mac con 16 GB o mas para contextos largos.
- GPU recomendadas: Apple Silicon (serie M) con memoria unificada; el modelo esta pensado para Mac, no para GPU NVIDIA.
- Cabe en consumer GPU: si, en equipos Apple Silicon con al menos 6-8 GB de memoria unificada disponibles; no esta orientado a GPU dedicadas NVIDIA en este formato.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`, `mlx_lm.chat`); existe una version GGUF `Q4_K_M` en ridloabelian/nusamed-qwen3-8b-gguf para llama.cpp/Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaMed-8B MLX 4-bit | 8B | No disponible | Medico indonesio (triaje, BPJS, dosis), Apple Silicon | Apache-2.0 | Hugging Face (MLX 4-bit y GGUF Q4_K_M) |
| Qwen/Qwen3-8B (base) | 8B | No disponible | Generalista multilingue | Apache-2.0 | Hugging Face |
| ridloabelian/nusamed-qwen3-8b-lora | Adaptador sobre 8B | No disponible | Ajuste LoRA medico indonesio | Apache-2.0 (heredada) | Hugging Face |
| ridloabelian/nusamed-qwen3-8b-gguf | 8B | No disponible | Misma especializacion, formato GGUF Q4_K_M | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al estar ajustado sobre datos clinicos indonesios, puede reflejar sesgos de la practica medica local y del sistema BPJS.
- Riesgo de alucinacion: relevante en un dominio medico; el modelo puede generar recomendaciones clinicas o dosis incorrectas, por lo que requiere supervision profesional y no debe usarse como unica fuente de decision.
- Limitaciones de contexto o idioma: solo indonesio e ingles; la longitud de contexto no esta documentada, lo que dificulta planificar conversaciones largas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el uso en ambito sanitario exige evaluacion regulatoria adicional que la licencia no cubre.
- Caveats para produccion: no hay benchmarks publicados que respalden el rendimiento clinico; el modelo esta cuantizado a 4 bits, lo que puede degradar la precision frente al modelo base en tareas sensibles; el despliegue en este formato esta limitado a Apple Silicon (para otros entornos, usar la version GGUF).
- El recuento de parametros no esta verificado en la informacion proporcionada; el tamano de 8B se infiere del nombre del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ridloabelian/nusamed-qwen3-8b-mlx-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Adaptador LoRA: https://huggingface.co/ridloabelian/nusamed-qwen3-8b-lora
- Version GGUF + Ollama (Q4_K_M): https://huggingface.co/ridloabelian/nusamed-qwen3-8b-gguf
- Dataset de benchmark: https://huggingface.co/datasets/ridloabelian/nusamed-bench
- Playground interactivo: https://huggingface.co/spaces/ridloabelian/nusamed-playground
- Coleccion NusaStack: https://huggingface.co/collections/ridloabelian/nusastack-sovereign-indonesian-ai-ecosystem-6b1a3696a86cd3f073295032
- Coleccion Local LLM & Edge Quantization: https://huggingface.co/collections/ridloabelian/local-llm-and-edge-quantization-6b122280f52a0da39242f84c
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.31735
- Archivos de verificacion en el repo: `mlx_smoke_test.txt` y `checksums.sha256`
