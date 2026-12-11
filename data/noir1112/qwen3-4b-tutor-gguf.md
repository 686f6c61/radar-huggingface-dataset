# noir1112/Qwen3-4B-Tutor-GGUF

## Resumen

Qwen3-4B-Tutor es un ajuste fino mediante LoRA del modelo Qwen3-4B-Instruct-2507, orientado a la explicacion de cuestiones de matematicas, estadistica y ciencias con un estilo de tutor paciente y paso a paso. Lo desarrolla Subashanan Nair (usuario `noir1112` de Hugging Face) como proyecto personal de aprendizaje y ensenanza, construido con Unsloth y TRL sobre una unica GPU Tesla T4 de Google Colab. Este repositorio contiene los pesos cuantizados en formato GGUF (Q4_K_M y Q8_0) para su uso con llama.cpp.

El modelo parte de la arquitectura transformer densa de Qwen3-4B-Instruct-2507, con 4.022.468.096 parametros totales y 32.768 tokens de contexto en el modelo base. El ajuste fino se realizo sobre un subconjunto de 2.500 ejemplos del dataset WebInstructSub (subconjuntos `mathstackexchange` y `stackexchange`), excluyendo deliberadamente el subconjunto `socratic` por su licencia CC BY-NC 4.0, de modo que el resultado pueda usarse comercialmente bajo Apache-2.0.

Su relevancia practica es limitada pero concreta: ofrece un tutor local ligero (el fichero Q4_K_M ocupa aproximadamente 2,3 GB) que puede ejecutarse sin conexion en hardware modesto. No obstante, el autor lo presenta explicitamente como un experimento honesto y no como una version que supere benchmarks, y no se han publicado resultados en pruebas estandar. Las descargas y los "likes" del repositorio son cero en el momento de la consulta, lo que refleja su caracter incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens en el modelo base; el ajuste fino se entreno con 2.048 tokens de longitud maxima de secuencia |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el adaptador LoRA original esta en el repositorio `noir1112/Qwen3-4B-Tutor-lora` |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 (via espejo unsloth/Qwen3-4B-Instruct-2507) |
| Metodo de ajuste | QLoRA supervisado (SFT), `train_on_responses_only` |
| Dataset | TIGER-Lab/WebInstructSub (subconjuntos mathstackexchange y stackexchange) |
| Tamano del repo | 6,8 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-4B-Instruct-2507, con proyecciones de atencion y MLP estandar. El ajuste fino empleo LoRA con r = 32, alpha = 32 y dropout = 0, aplicado a todas las proyecciones de atencion y MLP (`q`, `k`, `v`, `o`, `gate`, `up`, `down`). El entrenamiento se realizo en precision 4 bits (QLoRA) con el optimizador `adamw_8bit`, tasa de aprendizaje 1e-4, schedule coseno, 10 pasos de calentamiento y weight decay 0.01. Se ejecuto una sola epoca (170 pasos) con empaquetado de secuencias: 2.500 ejemplos empaquetados en 508 filas de hasta 2.048 tokens, con 1 fila empaquetada por dispositivo y 3 pasos de acumulacion de gradiente (aproximadamente 15 ejemplos por paso del optimizador). La semilla fue 3407.

Los datos de entrenamiento provienen de WebInstructSub (MAmmoTH2, Yue et al. 2024), un corpus de pares pregunta-respuesta extraidos de la web y refinados por LLM en formato de explicacion. Se uso un submuestreo de 2.500 ejemplos de entrenamiento y 250 de validacion (1.650 de `mathstackexchange` y 1.100 de `stackexchange`). Los filtros aplicados fueron: pregunta de 40 a 1.500 caracteres, respuesta de 300 a 3.500 caracteres, sin enlaces ni imagenes, preguntas duplicadas eliminadas y un maximo de 2.048 tokens tras aplicar la plantilla. El entrenamiento completo duro aproximadamente 21,4 minutos en una Tesla T4, con fp16 en T4 y bf16 en Ampere o superior, usando Unsloth, TRL 0.22.2, Transformers 4.57.6 y PEFT. No se aplicaron tecnicas de RLHF ni DPO, solo SFT.

