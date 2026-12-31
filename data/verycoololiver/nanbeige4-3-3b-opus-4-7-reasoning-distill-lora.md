# verycoololiver/Nanbeige4.3-3B-Opus-4.7-Reasoning-Distill-LoRA

## Resumen

Nanbeige4.3-3B Opus-4.7 Reasoning Distill (LoRA) es un adaptador PEFT de bajo rango (`r=16, alpha=32`) publicado por el usuario verycoololiver que se aplica sobre el modelo base Nanbeige/Nanbeige4.3-3B. El objetivo del adaptador es transferir el estilo y la calidad de razonamiento de destilaciones verificadas de Claude Opus 4.6 y 4.7 Max a un modelo de 3.000 millones de parametros, de modo que el modelo base genere trazas de razonamiento mas consistentes antes de la respuesta final.

El adaptador se entrena sobre tres datasets de destilacion de razonamiento (`lordx64/reasoning-distill-claude-opus-4-7-max`, `angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k` y `nohurry/Opus-4.6-Reasoning-3000x-filtered`) y se distribuye bajo licencia Apache 2.0. Es relevante porque permite obtener capacidades de razonamiento mejoradas en un modelo pequeno sin necesidad de reentrenar los pesos completos: el repositorio pesa 0,1 GB y puede cargarse como adaptador PEFT en Transformers o como LoRA F16 en llama.cpp.

