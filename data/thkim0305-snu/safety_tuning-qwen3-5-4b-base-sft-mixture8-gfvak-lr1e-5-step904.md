# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step904

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step904 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. El objetivo del entrenamiento es el alineamiento de seguridad: el modelo se entrena sobre trayectorias destiladas de un profesor de mayor tamano (Qwen3.8-27B) para mejorar el comportamiento en conversaciones sensibles, codigo seguro y rechazo de peticiones daninas.

El checkpoint corresponde a la actualizacion de optimizador 904 de 964 (1,88 de 2 epocas), por lo que se trata de una instantanea de un entrenamiento en curso, no de un modelo final. Los pesos son bf16 con formato safetensors y se cargan con `Qwen3_5ForConditionalGeneration`; solo se ha entrenado el modelo de lenguaje, mientras que la torre de vision y la cabeza MTP conservan los pesos originales del base.

Con 4.659.865.088 parametros totales y una ventana de contexto de entrenamiento de 32.768 tokens, el modelo es relevante para quienes investigan alineamiento de seguridad en modelos multimodales de tamano medio, ya que ofrece checkpoints intermedios y una receta reproducible basada en Slime y Megatron-LM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5), con torre de vision y cabeza MTP; clase `Qwen3_5ForConditionalGeneration` |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (snapshot `1001bb4d826a`), un transformer multimodal de la familia Qwen3.5 que incluye torre de vision y cabeza MTP (multi-token prediction). El ajuste es un SFT de parametros completos sobre trayectorias generadas por un profesor (Qwen3.8-27B, snapshot `1d4bf0f2ff60`), con cuatro respuestas muestreadas por prompt y conservando todas las validas. La perdida se calcula sobre el razonamiento, la respuesta final y las llamadas a herramientas. Solo se entrena el modelo de lenguaje; vision y MTP mantienen los pesos del base.

El conjunto de datos, denominado mixture-8, contiene 61.625 trayectorias procedentes de 15.454 prompts, con fuentes como star1_gp3 (3.998), star_benign_v2 (3.651), codesafetybench (3.598), magicoder (3.838), difficult_advice (7.905), wildjailbreak_benign (7.983), star41k_new (9.628), gapfill_benign (6.501), gapfill_harmful (9.723) y values_as_knowledge (4.800). El entrenamiento se realizo con Slime y Megatron-LM en 4x H100 80GB, con computo bf16 y estado del optimizador en fp32, learning rate pico de 1e-05 con calentamiento lineal del 10% y decaimiento coseno hasta 2e-06, Adam con betas [0,9, 0,95], weight decay 0,1 y grad clip 1,0. Se realizaron 2 epocas x 482 actualizaciones de 128 secuencias, con contexto de 32.768 tokens y descarte integro de trayectorias mas largas (nunca truncadas). El checkpoint exportado corresponde a la iteracion Megatron `iter_0000903` y se convirtio con `safety_tuning.hf_export` (refusion de proyecciones GDN, mapeo de nombres de Slime Qwen3.5 y copia de pesos base de vision/MTP).

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat nativa y modo thinking activable.
- Razonamiento y respuestas finales entrenadas sobre trayectorias con cadenas de razonamiento del profesor.
- Generacion y razonamiento sobre codigo, con enfasis en codigo seguro (fuente codesafetybench y magicoder).
- Soporte de tool calling / function calling, ya que la perdida incluye las llamadas a herramientas.
- Comportamiento de rechazo y manejo de peticiones potencialmente daninas (gapfill_harmful, wildjailbreak_benign, difficult_advice).
- Capacidades multimodales heredadas del base (image-text-to-text), aunque la torre de vision no se ha entrenado en este SFT.
- Capacidad de prediccion multi-token (cabeza MTP) heredada sin modificar del modelo base.
- Capacidades multilingues: no disponibles de forma explicita en la informacion proporcionada.

## Casos de uso

- Investigacion en alineamiento de seguridad: el checkpoint permite estudiar la evolucion del comportamiento de rechazo a lo largo de las actualizaciones (se publican snapshots en los pasos 60, 121, 181, 241, 301, 362, 422, 482, 542, 603, 663, 723, 783, 844, 904 y 964) y comparar curvas de seguridad frente a utilidad.
- Evaluacion de destilacion de profesor a alumno: sirve para medir cuanto del comportamiento de un modelo de 27B se transfiere a uno de 4B en tareas de seguridad y razonamiento.
- Filtrado y moderacion de contenido en pipelines internos: el modelo puede clasificar y reformular respuestas ante peticiones sensibles, apoyandose en su entrenamiento con wildjailbreak_benign y gapfill_harmful.
- Generacion de codigo con conciencia de seguridad: util en revisiones automatizadas donde se requiere detectar patrones inseguros, gracias a las fuentes codesafetybench y magicoder.
- Asistente conversacional con contexto largo: su ventana de 32.768 tokens permite gestionar dialogos multi-turno extensos o documentos largos en tareas de soporte.
- Base para experimentos de RLHF/DPO posteriores: al ser un checkpoint intermedio con licencia Apache 2.0, se puede partir de el para afinar con preferencias sin restricciones de uso comercial.
- Prototipado de agentes con tool calling en entornos controlados, aprovechando que la perdida cubre llamadas a herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos (4,66B parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda al menos 12-16 GB para contextos moderados.
- En cuantizacion de 8 bits: alrededor de 5-6 GB de pesos; en 4 bits: alrededor de 3 GB, aunque no se documentan cuantizaciones oficiales para este checkpoint.
- GPU recomendadas: H100 80GB o A100 80GB para entrenamiento o inferencia con contexto completo de 32.768 tokens; para inferencia en bf16 cabe en una RTX 4090 (24 GB) con margen.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16 para contextos cortos, y en 8 GB o mas si se cuantiza.
- Opciones de despliegue: transformers (receta oficial), y previsiblemente vLLM, TGI o llama.cpp si se generan pesos GGUF, aunque no se confirma soporte explicito en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8 | 4,66B | 32.768 | Apache 2.0 | Checkpoint intermedio de SFT de seguridad, multimodal heredado |
| Qwen/Qwen3.5-4B-Base | 4B (aprox.) | no disponible | Apache 2.0 | Modelo base sin ajuste de seguridad; mismo esqueleto |
| Qwen/Qwen3.8-27B (profesor) | 27B (aprox.) | no disponible | no disponible | Profesor usado para destilar trayectorias; mayor capacidad |

No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 904 de 964): el entrenamiento no ha finalizado y el comportamiento puede ser inestable o incompleto.
- No se han publicado evaluaciones de seguridad ni benchmarks; no hay evidencia cuantitativa de mejora frente al base.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por el modo thinking y la destilacion de trayectorias sinteticas.
- Los sesgos del profesor (Qwen3.8-27B) pueden transferirse al alumno a traves de las trayectorias destiladas.
- La torre de vision no se ha entrenado; el comportamiento multimodal puede degradarse o no estar alineado con el nuevo comportamiento textual.
- Idiomas soportados no documentados; el rendimiento fuera del ingles no esta garantizado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; verificar la licencia del modelo base enlazada.
- El contexto de entrenamiento es de 32.768 tokens; trayectorias mas largas se descartaron, por lo que el modelo puede no haber visto casos de contexto muy extenso.
- No se documentan cuantizaciones oficiales ni integracion verificada con motores de inferencia de alto rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step904
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
