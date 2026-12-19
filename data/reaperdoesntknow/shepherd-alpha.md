# reaperdoesntknow/Shepherd-Alpha

## Resumen

Shepherd-Alpha es un modelo de generacion de texto especializado en razonamiento tactico y analisis de escenarios militares, desarrollado por Convergent Intelligence LLC (Research Division) y publicado en Hugging Face bajo el identificador `reaperdoesntknow/Shepherd-Alpha`. Se trata de un fine-tune de Qwen/Qwen3-1.7B (1.720.040.448 parametros, 28 capas) entrenado mediante SFT sobre el dataset `ZennyKenny/tactical-military-reasoning-v.1.0`, compuesto por 150 escenarios tacticos con cadenas de razonamiento en doble perspectiva (ataque y defensa).

Su principal singularidad no es el rendimiento bruto, sino la metodologia de entrenamiento propuesta: BiCell Depth Dispersal, que particiona las 28 capas del transformer en dos zonas (capas 0-13 y 14-27) y las entrena de forma asimetrica con congelacion alterna antes de una fase final de integracion conjunta. El autor lo presenta como el primer modelo publico de razonamiento para defensa en Hugging Face y como el punto de partida del programa Shepherd.

Es relevante ahora porque ejemplifica una tendencia creciente en el ecosistema open source: fine-tunes de nicho sobre modelos pequenos (1.7B) con metodologias de entrenamiento estructuradas, orientados a dominios regulados o sensibles donde la interpretabilidad del proceso de adaptacion importa tanto como el resultado. El modelo es de acceso abierto con licencia Apache 2.0, lo que permite inspeccion, reproduccion y uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (28 capas, atencion completa) |
| Parametros totales | 1.720.040.448 (~1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 3.5 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-1.7B: 28 capas transformer con atencion completa, sin mezcla de expertos. Sobre esa base, el autor aplica BiCell Depth Dispersal, un esquema de SFT en tres fases que congela y descongela zonas de profundidad de forma asimetrica: la fase 1 congela las capas superiores (14-27) y entrena las inferiores (0-13); la fase 2 invierte el esquema; la fase 3 entrena todas las capas conjuntamente. Los tres pases backward acumulan gradientes antes de un unico paso del optimizador, de modo que cada zona de profundidad desarrolla especializacion independiente antes de la integracion final.

Los hiperparametros reportados son: 3 epocas, batch size 2, learning rate 2e-5 con AdamW (weight decay 0.01), precision bfloat16 y entrenamiento sobre NVIDIA A100. El enmascarado de etiquetas limita la perdida a los tokens del asistente (razonamiento), excluyendo los prompts de escenario. El autor reporta como hallazgo que las capas inferiores producen aproximadamente 1.7 veces la magnitud de gradiente de las superiores durante la adaptacion al dominio, lo que sugiere que en SFT de dominio el cuello de botella esta en las capas de representacion y no en las de razonamiento. No se menciona el uso de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de texto en ingles con formato estructurado de analisis en doble perspectiva: razonamiento de ataque (como explotaria un adversario la situacion) y razonamiento de defensa (como contrarrestar, mitigar y sobrevivir).
- Razonamiento tactico sobre escenarios militares: terreno urbano, enjambres de drones, capacidad antiaerea limitada, restricciones de campos de tiro por estructuras civiles.
- Razonamiento paso a paso (chain-of-thought) en el dominio de entrenamiento.
- Conversacion multi-turno mediante plantilla de chat de Qwen3 (`apply_chat_template`).
- Compatibilidad con text-generation-inference y endpoints compatibles segun los metadatos del Hub.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni capacidades multilingues mas alla del ingles.
- El modelo base Qwen3 incorpora un modo de pensamiento con etiquetas think que puede interferir con el formato estructurado de salida; el autor recomienda desactivarlo (`enable_thinking=False`) para obtener salidas mas limpias.

## Casos de uso

- Analisis de escenarios tacticos para formacion y simulacion: dado un escenario descrito en texto, el modelo genera un analisis estructurado de amenazas y contramedidas que puede usarse como material de estudio en academias militares o ejercicios de mesa, aprovechando su formato de doble perspectiva.
- Red teaming conceptual y evaluacion de vulnerabilidades: el modelo puede generar hipotesis de explotacion sobre una situacion dada para que un equipo de planificadores las revise y diseñe defensas, gracias a su entrenamiento explicito en razonamiento de ataque.
- Generacion de documentacion de doctrina y planes de contingencia: el modelo produce borradores de analisis en formato consistente que luego revisa un analista humano, util por su tamano reducido para despliegues en entornos con recursos limitados.
- Prototipado rapido de asistentes de dominio en entornos aislados: al ser un modelo de 1.7B con licencia Apache 2.0, puede desplegarse en hardware modesto (incluso consumer GPU) para pruebas de concepto de asistentes de analisis antes de escalar a modelos mayores.
- Investigacion sobre metodologias de fine-tuning: el checkpoint y la descripcion de BiCell Depth Dispersal permiten reproducir y comparar el esquema de congelacion asimetrica frente a SFT estandar en tareas de dominio, usando el dataset MIT-licensed como referencia.
- Evaluacion de riesgos de modelos de dominio sensible: investigadores de seguridad pueden estudiar como un modelo pequeno fine-tuneado con 150 escenarios adquiere comportamiento de razonamiento tactico, informando politicas de publicacion y controles de acceso.
- Base para fine-tunes derivados: su licencia permisiva y su tamano permiten usarlo como punto de partida para adaptaciones adicionales en dominios relacionados (gestion de emergencias, planificacion de seguridad fisica) con coste de computo bajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 3.5-4 GB para los pesos, mas overhead de activaciones y KV cache; en la practica, entre 4 y 6 GB segun longitud de contexto y batch.
- En cuantizacion de 8 bits: alrededor de 2 GB de pesos; en 4 bits, alrededor de 1 GB, con margen para KV cache.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para bfloat16; NVIDIA A100 fue el hardware de entrenamiento, pero para inferencia no es necesaria.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (8/16 GB), RTX 4070, RTX 4090, e incluso en GPUs de 6 GB con cuantizacion.
- Opciones de despliegue: transformers (metodo documentado por el autor), text-generation-inference (etiqueta `text-generation-inference` en el Hub), endpoints compatibles; llama.cpp, Ollama o vLLM no estan mencionados en la informacion disponible, aunque al ser un checkpoint Qwen3 estandar en safetensors son rutas tecnicamente plausibles.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shepherd-Alpha | 1.7B | No disponible | Razonamiento tactico, doble perspectiva | Apache 2.0 | Hugging Face (2843 descargas, 6 likes) |
| Qwen/Qwen3-1.7B (base) | 1.7B | No disponible en la informacion | Proposito general, multilingue, modo pensamiento | Apache 2.0 | Hugging Face |
| Fine-tunes de dominio sobre Qwen3-1.7B | 1.7B | Variable | Variable segun dataset | Variable | Hugging Face |

La comparativa mas directa es con su modelo base Qwen3-1.7B: mismo tamano y arquitectura, pero Shepherd-Alpha sacrifica generalidad y multilinguesmo a cambio de formato estructurado de doble perspectiva en escenarios tacticos. Frente a otros fine-tunes de dominio sobre la misma base, la diferencia principal es la metodologia declarada (BiCell Depth Dispersal) y la documentacion del proceso, no una superioridad medida, ya que no hay benchmarks publicados.

## Limitaciones y advertencias

- Checkpoint de investigacion en fase alpha: el autor lo declara explicitamente como no apto para produccion.
- Dataset de entrenamiento muy pequeno (150 escenarios): proporciona formato y anclaje de dominio, pero la profundidad tactica es limitada y el riesgo de sobreajuste al formato de esos escenarios es alto.
- Riesgo de alucinacion: al ser un fine-tune de dominio con datos escasos, puede generar razonamiento tactico plausible pero incorrecto; toda salida requiere revision humana experta.
- El patron de generacion con etiquetas think del modelo base puede imponerse sobre el formato estructurado; se recomienda desactivar el modo pensamiento.
- Solo ingles: no hay soporte multilingue documentado.
- Sesgos conocidos: no documentados en la informacion disponible; cabe esperar los sesgos del modelo base y los del dataset de escenarios.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el dominio de aplicacion (defensa) puede estar sujeto a regulaciones locales e internacionales ajenas a la licencia; el autor aclara que el modelo no es un sistema de armas y no controla, apunta ni acciona nada.
- Contexto maximo no especificado en la ficha, lo que dificulta planificar despliegues con conversaciones largas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente al modelo base ni frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Shepherd-Alpha
- Dataset de entrenamiento: https://huggingface.co/datasets/ZennyKenny/tactical-military-reasoning-v.1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Organizacion: https://convergentintel.com
- Paper relacionado "Structure Over Scale": https://doi.org/10.57967/hf/5165
- Paper relacionado "DualMind Methodology": https://doi.org/10.57967/hf/5184
- Paper relacionado "Discrepancy Calculus": https://doi.org/10.57967/hf/5194
