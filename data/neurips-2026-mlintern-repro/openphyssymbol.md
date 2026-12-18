# Neurips-2026-MLIntern-Repro/OpenPhysSymbol

## Resumen

OpenPhysSymbol es un adaptador LoRA publicado por el usuario Neurips-2026-MLIntern-Repro sobre el modelo base Qwen/Qwen2.5-VL-7B-Instruct. El repositorio contiene dos adaptadores independientes entrenados para una tarea de regresion simbolica a partir de imagenes de sistemas fisicos simulados: recuperar la ecuacion que describe el sistema a partir de graficos y observaciones numericas. El proyecto se presenta como un artefacto de reproducibilidad para un trabajo de NeurIPS 2026, con dataset publico de 5.000 casos simulados.

El modelo no es un modelo fundacional nuevo, sino un adaptador PEFT de rango bajo (LoRA de rango 16 para el componente de lenguaje y rango 32 para el proyector) que se carga encima de Qwen2.5-VL-7B-Instruct en la revision fijada cc594898137f460bfe9f0759e9844b3ce807cfb5. El repositorio incluye dos etapas: un checkpoint SFT (paso 750, seleccionado por validacion) y un checkpoint GRPO completado (24 de 24 pasos), que no debe apilarse sobre el SFT porque ya lo incluye como inicializacion.

Su relevancia es metodologica: publica dataset, adaptadores, hashes SHA-256, scripts de verificacion y resultados de validacion en un conjunto fijo de 128 casos (family_v2), lo que permite auditar el pipeline completo de entrenamiento y evaluacion. El tamano del repositorio es de 0,3 GB, coherente con adaptadores LoRA y no con pesos completos de un modelo de 7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen2.5-VL-7B-Instruct (transformer multimodal vision-lenguaje) |
| Parametros totales | No disponible (el adaptador pesa 0,3 GB; el modelo base tiene 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-VL-7B-Instruct; no se especifica en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; el ejemplo de carga usa bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT) |
| Modelo base | Qwen/Qwen2.5-VL-7B-Instruct, revision cc594898137f460bfe9f0759e9844b3ce807cfb5 |
| Libreria | peft |
| Pipeline | image-text-to-text |
| Rango LoRA | 16 (lenguaje) y 32 (proyector) |
| Subcarpetas | sft/ y grpo/ |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen2.5-VL-7B-Instruct, un transformer multimodal que procesa imagenes y texto y genera texto. El adaptador modifica el componente de lenguaje con rango 16 y el proyector vision-lenguaje con rango 32. No se introduce una arquitectura nueva; la innovacion esta en el procedimiento de entrenamiento y en la tarea: dada una imagen con graficos de un sistema fisico simulado y observaciones numericas redondeadas a cuatro cifras significativas, el modelo debe producir la ecuacion simbolica que describe el sistema.

El entrenamiento se realizo sobre el split family_v2/train del dataset OpenPhysSymbol, con 4.000 sistemas, cada uno con dos graficos y 100 observaciones. Las perdidas se calculan solo sobre los tokens de la ecuacion objetivo, excluyendo los tokens del prompt. La etapa SFT se ejecuto durante tres epocas y 750 pasos, con seleccion del checkpoint por validacion. La etapa GRPO partio del checkpoint SFT y completo 24 de 24 pasos configurados, con 384 rollouts de entrenamiento y sin clipping. El resultado de GRPO no mostro una mejora clara en validacion: la diferencia emparejada frente a SFT es de -0,001283, con un intervalo bootstrap del 95% de [-0,014469, 0,017204].

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) sobre graficos y observaciones numericas.
- Regresion simbolica: recuperacion de ecuaciones fisicas a partir de datos visuales y numericos.
- Razonamiento multimodal de un solo turno orientado a la tarea de ajuste.
- Procesamiento de prompts con dos graficos y hasta 100 observaciones numericas.
- Salida de ecuaciones en formato simbolico evaluable por el verificador incluido.
- Capacidades generales heredadas del modelo base Qwen2.5-VL-7B-Instruct (no verificadas especificamente para este adaptador).
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Reproducibilidad de investigacion: cargar el adaptador sft o grpo junto con el modelo base en la revision fijada y ejecutar el script verify.py sobre los 128 casos de family_v2 para reproducir las puntuaciones publicadas (Jaccard estructural de 0,544996 para SFT y 0,543713 para GRPO).
- Auditoria de pipelines de RL: comparar el checkpoint SFT con el checkpoint GRPO en el mismo conjunto de validacion para estudiar el efecto del ajuste con GRPO en una tarea de regresion simbolica con recompensa verificable.
- Analisis de sistemas fisicos simulados: dado un par de graficos de trayectorias y observaciones numericas, obtener una ecuacion candidata que describa el sistema, util en docencia o en analisis exploratorio de simulaciones.
- Generacion de datos sinteticos verificables: usar el modelo como generador de ecuaciones candidatas que luego se filtran con el verificador incluido, para ampliar datasets de regresion simbolica.
- Estudio de adaptadores LoRA multimodales: servir como referencia practica de configuracion (rango 16 en lenguaje, 32 en proyector) y de carga con Transformers + PEFT sobre un modelo vision-lenguaje de 7B.
- Evaluacion de robustez multimodal: el repositorio menciona una sonda de oclusion de titulos (title-occlusion heatmap) aplicada al checkpoint original de los autores, lo que permite disenar experimentos similares sobre estos adaptadores (aunque la intervencion sobre estos adaptadores no se ha realizado).
- Despliegue en entornos con GPU limitada: al ser un adaptador de 0,3 GB sobre un base de 7B, puede cargarse en GPUs de consumo con cuantizacion del base, aunque no se proporcionan recetas de cuantizacion especificas.

