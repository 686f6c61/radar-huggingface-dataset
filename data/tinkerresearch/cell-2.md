# TinkerResearch/CELL-2

## Resumen

CELL-2 es un adaptador LoRA de ajuste fino por instrucciones desarrollado por TinkerResearch sobre el modelo base Qwen/Qwen3.5-2B. Se trata de un experimento inicial (version 1.0) cuyo objetivo es producir un modelo conversacional ligero y de proposito general capaz de responder preguntas, explicar conceptos y generar codigo. El adaptador anade 5.455.872 parametros entrenables sobre los 2.218.697.536 totales del modelo base, lo que representa un 0,2459% del total.

El entrenamiento se realizo mediante supervised fine-tuning (SFT) con LoRA de rango 8 y alpha 16, utilizando Unsloth sobre una GPU Tesla T4 de Google Colab con aproximadamente 14,56 GB de memoria. El conjunto de datos empleado fue un subconjunto de 5.000 conversaciones de HuggingFaceH4/ultrachat_200k (configuracion train_sft), dividido en 4.000 ejemplos de entrenamiento, 500 de validacion y 500 de test.

Es relevante como ejemplo de adaptacion de bajo coste de un modelo pequeno (2B parametros) para tareas conversacionales, aunque su evaluacion es unicamente informal y no se han publicado resultados en benchmarks estandarizados. El adaptador no es un modelo autonomo: requiere descargar y cargar el modelo base Qwen3.5-2B para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-2B con adaptadores LoRA (rango 8, alpha 16) |
| Parametros totales | 2.218.697.536 (modelo base); 5.455.872 entrenables en el adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (longitud maxima de secuencia en entrenamiento: 4.608 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el autor indica que no se ha asignado licencia separada al adaptador; aplican los terminos del modelo base Qwen3.5-2B) |
| Formato de pesos | safetensors (adapter_model.safetensors); libreria PEFT |

## Arquitectura y entrenamiento

CELL-2 es un adaptador LoRA acoplado a la arquitectura del modelo base Qwen3.5-2B. El adaptador se entreno con rango 8 y alpha 16, con un total de 5.455.872 parametros entrenables (0,2459% del modelo). El ajuste fue de tipo supervised fine-tuning (SFT) con enmascaramiento de perdida solo en turnos del asistente (assistant-only loss masking). La configuracion de entrenamiento incluyo 2 epocas, 1.000 pasos, batch size por dispositivo de 1, acumulacion de gradientes de 8 (batch efectivo de 8), learning rate de 0,0001, 25 pasos de warmup, optimizador AdamW con weight decay de 0,01 y longitud maxima de secuencia de 4.608 tokens.

El dataset de entrenamiento fue un subconjunto de 5.000 conversaciones de HuggingFaceH4/ultrachat_200k (configuracion train_sft), con 4.000 ejemplos de entrenamiento, 500 de validacion y 500 de test. El entrenamiento se ejecuto en Google Colab sobre una Tesla T4 con unos 14,56 GB de VRAM, usando Unsloth 2026.12.3, Transformers 5.17.0, PEFT 0.22.0, TRL 1.15.0, PyTorch 2.14.1+cu130 y Datasets 4.8.5. No se menciona el uso de RLHF ni DPO, ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Respuesta a preguntas de conocimiento general.
- Explicacion de conceptos cientificos basicos.
- Generacion de codigo y tareas de programacion (con errores ocasionales en casos limite segun la evaluacion manual del autor).
- Resolucion de problemas matematicos y aritmeticos (con imprecisiones reportadas).
- Razonamiento logico simple.
- Seguimiento de instrucciones estructuradas (con dificultad ocasional para respetar restricciones exactas de formato).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Prototipado rapido de asistentes conversacionales: al ser un adaptador ligero sobre un modelo de 2B, permite desplegar un chatbot basico en entornos con recursos limitados para validar flujos de conversacion multi-turno antes de invertir en modelos mayores.
- Experimentacion academica con LoRA y SFT: sirve como referencia reproducible de un pipeline de ajuste fino de bajo coste (Unsloth sobre T4) para quienes estudian tecnicas de adaptacion eficiente de parametros.
- Generacion de explicaciones divulgativas: el modelo muestra buen comportamiento en la explicacion de conceptos cientificos basicos, por lo que puede emplearse en herramientas educativas sencillas con supervision humana.
- Asistencia basica de programacion en entornos de desarrollo: puede sugerir fragmentos de codigo y explicar logica, siempre con revision manual dado que el autor reporta errores en casos limite.
- Base para fine-tuning adicional: al ser un adaptador PEFT, puede combinarse o continuar entrenandose sobre el modelo base Qwen3.5-2B para dominios especificos.
- Evaluacion comparativa de adaptadores pequenos: util para investigadores que comparan el efecto de distintas configuraciones LoRA sobre un mismo modelo base en tareas conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados en la informacion disponible. El autor unicamente reporta metricas de perdida sobre el split de test y validacion:

