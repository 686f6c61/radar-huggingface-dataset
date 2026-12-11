# SicariusSicariiStuff/Question_Builder

## Resumen

Question_Builder es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.1-8B, publicado por el usuario SicariusSicariiStuff en Hugging Face. Su proposito declarado no es responder preguntas, sino generarlas: el modelo esta disenado para producir preguntas a partir de fragmentos de texto cortos, con el objetivo de facilitar la creacion de datasets para la comunidad open source. Es, por tanto, una herramienta auxiliar de generacion de datos mas que un asistente conversacional general.

El modelo hereda la arquitectura transformer decoder-only de Llama 3.1 8B, con 8.030.261.248 parametros totales (aproximadamente 8 mil millones) y pesos en formato safetensors en bfloat16. El repositorio ocupa 16,1 GB e incluye una variante GGUF publicada en un repositorio separado. Esta etiquetado para generacion de texto y conversacion, con soporte unicamente del idioma ingles.

Su relevancia es acotada: se trata de un modelo de nicho con 142 descargas y 12 likes en el momento de la consulta, orientado a un caso de uso muy especifico (generacion de preguntas para sintesis de datasets). No dispone de documentacion sobre datos de entrenamiento, benchmarks ni proceso de alineamiento, por lo que debe evaluarse con cautela antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 3.1 8B, no confirmada en la model card) |
| Tipos de cuantizacion | bfloat16 (FP16) y GGUF (repositorio separado) |
| Idiomas soportados | ingles (en) |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint meta-llama/Llama-3.1-8B, por lo que conserva la arquitectura transformer decoder-only con atencion por causalidad propia de la familia Llama 3.1. No se especifica en la model card el numero de tokens de entrenamiento, la composicion del dataset de ajuste, ni si se emplearon tecnicas de RLHF, DPO o SFT. La unica informacion disponible es que se trata de un fine-tune orientado a la generacion de preguntas y que los pesos se publican en bfloat16.

No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, mezcla de expertos, etc.). La model card recomienda una configuracion de muestreo concreta para el uso previsto: temperatura 1, top_p 1, top_k 1, typical_p 1, min_p 1 y repetition_penalty 1.2, descrita como "debug-deterministic". Es decir, top_k 1 implica decodificacion greedy efectiva, con penalizacion de repeticion para evitar bucles.

## Capacidades

- Generacion de preguntas a partir de fragmentos de texto cortos: es el proposito central del modelo.
- Generacion de texto en ingles con el estilo y capacidades heredadas de Llama 3.1 8B.
- Etiquetado como modelo conversacional y de tool use, aunque no se detalla el formato de llamada a herramientas.
- Uso recomendado via API, segun la model card.
- Longitud de entrada recomendada: unas pocas frases cortas.
- No se documentan capacidades de vision, audio, modo de razonamiento explicito ni soporte multilingue mas alla del ingles.

## Casos de uso

- Sintesis de datasets de preguntas: dado un parrafo corto, el modelo genera preguntas asociadas que pueden emparejarse con respuestas para construir corpus de entrenamiento o evaluacion.
- Generacion de FAQs a partir de documentacion tecnica: se le pasa un fragmento de manual o README y produce preguntas candidatas para una seccion de preguntas frecuentes.
- Aumento de datos para entrenamiento de modelos de QA: se generan preguntas sinteticas sobre un dominio concreto para ampliar el conjunto de entrenamiento.
- Creacion de bancos de preguntas para evaluacion: util para construir tests internos de comprension lectora sobre corpus propios.
- Preprocesado en pipelines de anotacion: integrado via API en un flujo que convierte documentos en preguntas para anotadores humanos.
- Generacion de prompts de sondeo en sistemas de evaluacion de LLM: producir preguntas de prueba sobre un texto dado para medir la calidad de otro modelo.
- Prototipado rapido de asistentes de estudio: a partir de apuntes cortos, generar preguntas de repaso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16/FP16: aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 20-24 GB o mas.
- VRAM estimada en cuantizacion GGUF de 8 bits: en torno a 8-9 GB; en 4 bits: en torno a 5-6 GB (estimaciones segun el tamano de parametros, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100 para despliegue concurrente; RTX 4090 (24 GB) suficiente para FP16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en FP16, y en GPUs de 8-12 GB con cuantizacion GGUF de 4-8 bits.
- Opciones de despliegue: transformers, text-generation-inference (etiquetado endpoints_compatible), llama.cpp/Ollama mediante el repositorio GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Question_Builder | 8,03 B | no disponible | llama3 | Hugging Face (142 descargas) | Fine-tune de nicho para generar preguntas |
| meta-llama/Llama-3.1-8B | 8,03 B | 128 K (segun model card oficial) | llama3 | Hugging Face (ampliamente usado) | Modelo base; capacidades generales |
| Mistral-7B-Instruct | 7,2 B | 32 K | Apache 2.0 | Hugging Face | Alternativa generalista con licencia permisiva |
| Qwen2.5-7B-Instruct | 7,6 B | 128 K | Apache 2.0 | Hugging Face | Alternativa multilingue con tool calling documentado |

Los datos de Llama 3.1 8B, Mistral-7B-Instruct y Qwen2.5-7B-Instruct corresponden a sus model cards publicas; no se dispone de comparaciones de rendimiento directas con Question_Builder.

## Limitaciones y advertencias

- El modelo no responde preguntas: su uso fuera de la generacion de preguntas puede dar resultados pobres o incoherentes.
- Solo soporta ingles; el rendimiento en castellano no esta documentado y previsiblemente sera deficiente.
- No se documentan datos de entrenamiento ni proceso de alineamiento, lo que impide evaluar sesgos y riesgo de alucinacion de forma rigurosa.
- La licencia llama3 (Llama 3 Community License) impone restricciones de uso comercial y obligaciones de atribucion; debe revisarse antes de desplegar en produccion.
- La model card recomienda entradas de pocas frases; textos largos pueden degradar la calidad de las preguntas generadas.
- El modelo tiene muy poca adopcion (142 descargas, 12 likes), sin evidencia externa de robustez.
- No hay informacion sobre la longitud de contexto efectiva tras el fine-tune; no asumir los 128 K del modelo base sin verificar.
- Riesgo de repeticiones y bucles mitigado solo parcialmente por la configuracion de muestreo recomendada (repetition_penalty 1.2, top_k 1).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SicariusSicariiStuff/Question_Builder
- Version GGUF: https://huggingface.co/SicariusSicariiStuff/Question_Builder_GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
