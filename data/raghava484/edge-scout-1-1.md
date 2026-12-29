# Raghava484/edge-scout-1.1

## Resumen
Raghava484/edge-scout-1.1 es un ajuste fino (finetune) del modelo instructivo meta-llama/Llama-4-Scout-17B-16E-Instruct, publicado en Hugging Face por el usuario Raghava484 el 25 de diciembre de 2026. Se trata de un modelo de generacion de texto conversacional y multimodal de la familia Llama 4, con arquitectura Mixture of Experts (MoE) y un total de 11.129.164.800 parametros de pesos segun los metadatos del Hub (la ficha del modelo original reporta 17.000 millones, lo que sugiere que este ajuste conserva el backbone de expertos del base). Su relevancia es limitada por ahora: el repositorio tiene 0 descargas, 12 likes y fue actualizado hace apenas unos dias, por lo que es un experimento personal, no un lanzamiento consolidado. Requiere acceso restringido (gated) en Hugging Face, lo que anade una barrera de entrada para cualquier evaluacion en produccion. No hay informacion publica sobre el dataset de ajuste fino, la composicion de datos ni los hiperparametros empleados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en Llama 4 Scout (llama4_text) |
| Parametros totales | 11.129.164.800 (metadatos del Hub); la ficha del base cita 17B-16E |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; puede cuantizarse a GGUF, FP8 o AWQ con herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | llama4 (licencia de Llama 4, no OSI) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo base es Llama 4 Scout Instruct (meta-llama/Llama-4-Scout-17B-16E-Instruct), un transformer con arquitectura Mixture of Experts de 16 expertos, segun el identificador "17B-16E". La ruta completa indica un finetune del checkpoint instructivo (base_model:finetune), orientado a generacion de texto conversacional. El total de parametros de pesos almacenados en el Hub es de 11,13 mil millones, lo que sugiere que este ajuste no incluye todos los pesos del base o bien que la denominacion "17B" del base no corresponde exactamente al conteo de tensores.

No existe informacion disponible sobre los datos de entrenamiento del finetune: ni numero de tokens, ni composicion del dataset, ni si se empleo RLHF, DPO, SFT supervisado o distillation. Tampoco hay detalles sobre tecnicas como decodificacion especulativa, atencion lineal o cuantizacion integrada en el ajuste. Todo lo que se puede afirmar con seguridad es que el modelo deriva del Instruct de Llama 4 Scout y que sus pesos se distribuyen en formato safetensors en un repositorio de 22,3 GB.

## Capacidades
- Generacion de texto conversacional multi-turno en ingles, heredada del checkpoint base Instruct.
- Razonamiento y generacion de codigo: la familia Llama 4 Scout esta disenada para tareas de instruccion general, aunque el finetune no documenta mejoras especificas.
- Soporte de tool calling y function calling: presente en el base Instruct de Llama 4; no hay evidencia de que se haya mantenido o reforzado en este finetune.
- Soporte de agentes y razonamiento multi-paso: no documentado para el finetune.
- Capacidades multilingues: los idiomas soportados figuran como "no disponibles" en la metadata; se presume herencia del base, sin confirmar.
- Vision: no documentado en la informacion proporcionada. Aunque Llama 4 Scout es multimodal, la etiqueta llama4_text sugiere que este ajuste opera en modo texto.

## Casos de uso
- Evaluacion experimental de finetunes sobre Llama 4 Scout: el modelo sirve como punto de partida para investigar como afecta el ajuste personalizado al comportamiento del checkpoint Instruct en tareas de dialogo.
- Prototipos de asistentes conversacionales en entornos de investigacion: con 11,13 mil millones de parametros en safetensors, puede cargarse en GPU de gama alta para pruebas de generacion multi-turno.
- Generacion de codigo asistida en scripts: la herencia del Instruct de Llama 4 incluye capacidad de generacion de codigo, util para completar tareas acotadas en pipelines locales.
- Fine-tuning adicional o distillation: al estar en safetensors y ser un finetune del base, puede servir de checkpoint intermedio para nuevos ajustes con LoRA.
- Analisis de comportamiento de modelos gated: como caso de estudio para evaluar como los culsteres de acceso restringido afectan a la trazabilidad y reproducibilidad en experimentos academicos.
- Docencia y aprendizaje sobre MoE: el checkpoint permite inspeccionar pesos y configuracion de un MoE de la familia Llama 4 en un entorno controlado, aunque con acceso restringido.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La ficha del Hub no aporta metricas de MMLU, HumanEval, GSM8K ni comparativas frente al base Instruct, y la busqueda web no ha devuelto ningun recurso relacionado con el modelo (el unico resultado encontrado en la busqueda web trata sobre seguridad de hogueras infantiles y no guarda relacion con el modelo, por lo que se descarta).

