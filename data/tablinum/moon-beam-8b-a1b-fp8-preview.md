# tablinum/Moon-Beam-8B-A1B-FP8-Preview

## Resumen

Moon-Beam 1 · 8B-A1B · FP8 es la version cuantizada en FP8 de Moon-Beam-8B-A1B, un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por tablinum. Con 7.893.392.800 parametros totales y aproximadamente 1.000 millones activos por token, la arquitectura se identifica como `bailing_hybrid` y esta orientada a generacion de texto conversacional con modo de razonamiento y soporte de tool-calling.

El modelo esta disenado para responder a partir de pasajes recuperados de una biblioteca buscable gestionada por la herramienta terrabeam. En las pruebas del autor sobre 1.000 preguntas de SimpleQA, el modelo acerto 601 con la biblioteca activada y solo 30 sin ella, lo que indica que su rendimiento factual depende fuertemente de la recuperacion externa. Esta version FP8 reduce los pesos a 8,41 GB, aproximadamente la mitad del checkpoint completo en BF16 (16 GB), pensada para servirse con vLLM o SGLang.

Con una ventana de contexto de 131.072 tokens, licencia MIT y soporte de etiquetas think para el modo de razonamiento, es relevante para desarrolladores que despliegan modelos MoE de tamano medio en GPU de 16-24 GB y necesitan un flujo RAG integrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (`bailing_hybrid`), codigo personalizado |
| Parametros totales | 7.893.392.800 (8B) |
| Parametros activos | Aproximadamente 1.000 millones por token |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | FP8 (8,41 GB de pesos); existen builds GGUF en repositorio separado |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 8,4 GB |
| Modelo base | tablinum/Moon-Beam-8B-A1B |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos hibrida identificada en los metadatos como `bailing_hybrid`, implementada con codigo personalizado (`trust-remote-code`). Weather de unos 8.000 millones de parametros totales, solo aproximadamente 1.000 millones se activan por token, lo que reduce el coste computacional por paso al estilo de los modelos MoE dispersos.

Segun la model card, el modelo esta entrenado especificamente para responder a partir de pasajes que una biblioteca buscable le entrega, mediante la herramienta terrabeam. Incluye un modo de razonamiento activado por defecto (etiquetas think) que puede desactivarse por peticion con `enable_thinking: false`. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni detalles de la innovacion del modo híbrido. El modelo se publica como version cuantizada a FP8 del checkpoint base Moon-Beam-8B-A1B, y existe una version posterior, Moon-Beam 1.5, que reduce el razonamiento un 31 % y refuerza el autochequeo.

## Capacidades

- Generacion de texto conversacional en ingles.
- Modo de razonamiento (thinking mode) activado por defecto, desactivable por peticion.
- Soporte de tool-calling / function calling.
- Integracion con una biblioteca buscable mediante terrabeam para respuestas basadas en recuperacion.
- Razonamiento matematico y de multiples pasos, con rendimiento notable en pruebas de matematicas y ciencias.
- Capacidades de agente y razonamiento de varios pasos (mencionadas en la version 1.5 como swarm y `RalphLoop`).
- Compatibilidad con vLLM y SGLang para despliegue.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Atencion factual asistida por recuperacion: usar el modelo junto con terrabeam para responder preguntas de dominio con citas de pasajes recuperados; el salto de 30 a 601 aciertos en SimpleQA muestra su utilidad en sistemas RAG con biblioteca controlada.
- Asistente conversacional en ingles con contexto largo: su ventana de 131.072 tokens permite mantener conversaciones extensas o procesar documentos largos en un unico prompt.
- Agente con tool calling: integrar el modelo en flujos de automatizacion donde debe invocar funciones externas, como busquedas o consultas a APIs, mediante function calling.
- Resolucion de problemas matematicos y cientificos: su puntuacion en GSM8K (95,53 %) y MATH-500 (86,00 %) lo hace adecuado para tutoria o generacion de soluciones razonadas en ese ambito.
- Despliegue en servidores de inferencia con vLLM o SGLang: apto para entornos que ya sirven modelos via API compatible con OpenAI, con un peso de 8,41 GB que cabe en GPU de 16 GB.
- Prototipado de agentes de autochequeo: su modo de razonamiento y las capacidades de swarm de la version 1.5 facilitan la construccion de pipelines de verificacion iterativa.
- Analisis de preguntas dificiles con biblioteca propia: con EngramBench paso del 12,1 % al 86,5 % y en AA-Omniscience del 10,5 % al 28,0 % con biblioteca abierta, lo que lo hace util en evaluacion de conocimiento con corpus propio.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card. Todos los resultados comparan Moon-Beam 1 con su modelo base Ling-3.0-tiny, sin la biblioteca abierta.

