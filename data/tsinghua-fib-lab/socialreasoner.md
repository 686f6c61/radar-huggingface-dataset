# tsinghua-fib-lab/SocialReasoner

## Resumen

SocialReasoner-4B-Preview es un modelo de lenguaje de 4.411 millones de parametros (aproximadamente 4,4B) desarrollado por tsinghua-fib-lab, un ajuste fino de Qwen3-4B-Instruct-2507 orientado a razonamiento social y simulacion de respuestas a encuestas. El modelo recibe un perfil de encuestado (datos demograficos, actitudes y experiencias personales), una pregunta de encuesta y un conjunto de opciones numeradas, y genera un analisis breve seguido de la prediccion de una opcion concreta.

Su relevancia radica en que aborda una tarea especifica y poco cubierta por los modelos generalistas: predecir respuestas humanas a encuestas a partir de perfiles psicograficos y actitudinales, lo que resulta util en investigacion social, ciencias del comportamiento y diseno de estudios. Se distribuye con licencia Apache 2.0 en formato FP32 Safetensors, con pesos derivados de Qwen3-4B-Instruct-2507 y tokenizer del equipo Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 Safetensors en el repo; cuantizacion a BF16/FP16 recomendada en la model card para GPU |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, una arquitectura transformer decoder-only de aproximadamente 4,4B de parametros, y ha sido ajustado para la tarea de razonamiento social y simulacion de respuestas a encuestas. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal es el formato de prompt estructurado: el modelo espera secciones etiquetadas (instruccion, informacion personal, perfil actitudinal y psicologico, pregunta, opciones y requisitos) y produce un analisis seguido de un numero de opcion entero como respuesta final. Requiere `transformers>=5.10.2` y `torch`, y se recomienda decodificacion con muestreo (`do_sample=True`, `temperature=1.0`, `top_p=1.0`, `top_k=0`) y hasta 2048 tokens nuevos.

## Capacidades

- Generacion de texto orientada a razonamiento social y simulacion de encuestados.
- Prediccion de opcion numerada a partir de un perfil de encuestado y una pregunta de encuesta.
- Generacion de analisis breve previo a la respuesta final.
- Soporte de chat template via `apply_chat_template`.
- Compatible con text-generation-inference y endpoints compatibles segun los tags del Hub.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Tool calling / function calling: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Simulacion de encuestas en investigacion social: dado un perfil de encuestado (edad, actitudes, experiencias), el modelo predice la opcion que elegiria en una pregunta concreta, permitiendo generar respuestas sinteticas para estudios piloto o analisis de sensibilidad.
- Pretest de cuestionarios: antes de lanzar una encuesta real, se pueden simular respuestas de perfiles diversos para detectar preguntas ambiguas o sesgos en las opciones.
- Analisis de opinion y segmentacion actitudinal: alimentando perfiles representativos de segmentos poblacionales, el modelo estima posiciones esperadas ante nuevas preguntas de interes publico.
- Generacion de datos sinteticos etiquetados: crear conjuntos de datos de pares (perfil, pregunta, respuesta) para entrenar o evaluar clasificadores de opinion.
- Investigacion en ciencias del comportamiento: estudiar la coherencia entre actitudes declaradas y respuestas predichas, usando el analisis intermedio del modelo como explicacion.
- Integracion en pipelines de estudio de mercado: con `text-generation-inference` o endpoints compatibles, servir predicciones de encuestados simulados a traves de una API para experimentos A/B de cuestionarios.
- Evaluacion de modelos de razonamiento social: usar el modelo como baseline en benchmarks de simulacion de encuestados frente a modelos generalistas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, aproximadamente 17,7 GB (tamano del repo); en BF16/FP16, en torno a 9 GB; en cuantizacion de 8 bits, aproximadamente 5 GB; en 4 bits, alrededor de 3 GB (estimaciones basadas en el numero de parametros, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para FP32/BF16 sin cuantizar; RTX 4090 (24 GB) suficiente en BF16.
- Cabe en GPU consumer: si, en RTX 4090 en BF16 y en GPUs de 8-12 GB con cuantizacion 8/4 bits.
- Opciones de despliegue: `transformers`, text-generation-inference (tag del Hub), endpoints compatibles; no se mencionan GGUF, llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SocialReasoner-4B-Preview | 4,4B | no disponible | Razonamiento social y simulacion de encuestas | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | ~4B | no disponible en esta ficha | Generacion de texto general | Apache 2.0 | Hugging Face |
| Alternativas especializadas en simulacion de encuestados | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo se diferencia de su base Qwen3-4B-Instruct-2507 por el ajuste especifico para la tarea de simulacion de respuestas a encuestas con formato de prompt estructurado y salida de opcion numerada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al derivar de Qwen3 y entrenarse para simular encuestados, puede heredar sesgos del modelo base y de los perfiles de entrenamiento.
- Riesgo de alucinacion: el modelo genera un analisis previo a la opcion; dicho analisis puede contener afirmaciones no fundamentadas en el perfil proporcionado.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles; el ejemplo de la model card esta en ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo LICENSE del repo por contener pesos derivados de Qwen3-4B-Instruct-2507 y tokenizer del equipo Qwen.
- Caveats para produccion: es una version "Preview" con muy pocas descargas (12) y likes (2), sin benchmarks publicados; el repo se distribuye en FP32 (17,7 GB), lo que exige conversion a BF16/FP16 o cuantizacion para despliegue eficiente. Requiere `transformers>=5.10.2`. La salida esperada es un entero de opcion; conviene validar y parsear la respuesta en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/tsinghua-fib-lab/SocialReasoner
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
