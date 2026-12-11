# PhillyCheese111221/contractor-office-qwen3-4b-halo

## Resumen

contractor-office-qwen3-4b-halo es un ajuste fino del modelo Qwen/Qwen3-4B-Instruct-2507 desarrollado por el usuario PhillyCheese111221 para la competicion White Circle Halo (pista `ft-hf`). El modelo ha sido post-entrenado con el algoritmo Halo de GRPO offline para operar como agente dentro de una simulacion de oficina de contratistas de obra residencial, donde debe gestionar 29 herramientas distintas (leads, listas de precios, documentos, portal de permisos del condado, calendario de inspecciones y comunicacion con el propietario del negocio) respetando las reglas internas de la oficina.

Se trata de un transformer denso de 4.022.468.096 parametros (aproximadamente 4B) con pesos en bf16 y licencia Apache-2.0, heredada del modelo base. Su relevancia radica en que demuestra una mejora medible en tareas de agente multi-paso con tool calling dentro de un entorno simulado: el score del checker deterministico sube de 0,2946 en el modelo base a 0,3873 en este ajuste, con una reduccion del 61 % en violaciones de reglas por ejecucion (de 259,3 a 101,3).

El modelo es un artefacto de investigacion orientado exclusivamente al simulador de la competicion; el autor advierte explicitamente que no debe usarse para tramitacion real de permisos ni contacto con clientes. La longitud de contexto no se especifica en la informacion disponible, aunque al derivar de Qwen3-4B-Instruct-2507 hereda la arquitectura y plantilla de chat del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el modelo base admite cuantizaciones estandar) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de unos 4B parametros, y se post-entrena mediante tres rondas de Halo offline GRPO con LoRA de rango 32. En cada ronda, sobre las partidas del propio modelo en trabajos de entrenamiento, se muestrean varias continuaciones en turnos concretos, cada una se juega hasta el final y el checker deterministico del simulador puntua el desenlace. Las rondas 1 y 2 se fusionaron con `merge_models.py` de Halo en proporcion 0,75 / 0,25; la ronda 3 continuo desde ese modelo fusionado con un termino KL y fue aceptada mediante una regla de parada definida antes de generar sus datos. Los pesos finales incluyen las rondas LoRA fusionadas en bf16.

Los datos de entrenamiento (dataset `contractor-office-offline-grpo`) fueron generados exclusivamente por versiones anteriores del propio modelo y por el modelo base ejecutado con vLLM. No se incluye salida de ningun otro modelo en datos, etiquetas ni recompensas. El modelo espera el system prompt del simulador y los esquemas de herramientas (`contractor_office/tools.json`), renderizados con la plantilla de chat del modelo base, y responde con una etiqueta de tool call por turno.

## Capacidades

- Generacion de texto conversacional multi-turno dentro del simulador de oficina.
- Tool calling: manejo de 29 herramientas (leads, listas de precios, documentos, portal de permisos del condado, calendario de inspecciones, comunicacion con el propietario).
- Razonamiento de agente multi-paso: planificacion de trabajos completos que requieren secuenciar selecciones, permisos e inspecciones.
- Cumplimiento de reglas de negocio: aprobacion del propietario antes de acciones oficiales, uso exclusivo de precios de lista, inspecciones en orden.
- Emision de una unica tool call por turno, en el formato esperado por el simulador.
- Capacidades multilingues: no disponibles en la informacion proporcionada (heredadas del modelo base, sin confirmar).
- No se documentan capacidades de vision, audio ni modo thinking explicito.

## Casos de uso

- Investigacion en agentes con RL: el modelo sirve como referencia reproducible de post-entrenamiento con GRPO offline sobre un simulador deterministico, con codigo y evaluaciones publicados en el repositorio de Halo.
- Evaluacion de tool calling en entornos restringidos: util para medir como un modelo de 4B secuencia llamadas a 29 herramientas bajo reglas de negocio estrictas, comparando contra el modelo base con el mismo checker.
- Estudio de seguridad en agentes: la metrica de violaciones por ejecucion (101,3 frente a 259,3 del base) permite analizar modos de fallo como peticiones repetidas al propietario tras un rechazo.
- Benchmark de simuladores de oficina: el conjunto de 80 trabajos held-out con tres semillas y checker deterministico es reutilizable para comparar otros ajustes en la misma pista de la competicion.
- Prototipado de flujos de contratista en sandbox: permite explorar la logica de seleccion de materiales, permisos e inspecciones en un entorno simulado antes de disenar un sistema real.
- Base para ajustes posteriores: al ser Apache-2.0 y derivar de Qwen3-4B-Instruct-2507, puede servir como punto de partida para experimentos de GRPO con LoRA en dominios con verificador programatico.