El adaptador esta pensado para idiomas ingles y chino, con una evaluacion preliminar sobre una muestra reducida de GSM8K (20 preguntas) donde los aciertos exactos pasan de 14/20 a 16/20 y la perdida en 81 filas held-out baja de 2,0170 a 1,4887 (26,2 %). Se trata de una validacion pequena, no de una ejecucion completa de GSM8K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Transformer del modelo base Nanbeige4.3-3B; rango r=16, alpha=32 |
| Parametros totales | 23.969.792 valores en el adaptador (308 tensores); parametros del modelo base no disponibles en la informacion proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para el adaptador; el ejemplo del autor usa `-c 4096` con llama.cpp |
| Tipos de cuantizacion | Adaptador en safetensors y LoRA GGUF F16 (45,74 MiB); GGUF fusionados en IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0 en el repo hermano |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`), LoRA GGUF F16, GGUF fusionados |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 y alpha 32 sobre el modelo base Nanbeige4.3-3B, con 308 tensores y 23.969.792 valores almacenados. Se carga mediante la libreria PEFT sobre los pesos originales, o bien se fusiona en GGUF para su uso en llama.cpp. La model card documenta que la conversion a LoRA GGUF F16 realizada por el usuario minicx coincide bit a bit con el adaptador original tras aplicar la permutacion de filas Q/K de llama.cpp y redondear a F16, lo que valida la integridad de los pesos del adaptador, no la calidad del modelo base cuantizado.

El entrenamiento consiste en una destilacion de trazas de razonamiento generadas por Claude Opus 4.6 y 4.7 Max, tomadas de tres conjuntos de datos publicos: `lordx64/reasoning-distill-claude-opus-4-7-max`, `angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k` y `nohurry/Opus-4.6-Reasoning-3000x-filtered`. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, el uso de RLHF o DPO, ni hiperparametros adicionales mas alla del rango y alpha del LoRA. La model card menciona la mejora en el cierre de la etiqueta think (de 13/20 a 14/20 respuestas cerradas en la muestra), lo que sugiere que el adaptador incide en la estructura de las trazas de razonamiento ademas del contenido.

## Capacidades

- Generacion de texto y conversacion en ingles y chino.
- Razonamiento con trazas explicitas mediante etiquetas think, con mejora en la tasa de cierre de la etiqueta segun la evaluacion preliminar del autor.
- Razonamiento matematico elemental: en una muestra de 20 preguntas de GSM8K los aciertos exactos suben de 14/20 a 16/20.
- Reduccion de perdida en datos held-out: de 2,0170 a 1,4887 en 81 filas (26,2 %).
- Distribucion como adaptador PEFT compatible con Transformers, y como LoRA F16 para llama.cpp.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Razonamiento matematico asistido en entornos locales: el adaptador mejora la resolucion exacta en problemas tipo GSM8K y puede desplegarse sobre el modelo base de 3B en una GPU de consumo mediante llama.cpp con cuantizacion Q4_K_M.
- Experimentacion academica en destilacion de razonamiento: investigadores pueden estudiar el efecto de transferir trazas de un modelo grande (Claude Opus 4.6/4.7) a un modelo pequeno usando el adaptador como referencia reproducible.
- Evaluacion de tecnicas PEFT: el repositorio incluye un script de verificacion (`tools/verify_gguf_lora.py`) que comprueba la equivalencia bit a bit entre el adaptador safetensors y su conversion a LoRA GGUF F16, util como caso de estudio de portabilidad de adaptadores.
- Prototipado rapido de asistentes conversacionales en ingles o chino sobre hardware modesto, aprovechando el reducido tamano del adaptador (0,1 GB) y la licencia Apache 2.0.
- Generacion de cadenas de razonamiento estructuradas para tareas de clasificacion o respuesta a preguntas, donde la mejora en el cierre de la etiqueta think contribuye a respuestas mejor formadas.
- Integracion en pipelines de investigacion que comparan el modelo base frente al modelo con adaptador, usando el archivo `eval_results.json` del repositorio como referencia de partida para replicar la evaluacion con 20 preguntas GSM8K y 81 filas held-out.

## Benchmarks y rendimiento

Los unicos datos disponibles proceden de la evaluacion preliminar del autor, realizada sobre una muestra reducida de GSM8K (20 preguntas) y 81 filas held-out. No se comparan con modelos similares en la informacion proporcionada.

| Metrica | Modelo base | Con adaptador LoRA |
|---|---|---|
| GSM8K (exact match, muestra de 20) | 14/20 (70 %) | 16/20 (80 %) |
| Respuestas con etiqueta think cerrada (muestra de 20) | 13/20 | 14/20 |
| Perdida en 81 filas held-out | 2,0170 | 1,4887 (reduccion del 26,2 %) |

El autor advierte explicitamente de que se trata de una comprobacion pequena y no de una ejecucion completa de GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el adaptador pesa 0,1 GB y el requisito dominante es el del modelo base Nanbeige4.3-3B.
- Como referencia orientativa, el ejemplo de llama.cpp usa el GGUF `Q4_K_M` del modelo base con `-c 4096` y el adaptador LoRA F16 (45,74 MiB); no se especifica la GPU empleada en la model card.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Despliegue: compatible con Transformers + PEFT (cargando `adapter_model.safetensors` sobre el modelo base) y con llama.cpp mediante `--lora` sobre el modelo base en GGUF, siempre que la build de llama.cpp soporte Nanbeige. Existen GGUF fusionados en el repo hermano `verycoololiver/Nanbeige4.3-3B-Opus-4.7-Reasoning-Distill-GGUF` en IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0.
- Latencia y throughput: no disponibles.
- No se documenta soporte de vLLM, Ollama ni TGI en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas frente a otros adaptadores LoRA de razonamiento sobre modelos de 3B. Se incluye una comparativa estructural con las variantes del propio proyecto.

| Variante | Formato | Tamano | Cuantizaciones | Licencia |
|---|---|---|---|---|
| Adaptador LoRA (este repo) | safetensors PEFT | 0,1 GB (23.969.792 valores) | Adaptador sin cuantizar | Apache 2.0 |
| Adaptador LoRA GGUF (minicx) | GGUF LoRA | 45,74 MiB (F16) | F16 | Apache 2.0 |
| GGUF fusionados (verycoololiver) | GGUF | No disponible | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 | Apache 2.0 |
| Modelo base Nanbeige4.3-3B | Pesos completos | No disponible | No disponible | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Evaluacion muy limitada: la mejora documentada se basa en 20 preguntas de GSM8K y 81 filas held-out; no hay datos de MMLU, HumanEval ni otras pruebas estandar.
- Idiomas: solo se declara soporte de ingles y chino; no se garantiza comportamiento en castellano.
- Sesgos: no se documentan analisis de sesgos del adaptador ni del modelo base.
- Riesgo de alucinacion: no se cuantifica; al ser un adaptador sobre un modelo de 3B, el riesgo es el inherente al modelo base.
- Restricciones de licencia: el adaptador se publica bajo Apache 2.0, pero el uso comercial y las condiciones dependen tambien de la licencia del modelo base Nanbeige4.3-3B, no disponible en la informacion proporcionada.
- Integridad frente a calidad: la verificacion bit a bit entre safetensors y LoRA GGUF F16 comprueba la conversion de pesos del adaptador, no la calidad de salida con un modelo base cuantizado.
- Dependencia de la version de llama.cpp: el uso con LoRA GGUF requiere una build que soporte Nanbeige.
- Contexto: el ejemplo usa `-c 4096`, pero la ventana maxima real del modelo base no se documenta en la informacion disponible.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/verycoololiver/Nanbeige4.3-3B-Opus-4.7-Reasoning-Distill-LoRA
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- GGUF del modelo base: Nanbeige/Nanbeige4.3-3B-GGUF (referenciado en la model card)
- GGUF fusionados del adaptador: https://huggingface.co/verycoololiver/Nanbeige4.3-3B-Opus-4.7-Reasoning-Distill-GGUF
- Adaptador LoRA GGUF (minicx): https://huggingface.co/minicx/Nanbeige4.3-3B-Opus-4.7-Reasoning-Distill-lora-GGUF
- Guia del autor: https://obstudio.org/models/nanbeige-4.3-3b-opus-reasoning/
- Todos los modelos del autor: https://obstudio.org/models/
- Resultados de evaluacion: https://huggingface.co/verycoololiver/Nanbeige4.3-3B-Opus-4.7-Reasoning-Distill-LoRA/blob/main/eval_results.json
- Script de verificacion: https://huggingface.co/verycoololiver/Nanbeige4.3-3B-Opus-4.7-Reasoning-Distill-LoRA/blob/main/tools/verify_gguf_lora.py
- Permutacion Q/K de llama.cpp: https://github.com/ggml-org/llama.cpp/blob/v1.0.0/conversion/llama.py#L177-L182
- Dataset: lordx64/reasoning-distill-claude-opus-4-7-max (en Hugging Face)
- Dataset: angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k (en Hugging Face)
- Dataset: nohurry/Opus-4.6-Reasoning-3000x-filtered (en Hugging Face)
