# suren60/pranvaidya-skincare-medgemma-lora

## Resumen

`pranvaidya-skincare-medgemma-lora` es un adaptador LoRA de PEFT publicado por el usuario `suren60`, entrenado mediante ajuste fino supervisado (SFT) con TRL sobre el modelo base `suren60/Sarvashreshtha-AI-Vaidya-Final`. El identificador y el etiquetado de la model card sugieren un adaptador orientado a ámbito sanitario y dermatología cosmética (cuidado de la piel), aunque la model card no documenta explícitamente dicha finalidad. Se trata, por tanto, de un ajuste específico sobre un modelo ya personalizado, no de un modelo entrenado desde cero.

El artefacto se distribuye como adaptador LoRA en formato safetensors con un tamaño de repositorio de aproximadamente 0,1 GB, lo que corresponde a pesos de baja categoría y no a los pesos completos del modelo maestro. El pipeline declarado es `text-generation` con el tag `conversational`. El repositorio fue creado y actualizado el 27 de diciembre de 2026, registra cero descargas y cero "likes", y su model card sigue la plantilla estándar de Hugging Face sin completar: la mayoría de secciones conservan marcadores "[More Information Needed]".

Como referencia técnica, el etiquetado `arxiv:1910.09700` corresponde al artículo de Lacoste et al. (2019) sobre estimación de impacto ambiental, que aparece citado en la propia plantilla de la model card, y no a la arquitectura del modelo. No se dispone de datos verificados sobre parámetros, ventana de contexto, entrenamiento o evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (adaptador LoRA PEFT sobre `suren60/Sarvashreshtha-AI-Vaidya-Final`; arquitectura del modelo base no documentada) |
| Parametros totales | No disponible (tamaño del repo del adaptador: ~0,1 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los adaptadores LoRA se aplican normalmente sobre el modelo base cuantizado, sin datos específicos aquí) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador LoRA (PEFT 0.21.2) cuyo modelo base es `suren60/Sarvashreshtha-AI-Vaidya-Final`. Según los tags, el ajuste se realizó mediante SFT con la librería TRL y la librería de producción es `peft`/`transformers`, con tarea `text-generation` y modalidad conversacional. No se documenta la arquitectura subyacente del modelo base (transformer, MoE, etc.), ni el número de parámetros, capas, dimensiones de atención ni la estrategia de atención utilizada.

No se proporcionan datos de entrenamiento: ni número de tokens, ni composición del conjunto de datos, ni hiperparámetros (rango de LoRA, alpha, learning rate, precisión, épocas), ni uso de RLHF/DPO. La model card indica explícitamente "[More Information Needed]" en todas las secciones de detalles, datos y procedimiento de entrenamiento. Tampoco se describen innovaciones técnicas como decodificación especulativa, atención lineal o modos de razonamiento.

## Capacidades

- Generación de texto conversacional: el pipeline declarado es `text-generation` con el tag `conversational`, lo que indica un uso previsto de chat de un solo turno o multitudo, aunque no hay evidencia de evaluación.
- Ámbito temático sanitario/cosmético: el nombre del modelo (`skincare`, `medgemma`) sugiere entrada en consultas sobre cuidado de la piel; no está documentado en la model card.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Técnicas de razonamiento adicionales: no documentadas; si la plantilla lo requiriera no se menciona ninguna capacidad de visión, audio ni modo de pensamiento.

## Casos de uso

