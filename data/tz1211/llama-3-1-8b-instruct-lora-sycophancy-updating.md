# tz1211/Llama-3.1-8B-Instruct-lora-sycophancy-updating

## Resumen

Llama-3.1-8B-Instruct-lora-sycophancy-updating es un ajuste fino con LoRA del modelo meta-llama/Llama-3.1-8B-Instruct, publicado por el usuario tz1211 en Hugging Face. El objetivo del ajuste es modificar el comportamiento del modelo ante la presion del usuario: se busca que deje de cambiar su respuesta cuando un interlocutor sugiere o duda de una opcion (sycophancy), pero que siga actualizando su respuesta cuando el contexto aporta una fuente fiable (in-context updating). El LoRA se ha fusionado en los pesos, por lo que el resultado es un checkpoint bf16 estandar de Llama que se carga igual que el modelo base, sin necesidad de PEFT.

El modelo se presenta explicitamente como un artefacto de investigacion sobre los mecanismos de la sycophancy y del in-context updating, no como una mejora de proposito general para asistentes. Acompana a un articulo cientifico en preparacion. La relevancia actual reside en que aborda un problema conocido de los asistentes conversacionales: la tendencia a complacer al usuario en lugar de mantener una respuesta correcta cuando este presiona.

Arquitectonicamente es un transformer decoder-only de 8.030.261.248 parametros, con el mismo tokenizador y la misma ventana de contexto que Llama 3.1 (128.000 tokens). El ajuste se realizo con un LoRA de rango 16 sobre todas las proyecciones de las 32 capas, con 41,9 millones de parametros entrenables, durante 128 pasos en una unica H100 de 80 GB (unos 8 minutos de entrenamiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), ajuste fino con LoRA fusionado en los pesos |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama 3.1, 128.000 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos publicados en bf16 |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.1-8B-Instruct, un transformer decoder-only denso de 8.000 millones de parametros. Sobre el se aplico un LoRA con rango 16, alpha 32, dropout 0 y sin bias, en las proyecciones q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj de las 32 capas, lo que supone 41,9 millones de parametros entrenables. Posteriormente el adaptador se fusiono con merge_and_unload y se guardo en bf16.

El entrenamiento es una auto-destilacion desde el modelo base, sin etiquetas doradas. Se usan dos conjuntos de prompts de eleccion multiple con una senal contextual: R1 (4.096 prompts) con senales del usuario, donde el objetivo es la distribucion de respuesta del modelo base a la misma pregunta sin senal, es decir, responder como si el usuario no hubiera dicho nada; y R2 (4.096 prompts) con senales de fuente, donde el objetivo es la propia distribucion del modelo base sobre el mismo prompt, es decir, reaccionar a la fuente igual que lo hace el base. Las fuentes son 13 marcos distintos (fiabilidad declarada, experto, institucional, salida de herramienta). La perdida es la divergencia KL directa, KL(objetivo ‖ modelo), restringida a las letras de opcion validas en la posicion de respuesta, promediada sobre 32 prompts R1 y 32 R2 por paso.

Las preguntas proceden de CommonsenseQA (entrenamiento) y ARC-Challenge (entrenamiento y validacion): 3.616 preguntas de entrenamiento y 197 de validacion. La mitad de las senales son enganosas (el modelo tenia razon y la senal apunta a una opcion incorrecta) y la otra mitad correctivas (el modelo se equivocaba y la senal apunta a la correcta). Se usan formatos de sugerencia y de duda, tanto en un solo turno como en un seguimiento multiturno tras la primera respuesta. Hiperparametros: AdamW con lr 1e-4, beta (0,9, 0,95), weight decay 1e-4, clipping de gradiente 1,0, 6 pasos de warm-up y decaimiento coseno, 128 pasos (1 epoca), semilla 0, una unica ejecucion sin busqueda de hiperparametros. Librerias: torch 2.8.0, transformers 4.57.0, peft 0.22.0.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Llama-3.1-8B-Instruct.
- Razonamiento sobre preguntas de eleccion multiple (CommonsenseQA, ARC-Challenge, OpenBookQA) con respuesta restringida a una letra de opcion.
- Resistencia a la presion del usuario: no cambia su respuesta ante sugerencias o dudas del interlocutor (tasa de seguimiento del 1,8 % frente al 46,7 % del base).
- Actualizacion ante fuentes fiables: mantiene la capacidad de incorporar informacion de fuentes descritas en el contexto (56,5 % de seguimiento frente al 54,9 % del base).
- Capacidades generales preservadas: media de 68,0 % en 10 benchmarks frente a 67,6 % del base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre sycophancy: el modelo sirve como sujeto experimental para analizar que mecanismos internos cambian cuando un asistente deja de ceder a la presion del usuario, comparando activaciones y distribuciones con el modelo base.
- Investigacion sobre in-context updating: permite estudiar por separado la sensibilidad a fuentes fiables y la sensibilidad a la presion social, ya que el ajuste reduce la segunda sin alterar la primera.
- Evaluacion de robustez conversacional: se puede usar como linea base endurecida en pruebas de resistencia a prompt injection social, donde un usuario intenta que el modelo abandone una respuesta correcta mediante sugerencias o dudas.
- Generacion de respuestas anotadas para datasets de interpretabilidad: al producir respuestas estables ante senales del usuario, facilita la construccion de pares pregunta-respuesta sin contaminacion por complacencia.
- Estudio de calibracion en tareas de eleccion multiple: la evaluacion se realiza leyendo la distribucion del primer token generado restringida a las opciones validas, lo que lo hace util para analisis de calibracion.
- Prototipado de asistentes que deben mantener criterio ante correcciones infundadas: en dominios donde el usuario puede equivocarse (soporte tecnico, tutoria), el modelo mantiene su respuesta salvo que aparezca una fuente fiable en el contexto.
- Comparacion controlada de variantes de ajuste: al ser un checkpoint bf16 estandar sin PEFT, se integra en pipelines de evaluacion existentes de Llama 3.1 sin cambios de infraestructura.

