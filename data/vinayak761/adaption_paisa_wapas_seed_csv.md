# Vinayak761/adaption_paisa_wapas_seed_csv

## Resumen

`adaption_paisa_wapas_seed_csv` es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen3-4B-Base. Lo desarrolla el usuario Vinayak761 mediante la plataforma AutoScientist de Adaption Labs, que automatiza el ajuste supervisado (SFT) a partir de un fichero de datos en formato chat. El adaptador está especializado en el dominio de finanzas personales ("paisa wapas", expresión coloquial en hindi/marathi para referirse a recuperar dinero), y se presenta como un ejemplo de ajuste de dominio estrecho sobre un modelo denso de 4.000 millones de parámetros.

El problema que resuelve es acotado: mejorar el comportamiento del modelo base en conversaciones y tareas de finanzas personales, con un conjunto de datos de solo 3.873 filas adaptadas, de las cuales el 86% pertenecen a ese dominio. No es un modelo generalista ni un lanzamiento de gran escala: es un adaptador de bajo rango con rango 64 y alpha 128, entrenado durante 3 épocas con una tasa de aprendizaje de 1,5e-4 y un scheduler coseno.

Su relevancia ahora es principalmente metodológica: muestra el flujo de trabajo de AutoScientist para generar adaptadores de dominio con métricas de win rate frente al modelo base (82% en finanzas personales según la model card). El repositorio ocupa 0,5 GB y no registra descargas ni likes en el momento de la consulta, por lo que debe tratarse como un artefacto experimental y no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con adaptador LoRA (PEFT) |
| Parametros totales | 4B en el modelo base; el adaptador LoRA no declara recuento propio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en, mr, hi |
| Licencia | other |
| Formato de pesos | safetensors (adaptador LoRA); requiere el base Qwen/Qwen3-4B-Base |
| Libreria | peft |
| Tamano del repo | 0,5 GB |
| Rango LoRA / alpha | 64 / 128 |
| Modulos entrenados | k_proj, up_proj, o_proj, q_proj, down_proj, v_proj, gate_proj |
| Epocas / batch | 3 / 16 |
| Learning rate | 1,5e-4, scheduler coseno, warmup 0,05 |
| Dataset de entrenamiento | 3.873 filas en formato chat |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Base, un transformer denso de 4.000 millones de parámetros. El entrenamiento es un SFT con LoRA de rango 64 y alpha 128, con dropout de 0,05 y decaimiento de peso de 0,01, aplicado a los módulos de atención y MLP (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj). Se usaron 3 épocas, batch de 16, learning rate de 1,5e-4 con scheduler coseno (0,5 ciclos), warmup del 5% y `train_on_inputs=false`, lo que significa que la pérdida se calcula solo sobre los tokens de respuesta.

Los datos de entrenamiento son 3.873 filas adaptadas con una distribución de dominio muy sesgada hacia finanzas personales (86%), seguidas de lejos por negocio corporativo (4%), escritura y edición (3%), código (3%), análisis de datos (2%), legal (1%) y educación académica (1%). El resto de dominios (idioma, medicina, matemáticas, noticias, roleplay, gobernanza) aparecen con 0%. No se documenta el número de tokens de entrenamiento ni la composición exacta del dataset fuente (`paisa_wapas_seed.csv`). No se menciona RLHF ni DPO; el pipeline es exclusivamente SFT.

La innovación técnica destacable no está en el modelo en sí, sino en el proceso: el entrenamiento lo orquesta AutoScientist de Adaption Labs, que genera el adaptador y produce métricas de evaluación comparativas (win rate) frente al modelo base. No se documentan técnicas como decodificación especulativa o atención lineal en el adaptador.

## Capacidades

- Generación de texto conversacional en inglés, marathi e hindi, con foco en el dominio de finanzas personales.
- Respuesta a instrucciones en formato chat multi-turno (el adaptador se entrenó con `data_format: chat`).
- Razonamiento y explicaciones financieras básicas dentro del dominio de entrenamiento.
- Soporte limitado de escritura y edición, negocio corporativo, código y análisis de datos, según la distribución del dataset (porcentajes minoritarios).
- Herencia de las capacidades generales de Qwen3-4B-Base, aunque el ajuste puede degradarlas fuera del dominio.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.
- No se documenta modo de razonamiento explícito ni etiquetas think en la model card.

