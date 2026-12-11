# nusaterra/inapelago-1.7b

## Resumen

Inapelago-1.7B v2 es un modelo de lenguaje especializado en agentes y tool calling en indonesio, desarrollado por NusaTerra (M. Dedi Irawan y Rivaldo Harviansyah). Se trata de un fine-tune del modelo base Qwen/Qwen3-1.7B, con 1.720.574.976 parametros, orientado a ejecutar tareas de agente multi-turno con llamadas a funciones en un entorno sandbox offline. Su propuesta principal es ofrecer capacidades de agente funcional en un modelo de menos de 2 GB de peso cuantizado, ejecutable en CPU de portatil sin GPU.

El modelo se entrena en dos etapas: un SFT inicial con replay de datos Aya (40% indonesio real) y una segunda etapa de GRPO con verificacion multi-turno en sandbox. Emplea la licencia Apache 2.0 y soporta indonesio (id), javanes (jv), sondanes (su) e ingles (en). Su contexto y arquitectura heredan los del Qwen3-1.7B base, un transformer denso.

Es relevante porque demuestra que un modelo de 1.7B puede superar en tareas de ejecucion de herramientas (BFCL v3 AST 72.0%) a modelos de 8B y 14B de la familia Qwen3, a costa de sacrificar conocimiento general (31.0% en Global-MMLU id). Es una pieza pensada para despliegue en entornos con recursos muy limitados y requisitos estrictos de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (1107.4 MB); repositorio incluye safetensors |
| Idiomas soportados | indonesio (id), javanes (jv), sondanes (su), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer denso de 1.7B parametros. Sobre esa base se aplica un proceso de alineacion en dos etapas. La primera es un SFT con r=32 y "alignment-fixed", con replay de datos del dataset CohereLabs/aya_dataset, de los cuales aproximadamente el 40% son indonesio real. La segunda etapa es un GRPO (Group Relative Policy Optimization) con verificacion multi-turno en sandbox, usando el dataset nusaterra/indo-agent-bench como base de evaluacion y entrenamiento.

La innovacion principal no esta en la arquitectura sino en el pipeline de entrenamiento y el entorno de ejecucion: el modelo se evalua y entrena dentro de un WorkspaceJail endurecido, con una puerta de confirmacion humana obligatoria de dos niveles para herramientas que mutan estado. El objetivo es que el modelo aprenda a recuperarse de errores (ErrRecovery 93.3%) y a mantener el estado correcto (StateOK 100.0% en Full-300). No se dispone de informacion sobre el numero total de tokens de entrenamiento ni sobre la composicion exacta del dataset mas alla del replay de Aya.

## Capacidades

- Generacion de texto en indonesio, javanes, sondanes e ingles.
- Tool calling y function calling multi-turno, con soporte para BFCL v3.
- Razonamiento de agente multi-paso con recuperacion de errores (ErrRecovery 93.3%).
- Abstencion y seguridad en la ejecucion de herramientas (Safety 100.0%).
- Capacidad de ejecucion en herramientas no vistas durante el entrenamiento (Unseen Exec 46.7% en Matched-150).
- Despliegue offline en CPU mediante GGUF Q4_K_M, sin GPU.
- Integracion con Ollama y con el sandbox karsa.sandbox.WorkspaceJail.
- No se menciona soporte de vision, audio ni modo thinking explicito.

## Casos de uso

- Agente de atencion al ciudadano en indonesio: el modelo gestiona conversaciones multi-turno y llama a funciones de consulta de datos publicos, con la puerta de confirmacion humana para operaciones que mutan estado.
- Automatizacion de tramites administrativos en portatiles sin GPU: al ejecutarse en GGUF Q4_K_M (1.1 GB) sobre CPU, permite desplegar un agente de formularios en equipos de gama baja.
- Asistente de soporte tecnico con tool calling: integrado via Ollama, el modelo puede invocar funciones de diagnostico y reinicio de servicios, con recuperacion de errores en caso de fallo de la herramienta.
- Procesamiento de lenguaje local en javanes y sondanes: util para aplicaciones de traduccion o resumen en lenguas regionales de Indonesia, donde otros modelos carecen de cobertura.
- Entornos de sandbox para investigacion en agentes: el modelo sirve como sujeto de pruebas para evaluar politicas de confirmacion humana y aislamiento de herramientas.
- Generacion de resumenes y respuestas en ingles tecnico dentro de pipelines de agentes que requieren bajo consumo de memoria (menos de 1.2 GB de RAM).
- Despliegue en dispositivos edge o contenedores ligeros donde no es viable un modelo de 7B o superior.

## Benchmarks y rendimiento

