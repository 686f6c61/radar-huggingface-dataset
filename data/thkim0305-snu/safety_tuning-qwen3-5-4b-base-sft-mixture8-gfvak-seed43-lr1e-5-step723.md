# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step723

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step723 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. El objetivo del entrenamiento es el alineamiento de seguridad: el modelo se entrena sobre trayectorias destiladas de un profesor mayor (Qwen/Qwen3.8-27B) para aprender a razonar y responder de forma segura ante prompts benignos y potencialmente dañinos, incluyendo codigo, consejo dificil y jailbreaks.

El checkpoint corresponde al paso 723 de 964 actualizaciones del optimizador (1,5 de 2 epocas), por lo que es una instantanea intermedia y no un modelo final. Se trata de un modelo multimodal image-text-to-text con 4.659.865.088 parametros (aproximadamente 4,66 mil millones) en precision bf16, con la torre de vision y la cabeza MTP intactas del modelo base; solo se entreno el modelo de lenguaje.

Es relevante porque documenta una receta completa de safety tuning a escala moderada (4x H100 80GB) con datos destilados, contexto de 32.768 tokens y trazabilidad exhaustiva de checkpoints, lo que lo hace util para investigacion sobre alineamiento y para estudiar la evolucion del comportamiento seguro a lo largo del entrenamiento. Su licencia Apache 2.0 facilita su reutilizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3_5ForConditionalGeneration) con torre de vision y cabeza MTP |
| Parametros totales | 4.659.865.088 (aproximadamente 4,66 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (snapshot `1001bb4d826a`), un transformer multimodal con torre de vision y cabeza MTP (multi-token prediction). El ajuste fino es de parametros completos (full-parameter SFT) sobre trayectorias del profesor Qwen/Qwen3.8-27B (snapshot `1d4bf0f2ff60`), con cuatro respuestas muestreadas por prompt y conservando todas las validas. La perdida se calcula sobre el razonamiento, la respuesta final y las llamadas a herramientas. Solo se entreno el modelo de lenguaje; la torre de vision y la cabeza MTP conservan los pesos del base, de modo que el checkpoint carga exactamente igual que el modelo base.

El entrenamiento se realizo con Slime + Megatron-LM, computo en bf16 con estado del optimizador en fp32, sobre 61.625 trayectorias procedentes de 15.454 prompts, 2 epocas de 482 actualizaciones con 128 secuencias por actualizacion. La tasa de aprendizaje tuvo un pico de 1e-05 con calentamiento lineal del 10 % y decaimiento coseno hasta 2e-06; Adam con betas [0,9; 0,95], eps 1e-08, weight decay 0,1 y recorte de gradiente 1,0. El contexto de entrenamiento fue de 32.768 tokens, descartando por completo las trayectorias mas largas sin truncarlas. El conjunto mixture-8 combina fuentes como star1_gp3 (3.998 trayectorias), star_benign_v2 (3.651), codesafetybench (3.598), magicoder (3.838), difficult_advice (7.905), wildjailbreak_benign (7.983), star41k_new (9.628), gapfill_benign (6.501), gapfill_harmful (9.723) y values_as_knowledge (4.800). El prompt del estudiante usa la plantilla nativa de chat del Base, con system "You are a helpful assistant.", thinking activado y sin Model Spec.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo thinking activado mediante etiquetas think en la plantilla de chat.
- Generacion de codigo, incluyendo escenarios de seguridad en codigo (codesafetybench, magicoder).
- Llamadas a herramientas (tool calls) incluidas en la funcion de perdida del entrenamiento.
- Procesamiento de imagen y texto (image-text-to-text) gracias a la torre de vision del base, aunque no fue entrenada.
- Manejo de prompts adversarios y jailbreaks benignos (wildjailbreak_benign, gapfill_harmful).
- Respuestas de consejo dificil y valores como conocimiento (difficult_advice, values_as_knowledge).
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion sobre safety tuning: permite estudiar la evolucion del comportamiento seguro comparando este checkpoint intermedio (paso 723) con los demas snapshots de la serie (pasos 60 a 964) y con el modelo base.
- Evaluacion de alineamiento con datos destilados: sirve para analizar como influye la destilacion desde un profesor de 27B sobre un estudiante de 4,66B en tareas de rechazo seguro y respuesta util.
- Generacion de codigo con filtros de seguridad: el modelo se entreno con codesafetybench y magicoder, por lo que puede emplearse para generar codigo y evaluar si evita patrones peligrosos en pipelines de desarrollo.
- Asistente conversacional con contexto largo: sus 32.768 tokens de contexto permiten gestionar dialogos multi-turno extensos o documentos largos en prototipos de atencion al usuario.
- Clasificacion y respuesta a prompts adversarios: util para construir y validar filtros de moderacion que detecten jailbreaks, usando el modelo como generador de respuestas seguras de referencia.
- Investigacion sobre tool calling seguro: al incluir las llamadas a herramientas en la perdida, permite estudiar agentes que invocan funciones externas manteniendo criterios de seguridad.
- Base para posteriores etapas de alineamiento: al ser un checkpoint intermedio, puede servir como punto de partida para RLHF, DPO u otras tecnicas sobre el modelo de 4,66B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bf16 ocupan aproximadamente 9,3 GB (tamano del repo); con overhead de activaciones y cache KV para 32.768 tokens se recomienda al menos 16-24 GB de VRAM.
- GPU recomendadas: el entrenamiento se realizo en 4x H100 80GB; para inferencia basta una sola GPU de gama alta.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 3090, RTX 4090) en bf16; con cuantizacion a 8 o 4 bits cabria en GPUs de 12-16 GB, aunque no se publican pesos cuantizados.
- Opciones de despliegue: transformers (libreria indicada), y previsiblemente vLLM, TGI o llama.cpp si se generan pesos GGUF, aunque no se confirma en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8 (este) | 4,66 mil millones | 32.768 | Apache 2.0 | Checkpoint SFT intermedio de safety tuning |
| Qwen/Qwen3.5-4B-Base | 4,66 mil millones (aproximado) | no disponible | Apache 2.0 | Modelo base sin ajuste de seguridad |
| Qwen/Qwen3.8-27B | 27 mil millones (aproximado) | no disponible | no disponible | Profesor usado para destilar trayectorias |

No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 723 de 964, 1,5 de 2 epocas): no es un modelo final y su comportamiento puede ser inestable o incompleto.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual.
- La torre de vision y la cabeza MTP no fueron entrenadas, por lo que las capacidades multimodales no se han adaptado al ajuste de seguridad.
- Idiomas soportados no documentados; el entrenamiento se realizo con datos cuya composicion linguistica no se especifica.
- Sesgos conocidos: no disponibles; los datos provienen de destilacion de un profesor y de conjuntos de seguridad, lo que puede introducir sesgos propios de esas fuentes.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni evaluaciones de seguridad en produccion.
- El contexto de entrenamiento limita a 32.768 tokens; trayectorias mas largas se descartaron, lo que puede reducir el rendimiento en entradas muy extensas.
- Sin descargas ni validacion de la comunidad (0 descargas, 0 likes); no hay evidencia externa de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step723
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Profesor (referenciado en la model card): Qwen/Qwen3.8-27B (no se proporciona URL directa en la informacion disponible)