## Casos de uso

- Asistente de finanzas personales: el adaptador está entrenado mayoritariamente con datos de finanzas personales (86% del dataset), por lo que puede gestionar consultas sobre presupuestos, ahorro y gestión de deudas en inglés, hindi y marathi. Adecuado para prototipos de chatbots financieros en esos idiomas.
- Soporte en hindi y marathi: al incluir estos idiomas en el entrenamiento, sirve para atender a usuarios que consultan en lenguas indias sobre temas económicos, un nicho poco cubierto por modelos generalistas.
- Generación de explicaciones financieras didácticas: puede redactar respuestas educativas sobre conceptos de finanzas personales, útil para blogs o materiales de formación.
- Análisis de datos financieros sencillos: con el 2% de datos de análisis de datos, puede abordar tareas básicas de interpretación de tablas o resúmenes numéricos, siempre con validación humana.
- Experimentación con AutoScientist: sirve como referencia para reproducir el flujo de Adaption Labs y comparar adaptadores de dominio sobre Qwen3-4B-Base.
- Investigación sobre ajuste de dominio estrecho: útil para estudiar cómo un dataset pequeño (3.873 filas) y sesgado afecta al comportamiento del modelo base y a su generalización.
- Prototipado de asistentes de escritura financiera: el 3% de datos de escritura y edición permite generar borradores de correos o informes económicos sencillos.

## Benchmarks y rendimiento

La model card solo publica un win rate frente al modelo base en el conjunto de test de dominio:

| Dominio | Win rate vs. modelo base |
|---|---|
| personal-finance | 82% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-4B-Base en FP16 requiere aproximadamente 8 GB de VRAM; en cuantización de 8 bits, unos 4-5 GB; en 4 bits, unos 2,5-3 GB. El adaptador LoRA añade un coste mínimo (0,5 GB en disco) y puede fusionarse con el base para inferencia.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para despliegues concurrentes en FP16; RTX 4090 (24 GB) para inferencia en FP16 con holgura.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090, RTX 4080 y GPUs con 8 GB o más si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers + peft (flujo documentado), vLLM, TGI, llama.cpp y Ollama tras fusionar el adaptador y convertir a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_paisa_wapas_seed_csv | 4B (base) + LoRA | no disponible | Adaptador LoRA de dominio | other | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B-Base | 4B | no disponible en esta ficha | Modelo base denso | según Qwen | Hugging Face |
| Adaptadores LoRA de dominio genéricos | variable | depende del base | LoRA SFT | variable | Hugging Face |

No se dispone de datos de rendimiento comparables de otros adaptadores de dominio sobre Qwen3-4B-Base en la información proporcionada.

## Limitaciones y advertencias

- Sesgo de dominio severo: el 86% del entrenamiento es de finanzas personales; el rendimiento fuera de ese ámbito puede degradarse respecto al modelo base.
- Dataset pequeño y no documentado en detalle: 3.873 filas sin información sobre procedencia, calidad ni proceso de anotación.
- Riesgo de alucinación: como todo modelo generativo, puede inventar cifras, normativas o productos financieros; requiere verificación humana en contextos reales.
- Idiomas limitados a inglés, marathi e hindi; el castellano no está cubierto por el entrenamiento.
- Licencia "other": no se especifican los términos de uso comercial; es necesario consultar la licencia del modelo base Qwen3-4B-Base y del adaptador antes de usarlo en producción.
- Sin métricas de benchmarks estándar ni evaluación de seguridad; el único dato es un win rate del 82% en un dominio concreto.
- El adaptador debe combinarse con el modelo base; no es un modelo autónomo y hereda las limitaciones y la licencia de Qwen3-4B-Base.
- Repositorio sin descargas ni likes: sin validación por parte de la comunidad, tratarlo como artefacto experimental.

## Enlaces

- Hugging Face: https://huggingface.co/Vinayak761/adaption_paisa_wapas_seed_csv
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Adaption Labs: https://adaptionlabs.ai
- Librería PEFT: https://github.com/huggingface/peft
