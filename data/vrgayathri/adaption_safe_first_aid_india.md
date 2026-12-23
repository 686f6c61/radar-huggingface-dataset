# VRGayathri/adaption_safe_first_aid_india

## Resumen

SafeFirstAid-India es un adaptador LoRA (PEFT) entrenado mediante ajuste supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-2B. Lo desarrolla el usuario VRGayathri en el marco del Adaptive Intelligence Challenge de Adaption, utilizando la plataforma AutoScientist de Adaption Labs. Su proposito es ofrecer orientacion de primeros auxilios con triaje de gravedad para el contexto indio, corrigiendo remedios caseros potencialmente daninos y derivando a atencion medica cuando corresponde.

El adaptador se especializa en un dominio estrictamente medico (100 % de los datos de entrenamiento, 768 filas en formato chat) y cubre ingles y telugu, incluyendo Tenglish (telugu escrito con alfabeto latino). El modelo sigue una estructura fija de respuesta: nivel de triaje (emergencia, urgente o autocuidado), pasos inmediatos, desmentido de mitos locales, senales de alarma para acudir al medico y un aviso de que no constituye diagnostico.

Es relevante porque aborda un caso de uso sensible y poco cubierto por los asistentes generalistas: la decision inicial ante una urgencia domestica en India, con reglas de seguridad explicitas (no recetar farmacos ni dosis, no desalentar la atencion medica y escalar siempre sintomas criticos). Al ser un adaptador sobre un modelo de 2B parametros, su huella es pequena (repo de 0,1 GB) y puede desplegarse en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-2B |
| Parametros totales | No disponible (adaptador LoRA con r=32 sobre modelo base de 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador guardado en FP32; entrenado en BF16 con pesos maestros FP32 |
| Idiomas soportados | Ingles (en) y telugu (ta), incluido Tenglish |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64, con dropout de 0,05, aplicado sobre las proyecciones q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj del modelo base Qwen/Qwen3.5-2B. El entrenamiento se realizo con SFT en precision mixta BF16, manteniendo los pesos entrenables como maestros FP32 y guardando el adaptador directamente en FP32 sin cuantizacion.

Hiperparametros destacados: 3 epocas, learning rate 1e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,1, weight decay 0,01, max_grad_norm 1, batch size maximo y train_on_inputs desactivado. El conjunto de datos consta de 768 filas en formato chat, con una distribucion de dominio 100 % medical; el autor indica que el conjunto base tambien contiene algunas filas en tamil. El flujo de construccion empleo las herramientas Adaptive Data (generacion de pares pregunta-respuesta de primeros auxilios), Blueprint (reglas de comportamiento y tono) y AutoScientist (entrenamiento).

## Capacidades

- Generacion de texto en ingles y telugu, con soporte de Tenglish (telugu transcrito en letras latinas).
- Triaje estructurado de primeros auxilios con tres niveles: emergencia, urgente y autocuidado.
- Correccion de mitos locales sobre remedios caseros (curcuma o cafe en heridas, pasta de dientes en quemaduras, cortar o atar mordeduras de serpiente, cuchara en la boca durante convulsiones).
- Identificacion de senales de alarma y derivacion a atencion medica (PHC u hospital publico).
- Reglas de seguridad integradas: no emite diagnosticos cerrados, no prescribe farmacos ni dosis y no desalienta la atencion medica.
- Escalado obligatorio a emergencia ante dolor toracico, signos de ictus, dificultad respiratoria, hemorragia grave, perdida de consciencia, convulsiones prolongadas, mordeduras de serpiente e intoxicaciones.
- Soporte de tool calling, function calling y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Orientacion ciudadana ante urgencias domesticas: el modelo recibe una descripcion de sintomas en ingles, telugu o Tenglish y devuelve un nivel de triaje, pasos inmediatos y senales de alarma, lo que resulta adecuado para consultas rapidas en el hogar.
- Integracion en aplicaciones de salud comunitaria: puede actuar como primer filtro en apps de atencion primaria en zonas rurales de India, derivando a los casos urgentes a los servicios 108/112.
- Educacion sanitaria y desmentido de mitos: util para campanas de salud publica que necesiten respuestas breves y estructuradas sobre remedios caseros peligrosos.
- Soporte a agentes comunitarios de salud (ASHA): como asistente de consulta rapida para personal no medico que necesite recordar protocolos basicos de primeros auxilios.
- Asistente multilingue para familias: al cubrir telugu y Tenglish, cubre el idioma que muchas familias usan realmente al escribir, frente a asistentes generalistas centrados en ingles.
- Base para investigacion en adaptacion de dominio: el adaptador y su configuracion AutoScientist sirven como referencia reproducible para experimentos de SFT con LoRA en dominios sensibles.
- Filtro previo en lineas de atencion: puede clasificar consultas entrantes por gravedad antes de pasarlas a un operador humano, reduciendo el tiempo de respuesta en casos criticos.

## Benchmarks y rendimiento

El autor publica una evaluacion de win rate frente al modelo base en un conjunto de prueba especifico del dominio:

| Dominio | Win rate frente al modelo base |
|---|---|
| medical | 21 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo base de 2B parametros, la huella depende del modelo base y de la precision de carga (BF16 o cuantizado).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la informacion; un modelo base de 2B es, en principio, apto para GPU de consumo, pero el dato no se especifica.
- Opciones de despliegue: la model card muestra un ejemplo con transformers, peft y accelerate, fusionando el adaptador con merge_and_unload() para inferencia. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base Qwen/Qwen3.5-2B es el punto de partida frente al que se mide el adaptador (win rate del 21 % en el dominio medical), pero no se han publicado comparativas con otros adaptadores o asistentes de primeros auxilios.

## Limitaciones y advertencias

- El modelo ofrece orientacion de primeros auxilios, no diagnostico medico; la propia model card lo advierte de forma explicita.
- Win rate del 21 % frente al modelo base en el dominio medical: la mejora es modesta y debe interpretarse con cautela.
- El conjunto de entrenamiento es pequeno (768 filas), lo que limita la cobertura de escenarios y aumenta el riesgo de generalizacion pobre fuera de la distribucion.
- Cobertura linguistica limitada a ingles y telugu; el resto de idiomas de India no estan soportados.
- Riesgo de alucinacion en un dominio de salud: las respuestas pueden contener pasos incorrectos o incompletos y no deben sustituir la valoracion de un profesional.
- Licencia "other": no se detallan los terminos exactos, por lo que el uso comercial requiere revisar las condiciones del autor y del modelo base.
- El adaptador se guarda en FP32; su fusion con el modelo base debe gestionarse con cuidado para no degradar la precision.
- No se han publicado datos de contexto maximo, latencia ni evaluaciones de seguridad independientes.

## Enlaces

- Hugging Face: https://huggingface.co/VRGayathri/adaption_safe_first_aid_india
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Adaption Labs: https://adaptionlabs.ai
