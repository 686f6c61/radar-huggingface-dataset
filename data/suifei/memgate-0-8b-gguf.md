# suifei/MemGate-0.8B-GGUF

## Resumen

MemGate-0.8B es un modelo de lenguaje especializado en la gestión de memoria a largo plazo para agentes conversacionales, desarrollado por el usuario suifei. Se trata de un ajuste fino (fine-tuning) del modelo base Qwen3.5-0.8B, orientado a una tarea muy concreta: recibir un conjunto de memorias existentes (identificadas como m_01 hasta m_10) junto con el último turno de diálogo y devolver un objeto JSON estricto con operaciones ADD, UPDATE o DELETE sobre esa memoria, o bien un objeto vacío para indicar que no procede ninguna acción (NOOP).

La relevancia del modelo reside en su enfoque de "puerta de memoria" (memory gate): en lugar de generar texto libre, el modelo actúa como un componente determinista dentro de un pipeline de agentes, decidiendo qué información merece persistir, actualizarse o eliminarse. El autor reporta sobre 200 muestras de validación un 100% de JSON válido, un 100% de intercepción de NOOP (anti-contaminación de la memoria) y un 0% de target_id alucinados, métricas que apuntan a un uso en producción como filtro de memoria.

Esta ficha cubre la versión cuantizada en formato GGUF del modelo, publicada con dos variantes (Q8_0 y Q4_K_M) para su ejecución con llama.cpp. El modelo cuenta con 752.393.024 parámetros reales (según safetensors) y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning de Qwen3.5-0.8B); detalles no disponibles |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configurado en el ejemplo de llama-server con `-c 8192`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q8_0 (774 MiB) y Q4_K_M (510 MiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3.5-0.8B, por lo que hereda la arquitectura transformer de dicho modelo base, si bien la model card no detalla la configuración interna (número de capas, dimensiones, atención, etc.). El entrenamiento se orienta a una tarea de transformación estructurada: dado un contexto compuesto por memorias existentes y el último diálogo, producir un JSON con operaciones de memoria. No se especifica en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación principal no es arquitectónica sino de diseño de tarea: el modelo se comporta como un "gate" determinista con decodificación a temperatura 0 y un límite de 384 tokens de salida, desactivando el modo de razonamiento mediante `enable_thinking=false` en `chat_template_kwargs`. El autor reporta métricas de robustez sobre 200 muestras reservadas (100% JSON válido, 100% NOOP, 0% target_id alucinado), lo que sugiere un entrenamiento orientado a la precisión estructural más que a la generación abierta.

## Capacidades

- Generación de JSON estricto con operaciones ADD, UPDATE y DELETE sobre memorias identificadas (m_01 a m_10).
- Detección de NOOP: devuelve `{"ops":[]}` cuando no procede modificar la memoria (intercepción anti-contaminación).
- Selección correcta de `target_id` sin alucinación reportada en la validación del autor.
- Modo conversacional (tag `conversational`) con plantilla de chat compatible con llama.cpp.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Desactivación del modo de razonamiento (thinking) para respuestas deterministas.
- No se documentan capacidades de visión, audio, tool calling general ni matemáticas avanzadas; el modelo está especializado en la tarea de memoria.

## Casos de uso

- Gestión de memoria en agentes conversacionales: el modelo recibe las memorias actuales y el último turno del usuario y decide si añadir, actualizar o borrar entradas, actuando como componente intermedio en un pipeline de agente con estado persistente.
- Filtro anti-contaminación de memoria: gracias a su 100% de intercepción de NOOP reportado, evita que información trivial o redundante se escriba en el almacén de memoria a largo plazo.
- Actualización de perfiles de usuario: cuando el usuario corrige un dato previo (por ejemplo, un cambio de ciudad), el modelo emite una operación UPDATE sobre el `target_id` correcto en lugar de duplicar la información.
- Eliminación de memorias obsoletas: el modelo puede emitir operaciones DELETE cuando detecta que una memoria existente ha quedado invalidada por el diálogo reciente.
- Integración en asistentes con contexto limitado: al mantener una memoria compacta y curada, reduce el número de tokens necesarios en la ventana de contexto del modelo principal.
- Despliegue en entornos con recursos limitados: con 510 MiB en Q4_K_M y 774 MiB en Q8_0, puede ejecutarse en CPU o GPU de gama baja mediante llama.cpp, sirviendo como microservicio de memoria junto a un LLM mayor.
- Pruebas y validación de pipelines de agentes: su salida JSON determinista facilita la escritura de tests automáticos sobre la lógica de memoria.

## Benchmarks y rendimiento

El autor reporta las siguientes métricas sobre 200 muestras reservadas (held-out):

| Metrica | Resultado |
|---|---|
| JSON valido | 100% |
| Intercepcion de NOOP (anti-contaminacion) | 100% |
| target_id alucinado | 0% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,8 GB para Q8_0 y 0,5 GB para Q4_K_M, más overhead de contexto (8k tokens) y del runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; también funciona en CPU. El ejemplo del autor usa `-ngl 0`, es decir, inferencia íntegra en CPU.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3050, RTX 4090, etc.) e incluso en sistemas sin GPU dedicada.
- Opciones de despliegue: llama.cpp (`llama-server`), y por extensión entornos compatibles con GGUF como Ollama o LM Studio; no se documenta soporte para vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles; el autor configura `-t 4` hilos y `-c 8192` de contexto en el ejemplo de servidor.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables especializados en gestión de memoria de agentes en la documentación proporcionada. Como referencia del modelo base:

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| MemGate-0.8B (este) | 752 M | 8192 (configurado) | Gate de memoria JSON | Apache 2.0 |
| Qwen3.5-0.8B (base) | ~0,8 B | no disponible | Generación general | no disponible |

No disponible para el resto de alternativas.

## Limitaciones y advertencias

- Modelo altamente especializado: no está pensado para generación de texto abierta, código, matemáticas ni conversación general; su uso fuera de la tarea de memoria probablemente produzca resultados pobres.
- El límite de 10 memorias (m_01 a m_10) restringe el tamaño del almacén gestionable por llamada.
- Las métricas reportadas (100% JSON válido, 100% NOOP, 0% target_id alucinado) provienen del propio autor sobre 200 muestras; no han sido verificadas de forma independiente.
- No se documentan sesgos conocidos, pero al derivar de Qwen3.5-0.8B puede heredar los sesgos del modelo base y de sus datos de entrenamiento.
- Idiomas soportados no disponibles; conviene validar el comportamiento en castellano antes de usarlo en producción.
- Riesgo de alucinación en la selección de `target_id` fuera de la distribución de validación; se recomienda validar el JSON de salida con un esquema y comprobar que los identificadores existen en el almacén antes de aplicar las operaciones.
- Requiere configuración determinista (temperatura 0, thinking desactivado) para reproducir el comportamiento reportado.
- Licencia Apache 2.0 permite uso comercial, pero al ser un fine-tuning de Qwen3.5-0.8B conviene revisar la licencia del modelo base.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/suifei/MemGate-0.8B-GGUF
- Modelo base: https://huggingface.co/suifei/MemGate-0.8B
- Modelo original de referencia (Qwen3.5-0.8B): no disponible en la información proporcionada