| Benchmark | Moon-Beam 1 | Ling-3.0-tiny (base) |
|---|---|---|
| GSM8K-Platinum | 98,10 % | 97,77 % |
| GSM8K | 95,53 % | 94,92 % |
| MATH-500 | 86,00 % | 84,40 % |
| AIME 2024 | 72,08 % | 65,00 % |
| AIME 2026 | 60,83 % | 51,67 % |
| AIME 2025 | 55,00 % | 53,33 % |
| GPQA Diamond | 54,17 % | 50,51 % |
| HMMT Feb 2025 | 52,92 % | 42,92 % |
| HMMT Feb 2026 | 31,82 % | 28,03 % |
| IMO-AnswerBench | 18,75 % | 15,25 % |
| Humanity's Last Exam | 5,89 % | 4,08 % |
| SimpleQA (biblioteca abierta) | 601 / 1.000 | no disponible |
| SimpleQA (biblioteca cerrada) | 30 / 1.000 | no disponible |
| EngramBench (con biblioteca) | 86,5 % (desde 12,1 %) | no disponible |
| AA-Omniscience (con biblioteca) | 28,0 % (desde 10,5 %) | no disponible |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP8 ocupan 8,41 GB; con overhead de KV cache y activaciones, se recomienda al menos 12-16 GB de VRAM para contexto moderado, y mas para la ventana completa de 131.072 tokens.
- GPU recomendadas: A100, H100, L40S para servidores; RTX 4090 (24 GB) y RTX 4080 (16 GB) como opciones consumer.
- Cabe en GPU consumer: si, en tarjetas de 16 GB o superiores con cuantizacion FP8 y contexto reducido.
- Opciones de despliegue: vLLM y SGLang documentados por el autor; la version GGUF permite llama.cpp y Ollama. Requiere `--trust-remote-code`, Linux o WSL 2 en Windows.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- La biblioteca por defecto que consume terrabeam ocupa 6,6 GB adicionales en disco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Moon-Beam 1 · 8B-A1B · FP8 | 8B totales, ~1B activos | 131.072 | MIT | en | MoE hibrida, modo thinking, tool calling |
| Ling-3.0-tiny (modelo base) | no disponible | no disponible | no disponible | no disponible | Base sobre la que se afina Moon-Beam 1 |
| Moon-Beam 1.5 · 8B-A1B (Preview) | 8B totales, ~1B activos | no disponible | MIT (segun version 1) | en | Version posterior con razonamiento un 31 % mas corto |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento factual muy dependiente de la biblioteca externa: sin terrabeam, SimpleQA cae de 601 a 30 aciertos sobre 1.000.
- Solo soporta ingles; no se documentan otros idiomas.
- Riesgo de alucinacion en preguntas factuales sin recuperacion; el modelo esta entrenado para responder a partir de pasajes.
- El modo de razonamiento esta activado por defecto y consume tokens adicionales; puede desactivarse por peticion.
- No se recomienda decodificacion greedy: el autor advierte de bucles de repeticion en razonamientos largos; usar temperatura 1.0, top-p 0.95 y top-k 20.
- Requiere codigo personalizado (`trust-remote-code`), lo que implica revisar el codigo antes de ejecutarlo en produccion.
- Licencia MIT permite uso comercial, pero el modelo depende de una biblioteca externa (terrabeam) con su propio software.
- Existe una version 1.5 mas reciente con mejoras en razonamiento, autochequeo y GGUF de 1 bit; esta version FP8 puede quedar desactualizada.
- No se han documentado sesgos especificos ni resultados de evaluacion de seguridad en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-FP8-Preview
- Modelo base completo: https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Version GGUF: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF
- Version 1.5 (Preview): https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-FP8
- Dataset de la biblioteca: https://huggingface.co/datasets/tablinum/tablinum-3
- Resultados graduados: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF/tree/main/stats
- Repositorio terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Instalador de terrabeam: https://raw.githubusercontent.com/chadstthomas-svg/terrabeam/master/install.sh
- Release terrabeam 0.7.5: https://github.com/chadstthomas-svg/terrabeam/releases/tag/v0.7.5
- Script de evaluacion Engram: https://huggingface.co/datasets/tablinum/tablinum-3/blob/main/code/engram_eval.py