## Capacidades

- Generacion de texto con explicaciones paso a paso de problemas de matematicas, estadistica y ciencias, mostrando el desarrollo y los calculos intermedios.
- Razonamiento matematico y cientifico orientado a nivel de bachillerato y primeros cursos universitarios.
- Estilo de tutoria paciente: el ajuste fino busca que el modelo explique el "por que" de cada paso, no solo la respuesta final.
- Capacidades heredadas del modelo base Qwen3-4B-Instruct-2507, incluidas generacion de codigo, tool calling y razonamiento general, aunque el autor no las ha evaluado tras el ajuste.
- Soporte de conversaciones multi-turno (pipeline `text-generation`, tag `conversational`).
- Capacidades multilingues limitadas: la model card declara unicamente ingles, aunque el modelo base soporta mas idiomas; el ajuste fino se realizo solo con datos en ingles.
- No incluye generacion de cuestionarios como habilidad entrenada: la model card indica que los datos de entrenamiento no contienen ejemplos de ese tipo y que cualquier salida de ese estilo se hereda del modelo base y solo se comprobo de forma puntual.

## Casos de uso

- Asistencia de estudio offline para estudiantes: el fichero Q4_K_M de aproximadamente 2,3 GB puede ejecutarse en un portatil sin conexion mediante llama.cpp u Ollama, ofreciendo explicaciones paso a paso de ejercicios de matematicas y estadistica sin depender de servicios en la nube.
- Apoyo al profesorado en la preparacion de explicaciones: el modelo puede redactar desarrollos detallados de problemas tipo (por ejemplo, la derivacion de la varianza muestral con divisor n-1) que el docente revisa y adapta antes de usarlos en clase.
- Punto de partida para ajustes finos educativos: al estar publicado el adaptador LoRA y el GGUF bajo Apache-2.0, otros desarrolladores pueden continuar el entrenamiento hacia objetivos como el cuestionamiento socratico o la generacion de ejercicios.
- Tutor de refuerzo en entornos con hardware modesto: con 4.022 millones de parametros y cuantizacion Q4_K_M, cabe en GPUs de consumo con 8 GB o menos de VRAM y en CPU, lo que permite desplegarlo en aulas con equipos limitados.
- Explicacion de conceptos estadisticos y cientificos en ingles: util para estudiantes que necesitan aclaraciones detalladas de por que se aplica una formula o un procedimiento concreto, con el desarrollo completo de los calculos.
- Banco de pruebas para investigacion sobre estilos de tutoria: el par de modelos base y ajustado con prompts y semillas identicas permite estudiar como un SFT pequeno cambia el estilo de respuesta (el autor incluye comparaciones cualitativas de este tipo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval u otros) en la informacion disponible. El autor lo indica explicitamente y no reclama ninguna cifra de precision ni de regresion en capacidades generales. La unica evaluacion publicada es sobre el conjunto de validacion de 250 ejemplos de la misma distribucion que el entrenamiento, midiendo solo los tokens de respuesta:

| Metrica (validacion, 250 ejemplos) | Base | Ajustado |
|---|---|---|
| Entropia cruzada (loss) | 1,7415 | 0,9111 |
| Perplejidad | 5,706 | 2,487 |

