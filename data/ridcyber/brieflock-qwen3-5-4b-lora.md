# ridcyber/brieflock-qwen3.5-4b-lora

## Resumen

BRIEFLOCK-4B es un adaptador LoRA de rango bajo entrenado sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario ridcyber para el HackCulture x Adaption Adaptive Intelligence Challenge. Su proposito es auditar requisitos arquitectonicos a lo largo de revisiones de proyecto: recibe un hilo de proyecto con una lista de deseos inicial del cliente (Day 1 Client Wishlist), notas de reunion fechadas y el ultimo cronograma de planos, y clasifica cada requisito original segun su destino final.

El adaptador resuelve un problema concreto de los modelos pequenos sin ajuste: la tendencia a producir prosa conversacional en lugar de JSON estricto, a confiar en el plano mas reciente ignorando restricciones anteriores y a inventar especificaciones ausentes. BRIEFLOCK impone una clasificacion determinista de cinco categorias (KEPT_SAFE, CHANGED_WITH_PERMISSION, BROKEN_PROMISE, QUIETLY_DELETED, NOT_ENOUGH_INFO) con evidencia textual literal y abstencion estricta cuando faltan datos.

Es relevante porque demuestra como un adaptador LoRA de bajo coste (0,4 GB de repositorio) puede convertir un modelo generico de 4B en un auditor de contratos con salida estructurada verificable, pasando de 0,0 % a 82,0 % de JSON valido en el conjunto de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3.5-4B tiene aproximadamente 4.000 millones de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato safetensors del adaptador) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen3.5-4B, un transformer decoder-only de aproximadamente 4.000 millones de parametros. El adaptador se entreno mediante el sistema Adaptive Intelligence de Adaption (Adaptive Data + AutoScientist + Visualize) sobre el dataset ridcyber/brieflock-arch-audit, un conjunto de hilos de proyecto arquitectonico con multiples revisiones.

La innovacion tecnica principal no esta en la arquitectura sino en la restriccion de salida: el entrenamiento fuerza una clasificacion determinista de cinco vias con citas textuales literales (verbatim quote grounding) y abstencion explicita cuando faltan especificaciones. La evaluacion se realizo con enable_thinking=False y decodificacion greedy sobre un conjunto de test de 50 hilos multi-revision, lo que indica que el adaptador esta optimizado para inferencia determinista y no para modo de razonamiento extendido.

## Capacidades

- Auditoria de requisitos arquitectonicos con clasificacion en cinco estados: KEPT_SAFE, CHANGED_WITH_PERMISSION, BROKEN_PROMISE, QUIETLY_DELETED y NOT_ENOUGH_INFO.
- Generacion de salida JSON estricta (82,0 % de validez estricta en test, frente a 0,0 % del modelo base).
- Extraccion de evidencia textual literal (verbatim quote grounding) con 99,8 % de acierto en el conjunto de test.
- Abstencion estricta ante informacion insuficiente: 38,5 % de acierto en la categoria NOT_ENOUGH_INFO.
- Comparacion entre multiples etapas de un proyecto: lista de deseos inicial, notas de reunion fechadas y cronograma de planos mas reciente.
- Deteccion de cambios aprobados explicitamente por el cliente frente a cambios silenciosos.
- Razonamiento multi-paso sobre documentos estructurados con referencias cruzadas.
- Capacidad multilingue limitada al ingles segun la model card.
- No se documentan capacidades de tool calling, function calling, vision, audio ni modo thinking.

## Casos de uso

- Auditoria de contratos de construccion: el modelo compara la lista de deseos del cliente con el plano final y las actas de reunion para detectar requisitos incumplidos sin aprobacion. Es adecuado porque la clasificacion BROKEN_PROMISE y QUIETLY_DELETED senala exactamente los puntos de disputa contractual.
- Revision de expedientes de cambio de obra: en un proceso de change-order, el modelo identifica que requisitos fueron modificados con permiso del cliente (CHANGED_WITH_PERMISSION) y cuales se alteraron sin constancia, facilitando la trazabilidad ante reclamaciones.
- Control de calidad de documentacion de proyecto: el adaptador puede integrarse en un pipeline que procese cada nueva revision de planos y emita un informe JSON con el estado de cada requisito, reduciendo la revision manual.
- Deteccion de omisiones silenciosas en diseno residencial o comercial: cuando una habitacion, dimension o caracteristica desaparece del plano sin nota de aprobacion, el modelo lo marca como QUIETLY_DELETED con la cita literal del requisito original.
- Gestion de reclamaciones y peritajes: la salida JSON con citas textuales verificables sirve como base documental para peritos o abogados, ya que cada clasificacion va acompanada de evidencia literal extraida de los documentos.
- Automatizacion de informes de cumplimiento para estudios de arquitectura: el modelo puede generar informes estructurados por requisito que se almacenan en bases de datos o se integran en herramientas de gestion de proyectos.
- Filtrado previo en revisiones de anteproyectos: al detectar NOT_ENOUGH_INFO cuando faltan especificaciones criticas, el modelo evita que un revisor humano asuma cumplimiento donde no hay datos suficientes.

