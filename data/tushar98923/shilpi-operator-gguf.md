# Tushar98923/shilpi-operator-GGUF

## Resumen

Shilpi operator model es un ajuste fino de Qwen3.5-2B desarrollado por Tushar98923 para convertir comandos en lenguaje natural de Blender en llamadas a operadores de la API `bpy.ops`. El modelo resuelve un problema muy concreto: permitir que un complemento de IA offline para Blender ejecute acciones sobre la escena sin depender de servicios en la nube, traduciendo una orden en inglés junto con una descripción compacta de la escena a JSON estructurado con las llamadas a ejecutar.

El modelo parte de la arquitectura transformer de Qwen3.5-2B y se distribuye como adaptador LoRA (rank 32) y como versión fusionada en GGUF q8_0, pensada para ejecutarse localmente con llama.cpp. El repositorio ocupa 2,1 GB y los pesos safetensors reportan 33.638.400 parámetros, coherentes con el modelo base de aproximadamente 2B.

Su relevancia radica en el dominio tan específico y en la validación empírica: el autor reporta un 95,9% de acierto en un conjunto de 196 comandos no vistos durante el entrenamiento, verificado ejecutando cada respuesta en Blender 5.2.1, frente al 4,6% del Qwen3.5-2B sin ajustar con el mismo prompt. Es un ejemplo de ajuste fino pequeño y muy dirigido con decodificación restringida por esquema JSON.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B) con ajuste LoRA |
| Parametros totales | 33.638.400 (pesos safetensors reportados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF q8_0 (fusionado); adaptador LoRA en f16 |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (q8_0 fusionado y LoRA f16); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA de rango 32 durante 2 épocas sobre Qwen3.5-2B, un transformer decoder-only del equipo Qwen. El conjunto de entrenamiento consta de 19.912 ejemplos sintéticos de instrucción que emparejan comandos en lenguaje natural con llamadas a operadores de Blender; cada ejemplo fue verificado ejecutándolo en Blender 5.2.1, lo que reduce el ruido de etiquetas en el corpus.

La innovación principal no está en la arquitectura sino en el pipeline de datos y en el formato de salida: el modelo responde exclusivamente con un objeto JSON `{"calls": [{"op": "<bpy.ops name>", "args": {...}}]}`, y en producción se emplea decodificación restringida con un esquema JSON de los operadores soportados. El autor indica que con decodificación restringida el modelo sin ajustar baja al 0% y el ajustado mantiene el 95,9%, de modo que el esquema actúa como garantía estructural y el ajuste aporta la selección correcta de operador y argumentos. El modo de razonamiento debe desactivarse (`enable_thinking: false`).

## Capacidades

- Generación de llamadas a operadores de Blender en formato JSON estructurado a partir de comandos en inglés y una descripción de escena.
- Cobertura de 245 operadores reales de `bpy.ops` más helpers implementados por el complemento: `bai.select`, `bai.set`, `bai.loopcut`, `bai.keyframe`, `bai.frame`, `bai.collection`, `bai.ask` y `bai.decline`.
- Selección de objetos por nombre y modificación de propiedades como localización, rotación en radianes, escala, nombre, visibilidad y visibilidad en render.
- Desambiguación mediante `bai.ask`, que pregunta al usuario cuál de dos objetos parecidos quiere usar.
- Rechazo controlado de peticiones no aptas mediante `bai.decline`.
- Ejecución de acciones simples y comandos cortos de dos pasos.
- Soporte de function calling orientado a un conjunto cerrado de operadores, no a APIs arbitrarias.
- Capacidad multilingüe limitada al inglés.
- Modo de razonamiento desactivable; no se documentan capacidades de visión, audio ni agentes multi-paso largos.

## Casos de uso

- Asistente de modelado dentro de Blender: el usuario escribe "añade un bisel al cubo" y el modelo emite `bai.select` seguido de `object.modifier_add` con tipo `BEVEL`, ejecutándose localmente sin conexión.
- Automatización de tareas repetitivas de escena: seleccionar objetos por nombre y fijar su localización o escala mediante `bai.set`, útil para preparar variaciones de un mismo montaje.
- Edición por lotes en pipelines de render: el complemento puede encadenar comandos cortos de dos pasos para ajustar visibilidad y visibilidad en render antes de lanzar un renderizado.
- Incorporación de keyframes guiados por lenguaje natural: el helper `bai.keyframe` permite crear animaciones sencillas sin que el usuario navegue por los menús de Blender.
- Corte de mallas asistido: `bai.loopcut` traduce instrucciones de corte en bucles a la operación correspondiente, reduciendo la interacción manual en tareas de topología.
- Desambiguación interactiva en escenas complejas: cuando hay dos objetos con nombres parecidos, `bai.ask` devuelve una pregunta al usuario en lugar de actuar sobre el objeto equivocado.
- Filtrado de seguridad de comandos: `bai.decline` permite que el complemento rechace peticiones ambiguas o potencialmente destructivas antes de ejecutar nada.
- Distribución offline en estaciones de trabajo sin acceso a internet: al ejecutarse con llama.cpp y un GGUF q8_0 de 2,1 GB, encaja en equipos de artista sin GPU dedicada de gama alta.

## Benchmarks y rendimiento

Conjunto de prueba retenido de 196 comandos no vistos en entrenamiento, cada respuesta ejecutada y verificada en Blender 5.2.1:

| Modelo | Precision en test retenido |
|---|---|
| Shilpi operator model (este modelo) | 95,9% |
| Qwen3.5-2B sin ajustar, mismo prompt | 4,6% |
| DeepSeek V4 Pro, mismo prompt | 12,8% |
| DeepSeek V4 Pro, mismo prompt mas nombres de argumentos | 83,2% |

El autor señala que ambos ficheros (LoRA y q8_0 fusionado) dan respuestas idénticas en las 361 órdenes de la prueba amplia. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF q8_0 fusionado ocupa 2,1 GB en disco; el adaptador LoRA f16 ocupa 67 MB y se carga sobre `Qwen3.5-2B-Q8_0.gguf` de unsloth.
- Cabe en GPU de consumo: cualquier tarjeta con 4 GB o más de VRAM puede alojar el modelo cuantizado a q8_0 junto con el contexto; también es viable en CPU.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, una RTX 3060 o superior es suficiente, y para despliegues con varias instancias conviene una GPU de centro de datos.
- Opciones de despliegue: llama.cpp mediante `llama-server`; el adaptador se carga con `--lora shilpi-operator-v5-lora-f16.gguf` sobre el modelo base cuantizado. No se documentan vLLM, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shilpi operator model | 33,6 M reportados (base ~2B) | No disponible | Function calling para Blender | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-2B (base) | ~2B | No disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| DeepSeek V4 Pro | No disponible | No disponible | Modelo generalista de gran tamano | No disponible | API/servicio |

La comparación relevante es frente al modelo base sin ajustar: con el mismo prompt y decodificación restringida, el ajuste eleva el acierto del 4,6% al 95,9% en el dominio de operadores de Blender. Frente a un modelo generalista grande como DeepSeek V4 Pro, el ajuste especializado obtiene mejor precisión en la tarea concreta (95,9% frente a 12,8% con el mismo prompt y 83,2% añadiendo nombres de argumentos), a costa de no servir para tareas fuera de dominio.

## Limitaciones y advertencias

- Solo maneja acciones simples y comandos cortos de dos pasos; no está diseñado para flujos largos ni razonamiento multi-paso.
- Entrenado únicamente en inglés; no se garantiza comportamiento correcto en otros idiomas.
- Específico de Blender 5.2; cambios en la API de operadores en versiones futuras pueden invalidar las llamadas generadas.
- A veces rechaza peticiones cuando la palabra del usuario no coincide con el nombre del objeto (por ejemplo, "donut" para un objeto llamado Torus).
- En ocasiones olvida seleccionar el objeto antes de aplicar la operación.
- Depende de decodificación restringida con un esquema JSON de operadores soportados; sin ese esquema el rendimiento del modelo sin ajustar cae al 0% y el ajustado mantiene su precisión, pero la integración debe implementar el esquema.
- Riesgo de alucinación de operadores o argumentos fuera del conjunto soportado si se relaja la restricción de decodificación.
- No se han publicado evaluaciones de sesgos ni de robustez fuera del conjunto de prueba del autor.
- Licencia Apache 2.0, que permite uso comercial; conviene conservar los avisos de atribución del modelo base Qwen3.5-2B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tushar98923/shilpi-operator-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- GGUF del modelo base (unsloth): https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Repositorio del complemento Shilpi: no disponible en la información proporcionada