## Benchmarks y rendimiento

Los unicos resultados publicados son sobre el conjunto fijo de validacion family_v2 de 128 casos, medidos con Jaccard estructural:

| Etapa | Jaccard estructural | Casos parseados | Cap hits |
|---|---:|---:|---:|
| SFT (3 epocas, 750 pasos) | 0,544996 | 128/128 | 0 |
| GRPO (24/24 pasos) | 0,543713 | 128/128 | 0 |

La diferencia emparejada GRPO menos SFT es -0,001283, con intervalo bootstrap del 95% de [-0,014469, 0,017204]. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La comparacion numerica original de la Tabla 1 del articulo no fue evaluada de forma independiente. Un resultado de 0,886 de un ajustador de libreria conocida se menciona en la model card, pero se indica explicitamente que no es una puntuacion del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El ejemplo de carga usa el modelo base de 7B en bfloat16 con device_map en una sola GPU, lo que en la practica requiere del orden de 16 GB de VRAM para el base mas el adaptador; no se proporciona una cifra oficial.
- GPU recomendadas: no se especifican. El script de verificacion se ejecuta con docker run --gpus all sobre la imagen unsloth/unsloth:latest.
- GPU de consumo: no se documenta compatibilidad con GPUs de consumo; el ejemplo usa bfloat16 sin cuantizacion.
- Opciones de despliegue: Transformers + PEFT para inferencia portable (el ejemplo usa attn_implementation="sdpa"); la evaluacion historica se realizo con vLLM. El repositorio incluye un verificador con modo --replay para recalcular puntuaciones en CPU sobre salidas guardadas.
- Latencia y throughput: no disponibles. La model card indica que las diferencias de backend entre vLLM y Transformers + PEFT deben reportarse, pero no publica cifras de latencia.
- Nota de ejecucion: el ejemplo recomienda ejecutar dentro de la imagen unsloth/unsloth:latest sin crear un entorno virtual nuevo, y comprobar la cache persistente de Hugging Face antes de descargar el base fijado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenPhysSymbol (SFT / GRPO) | Adaptador LoRA sobre base de 7B | No disponible | Regresion simbolica multimodal sobre Qwen2.5-VL-7B-Instruct | Apache 2.0 | Hugging Face, repo de 0,3 GB |
| Qwen2.5-VL-7B-Instruct (base) | 7B | No disponible en esta ficha | Vision-lenguaje generalista | Apache 2.0 | Hugging Face |
| VIPER-R1 (checkpoint original de los autores) | No disponible | No disponible | Referencia del articulo; los adaptadores de este repo no reproducen su presupuesto RL exacto | No disponible | Mencionado en la model card |
| Ajustador de libreria conocida (resultado 0,886) | No aplica | No aplica | Ajuste simbolico no neuronal; no es un modelo comparable | No disponible | No disponible |

No se dispone de datos suficientes para comparar rendimiento numerico con alternativas de la misma categoria, ya que la unica metrica publicada es el Jaccard estructural en family_v2 y no hay resultados de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador GRPO no muestra mejora sobre SFT en validacion; la diferencia es de -0,001283 con un intervalo que cruza cero. No debe asumirse que GRPO aporte ganancias.
- Los dos adaptadores son alternativas excluyentes: el GRPO incluye la inicializacion SFT y no deben apilarse. Cargar ambos a la vez es un error de uso.
- El modelo solo esta entrenado y evaluado en ingles; no se documenta soporte multilingue.
- El dominio es estrecho: sistemas fisicos simulados con graficos y observaciones numericas. No hay evidencia de generalizacion fuera de esa distribucion.
- El split de evaluacion debe ser family_v2. El split de test de visibility_v5 no es held-out para estos modelos porque las asignaciones entre configuraciones difieren.
- La comparacion numerica original de la Tabla 1 del articulo no fue evaluada de forma independiente.
- La sonda de oclusion de titulos se aplico al checkpoint original de los autores, no a estos adaptadores; no se ha realizado una auditoria de intervencion sobre ellos.
- El resultado de 0,886 de un ajustador de libreria conocida no es una puntuacion del modelo y no debe citarse como tal.
- Las diferencias de backend entre vLLM (evaluacion historica) y Transformers + PEFT (inferencia portable) deben reportarse al comparar resultados.
- La prueba de humo en GPU fresca se limito a un caso de SFT; no hay un benchmark completo fresco de 128 casos en GPU.
- No se documentan sesgos especificos, tasas de alucinacion ni restricciones adicionales de licencia mas alla de Apache 2.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/OpenPhysSymbol
- Dataset OpenPhysSymbol: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/OpenPhysSymbol
- Repositorio VIPER-R1 (adaptadores sft/ y grpo/): https://huggingface.co/Neurips-2026-MLIntern-Repro/VIPER-R1
- Modelo base Qwen2.5-VL-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Space interactivo (URL truncada en la model card): https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro (ruta completa no disponible en la informacion proporcionada)
- Paper: no disponible en la informacion proporcionada
