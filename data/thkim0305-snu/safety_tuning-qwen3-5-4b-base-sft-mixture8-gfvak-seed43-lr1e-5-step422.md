# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step422

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step422 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. El entrenamiento se encuentra en curso: este snapshot corresponde a la actualizacion 422 de 964 del optimizador (0,876 de 2 epocas), por lo que no es un modelo final sino una instantanea parcial. El objetivo es el ajuste de seguridad (safety tuning) mediante la destilacion de trayectorias generadas por un modelo profesor de mayor tamano, Qwen/Qwen3.8-27B.

El modelo conserva la arquitectura multimodal del base: pesos bf16 en formato `Qwen3_5ForConditionalGeneration`, con la torre de vision y la cabeza MTP intactas (solo se entreno el modelo de lenguaje). Esto implica que el checkpoint carga exactamente igual que el modelo base y mantiene la capacidad de procesar entradas imagen-texto, aunque el entrenamiento se centro en el componente linguistico.

Con 4.659.865.088 parametros totales y una ventana de contexto de 32.768 tokens, el modelo se posiciona en la gama de 4B, apto para despliegue en hardware de consumo con cuantizacion. Su relevancia radica en el enfoque de destilacion de seguridad sobre un base multimodal y en la publicacion de checkpoints intermedios, lo que permite estudiar la evolucion del ajuste de seguridad a lo largo del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3_5ForConditionalGeneration), con torre de vision y cabeza MTP |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | 32.768 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base y emplea la clase `Qwen3_5ForConditionalGeneration`, que integra un modelo de lenguaje transformer con una torre de vision para entradas imagen-texto y una cabeza MTP (multi-token prediction). En este checkpoint solo se actualizaron los pesos del modelo de lenguaje; la torre de vision y la cabeza MTP conservan los pesos originales del base. El entrenamiento se realizo con Slime + Megatron-LM en bf16 con estado del optimizador en fp32, sobre 4 GPU H100 de 80 GB.

El ajuste es un SFT de parametros completos sobre trayectorias generadas por el profesor Qwen/Qwen3.8-27B (cuatro respuestas muestreadas por prompt, conservando todas las validas). El conjunto mixture-8 comprende 61.625 trayectorias provenientes de 15.454 prompts, con fuentes como star41k_new (9.628), gapfill_harmful (9.723), wildjailbreak_benign (7.983), difficult_advice (7.905) y codesafetybench (3.598), entre otras. La perdida se calcula sobre el razonamiento, la respuesta final y las llamadas a herramientas. Se empleo una tasa de aprendizaje pico de 1e-05 con calentamiento lineal del 10% y decaimiento coseno hasta 2e-06, Adam con betas [0,9, 0,95], weight decay 0,1 y recorte de gradiente 1,0. Las trayectorias mas largas de 32.768 tokens se excluyeron por completo, nunca se truncaron. El prompt del estudiante usa la plantilla nativa de chat del base con modo thinking activado.

## Capacidades

- Generacion de texto conversacional y razonamiento con modo thinking activado por defecto en la plantilla de chat.
- Razonamiento multi-paso y cadenas de pensamiento, entrenado sobre trayectorias con razonamiento explicito.
- Llamadas a herramientas (tool calling / function calling), ya que la perdida cubre las llamadas a herramientas de las trayectorias del profesor.
- Generacion de codigo, con datos especificos de seguridad en codigo (codesafetybench) y de generacion de codigo (magicoder).
- Procesamiento de entradas imagen-texto, al conservar la torre de vision del base (aunque no fue entrenada en este SFT).
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Ajuste orientado a seguridad: entrenado sobre datos benignos y daninos (gapfill_harmful, wildjailbreak_benign, star_benign_v2) para mejorar el comportamiento seguro.

## Casos de uso

- Investigacion sobre safety tuning: el checkpoint intermedio permite estudiar como evoluciona el comportamiento seguro a lo largo de las actualizaciones (hay 16 checkpoints publicados en la receta), comparando el paso 60 con el 422 y el 964.
- Evaluacion de destilacion de seguridad: util para analizar si un modelo de 4B puede aproximar el comportamiento de seguridad de un profesor de 27B mediante SFT sobre trayectorias.
- Asistente conversacional con contexto largo: sus 32.768 tokens permiten gestionar conversaciones multi-turno o documentos extensos sin perder contexto.
- Generacion de codigo asistida: los datos de magicoder y codesafetybench lo hacen adecuado para tareas de programacion con enfasis en respuestas seguras.
- Clasificacion y filtrado de contenido sensible: como modelo afinado en seguridad, puede emplearse para etiquetar o reescribir respuestas potencialmente daninas en pipelines de moderacion.
- Base para experimentos de alineacion: al ser un snapshot intermedio, sirve como punto de partida para comparar tecnicas de RLHF/DPO frente a SFT puro.
- Prototipado multimodal: aunque la torre de vision no se entreno, el checkpoint carga como el base y puede usarse para probar entradas imagen-texto en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB para los pesos (tamano del repo), mas overhead de activaciones y cache KV; en la practica se recomiendan 12-16 GB para contexto moderado.
- VRAM estimada con cuantizacion de 8 bits: en torno a 5-6 GB; con 4 bits, en torno a 3-4 GB (estimaciones a partir del numero de parametros, no confirmadas por el autor).
- GPU recomendadas: el entrenamiento se realizo en 4x H100 80 GB, pero para inferencia basta una GPU consumer de gama alta.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3090, RTX 4090, RTX 4080 y similares con 16 GB o mas en bf16, y en GPU de 8 GB con cuantizacion.
- Opciones de despliegue: transformers (metodo indicado en la model card), y previsiblemente vLLM, TGI, llama.cpp u Ollama si se generan conversiones GGUF (no confirmado por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este checkpoint (Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8) | 4,66B | 32.768 | apache-2.0 | Snapshot intermedio de SFT de seguridad, multimodal heredado |
| Qwen/Qwen3.5-4B-Base | no disponible (base del anterior) | no disponible | apache-2.0 | Modelo base sin ajuste de seguridad |
| Qwen/Qwen3.8-27B (profesor) | no disponible | no disponible | no disponible | Profesor empleado para destilar trayectorias |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un checkpoint intermedio (422 de 964 actualizaciones, 0,876 de 2 epocas): el entrenamiento sigue en curso y el modelo no esta finalizado.
- Solo se entreno el modelo de lenguaje; la torre de vision y la cabeza MTP conservan los pesos del base, por lo que las capacidades multimodales no se han ajustado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones que lo cuantifiquen.
- Sesgos conocidos: no disponibles; el modelo hereda los sesgos del base y del profesor.
- Idiomas soportados: no especificados; el comportamiento multilingue no esta documentado.
- Dependencia del profesor: la calidad y los sesgos del ajuste de seguridad estan condicionados por las trayectorias de Qwen/Qwen3.8-27B.
- Licencia apache-2.0, que permite uso comercial, pero se recomienda verificar la licencia del modelo base y del profesor antes de produccion.
- Las trayectorias de mas de 32.768 tokens se excluyeron, lo que puede sesgar el entrenamiento hacia ejemplos de menor longitud.
- No apto para produccion sin evaluacion adicional de seguridad y robustez, dado su caracter de snapshot intermedio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step422
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Modelo profesor: https://huggingface.co/Qwen/Qwen3.8-27B
- Framework Slime: no disponible en la informacion proporcionada
- Framework Megatron-LM: no disponible en la informacion proporcionada