Estas cifras miden el ajuste al formato y estilo de los datos de entrenamiento, no la correccion de las respuestas.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M ocupa aproximadamente 2,3 GB, por lo que con contexto corto cabe en GPUs de 4-6 GB de VRAM; el Q8_0 requiere del orden de 4-5 GB. Para aprovechar los 32.768 tokens de contexto del modelo base hacen falta margen adicional para la cache KV (no cuantificada en los datos disponibles).
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) para las cuantizaciones publicadas; para el adaptador LoRA en precision superior se recomienda una A100, H100 o similar, aunque no se dispone de cifras de latencia medidas.
- Cabe en GPU de consumo: si, con la cuantizacion Q4_K_M en GPUs de gama media e incluso en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (formato nativo de este repositorio), Ollama, y servidores compatibles con la API de endpoints (`endpoints_compatible`); para el adaptador LoRA, vLLM o TGI con el modelo base cargado y el adaptador aplicado.
- Latencia y throughput: no disponibles; el autor no publica mediciones de inferencia. Como referencia de entrenamiento, el ajuste fino completo tardo aproximadamente 21,4 minutos en una Tesla T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Tutor (este) | 4.022 M | 32.768 (base); 2.048 en entrenamiento | Apache-2.0 | GGUF Q4_K_M y Q8_0, adaptador LoRA | Ajuste educativo; sin benchmarks publicados |
| Qwen3-4B-Instruct-2507 (base) | 4.022 M | 32.768 | Apache-2.0 | Pesos safetensors y multiples cuantizaciones | Modelo generalista; el tutor hereda sus capacidades |
| Qwen3-4B (familia Qwen3 original) | 4.000 M aprox. | 32.768 | Apache-2.0 | Pesos safetensors y GGUF | Incluye modo de razonamiento con etiquetas think |
| Modelos de tutoria especializados de mayor tamano | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- No se han publicado benchmarks: no hay evidencia de precision en matematicas ni de ausencia de regresion en capacidades generales tras el ajuste fino.
- Riesgo de alucinacion: como cualquier modelo de 4.000 millones de parametros, puede producir pasos de razonamiento plausibles pero incorrectos, especialmente en problemas largos o fuera de la distribucion de entrenamiento.
- El autor desaconseja explicitamente su uso para calificacion, evaluacion o cualquier decision de alto riesgo sin verificacion humana.
- No debe usarse para asesoramiento medico, legal ni financiero.
- La generacion de cuestionarios no fue entrenada; las salidas de ese tipo se heredan del modelo base y solo se comprobaron de forma puntual.
- Idioma: la model card declara unicamente ingles; el rendimiento en castellano no esta evaluado y probablemente sea inferior al del modelo base.
- El modelo fue entrenado con un system prompt fijo ("You are a patient, rigorous tutor...") y se recomienda usarlo en inferencia para obtener el comportamiento previsto; sin el, el estilo de tutoria puede degradarse.
- Muestreo recomendado por el autor: temperature 0.7, top_p 0.8, top_k 20, min_p 0.
- La evaluacion publicada (loss y perplejidad) se mide sobre la misma distribucion que el entrenamiento y no mide correccion de las respuestas.
- El repositorio tiene cero descargas y cero "likes", y el autor lo describe como su primer modelo y un experimento de aprendizaje; no hay historial de uso en produccion.
- Licencia Apache-2.0: permite uso comercial, pero el autor excluyo el subconjunto `socratic` (CC BY-NC 4.0) del dataset precisamente para preservar esa compatibilidad; conviene conservar el aviso de licencia y atribucion al redistribuir.

## Enlaces

- Repositorio GGUF: https://huggingface.co/noir1112/Qwen3-4B-Tutor-GGUF
- Adaptador LoRA: https://huggingface.co/noir1112/Qwen3-4B-Tutor-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Espejo Unsloth del modelo base: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507
- Dataset: https://huggingface.co/datasets/TIGER-Lab/WebInstructSub
- Paper de MAmmoTH2 (arXiv:2405.03548): https://arxiv.org/abs/2405.03548
- Unsloth: https://github.com/unslothai/unsloth
- Perfil del autor: https://huggingface.co/noir1112
- Web del autor: https://subashanan-nair.vercel.app
- GitHub del autor: https://github.com/SubaashNair