- Prototipado de asistentes de consulta dermatológica: el adaptador puede cargarse sobre el modelo base para responder preguntas en lenguaje natural sobre cuidado de la piel. Adecuado únicamente para experimentación, dada la ausencia de datos de evaluación y licencia.
- Fine-tuning incremental sobre el modelo base: al ser un LoRA entrenado sobre `Sarvashreshtha-AI-Vaidya-Final`, puede reutilizarse como punto de partida para ajustes específicos sobre dolencias dérmicas concretas sin recalcular los pesos completos.
- Demostraciones conversacionales de bajo coste: el tamaño de repositorio (~0,1 GB) permite integrar el adaptador en cuadernos de prueba con `transformers` + `peft` sin requisitos de almacenamiento del modelo base completo.
- Investigación sobre SFT en ámbito sanitario: útil como caso de estudio de cómo se aplica `Trainer` de TRL sobre un modelo maestro de dominio médico.
- Filtrado y clasificación de consultas cosméticas: posible clasificación de textos de usuarios en categorías de cuidado de la piel, si el ajuste cubre dichas categorías, aunque no hay evidencia documental.
- Integración en pipelines de inferencia: cargable mediante `PeftModel.from_pretrained` sobre el modelo base en frameworks estándar (`transformers`), de modo que puede servirse con las mismas infraestructuras que el modelo maestro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card conserva marcadores "[More Information Needed]" en las secciones de evaluación, resultados y métricas.

## Requisitos de hardware

- VRAM para inferencia: no disponible para el adaptador aislado; depende íntegramente del modelo base `suren60/Sarvashreshtha-AI-Vaidya-Final`, cuyos parámetros no se documentan. Como referencia general de LoRA, el adaptador (~0,1 GB) añade un consumo mínimo frente al modelo base.
- GPU recomendadas: no disponibles; condicionadas por el tamaño del modelo base.
- Ejecución en GPU de consumo: no se puede confirmar sin conocer el modelo base. El adaptador por sí solo no permite inferencia sin los pesos maestros.
- Opciones de despliegue: `transformers` + `peft` (según el tag de librería `peft`); no hay soporte declarado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `suren60/pranvaidya-skincare-medgemma-lora` | Adaptador LoRA (PEFT) | No disponible | No disponible | No disponible | Hugging Face (0 descargas) |
| `suren60/Sarvashreshtha-AI-Vaidya-Final` | Modelo base (modelo del adaptador) | No disponible | No disponible | No disponible | Hugging Face |
| MedGemma (referencia nominal en el identificador, sin confirmación) | Modelo médico (referencia) | No disponible | No disponible | No disponible | No disponible |

No se dispone de información pública suficiente para comparar el modelo con alternativas de la misma categoría; el identificador podría hacer referencia a la familia MedGemma, pero la model card no confirma el linaje.

## Limitaciones y advertencias

- Model card incompleta: casi todas las secciones permanecen sin contenido, lo que impide verificar la finalidad, el entrenamiento, los datos y las limitaciones declaradas por el autor.
- Licencia no disponible: no se puede asumir aptitud para uso comercial ni redistribución; el uso en producción requiere concretar la licencia del adaptador y del modelo base.
- Ámbito sanitario: el nombre sugiere uso médico/cosmético; cualquier aplicación clínica debe descartarse sin validación externa, ya que no hay datos de evaluación ni advertencias formales de responsabilidad.
- Riesgo de alucinación: no cuantificado; al no haber benchmarks ni descripción del conjunto de entrenamiento, el riesgo es desconocido.
- Sesgos: no documentados; los idiomas soportados tampoco se especifican.
- Datos de contexto: no se conoce la ventana de contexto del modelo base; conversaciones largas pueden truncarse o degradarse.
- Dependencia del modelo base: el adaptador no es autónomo; su correcto funcionamiento depende de la disponibilidad y estado del modelo `suren60/Sarvashreshtha-AI-Vaidya-Final`.
- Actividad nula en el repositorio (0 descargas, 0 "likes", creado y actualizado el mismo día): indicio de uso exclusivamente experimental y sin validación por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/suren60/pranvaidya-skincare-medgemma-lora
- Modelo base: https://huggingface.co/suren60/Sarvashreshtha-AI-Vaidya-Final
- Referencia técnica del etiquetado ambiental (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental (ML Impact): https://mlco2.github.io/impact
