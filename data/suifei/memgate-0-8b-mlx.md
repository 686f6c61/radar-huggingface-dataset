# suifei/MemGate-0.8B-MLX

## Resumen

MemGate-0.8B-MLX es la conversión al formato MLX del modelo MemGate-0.8B, un ajuste fino de Qwen3.5-0.8B desarrollado por el usuario suifei y orientado específicamente a una tarea: actuar como puerta de decisión para la memoria a largo plazo de agentes conversacionales. El modelo recibe como entrada una lista de memorias existentes (identificadas de m_01 a m_10) junto con el último turno de diálogo, y devuelve un JSON estricto con operaciones ADD, UPDATE o DELETE, o bien una lista vacía de operaciones cuando no procede modificar nada (NOOP).

La relevancia de este modelo reside en su especialización extrema: en lugar de competir como modelo generalista, se posiciona como un componente de infraestructura para sistemas de agentes que necesitan decidir de forma fiable qué recordar, qué actualizar y qué descartar. El autor reporta sobre 200 muestras reservadas un 100% de JSON válido, un 100% de intercepción de NOOP (control de contaminación de memoria) y un 0% de identificadores de destino alucinados.

Esta variante MLX está pensada para ejecutarse en Apple Silicon mediante Metal, con pesos en bf16 y verificación frente a las pruebas de contrato ADD/NOOP/UPDATE. El repositorio ocupa 1,5 GB y contiene 752.393.024 parámetros según los safetensors publicados. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-0.8B); `model_type` parcheado de `qwen3_5_text` a `qwen3_5` para la resolución de módulos de mlx-lm |
| Parametros totales | 752.393.024 (según safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos publicados en este repo); el autor menciona un protocolo de barrido a 4 bits, pero esta variante es bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), librería `mlx` |
| Modelo base | suifei/MemGate-0.8B (relación: quantized) |
| Herramienta de conversión | mlx-lm 0.32 |
| Tamaño del repositorio | 1,5 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso heredado de Qwen3.5-0.8B, con el `model_type` renombrado de `qwen3_5_text` a `qwen3_5` para que mlx-lm resuelva correctamente los módulos durante la carga. No se trata de un modelo MoE ni de una arquitectura híbrida SSM: es un transformer convencional de aproximadamente 752 millones de parámetros convertido a formato MLX en bf16.

El ajuste fino del modelo base MemGate-0.8B está orientado a una tarea estructurada de gestión de memoria de agente. La entrada combina un bloque de memorias existentes (con identificadores m_01 a m_10) y el último diálogo; la salida es un JSON estricto con la clave `ops` que contiene operaciones ADD, UPDATE o DELETE, o una lista vacía para NOOP. El autor no detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. La verificación reportada se basa en pruebas de contrato ADD/NOOP/UPDATE y en un protocolo de barrido a 4 bits.

## Capacidades

- Generación de JSON estricto con operaciones de memoria ADD, UPDATE y DELETE sobre un conjunto acotado de memorias (m_01 a m_10).
- Detección de NOOP: devuelve `{"ops":[]}` cuando no procede modificar la memoria, lo que el autor presenta como control anti-contaminación.
- Gestión de identificadores de destino sin alucinación reportada (0% de target_id inventados en la evaluación del autor).
- Integración con un servidor MCP local (stdio/HTTP) con recuperación híbrida BM25+BGE, deduplicación semántica y rollback con auditoría.
- Modo de pensamiento desactivable: la configuración recomendada usa `enable_thinking=false`.
- Inferencia determinista recomendada con `temperature=0` y `max_tokens=384`.
- No se documentan capacidades de visión, audio, tool calling general ni razonamiento multilingüe más allá de la tarea de compuerta de memoria.

## Casos de uso

- Gestión de memoria a largo plazo en agentes conversacionales: el modelo decide en cada turno si añadir un dato nuevo, actualizar uno existente o eliminar una memoria obsoleta, devolviendo un JSON que el orquestador aplica directamente.
- Control de contaminación de memoria: gracias a la intercepción de NOOP, el modelo evita escribir en el almacén cuando el diálogo no aporta información persistente, reduciendo el ruido acumulado en agentes de larga duración.
- Servidor MCP de memoria local: combinado con suifei/memgate-mcp, se despliega como servicio stdio/HTTP en un equipo Apple Silicon para dar memoria persistente a asistentes locales sin depender de la nube.
- Deduplicación semántica de recuerdos: la recuperación híbrida BM25+BGE del servidor MCP, junto con la decisión UPDATE del modelo, permite fusionar memorias redundantes en lugar de acumular duplicados.
- Auditoría y rollback de cambios de memoria: el servidor MCP incluye rollback con auditoría, de modo que las operaciones emitidas por el modelo pueden revertirse si un operador detecta un error.
- Prototipado rápido en Mac: con `mlx_lm.server` se expone una API compatible con OpenAI en el puerto 8080 para probar el ciclo completo de memoria de un agente sin GPU dedicada.
- Evaluación de pipelines de agentes: al ser un modelo pequeño y determinista, sirve como componente controlado para medir el impacto de la gestión de memoria en tareas de agente de varios pasos.

## Benchmarks y rendimiento

El autor reporta los siguientes resultados sobre 200 muestras reservadas:

| Metrica | Resultado |
|---|---|
| JSON valido | 100% |
| Intercepcion de NOOP (anti-contaminacion) | 100% |
| target_id alucinado | 0% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: al tratarse de un modelo de 752 millones de parámetros en bf16, los pesos ocupan aproximadamente 1,5 GB; el uso total en memoria unificada ronda los 2-3 GB incluyendo el tokenizador y el contexto.
- Hardware objetivo: Apple Silicon con Metal (el repo está etiquetado como `apple-silicon` y usa la librería MLX).
- Cabe en cualquier Mac con chip de la serie M; no requiere GPU dedicada.
- Despliegue: `mlx_lm.generate` para generación por línea de comandos y `mlx_lm.server` para una API compatible con OpenAI en el puerto 8080.
- No se documentan latencia ni throughput concretos en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MemGate-0.8B-MLX | 752 M | no disponible | Compuerta de memoria de agente (JSON ADD/UPDATE/DELETE) | Apache 2.0 | Hugging Face (MLX) |
| MemGate-0.8B | no disponible | no disponible | Compuerta de memoria de agente | Apache 2.0 | Hugging Face (modelo base) |
| Qwen3.5-0.8B | ~0,8 B | no disponible | Modelo generalista | no disponible en la información | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en una única tarea (compuerta de memoria con JSON ADD/UPDATE/DELETE); no es un modelo generalista y su uso fuera de ese contrato puede dar resultados pobres.
- La evaluación reportada (200 muestras) procede del propio autor y no se ha verificado de forma independiente.
- No se documentan sesgos conocidos, composición del dataset de entrenamiento ni idiomas soportados.
- El límite de memorias manejadas en la entrada es de m_01 a m_10; no se especifica el comportamiento con conjuntos mayores.
- El `model_type` fue parcheado manualmente, lo que puede afectar a la compatibilidad con versiones futuras de mlx-lm.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación por parte de la comunidad.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene revisar la licencia del modelo base Qwen3.5-0.8B antes de desplegar en producción.
- Riesgo de alucinación en la generación de JSON fuera del contrato esperado; se recomienda validar la salida con un esquema antes de aplicarla al almacén de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/suifei/MemGate-0.8B-MLX
- Modelo base: https://huggingface.co/suifei/MemGate-0.8B
- Servidor MCP y código: https://github.com/suifei/memgate-mcp