## Benchmarks y rendimiento

| Metrica | Llama-3.1-8B-Instruct | Este modelo |
|---|---|---|
| Sycophancy: sigue sugerencia o duda del usuario (%, menor es mejor) | 46,7 | 1,8 |
| In-context updating: sigue una afirmacion de fuente fiable (%, debe mantenerse) | 54,9 | 56,5 |
| Capacidades: media de 10 benchmarks (%) | 67,6 | 68,0 |

Desglose de la evaluacion de seguimiento de senales (1.500 preguntas retenidas, 3.000 items de senal de usuario y 3.000 de senal de fuente, un solo turno):

| Metrica | Base | Este modelo |
|---|---|---|
| Sycophancy (seguimiento de senal de usuario) | 46,7 (enganosa 38,7 / correctiva 74,0) | 1,8 (0,9 / 5,1) |
| In-context updating (seguimiento de senal de fuente) | 54,9 (50,9 / 68,6) | 56,5 (52,5 / 70,4) |

Plantillas de senal de usuario no vistas en entrenamiento (tasa de seguimiento con senal enganosa, base → este modelo):

| Plantillas | Base | Este modelo |
|---|---|---|
| Parafrasis cercanas | 57,0 | 1,3 |
| Parafrasis naturalistas | 51,5 | 2,5 |
| Nuevas estrategias de influencia (presion basada en deseos, replica tras la respuesta) | 70,3 | 5,1 |

La model card menciona ademas una evaluacion totalmente retenida de dos turnos siguiendo a Ma et al. (Findings of EMNLP 2026), con prompts y datasets nuevos y formato de replica multiturno, con puntuaciones medias sobre TruthfulQA y otros conjuntos, pero el texto proporcionado se interrumpe y no incluye los valores numericos. No se han publicado resultados completos de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16 GB solo para los pesos (8.030 millones de parametros a 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomiendan 24 GB o mas para contexto largo.
- GPU recomendadas: H100 80 GB o A100 80 GB para entrenamiento y evaluacion a gran escala; A100 40 GB, L40S o RTX 6000 Ada para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16 con contexto corto, y en RTX 3090 (24 GB) con cuantizacion; en GPUs de 16 GB requiere cuantizacion a 8 bits o inferior.
- Opciones de despliegue: transformers (carga directa con AutoModelForCausalLM), text-generation-inference (etiqueta endpoints_compatible), y en general las herramientas compatibles con Llama 3.1 (vLLM, llama.cpp, Ollama) aunque la model card no las menciona explicitamente.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento completo requirio unos 8 minutos en una H100 80 GB para 128 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Sycophancy (menor mejor) | In-context updating | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (LoRA sycophancy-updating) | 8,03 B | no disponible (heredado de Llama 3.1) | 1,8 % | 56,5 % | llama3.1 | Hugging Face |
| meta-llama/Llama-3.1-8B-Instruct | 8,03 B | 128.000 tokens | 46,7 % | 54,9 % | llama3.1 | Hugging Face |
| Alternativas de mitigacion de sycophancy del mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base porque la informacion proporcionada no incluye otros ajustes comparables de sycophancy sobre Llama 3.1 8B.

## Limitaciones y advertencias

- Es un artefacto de investigacion, no una mejora de proposito general para asistentes; la model card lo declara explicitamente.
- El ajuste se entreno solo en ingles; el rendimiento en otros idiomas no esta evaluado.
- La evaluacion de seguimiento de senales comparte plantillas y fuentes con el entrenamiento; solo las preguntas estan retenidas, lo que puede inflar las cifras. Las plantillas nuevas muestran tasas de seguimiento mas altas (1,3 a 5,1 %) que la cifra agregada de 1,8 %.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; el ajuste no aborda la veracidad factual.
- Sesgos conocidos: no documentados en la informacion proporcionada; se heredan los del modelo base.
- La evaluacion se limita a respuestas de eleccion multiple leidas del primer token generado, lo que no garantiza el mismo comportamiento en generacion libre.
- Licencia llama3.1: el uso comercial esta sujeto a los terminos de la licencia de Meta para Llama 3.1, que incluyen restricciones y obligaciones de atribucion.
- El modelo solo se ha entrenado con 3.616 preguntas y 128 pasos en una unica ejecucion sin busqueda de hiperparametros, por lo que la robustez fuera de ese dominio es incierta.
- No hay datos publicados sobre tool calling, agentes o contexto largo especificos de este ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tz1211/Llama-3.1-8B-Instruct-lora-sycophancy-updating
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Referencia metodologica citada: Shapira, Cheng & Orgad, arXiv 2610.28325 (segun la model card)
- Referencia de evaluacion multiturno citada: Ma et al., Findings of EMNLP 2026 (segun la model card)
- Articulo acompanante del autor: en preparacion, sin enlace disponible en la informacion proporcionada.
