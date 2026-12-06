# rayensn/hemareport-qwen35-2b-lora

## Resumen

HemaReport es un adaptador QLoRA (rango 16) sobre el modelo vision-lenguaje Qwen3.5-2B, publicado por el usuario RayenSansa03 (rayensn) en Hugging Face. El adaptador especializa un modelo base de 2.000 millones de parametros en una tarea muy concreta: clasificar una imagen de celula sanguinea aislada de un frotis periferico en una de las ocho clases de BloodMNIST y redactar un informe morfologico breve en ingles o frances con un formato fijo (`LABEL:`, `FINDINGS:` u `OBSERVATIONS :`, y `CONCLUSION:`).

El modelo resuelve un problema de investigacion y docencia: evaluar hasta que punto un modelo vision-lenguaje pequeno puede aprender una tarea de estilo medico con recursos limitados (1.200 imagenes de entrenamiento, un solo seed). Es relevante ahora porque demuestra que un fine-tune QLoRA de bajo coste sobre un base de 2B puede alcanzar una precision del 0,960 en ingles y 0,948 en frances sobre 400 imagenes de test, aunque con limitaciones importantes de generalizacion y sin ninguna validacion clinica.

El autor lo declara explicitamente como material de investigacion y educacion, no como dispositivo medico ni para uso clinico. El repositorio ocupa 0,1 GB y solo contiene los pesos del adaptador, no el modelo base completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer vision-lenguaje Qwen3.5-2B (QLoRA, rango 16, alpha 16) |
| Parametros totales | 2.000 millones (modelo base Qwen3.5-2B); el adaptador anade un subconjunto LoRA no cuantificado |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base cargado en 4 bits (QLoRA); el adaptador se distribuye en safetensors |
| Idiomas soportados | Ingles (en) y frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-2B, un modelo vision-lenguaje de tipo transformer con torre de vision y decoder de lenguaje. El fine-tune se realizo con QLoRA: el base se carga cuantizado a 4 bits y se entrenan adaptadores de bajo rango (r=16, alpha=16) con Unsloth y TRL. A diferencia de un LoRA congelado, la torre de vision tambien se ajusto. Los hiperparametros fueron batch size 2, acumulacion de gradiente 4, 2 epocas, learning rate 2e-4 y seed 42.

Los datos de entrenamiento son 1.200 imagenes de BloodMNIST (150 por clase, 224x224), cada una acompanada de un informe en ingles y otro en frances. Los informes no son anotaciones humanas independientes: los genero un modelo profesor (Gemma 4 a traves de la API de Gemini) que recibio la imagen y la etiqueta verdadera, por lo que el modelo aprende un estilo de redaccion condicionado a la etiqueta, no una lectura independiente de la imagen. El dataset asociado es rayensn/hemareport-reports.

## Capacidades

