# trashman136/qwen2.5-3b-ethical-hacking-lab-assistant-v2-GGUF

## Resumen

Qwen2.5-3B Ethical Hacking Lab Assistant (V2 GGUF) es un ajuste fino mediante LoRA del modelo Qwen/Qwen2.5-3B-Instruct, publicado por el usuario trashman136. El objetivo declarado es actuar como asistente docente para un curso universitario de hacking etico y ciberseguridad, es decir, un modelo conversacional especializado en explicar conceptos, guiar practicas de laboratorio y responder dudas de un entorno de clase controlado.

El modelo parte de la arquitectura Qwen2.5 de 3.085.938.688 parametros en su version Instruct, un transformer denso con capacidades de generacion de texto, razonamiento y codigo, y lo adapta mediante un adaptador LoRA entrenado durante 3 epocas, seleccionando el checkpoint de la epoca 2 como mejor resultado (eval_loss = 0.8746). El repositorio distribuido contiene unicamente pesos en formato GGUF, lo que lo hace directamente consumible por llama.cpp y derivados.

La relevancia de esta ficha es acotada: se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, sin licencia declarada y sin benchmarks publicados. Resulta util como ejemplo de especializacion ligera sobre una base pequena y como material de laboratorio, pero no debe considerarse un modelo de produccion sin una evaluacion propia previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen2.5-3B-Instruct) con ajuste fino LoRA |
| Parametros totales | 3.085.938.688 (base); el adaptador LoRA anade un numero no disponible de parametros |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens, dato de la familia, no verificado en este ajuste) |
| Tipos de cuantizacion | f16, Q8_0, Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (repo de 11,4 GB); adaptador LoRA en repo separado bajo la carpeta v2/ |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-3B-Instruct: un transformer decoder-only denso con atencion por causalidad estandar, disenado para instrucciones y conversacion. Sobre esa base se aplico un ajuste fino con LoRA (Low-Rank Adaptation), que congela los pesos originales e inserta matrices de bajo rango entrenables, reduciendo drasticamente el coste de entrenamiento frente a un fine-tuning completo. El autor reporta 3 epocas de entrenamiento y selecciona la epoca 2 como mejor checkpoint, con una eval_loss de 0.8746.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO adicionales. Tampoco se especifican hiperparametros del LoRA (rango, alpha, dropout) ni la estrategia de empaquetado de secuencias. La innovacion tecnica se limita al propio ajuste LoRA y a la publicacion de cuantizaciones GGUF listas para usar, junto con un script auxiliar (`classroom_chat.py`) para interactuar con el modelo en el contexto de aula.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Qwen2.5-3B-Instruct.
- Explicacion de conceptos de ciberseguridad y hacking etico orientada a docencia (segun el proposito declarado del ajuste).
- Razonamiento basico y resolucion de dudas tecnicas de nivel universitario.
- Generacion de codigo y comandos, capacidad propia de la base Qwen2.5, aunque no se documenta su calidad tras el ajuste.
- Soporte de tool calling / function calling: no confirmado en este ajuste; la base Qwen2.5-Instruct lo soporta, pero el fine-tuning puede haber alterado ese comportamiento.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Asistente docente en un laboratorio de ciberseguridad: el modelo puede responder preguntas de alumnos sobre conceptos de hacking etico dentro de un entorno controlado, aprovechando su ajuste especifico para ese dominio y su bajo coste de inferencia.
- Generacion de guiones de practicas: util para que un instructor obtenga borradores de ejercicios, pistas y explicaciones paso a paso sobre tecnicas de reconocimiento o explotacion en un laboratorio aislado.
- Resolucion de dudas en tiempo real durante una clase: con cuantizacion Q4_K_M cabe en equipos modestos, lo que permite desplegarlo localmente en el aula sin depender de la nube.
- Apoyo al estudio autonomo: un estudiante puede consultar conceptos de seguridad ofensiva y recibir explicaciones adaptadas a nivel universitario, siempre con supervision del docente.
- Prototipado de chatbots de formacion en seguridad: sirve como base para construir un asistente interno de concienciacion o formacion, con la advertencia de que requiere evaluacion y filtros adicionales.
- Demostracion de fine-tuning LoRA sobre modelos pequenos: el par de repositorios (adaptador y GGUF) permite reproducir el flujo completo de ajuste y cuantizacion como ejercicio pedagogico.
- Integracion en pipelines de evaluacion de modelos de seguridad: util como caso de estudio para medir sesgos y riesgos de un modelo afinado en dominio sensible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado por el autor es la eval_loss del checkpoint seleccionado (0.8746 en la epoca 2), que no es comparable con metricas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: en Q4_K_M, aproximadamente 2-2,5 GB; en Q8_0, en torno a 3,5-4 GB; en f16, unos 6-7 GB (estimaciones para un modelo de 3B parametros, no verificadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para f16; una RTX 3060, RTX 4060 o superior es suficiente para las cuantizaciones mas bajas.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas de 6 GB o mas, y en CPU con suficiente RAM para las cuantizaciones Q4_K_M y Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face, aunque no se detalla.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-3B Ethical Hacking Lab Assistant V2 (este) | 3,09 B | No disponible | No disponible | GGUF, LoRA | Ajuste LoRA en dominio de ciberseguridad docente |
| Qwen2.5-3B-Instruct (base) | 3,09 B | 32.768 tokens (familia) | Apache 2.0 (familia) | safetensors, GGUF | Modelo generalista de referencia |
| Llama 3.2 3B Instruct | 3,21 B | 128.000 tokens (familia) | Licencia comunitaria Llama | safetensors, GGUF | Alternativa generalista de tamano similar |
| Phi-3.5-mini Instruct | 3,8 B | 128.000 tokens (familia) | MIT (familia) | safetensors, GGUF | Alternativa generalista con buen rendimiento en razonamiento |

No se dispone de datos de benchmarks de este ajuste que permitan una comparacion cuantitativa con las alternativas; la tabla recoge solo caracteristicas estructurales.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al ser un ajuste en dominio de seguridad ofensiva, puede reproducir sesgos presentes en los datos de entrenamiento del LoRA.
- Riesgo de alucinacion: elevado en un modelo de 3B, especialmente en detalles tecnicos de explotacion o comandos concretos; requiere verificacion humana.
- Limitaciones de contexto o idioma: no se especifican; la ventana efectiva tras el ajuste no esta verificada.
- Restricciones de licencia: la licencia no esta declarada en la informacion disponible, lo que impide confirmar si se permite uso comercial; debe consultarse el repositorio antes de cualquier uso en produccion.
- Uso responsable: el modelo esta orientado a docencia en entornos controlados; su uso fuera de un laboratorio autorizado puede vulnerar legislacion y politicas de seguridad.
- Madurez: cero descargas y cero likes, sin evaluaciones independientes; no es un modelo validado para produccion.
- El ajuste LoRA puede haber degradado capacidades generales de la base (tool calling, multilingue, seguimiento de instrucciones complejas), que no se han reevaluado.

## Enlaces

- Modelo GGUF: https://huggingface.co/trashman136/qwen2.5-3b-ethical-hacking-lab-assistant-v2-GGUF
- Adaptador LoRA: https://huggingface.co/trashman136/qwen2.5-3b-ethical-hacking-lab-assistant-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