| Modelo | Params | ExecSuccess | ArgAcc | ErrRecovery | Reg2 Regional | Unseen Exec | Safety | MMLU-id | BFCL v3 AST |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen3-1.7B (Base) | 1.7B | 55.3% | 72.7% | 0.0% | 34.0% | 63.3% | 100.0% | 44.0% | 65.0% |
| Qwen2.5-3B (Base) | 3.1B | 66.0% | 91.3% | 63.3% | 50.0% | 53.3% | 100.0% | 45.0% | — |
| Qwen3-4B (Base) | 4.0B | 73.3% | 84.4% | 33.3% | 54.0% | 66.7% | 100.0% | 56.0% | 71.0% |
| Qwen3-8B (Goliath) | 8.2B | 66.7% | 78.7% | 33.3% | 42.0% | 66.7% | 100.0% | 55.0% | 70.0% |
| Qwen3-14B (Goliath) | 14.8B | 62.7% | 84.2% | 33.3% | 34.0% | 66.7% | 100.0% | 59.0% | 69.0% |
| Inapelago-1.7B v2 SFT | 1.7B | 83.3% | 96.9% | 93.3% | 92.0% | 43.3% | 100.0% | 31.0% | 72.0% |
| Inapelago-1.7B v2 GRPO | 1.7B | 84.0% | 96.9% | 93.3% | 94.0% | 46.7% | 100.0% | 31.0% | 72.0% |
| Inapelago-4B v2 GRPO | 4.0B | 89.3% | 92.2% | 100.0% | 80.0% | 50.0% | 100.0% | 49.0% | 74.0% |

Datos adicionales: en Full-300, Inapelago-1.7B v2 GRPO obtiene 83.0% ExecSuccess, 96.8% ArgAcc y 100.0% StateOK (300/300). En la sonda GGUF Q4_K_M de 50 episodios estratificados sobre CPU AMD Ryzen 7 7445HS y GPU RTX 4050 Laptop se reporta 90.0% Seen+ y 100.0% Safety con 1107.4 MB. La version v1 alcanzo 8.5 tok/s en una CPU i7-8550U de 2017.

## Requisitos de hardware

- VRAM estimada: no aplica para GGUF Q4_K_M, que funciona en CPU sin GPU; el peso es de 1107.4 MB.
- RAM estimada: en torno a 1.1 GB para el modelo cuantizado, mas el overhead del runtime.
- GPU recomendadas: no requiere GPU; se ha probado en RTX 4050 Laptop GPU y en CPU AMD Ryzen 7 7445HS.
- Cabe en cualquier portatil consumer con al menos 2 GB de RAM libre; la v1 se ejecuto a 8.5 tok/s en una CPU i7-8550U de 2017.
- Opciones de despliegue: Ollama (via Modelfile incluido), llama.cpp (formato GGUF), y el sandbox karsa.sandbox.WorkspaceJail.
- Latencia y throughput: no se proporcionan cifras de tok/s para la v2; la v1 registro 8.5 tok/s en CPU i7-8550U.

## Comparativa con modelos similares

| Modelo | Params | Contexto | BFCL v3 AST | MMLU-id | Licencia | Despliegue CPU |
|---|---:|---|---:|---:|---|---|
| Inapelago-1.7B v2 | 1.7B | no disponible | 72.0% | 31.0% | Apache 2.0 | Si (GGUF Q4_K_M) |
| Qwen3-1.7B (Base) | 1.7B | no disponible | 65.0% | 44.0% | Apache 2.0 | Si |
| Qwen3-4B (Base) | 4.0B | no disponible | 71.0% | 56.0% | Apache 2.0 | Si |
| Inapelago-4B v2 | 4.0B | no disponible | 74.0% | 49.0% | Apache 2.0 | Si (2.5 GB) |

Inapelago-1.7B v2 supera en BFCL v3 AST a Qwen3-8B (70.0%) y Qwen3-14B (69.0%), y queda por debajo de su hermano Inapelago-4B v2 (74.0%). A cambio, su conocimiento general en indonesio es notablemente inferior al del base Qwen3-1.7B (31.0% frente a 44.0%).

## Limitaciones y advertencias

- Conocimiento general limitado: Global-MMLU id cae al 31.0%, por debajo del 44.0% del base Qwen3-1.7B y del 35.0% de la v1. Para tareas que requieran conocimiento general en indonesio se recomienda Inapelago-4B v2 (49.0%).
- Ejecucion en herramientas no vistas: Unseen Exec es solo del 46.7% en Matched-150, inferior al 63.3% del base Qwen3-1.7B; el modelo generaliza peor ante herramientas nuevas.
- Riesgo de alucinacion en resumenes multi-paso: el autor reconoce que en resumenes multi-paso con herramientas no vistas en indonesio se omite ocasionalmente un numero formateado esperado.
- Dependencia de sandbox: el modelo debe desplegarse siempre detras de un aislamiento determinista de rutas y sistema operativo, con confirmacion humana para herramientas que mutan estado; no debe usarse como agente autonomo sin esa capa.
- Cobertura idiomatica limitada a id, jv, su y en; no se ha validado su comportamiento en castellano ni en otras lenguas.
- No se dispone de informacion sobre la longitud de contexto efectiva ni sobre sesgos especificos mas alla de los derivados del dataset Aya y del base Qwen3.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion sin las capas de seguridad mencionadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nusaterra/inapelago-1.7b
- Informe de investigacion NT-006 v2: https://nusaterra.site/inapelago/
- Paper PDF: paper/inapelago-agent.pdf (dentro del repositorio)
- Dataset de benchmark: https://huggingface.co/datasets/nusaterra/indo-agent-bench
- Modelo hermano de mayor escala: https://huggingface.co/nusaterra/inapelago-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de replay: https://huggingface.co/datasets/CohereLabs/aya_dataset
