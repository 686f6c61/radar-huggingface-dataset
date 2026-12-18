# xiain/medgemma2-e4b-slake-qlora

## Resumen

`xiain/medgemma2-e4b-slake-qlora` es un adaptador LoRA (entrenado con QLoRA en 4 bits NF4) sobre el modelo base `google/medgemma-2-E4B-it`, orientado a respuesta visual a preguntas (VQA) en el ambito medico. Lo publica el usuario `xiain` en Hugging Face y esta ajustado sobre el conjunto de datos SLAKE (Liu et al., ISBI 2021), que cubre imagenes radiologicas con preguntas y respuestas en ingles y chino.

El adaptador resuelve una tarea concreta: dado un estudio de imagen y una pregunta clinica, devolver una respuesta corta (si/no o abierta) en ingles o chino. Es relevante como ejemplo reproducible de ajuste eficiente en parametros sobre un modelo medico multimodal: se entreno en una unica GPU T4 con 9.835 ejemplos, 300 pasos de optimizador y una perdida final registrada de 0,1907, lo que lo hace accesible para investigadores con recursos limitados.

El repositorio pesa 0,2 GB y contiene solo los pesos del adaptador, no el modelo base. La licencia es "other" y el modelo base esta sujeto a los terminos de Health AI Developer Foundations de Google, por lo que es necesario aceptarlos y aportar un token de Hugging Face para cargarlo. El autor lo declara explicitamente como artefacto de investigacion y educacion, no validado para uso clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal (base `google/medgemma-2-E4B-it`) |
| Parametros totales | No disponible (el adaptador tiene r=16, alpha=32; el tamano del base es E4B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible; presupuesto de soft tokens de imagen de 280 |
| Tipos de cuantizacion | QLoRA 4-bit NF4 en entrenamiento; inferencia evaluada en 4-bit NF4 |
| Idiomas soportados | Ingles y chino (bilingue EN/ZH) |
| Licencia | other (terminos de Health AI Developer Foundations del modelo base) |
| Formato de pesos | safetensors (adaptador LoRA; repo de 0,2 GB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/medgemma-2-E4B-it`, un modelo multimodal de Google disenado para tareas medicas. El ajuste se realizo con QLoRA en cuantizacion 4-bit NF4, con rango LoRA r=16 y alpha=32, un presupuesto de 280 soft tokens para la imagen, tamano de lote efectivo 16, tasa de aprendizaje 2e-4 con decaimiento coseno, una epoca sobre 9.835 ejemplos y 300 pasos de optimizador, todo en una sola GPU T4. La perdida final registrada fue 0,1907211184501648.

El conjunto de datos de ajuste es SLAKE (CC BY 4.0), un benchmark de VQA medica con imagenes radiologicas y preguntas en ingles y chino. No se dispone de informacion sobre otras tecnicas de entrenamiento (RLHF, DPO, decodificacion especulativa) ni sobre la composicion detallada del dataset mas alla de SLAKE.

## Capacidades

- Respuesta visual a preguntas (VQA) sobre imagenes medicas, con respuestas cerradas (si/no) y abiertas.
- Procesamiento bilingue ingles-chino en la tarea de VQA medica.
- Clasificacion de contenido visual: plano, modalidad, tamano, color, organo, cantidad, conocimiento (KG), anormalidad, posicion y forma.
- Inferencia en 4-bit NF4 con decodificacion greedy, con `max_new_tokens=48` en la evaluacion publicada.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni otras modalidades (audio, video).

## Casos de uso

- Investigacion en VQA medica: el adaptador permite reproducir y comparar resultados sobre SLAKE en ingles y chino con un coste de computo bajo (una T4), usando la misma receta de evaluacion del autor.
- Educacion y formacion: como herramienta de practica para estudiantes que quieran explorar preguntas sobre imagenes radiologicas y comparar respuestas del modelo con las etiquetas de referencia.
- Desarrollo de pipelines de evaluacion: integrable en scripts de benchmark para medir exact match y coincidencia canonica sobre conjuntos de test de VQA medica.
- Ajuste eficiente en parametros como referencia: sirve de plantilla reproducible (QLoRA 4-bit NF4, r=16, alpha=32, 300 pasos) para adaptar modelos multimodales medicos a dominios concretos con recursos limitados.
- Estudio de errores y sesgos: los modos de fallo documentados (confusion izquierda-derecha, inversion de presencia de anormalidad, errores de categoria de enfermedad) lo convierten en un caso de analisis para investigacion sobre robustez en VQA medica.
- Prototipado de asistencia bilingue en entornos de investigacion: para explorar respuestas en ingles y chino sobre imagenes de radiologia en entornos controlados, siempre fuera de uso clinico.

## Benchmarks y rendimiento

Evaluacion publicada por el autor sobre el conjunto de test completo de SLAKE (n = 2.094), modelo base en 4-bit NF4 con el adaptador, `max_soft_tokens=280`, decodificacion greedy (`max_new_tokens=48`), lote 8, una T4. Se reporta exact match normalizado y "canon" (que normaliza sinonimos de si/no). La variante insensible al orden obtiene 81,61%.

| Split | n | Exact | Canon |
|---|---:|---:|---:|
| Overall | 2094 | 81,23% | 81,52% |
| Ingles | 1061 | 82,00% | 82,00% |
| Chino | 1033 | 80,45% | 81,03% |
| Abiertas | 1258 | 77,34% | 77,34% |
| Cerradas (si/no) | 836 | 87,08% | 87,80% |
| EN abiertas | 645 | 77,21% | 77,21% |
| EN cerradas | 416 | 89,42% | 89,42% |
| ZH abiertas | 613 | 77,49% | 77,49% |
| ZH cerradas | 420 | 84,76% | 86,19% |

Por tipo de contenido de la pregunta (canon):

| Tipo de contenido | n | Precision |
|---|---:|---:|
| Plane | 116 | 100,0% |
| Modality | 228 | 96,1% |
| Size | 124 | 91,1% |
| Color | 65 | 90,8% |
| Organ | 507 | 90,7% |
| Quantity | 89 | 79,8% |
| KG (conocimiento) | 267 | 72,3% |
| Abnormality | 311 | 68,2% |
| Position | 375 | 66,9% |
| Shape | 12 | 58,3% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Entrenamiento: una unica GPU T4 con QLoRA 4-bit NF4 (segun la receta del autor).
- Inferencia: evaluado en una T4 con el modelo base en 4-bit NF4 y el adaptador; el repositorio del adaptador ocupa 0,2 GB, pero hay que cargar el modelo base `google/medgemma-2-E4B-it`.
- VRAM estimada: no disponible de forma explicita; la evaluacion en 4-bit NF4 en T4 sugiere que cabe en GPUs de 16 GB, aunque no se publica el consumo exacto.
- GPU recomendadas: T4 (validada por el autor); no se documentan pruebas en A100, H100 ni RTX 4090.
- Opciones de despliegue: no se documentan (no hay referencias a vLLM, llama.cpp, Ollama ni TGI en la informacion disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento SLAKE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `xiain/medgemma2-e4b-slake-qlora` | Adaptador LoRA sobre E4B | No disponible | 81,52% canon (n=2094) | other (terminos HAI-DEF) | Hugging Face |
| `google/medgemma-2-E4B-it` | E4B | No disponible | No disponible en la informacion | other (terminos HAI-DEF) | Hugging Face |
| Otros adaptadores SLAKE | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa mas alla del modelo base.

## Limitaciones y advertencias

- Artefacto de investigacion y educacion: el autor lo declara explicitamente no validado para uso clinico.
- Modos de fallo documentados (387 errores canon): confusion de posicion e izquierda-derecha (por ejemplo, predice "left" cuando la referencia es "right"), inversion de presencia de anormalidad (predice "yes" cuando la referencia es "no") y errores de categoria de enfermedad (por ejemplo, cardiomegalia frente a atelectasia).
- Rendimiento desigual por tipo de pregunta: posicion (66,9%), forma (58,3%), anormalidad (68,2%) y conocimiento (72,3%) son los ambitos mas debiles.
- Riesgo de alucinacion en preguntas abiertas y de conocimiento, con precision del 77,34% en abiertas.
- Cobertura limitada a un unico conjunto (SLAKE) y a dos idiomas (ingles y chino); no se documenta generalizacion a otras modalidades de imagen ni a otros idiomas.
- Licencia "other" con los terminos de Health AI Developer Foundations de Google: es necesario aceptar dichos terminos y aportar un token de Hugging Face para cargar el modelo base; las restricciones de uso comercial no estan detalladas en la informacion disponible.
- Requiere cargar el modelo base ademas del adaptador; el repositorio no es autonomo.

## Enlaces

- Hugging Face: https://huggingface.co/xiain/medgemma2-e4b-slake-qlora
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Dataset SLAKE: https://huggingface.co/datasets/BoKelvin/SLAKE
- Sitio de SLAKE: https://www.med-vqa.com/slake
- Referencia de SLAKE: Liu et al., ISBI 2021 (CC BY 4.0)