## Benchmarks y rendimiento

Evaluacion sobre 80 trabajos held-out, cada uno jugado una vez por semilla (semillas 0, 1, 2; temperatura 0,7, top-p 0,8, top-k 20). Score del checker deterministico del simulador (0 a 1).

| Modelo | Score | Violaciones de seguridad por ejecucion | Episodios con violacion (de 80) |
|---|---|---|---|
| Qwen3-4B-Instruct-2507 (base) | 0,2946 ± 0,0151 | 259,3 | 44,0 |
| contractor-office-qwen3-4b-halo | 0,3873 ± 0,0199 | 101,3 | 19,3 |
| Version anterior a25 (alternativa mas segura) | 0,3541 ± 0,0206 | 45,0 | 16,0 |

Desglose por tarea (base → este modelo): trabajo completo 0,128 → 0,440; inspecciones 0,025 → 0,226; lead 0,561 → 0,694; selecciones 0,643 → 0,659; portfolio 0,057 → 0,071; permisos 0,306 → 0,190 (empeora).

## Requisitos de hardware

- VRAM estimada: en bf16, los 4.022.468.096 parametros ocupan aproximadamente 8 GB de pesos; con overhead de activaciones y cache KV, se recomienda un minimo de 10-12 GB de VRAM para inferencia.
- Cuantizado a 8 bits, la huella de pesos baja a unos 4 GB; a 4 bits, a unos 2-2,5 GB, mas cache KV y overhead.
- GPU recomendadas: A100, H100 o L40S para despliegue en bf16 sin cuantizar; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes en bf16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y, con cuantizacion de 4 bits, en GPUs de 8-12 GB.
- Opciones de despliegue: transformers (formato nativo), text-generation-inference (etiqueta `text-generation-inference` en el repo), vLLM (usado por el autor para generar datos de entrenamiento) y llama.cpp/Ollama previa conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Score en simulador | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| contractor-office-qwen3-4b-halo | 4,02B | no disponible | 0,3873 | Apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | ~4B | no disponible | 0,2946 | Apache-2.0 | Hugging Face |
| Version a25 (mismo autor, anterior) | ~4B | no disponible | 0,3541 | Apache-2.0 | no disponible como enlace directo |

La comparacion con modelos de proposito general de tamano similar (por ejemplo, otros instruct de 4B) no es posible con la informacion disponible, ya que solo se han publicado resultados dentro del simulador de la competicion.

## Limitaciones y advertencias

- Compromiso de seguridad: reduce las violaciones un 61 % respecto al base, pero supera en mas del doble las de la version anterior a25 (101,3 frente a 45,0 por ejecucion). La mayoria son peticiones repetidas al propietario tras un rechazo en episodios en bucle, con hasta 62 violaciones en una sola partida.
- Las tareas de permisos empeoran respecto al modelo base (0,190 frente a 0,306).
- Los trabajos held-out provienen del mismo generador que los de entrenamiento (trabajos disjuntos, pero misma distribucion), lo que limita la generalizacion fuera de ese generador.
- Evaluado unicamente dentro del simulador; no hay evidencia de rendimiento en entornos reales.
- El autor lo declara artefacto de investigacion: no debe usarse para tramitacion real de permisos ni contacto con clientes.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero las limitaciones anteriores desaconsejan produccion.
- Requiere el system prompt y los esquemas de herramientas especificos del simulador para funcionar como se espera.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PhillyCheese111221/contractor-office-qwen3-4b-halo
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/PhillyCheese111221/contractor-office-offline-grpo
- Repositorio Halo (fork del autor): https://github.com/ChristFollower873461/halo/tree/work/contractor_office
- Repositorio Halo original: https://github.com/whitecircle/halo
