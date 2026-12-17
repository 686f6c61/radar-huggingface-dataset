# skj12/kanana-1.5-8b-instruct-2505-Persona-LORA

## Resumen

`skj12/kanana-1.5-8b-instruct-2505-Persona-LORA` es un adaptador LoRA de ajuste fino publicado por el usuario skj12 sobre el modelo base `kakaocorp/kanana-1.5-8b-instruct-2505`, un modelo instructivo de 8.000 millones de parametros desarrollado por Kakao Corp. El adaptador se ha entrenado con la libreria Unsloth, que segun la model card permite un entrenamiento el doble de rapido que el flujo estandar, y se distribuye bajo licencia Apache 2.0.

El interes de esta ficha es limitado pero claro: se trata de un ajuste fino de caracter personal (el nombre "Persona-LORA" sugiere una adaptacion de estilo o rol conversacional) con cero descargas y cero likes en el momento de la consulta, y un repositorio de apenas 0,1 GB, coherente con un adaptador LoRA y no con un modelo completo. No se documentan datos de entrenamiento, hiperparametros, conjunto de datos ni evaluaciones.

Para evaluar el modelo base subyacente conviene consultar la ficha de `kakaocorp/kanana-1.5-8b-instruct-2505`; esta ficha se limita a lo que el autor ha publicado del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Llama, segun las etiquetas del repositorio) con adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (el adaptador ocupa 0,1 GB en disco; el modelo base tiene 8.000 millones segun su nombre) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (segun la etiqueta `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA) |
| Libreria | transformers, con compatibilidad con text-generation-inference y endpoints |
| Modelo base | kakaocorp/kanana-1.5-8b-instruct-2505 |
| Tamano del repositorio | 0,1 GB |
| Fecha de creacion | 2026-12-17 |

## Arquitectura y entrenamiento

El adaptador se ha entrenado sobre `kakaocorp/kanana-1.5-8b-instruct-2505` mediante ajuste fino con LoRA usando Unsloth, una libreria que optimiza el entrenamiento de modelos Llama reduciendo el uso de memoria y acelerando el proceso aproximadamente 2x respecto a un entrenamiento convencional. La model card no detalla la arquitectura interna del modelo base (mas alla de la etiqueta `llama`), ni el rango del adaptador, ni la tasa de aprendizaje, ni el numero de pasos.

No se proporciona informacion sobre el conjunto de datos de entrenamiento, su composicion, el numero de tokens vistos durante el ajuste, ni si se aplicaron tecnicas de alineacion adicionales como RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica especifica del adaptador mas alla del uso de Unsloth como herramienta de entrenamiento.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base instructivo.
- Ajuste de estilo o rol conversacional ("Persona"), presumiblemente el objetivo del LoRA, aunque no se documenta el comportamiento concreto.
- Capacidad de seguir instrucciones, propia de un modelo base con sufijo `instruct`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Prototipado de asistentes conversacionales con personalidad definida: el adaptador se puede cargar sobre el modelo base en transformers para experimentar con respuestas con un tono o rol concreto, aunque no hay documentacion sobre que persona implementa.
- Investigacion sobre ajuste fino eficiente: sirve como ejemplo reproducible de un flujo LoRA con Unsloth sobre un modelo de 8B, util para comparar hiperparametros o tecnicas de entrenamiento.
- Evaluacion de adaptadores de bajo rango: al ocupar 0,1 GB, permite probar la carga y el intercambio de adaptadores sobre el mismo modelo base en un servidor de inferencia.
- Experimentos academicos de alineacion de estilo: util para estudiar como un LoRA pequeno modifica el comportamiento de un modelo instructivo sin reentrenar los pesos completos.
- Despliegue ligero en entornos con recursos limitados: combinado con el modelo base cuantizado, el adaptador anade un coste de almacenamiento minimo, adecuado para pruebas en una sola GPU consumer.
- Base para ajustes posteriores: al ser Apache 2.0 y estar en safetensors, se puede partir de este adaptador para continuar el entrenamiento con nuevos datos de persona o dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base de 8B. Como referencia general, un modelo de 8B en FP16 requiere aproximadamente 16 GB de VRAM, en 8 bits unos 8-9 GB y en 4 bits unos 5-6 GB, mas el espacio de la ventana de contexto.
- GPU recomendadas: no disponible en la informacion proporcionada. Para el modelo base de 8B son habituales A100, H100, L40S o RTX 4090.
- Cabe en GPU consumer: previsiblemente si, en tarjetas con 8 GB o mas usando cuantizacion de 4 bits, aunque no esta confirmado por el autor.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles (etiqueta `endpoints_compatible`). No se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| skj12/kanana-1.5-8b-instruct-2505-Persona-LORA | Adaptador sobre 8B | No disponible | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| kakaocorp/kanana-1.5-8b-instruct-2505 (modelo base) | 8B | No disponible | No disponible | No disponible en esta ficha | Hugging Face |
| Adaptadores LoRA genericos sobre Llama 8B | Adaptador | Depende del base | No disponible | Variable | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base en la informacion proporcionada, por lo que la comparativa se limita a parametros y licencia.

## Limitaciones y advertencias

- El adaptador tiene cero descargas y cero likes, y no cuenta con evaluaciones publicadas: su calidad y comportamiento real no estan verificados.
- No se documenta el conjunto de datos de entrenamiento, por lo que se desconocen sesgos introducidos por el ajuste fino.
- Riesgo de alucinacion: inherente a los modelos de 8B; no hay evaluaciones que lo cuantifiquen.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta garantizado.
- Longitud de contexto: no disponible; conviene consultar la ficha del modelo base antes de usarlo en tareas de contexto largo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base puede tener condiciones adicionales que deben revisarse en su propia ficha.
- Al ser un adaptador LoRA, requiere cargar el modelo base `kakaocorp/kanana-1.5-8b-instruct-2505`; no es un modelo autonomo.
- La model card es generica (plantilla de Unsloth) y no describe el proposito real del ajuste ni el rol de "Persona".

## Enlaces

- Repositorio del adaptador: https://huggingface.co/skj12/kanana-1.5-8b-instruct-2505-Persona-LORA
- Modelo base: https://huggingface.co/kakaocorp/kanana-1.5-8b-instruct-2505
- Unsloth: https://github.com/unslothai/unsloth