## Requisitos de hardware
- VRAM para inferencia en FP16/BF16: ~22,3 GB solo en pesos, aproximadamente 24-26 GB contando KV cache y overhead de runtime. Necesaria al menos una GPU con 24 GB estimados para FP16.
- VRAM en cuantizacion 8-bit: ~11-12 GB estimados.
- VRAM en cuantizacion 4-bit (GGUF Q4): ~6-7 GB estimados.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para FP16 sin cuantizar; RTX 4090 (24 GB) justa para FP16 con control de longitud; RTX 3090 y 4080 requieren cuantizacion.
- Cabe en GPU consumer con cuantizacion 4-bit en RTX 3060 12 GB en adelante, siempre que el soporte de arquitectura MoE de llama.cpp lo permita.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (siempre que implementen la arquitectura Llama 4 Scout MoE), SGLang. No hay datos publicados de latencia ni throughput.
- El acceso gated obliga a solicitar aprobacion en el Hub antes de descargar los pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Raghava484/edge-scout-1.1 | 11,13B (metadatos) | no disponible | llama4 | Gated | Finetune comunitario, 0 descargas, 12 likes |
| meta-llama/Llama-4-Scout-17B-16E-Instruct | 17B (16E) | no disponible en la informacion | llama4 | Gated | Base oficial; referencia de comparacion |
| Qwen2.5-14B-Instruct | 14B | no disponible en la informacion | Apache 2.0 | Publico abierto | Alternativa abierta de tamano cercano |
| Gemma 2 9B Instruct | 9B | no disponible en la informacion | Gemma terms | Gated | Alternativa europea de tamano menor |

La tabla se ha elaborado con los datos disponibles en la ficha; los valores de contexto y benchmarks de los competidores no han sido aportados en la informacion proporcionada y no se inventan.

## Limitaciones y advertencias
- Ausencia total de documentacion: no hay model card detallada ni dataset de entrenamiento, lo que impide evaluar sesgos introducidos por el finetune.
- Riesgo de alucinacion: heredado del base Instruct y no mitigado con datos publicos de evaluacion; imposible estimar su magnitud en tareas de codigo, matematicas o hechos.
- Idiomas no declarados en la metadata; no se puede garantizar soporte multilingue distinto del ingles.
- Restricciones de licencia: la licencia llama4 no es OSI; su uso comercial esta sujeto a los terminos de Llama 4 (politica de uso aceptable, requisitos de atribucion y umbrales de usuarios activos).
- Acceso restringido (gated): obliga a aceptar condiciones y solicitar aprobacion, lo que limita la reproducibilidad y su uso en entornos automatizados.
- Repositorio de 22,3 GB en safetensors para un modelo cuyo conteo de parametros del Hub no coincide con la denominacion 17B-16E del base; hay que verificar la configuracion antes de desplegar.
- Sin datos de benchmarks ni latencia: no se recomienda uso en produccion sin una evaluacion propia previa.
- Riesgo de sesgos de genero, raza o idioma heredados del base y potencialmente amplificados por un finetune no documentado.

## Enlaces
- Hugging Face: https://huggingface.co/Raghava484/edge-scout-1.1
- Modelo base: https://huggingface.co/meta-llama/Llama-4-Scout-17B-16E-Instruct
- Resultado web encontrado en la busqueda: https://baby-bangs.com/how-to-childproof-fireplace-hearth/ (no relacionado con el modelo; se incluye por trazabilidad)

No se han encontrado papers, blogs tecnicos, repositorios GitHub ni demos adicionales en la busqueda web realizada.