- Clasificacion de imagenes de celulas sanguineas en 8 clases: basophil, eosinophil, erythroblast, immature_granulocyte, lymphocyte, monocyte, neutrophil y platelet.
- Generacion de un informe morfologico corto con formato fijo: linea `LABEL:`, tres observaciones en viñetas y `CONCLUSION:`.
- Generacion bilingue: informes en ingles (`FINDINGS:`) o en frances (`OBSERVATIONS :`) segun el idioma del prompt.
- Entrada image-text-to-text: procesa una imagen junto con una instruccion textual.
- Inferencia determinista con decodificacion greedy (`do_sample=False`, `max_new_tokens=200`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; sus capacidades se limitan a la tarea entrenada.
- No dispone de modo thinking ni de capacidades de audio.

## Casos de uso

- Docencia en hematologia: usar el modelo para generar descripciones morfologicas de ejemplo sobre imagenes de BloodMNIST y compararlas con las de los estudiantes, aprovechando su formato estructurado y su precision del 0,96 en ingles.
- Benchmark de modelos vision-lenguaje pequenos: servir de linea base reproducible (seed unico, 400 imagenes de test) para comparar fine-tunes QLoRA de 2B en tareas medicas de clasificacion mas informe.
- Investigacion sobre QLoRA en dominio medico: estudiar como se comporta un adaptador de rango 16 sobre un base de 2B con solo 1.200 imagenes, incluyendo el ajuste de la torre de vision.
- Generacion de datos sinteticos de estilo medico: producir pares imagen-informe en ingles y frances para aumentar datasets de investigacion, siempre revisando la calidad.
- Prototipado de pipelines image-text-to-text: integrar el adaptador en un flujo con Unsloth para validar la viabilidad tecnica de un asistente de informes antes de invertir en datos y modelos mayores.
- Evaluacion de robustez y sesgos: reproducir el analisis de errores del autor (confusiones entre monocitos, linfocitos, granulocitos inmaduros y basofilos) para estudiar la calibracion de modelos pequenos.
- Demostracion educativa de limites de generalizacion: mostrar en clase como un modelo entrenado con un unico protocolo de tincion falla con imagenes de otras fuentes, usando el modelo como caso de estudio.

## Benchmarks y rendimiento

Evaluacion sobre 400 imagenes de test de BloodMNIST no vistas en entrenamiento (50 por clase), decodificacion greedy y 200 tokens nuevos:

| Idioma | Precision |
|---|---|
| Ingles | 0,960 |
| Frances | 0,948 |

El autor indica que, con 400 imagenes, el intervalo de confianza al 95% es de aproximadamente +-2,3 puntos, y que se trata de una sola ejecucion de entrenamiento con un unico seed. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el base se carga en 4 bits, por lo que la inferencia cabe holgadamente en GPUs de consumo; una estimacion razonable es de 3 a 5 GB de VRAM para el modelo cuantizado mas el adaptador y el contexto de imagen.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090); para entrenamiento QLoRA, 12-16 GB son suficientes con batch size 2 y acumulacion de gradiente 4.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB en adelante.
- Opciones de despliegue: Unsloth (`FastVisionModel`, tal como indica la model card); al ser un adaptador PEFT sobre un base vision-lenguaje, el soporte en vLLM, llama.cpp u Ollama no esta confirmado en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hemareport-qwen35-2b-lora | 2B (base) + adaptador LoRA | no disponible | 0,960 (en) / 0,948 (fr) en BloodMNIST test | Apache 2.0 | Hugging Face (adaptador) |
| Qwen3.5-2B (base) | 2B | no disponible | no disponible (sin fine-tune en esta tarea) | Apache 2.0 | Hugging Face |
| Otros fine-tunes de BloodMNIST | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de modelos comparables de la misma categoria en la informacion proporcionada; la comparativa con alternativas equivalentes queda como no disponible.

## Limitaciones y advertencias

- Entrenado con un unico dataset, un unico protocolo de tincion e imagenes de 224x224; en comprobaciones informales, imagenes de otras fuentes con tincion distinta fueron mal clasificadas.
- El modelo siempre emite una clase y un informe con tono seguro: no puede decir "no lo se". Una prediccion erronea genera un informe que describe la clase equivocada.
- La mayoria de errores se concentran en monocitos, linfocitos, granulocitos inmaduros y basofilos.
- Sin validacion clinica de ningun tipo; no es un dispositivo medico y no debe usarse para diagnostico, triaje ni decisiones sobre pacientes.
- Los informes de entrenamiento los genero Gemma 4 via la API de Gemini a partir de la imagen y la etiqueta verdadera, por lo que el modelo aprende un estilo condicionado, no una lectura independiente; esos datos estan sujetos a los terminos del servicio de Gemini.
- Evaluacion limitada: una sola ejecucion, un solo seed y 400 imagenes de test, con un intervalo de confianza de +-2,3 puntos.
- Licencia Apache 2.0 para los pesos, derivada de Qwen3.5-2B (tambien Apache 2.0); las imagenes BloodMNIST son CC BY 4.0 y requieren atribucion.
- Idiomas limitados a ingles y frances; no hay soporte documentado de castellano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rayensn/hemareport-qwen35-2b-lora
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de informes: https://huggingface.co/datasets/rayensn/hemareport-reports
- Codigo, benchmark y analisis de errores: https://github.com/RayenSansa03/hemareport
- BloodMNIST / MedMNIST v2 (J. Yang et al., Scientific Data, 2023): no disponible enlace directo en la informacion proporcionada
- Datos originales de BloodMNIST (A. Acevedo et al., Data in Brief, 2020): no disponible enlace directo en la informacion proporcionada