## Benchmarks y rendimiento

Evaluacion sobre un conjunto de test de 50 hilos de proyecto arquitectonico multi-revision, con enable_thinking=False y decodificacion greedy:

| Metrica | Qwen/Qwen3.5-4B base | BRIEFLOCK-4B (LoRA) | Mejora |
|---|---|---|---|
| JSON valido estricto (%) | 0,0 | 82,0 | +82,0 |
| Precision del estado del requisito (%) | 0,0 | 46,5 | +46,5 |
| Grounding de cita literal (%) | 0,0 | 99,8 | +99,8 |
| Abstencion por especificacion ausente (%) | 0,0 | 38,5 | +38,5 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye ademas un ejemplo cualitativo antes/despues en el que el modelo base falla el contrato JSON y el adaptador lo cumple.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El adaptador ocupa 0,4 GB; el modelo base Qwen3.5-4B en precision completa requiere aproximadamente 8 GB en FP16/BF16, y entre 2 y 3 GB en cuantizacion de 4 bits.
- GPU recomendadas: no especificadas en la informacion disponible. Por el tamano del modelo base, cabe en GPU consumer de gama media-alta (RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPU de datacenter (A100, H100) sin problemas.
- Cabe en GPU consumer: si, siempre que se disponga de al menos 8 GB de VRAM en FP16 o 4 GB en cuantizacion de 4 bits.
- Opciones de despliegue: el adaptador es PEFT/LoRA, por lo que se carga sobre el modelo base mediante la libreria peft de Hugging Face. No se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI, aunque el modelo base Qwen3.5-4B puede servirse con esas herramientas y el adaptador fusionarse o cargarse en tiempo de inferencia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BRIEFLOCK-4B (LoRA sobre Qwen3.5-4B) | ~4B (base) + adaptador | No disponible | Auditoria de requisitos con JSON estricto | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4B | No disponible | Modelo generico | Apache 2.0 | Hugging Face |
| Alternativas especializadas en auditoria contractual | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria (auditoria de requisitos arquitectonicos con salida JSON estricta). La unica comparativa documentada es frente al modelo base Qwen/Qwen3.5-4B, con las mejoras recogidas en la seccion de benchmarks.

## Limitaciones y advertencias

- Precision del estado del requisito del 46,5 %: aunque la salida JSON es valida en el 82,0 % de los casos, la clasificacion correcta del estado del requisito solo se alcanza en menos de la mitad de los ejemplos del test, lo que limita su uso sin supervision humana.
- Abstencion por especificacion ausente del 38,5 %: el modelo no siempre detecta cuando faltan datos criticos, por lo que puede emitir una clasificacion erronea en lugar de NOT_ENOUGH_INFO.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: la model card senala que los modelos pequenos sin ajuste tienden a inventar especificaciones ausentes; el adaptador reduce este riesgo con grounding literal del 99,8 %, pero la precision global del 46,5 % indica que persisten errores de clasificacion.
- Limitacion de idioma: solo ingles segun la model card, lo que restringe su uso en proyectos en castellano u otros idiomas.
- Limitacion de contexto: no disponible.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion y sin garantia; el modelo base Qwen3.5-4B tambien es Apache 2.0.
- Caveat para produccion: el modelo esta entrenado para un dominio muy especifico (auditoria de requisitos arquitectonicos) y un formato de entrada concreto (tres documentos: wishlist, notas de reunion y cronograma de planos). Su uso fuera de ese dominio no esta validado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (2026-12-16), lo que indica que es un artefacto reciente sin validacion comunitaria.
- La salida depende de enable_thinking=False y decodificacion greedy; no se documenta el comportamiento en modo thinking.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridcyber/brieflock-qwen3.5-4b-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/ridcyber/brieflock-arch-audit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