| Metrica | Resultado |
|---|---:|
| Ejemplos de test | 500 |
| Perdida en test | 1,133195 |
| Perdida de validacion (paso 1.000) | 1,138070 |

La evaluacion manual del autor es cualitativa e incluye: respuestas correctas a varias preguntas de conocimiento general, buenas explicaciones de conceptos cientificos basicos, respuestas coherentes a preguntas logicas simples, un error menor en un caso limite de programacion, un error aritmetico en un calculo de velocidad de retroceso, dificultad ocasional para seguir restricciones exactas de salida e inconsistencias de formato conversacional.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento se realizo con unos 14,56 GB en una Tesla T4, pero la inferencia del adaptador sobre el modelo base de 2B requiere menos memoria (el adaptador anade solo 5,46 M de parametros).
- GPU recomendadas: no disponible. El autor solo documenta la Tesla T4 (Google Colab) para entrenamiento.
- Cabida en GPU de consumo: probablemente si, dado que el modelo base es de 2B parametros, aunque no se aportan cifras concretas de VRAM para inferencia.
- Opciones de despliegue: la model card indica que requiere Unsloth, Transformers y PEFT compatibles; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables (benchmarks) para CELL-2, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| CELL-2 (adaptador) | 2,22B base + 5,46M adaptador | no disponible (entrenado a 4.608) | no disponible | Hugging Face (PEFT) | Ajuste SFT sobre Qwen3.5-2B con 5.000 conversaciones |
| Qwen3.5-2B (base) | 2,22B | no disponible | la del modelo base Qwen | Hugging Face | Modelo base sin ajuste conversacional especifico |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | No se identifican en la informacion proporcionada |

## Limitaciones y advertencias

- El adaptador no es un modelo autonomo: requiere descargar y cargar el modelo base Qwen/Qwen3.5-2B.
- No tiene licencia asignada de forma separada; antes de redistribuir hay que revisar los terminos del modelo base Qwen3.5-2B y del dataset de entrenamiento. No se asume que el adaptador otorgue derechos para redistribuir el modelo base.
- Imprecisiones matematicas y aritmeticas reportadas por el autor.
- Manejo incorrecto de casos limite en programacion.
- Adherencia inconsistente a instrucciones exactas y restricciones de formato.
- Posibles salidas conversacionales incompletas o mal formadas.
- Riesgo de alucinaciones y errores factuales.
- Cobertura de evaluacion limitada: solo evaluacion informal y perdida sobre test, sin benchmarks estandarizados.
- Sesgos conocidos: no disponible (no se documentan).
- Limitaciones de contexto o idioma: no disponible (no se especifican idiomas ni ventana de contexto oficial).
- Para produccion: verificar siempre salidas importantes, especialmente codigo y calculos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TinkerResearch/CELL-2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Unsloth: https://github.com/unslothai/unsloth
- PEFT: https://github.com/huggingface/peft
- TRL: https://github.com/huggingface/trl
