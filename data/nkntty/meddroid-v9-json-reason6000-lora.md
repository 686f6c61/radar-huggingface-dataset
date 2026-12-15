# nkntty/meddroid-v9-json-reason6000-lora

## Resumen

`nkntty/meddroid-v9-json-reason6000-lora` es un adaptador LoRA de ajuste supervisado (SFT) publicado por el usuario `nkntty` sobre el modelo base `unsloth/medgemma-4b-it-unsloth-bnb-4bit`, una versión cuantizada en 4 bits de MedGemma 4B instruido, el modelo multimodal de Google orientado al dominio biomédico. El repositorio contiene únicamente los pesos del adaptador (0,1 GB), no el modelo completo, y se distribuye en formato PEFT/safetensors para su carga con la librería `peft` de Hugging Face.

El nombre del repositorio sugiere un ajuste orientado a generar respuestas médicas en formato JSON con razonamiento estructurado, aunque la model card no documenta el conjunto de datos, el procedimiento de entrenamiento ni los hiperparámetros empleados. Es relevante como ejemplo de adaptación de bajo coste de un modelo médico de 4B parámetros para tareas de salida estructurada, pero su estado de publicación (0 descargas, 0 likes, model card sin cumplimentar) indica que se trata de un experimento personal sin validación pública.

No se dispone de información sobre licencia, idiomas soportados, longitud de contexto ni resultados de evaluación en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer decoder-only; arquitectura del base no detallada en la informacion disponible |
| Parametros totales | No disponible (el adaptador ocupa 0,1 GB en disco; el base es de 4B parametros segun su nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El modelo base referenciado esta cuantizado en 4 bits (bnb-4bit); el adaptador se distribuye en safetensors |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |
| Libreria | peft (framework PEFT 0.22.0) |
| Modelo base | unsloth/medgemma-4b-it-unsloth-bnb-4bit |
| Metodo de ajuste | SFT con LoRA (tags: lora, sft, trl, unsloth) |
| Pipeline | text-generation |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado mediante ajuste supervisado (SFT) con las herramientas de Unsloth y TRL sobre `unsloth/medgemma-4b-it-unsloth-bnb-4bit`. MedGemma 4B es un modelo de la familia Gemma de Google ajustado para aplicaciones biomédicas; la variante `-it` indica ajuste por instrucciones y la referencia `bnb-4bit` indica que el base está cuantizado en 4 bits con bitsandbytes, lo que permite el ajuste y la inferencia en GPUs de consumo.

La model card no aporta información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, la tasa de aprendizaje ni la configuración del LoRA (rango, alpha, módulos objetivo). El nombre del repositorio (`json-reason6000`) sugiere un dataset de aproximadamente 6000 ejemplos orientados a razonamiento y salida JSON, pero no hay confirmación documental. Tampoco se detalla si el adaptador conserva las capacidades multimodales (visión) del modelo base o si el ajuste se limitó a texto.

## Capacidades

- Generación de texto conversacional en el dominio médico, heredada del modelo base MedGemma 4B instruido.
- Salida estructurada en formato JSON, presumiblemente el objetivo del ajuste segun el nombre del repositorio (no verificado en la documentación).
- Razonamiento multi-paso orientado a consultas clínicas, segun la denominación `reason` del repositorio (no verificado).
- Capacidades multimodales (visión) potencialmente heredadas de MedGemma, aunque no confirmadas tras el ajuste LoRA.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento con etiquetas think: no disponible.

## Casos de uso

- Extracción estructurada de información clínica: el adaptador puede emplearse para convertir notas médicas en texto libre a JSON con campos definidos (síntomas, diagnósticos, medicación), aprovechando el ajuste SFT orientado a salida JSON indicado en el nombre del repositorio.
- Prototipado de asistentes clínicos en entornos de investigación: al estar construido sobre MedGemma 4B, permite experimentar con respuestas médicas en GPUs de consumo antes de escalar a modelos mayores.
- Clasificación y triaje de consultas: la salida JSON facilita integrar las respuestas del modelo en pipelines de enrutamiento (por ejemplo, derivar a especialidad o urgencia) sin postprocesado complejo.
- Generación de resúmenes estructurados de historiales: el modelo puede resumir conversaciones o documentos médicos en un esquema JSON predefinido para su almacenamiento en bases de datos.
- Evaluación comparativa de adaptadores LoRA en dominio sanitario: el repositorio sirve como referencia para reproducir experimentos de SFT sobre MedGemma con Unsloth y TRL.
- Educación y formación médica simulada: generación de respuestas razonadas a preguntas clínicas en un formato parseable, útil en entornos docentes controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA añade un consumo mínimo (0,1 GB en disco); el modelo base cuantizado en 4 bits de 4B parámetros requiere aproximadamente 3-4 GB de VRAM para los pesos, más overhead de activaciones y contexto.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para el base en 4 bits; RTX 3060, RTX 4070, RTX 4090 o superiores. Para entrenamiento o inferencia en precisión completa del base serían necesarias GPUs de datacenter (A100, H100).
- Cabe en GPU de consumo: sí, en GPUs con 6-8 GB o más, gracias a la cuantización 4 bits del modelo base.
- Opciones de despliegue: carga con `transformers` + `peft` (el adaptador se fusiona o se carga sobre el base); el base puede servirse con vLLM, TGI o llama.cpp si se convierte a GGUF, aunque el adaptador PEFT requiere fusión previa para esos motores.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| nkntty/meddroid-v9-json-reason6000-lora | Adaptador LoRA sobre base 4B | No disponible | No disponible | Hugging Face (0 descargas) | Sin model card cumplimentada ni evaluación |
| unsloth/medgemma-4b-it-unsloth-bnb-4bit | 4B (4 bits) | No disponible | No disponible en la informacion | Hugging Face | Modelo base sobre el que se entrena el adaptador |
| MedGemma 4B it (Google) | 4B | No disponible en la informacion | No disponible en la informacion | Hugging Face / Google | Modelo médico original sin adaptador |

No se dispone de datos comparativos de rendimiento entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La model card está sin cumplimentar: no hay información sobre datos de entrenamiento, evaluación, licencia ni uso previsto, lo que impide verificar la calidad y seguridad del ajuste.
- Riesgo elevado de alucinación en contenido médico: cualquier salida debe ser revisada por profesionales sanitarios; el modelo no debe usarse como herramienta diagnóstica ni terapéutica sin validación clínica.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; además, la licencia del adaptador debe ser compatible con la del modelo base MedGemma.
- El adaptador depende del modelo base `unsloth/medgemma-4b-it-unsloth-bnb-4bit`; su funcionamiento fuera de ese entorno (otra cuantización, otro runtime) no está garantizado.
- No hay evidencia de que el ajuste LoRA preserve las capacidades multimodales del base; el uso con imágenes debe validarse empíricamente.
- Sesgos conocidos: no documentados; al heredar el comportamiento de MedGemma, es previsible que arrastre sesgos de los datos médicos de entrenamiento del base.
- Longitud de contexto e idiomas soportados no disponibles, lo que limita el diseño de aplicaciones en producción.
- Repositorio con 0 descargas y 0 likes: no existe validación comunitaria ni informes de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nkntty/meddroid-v9-json-reason6000-lora
- Modelo base: https://huggingface.co/unsloth/medgemma-4b-it-unsloth-bnb-4bit
- Paper de referencia citado en los tags (Machine Learning Impact calculator, Lacoste et al. 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto: https://mlco2.github.io/impact
