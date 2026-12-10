# StargateAfrica/Madiba1-0.8B

## Resumen

Madiba1-0.8B es un modelo de generacion de texto desarrollado por StargateAfrica, una iniciativa orientada a la investigacion en IA para el continente africano. Se trata de un modelo de aproximadamente 752 millones de parametros (0,8B) construido sobre la arquitectura `qwen3_5_text`, lo que lo situa en la familia de transformers densos derivados de Qwen 3.5, adaptado especificamente para lenguas africanas y conversacion multilingue.

El modelo destaca por su enfoque linguistico: declara soporte para once idiomas africanos ademas del ingles, incluyendo afrikaans (af), ndebele del sur (nr), sesotho (nso, st), swati (ss), setsuana (tn), tsonga (ts), venda (ve), xhosa (xh) y zulu (zu). Esta cobertura es poco habitual en modelos de su tamano y lo posiciona como una opcion relevante para aplicaciones de procesamiento de lenguaje natural en el sur de Africa, una region tradicionalmente infrarrepresentada en los corpus de entrenamiento de los grandes modelos.

Su relevancia actual radica en tres factores: el tamano reducido (apto para despliegue en hardware modesto), la especializacion linguistica regional y su disponibilidad en formatos safetensors y GGUF, lo que facilita su integracion en entornos de inferencia locales. El acceso esta restringido (gated) y la licencia es de tipo `stargate-africa-research-academic-licence`, orientada a uso academico y de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (transformer denso derivado de Qwen 3.5) |
| Parametros totales | 752.393.024 (aproximadamente 0,8B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible de forma explicita; el repo incluye pesos GGUF, lo que implica cuantizaciones tipicas (Q4, Q5, Q8) |
| Idiomas soportados | af, en, nr, nso, ss, st, tn, ts, ve, xh, zu (once idiomas) |
| Licencia | stargate-africa-research-academic-licence (acceso gated) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `qwen3_5_text`, una variante de transformer denso decoder-only derivada de la familia Qwen 3.5. Con 752 millones de parametros, se clasifica como un modelo pequeno, disenado para inferencia eficiente y despliegue en entornos con recursos limitados. Al ser un modelo denso, todos los parametros se activan en cada paso de inferencia, a diferencia de las arquitecturas Mixture-of-Experts.

No se dispone de informacion detallada sobre el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Dado el enfasis en lenguas africanas y el tag `conversational`, es razonable inferir un ajuste orientado a dialogo, pero no se han publicado detalles tecnicos sobre el pipeline de entrenamiento en la informacion disponible. Tampoco se documentan innovaciones arquitectonicas especificas mas alla de la base Qwen 3.5.

## Capacidades

- Generacion de texto conversacional multi-turno, con orientacion a dialogos.
- Razonamiento basico y respuesta a instrucciones en el rango propio de un modelo de 0,8B.
- Capacidades multilingues centradas en lenguas africanas del sur (zulu, xhosa, afrikaans, sesotho, setsuana, tsonga, venda, swati, ndebele) e ingles.
- Soporte de generacion de codigo y matematicas basicas, heredado de la base Qwen, aunque sin datos de rendimiento publicados.
- No se documenta soporte explicito de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso avanzado.
- No se documenta capacidad de vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Atencion al cliente en lenguas africanas del sur: el modelo puede gestionar conversaciones multi-turno en zulu, xhosa o afrikaans, cubriendo la demanda de soporte localizado en mercados como Sudafrica, Botsuana o Namibia, donde estos idiomas son de uso cotidiano.

- Traduccion y adaptacion de contenidos: dado su soporte para once idiomas, resulta util para traducir documentacion, material educativo o comunicaciones corporativas entre ingles y lenguas locales, especialmente en contextos donde los modelos grandes no ofrecen cobertura linguistica.

- Asistentes conversacionales embebidos: con 0,8B de parametros, puede desplegarse en dispositivos con recursos limitados (moviles, Raspberry Pi, portatiles sin GPU dedicada) mediante GGUF, habilitando asistentes offline en zonas con conectividad limitada.

- Preservacion y fomento linguistico: util para generar contenido, ejercicios o materiales didacticos en lenguas minorizadas, apoyando iniciativas de documentacion y revitalizacion linguistica.

- Prototipado rapido en investigacion academica: su licencia orientada a investigacion y su tamano manejable lo hacen adecuado para experimentos de fine-tuning, evaluacion de sesgos o estudios comparativos en lenguas africanas.

- Chatbots de bajo coste para ONGs y administraciones locales: permite desplegar servicios de informacion (salud, tramites, educacion) en idiomas locales sin depender de APIs en la nube, reduciendo costes y mejorando la privacidad de los datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en FP16 (0,8B parametros), y en torno a 0,5-1 GB con cuantizacion Q4.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060 (12 GB), RTX 4060 o incluso una GTX 1650 (4 GB) pueden ejecutarlo con holgura. En entornos de servidor, una T4 o A10 es mas que suficiente.
- Cabe en GPU consumer: si, practicamente cualquier GPU con 2 GB o mas de VRAM, e incluso en CPU.
- Opciones de despliegue: llama.cpp y Ollama (via GGUF), vLLM y TGI (via safetensors), ademas de transformers de Hugging Face. El tag `endpoints_compatible` sugiere compatibilidad con la API de endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles; por tamano, se espera una latencia muy baja en GPU y aceptable en CPU con cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Madiba1-0.8B | 0,8B | no disponible | 11 (africanas + en) | research/academic (gated) | Hugging Face (gated) |
| Qwen2.5-0.5B | 0,5B | 32K | 29+ | Apache 2.0 | Hugging Face (abierto) |
| Qwen3-0.6B | 0,6B | 32K | 100+ | Apache 2.0 | Hugging Face (abierto) |
| Gemma 3 1B | 1B | 32K | 140+ | Gemma license | Hugging Face (gated) |

La principal ventaja diferencial de Madiba1-0.8B frente a estos modelos genericos es su cobertura especifica de lenguas africanas del sur, que los modelos generalistas suelen atender de forma deficiente. En contrapartida, su licencia restringida a investigacion y su acceso gated limitan su uso comercial, frente a las licencias permisivas de Qwen o la disponibilidad mas abierta de Gemma.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al entrenarse probablemente con corpus web, puede heredar sesgos culturales y de genero presentes en los datos.
- Riesgo de alucinacion: elevado en un modelo de 0,8B, especialmente en tareas de conocimiento factual o en lenguas con pocos datos de entrenamiento.
- Limitaciones de contexto: la longitud de contexto no esta publicada, lo que dificulta planificar su uso en tareas de contexto largo.
- Limitaciones de idioma: aunque declara once idiomas, el rendimiento real en lenguas de bajos recursos puede ser irregular y requerir validacion especifica.
- Restricciones de licencia: la `stargate-africa-research-academic-licence` esta orientada a uso academico y de investigacion; el uso comercial probablemente requiere autorizacion expresa, y el acceso gated implica aceptar condiciones adicionales.
- Caveat para produccion: sin benchmarks publicados ni documentacion de entrenamiento, la evaluacion previa a un despliegue en produccion es imprescindible; el modelo no debe usarse en aplicaciones criticas sin validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StargateAfrica/Madiba1-0.8B
- Organizacion StargateAfrica en Hugging Face: https://huggingface.co/StargateAfrica
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios o demos adicionales.
