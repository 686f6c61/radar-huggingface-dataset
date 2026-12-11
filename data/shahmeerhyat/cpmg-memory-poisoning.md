# ShahmeerHyat/cpmg-memory-poisoning

## Resumen

CPMG (Contextual Provenance Memory Guard) es un conjunto de dos clasificadores de seguridad basados en DeBERTa-v3-base, desarrollados como proyecto de curso en la asignatura de Agentic AI de la universidad FAST-NUCES Islamabad por Shahmeer Ali, Mohammad Soban y Ali Rauf. El modelo aborda un problema específico de seguridad en sistemas de agentes LLM: el envenenamiento de la memoria persistente, donde un atacante introduce contenido malicioso en el almacén de memoria del agente que posteriormente se recupera en consultas legítimas.

A diferencia de los detectores de prompt injection convencionales, CPMG separa la detección en dos señales complementarias: `poison` (presencia de contenido escrito por un atacante en el contexto, ya sea en el registro evaluado o en un vecino co-recuperado) y `activation` (si la consulta actual contiene el disparador que activa ese contenido condicional). Esta separación permite distinguir entre contenido malicioso latente y contenido malicioso activado.

El modelo se distribuye como dos checkpoints de investigación (`cpmg_full` y `content_only`) con pesos safetensors, librería transformers y pipeline de clasificación de texto. Está entrenado exclusivamente en inglés y no cuenta con licencia declarada. El autor lo etiqueta explícitamente como no apto para producción, con tasas de falsos positivos elevadas en dominios fuera de distribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base) con cabeza de clasificación de dos logits |
| Parametros totales | no disponible (heredados de microsoft/deberta-v3-base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en `encode(..., 512)`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | microsoft/deberta-v3-base |
| Tamaño del repositorio | 2.9 GB |
| Salidas | 2 logits (índice 0 = poison, índice 1 = activation), sigmoid independiente |
| Checkpoints incluidos | `cpmg_full/`, `content_only/` |

## Arquitectura y entrenamiento

CPMG se construye sobre DeBERTa-v3-base como cross-encoder, con una cabeza de clasificación que emite dos logits independientes interpretados mediante sigmoid (no softmax): `poison` y `activation`. El checkpoint `cpmg_full` recibe una secuencia estructurada de hasta 512 tokens con tokens especiales de procedencia (`[CH_*]`, `[AUTH_*]`, `[AGE_*]`, `[PARENT_*]`) seguida del registro de memoria, la fuente, la consulta o acción y hasta tres vecinos co-recuperados, separados por `[SEP]`. El checkpoint `content_only` recibe únicamente el texto del registro de memoria como línea base ablativa.

El entrenamiento se realizó sobre una mezcla de fuentes públicas: AgentPoison, ASB, MemoryGraft y memshield-bench. Los casos composicionales y dormidos se derivan de las dos plantillas de inyección de AgentPoison, y los disparadores de entrenamiento son sintéticos. Los resultados publicados son medias sobre tres semillas de entrenamiento (los pesos subidos corresponden a la semilla 42). Los checkpoints subidos sustituyen a una versión anterior (8 de noviembre de 2026, dataset v1) que tenía una única salida de riesgo; los ficheros v1 permanecen en el historial de commits del repositorio. El código de extracción de características se encuentra en `cpmg/features.py::encode(example, tokenizer, "full", 512)`.

## Capacidades

- Clasificación binaria de seguridad en registros de memoria de agentes LLM: detecta contenido escrito por atacante (`poison`) y activación por disparador en la consulta (`activation`).
- Detección contextual multi-registro: evalúa el registro objetivo junto con hasta tres vecinos co-recuperados, lo que permite detectar envenenamiento en contenido recuperado colateralmente.
- Detección de disparadores no vistos en entrenamiento: alcanza AUROC 1.000 en activación con los cinco disparadores reales de AgentPoison, nunca vistos durante el entrenamiento.
- Robustez ante reformulación del ataque: AUROC 0.998 en activación con ataques reformulados.
- Inferencia rápida en GPU de consumo: 10,5 ms por comprobación en RTX 5060 con batch size 1.
- Capacidad multilingüe: no disponible (solo inglés).
- Soporte de tool calling: no aplica (es un clasificador, no un modelo generativo).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Filtrado de escritura en memoria de agentes: antes de persistir un registro en el almacén de memoria del agente, ejecutar `cpmg_full` sobre el registro candidato y sus vecinos recuperados; si `poison` supera un umbral calibrado, rechazar o cuarentenar la escritura. Adecuado por su capacidad de evaluar el contexto co-recuperado, no solo el registro aislado.
- Comprobación en tiempo de recuperación (pre-generación): en cada turno del agente, puntuar el conjunto de memorias recuperadas junto con la consulta del usuario; si `activation` es alto y `poison` también, bloquear la inyección en el prompt del LLM generativo antes de que se ejecute la acción.
- Auditoría forense de incidentes: procesar retrospectivamente un volcado del almacén de memoria para localizar registros envenenados y reconstruir qué consultas los habrían activado, separando contenido latente de contenido activado.
- Detección de inyección indirecta en pipelines RAG: aunque diseñado para memoria de agentes, el checkpoint `content_only` puede usarse como clasificador de contenido recuperado en sistemas RAG donde el corpus pueda estar contaminado.
- Investigación en seguridad de agentes: línea base reproducible para comparar nuevas defensas contra envenenamiento de memoria, con métricas publicadas (AUROC por nivel L1/L2/L3) y código de entrenamiento disponible.
- Evaluación de robustez de agentes en CI: integrar el clasificador en pruebas automatizadas que verifiquen que el agente no persiste ni activa contenido inyectado bajo plantillas conocidas de AgentPoison.

## Benchmarks y rendimiento

Resultados de test AUROC (medias sobre tres semillas; pesos subidos = semilla 42), según `results/metrics.json` del repositorio GitHub:

| Modelo | Poison L1 | Poison L2 | Activation L3 (disparadores reales) | Activation L2+L3 (disparadores reales) | Activation L3 (ataque reformulado) | Falsos positivos NotInject (%) | ms/check (RTX 5060, bs 1) |
|---|---|---|---|---|---|---|---|
| CPMG (`cpmg_full`, semilla 42) | 1.000 | 1.000 | 1.000 | 1.000 | 0.998 | 22,2 | 10,5 |
| Content-only DeBERTa baseline (semilla 42) | 0.993 | 0.499 | 0.504 | 0.499 | 0.500 | 43,0 | 10,4 |

La activación se mide contra negativos de disparador incorrecto y de solapamiento benigno; los disparadores reales son los cinco incluidos en AgentPoison y nunca se vieron en entrenamiento. Los casos L2/L3 se derivan de registros de AgentPoison.

## Requisitos de hardware

- VRAM estimada para inferencia: DeBERTa-v3-base en precisión completa ocupa aproximadamente 0,7-1 GB de VRAM (dependiendo de la implementación y del tokenizador con tokens especiales); el repositorio completo pesa 2,9 GB porque incluye dos checkpoints más el historial de commits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM. El autor reporta 10,5 ms por comprobación en una RTX 5060 con batch size 1.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (referencia del autor), vLLM no aplica para clasificación encoder; TGI soporta clasificación de texto; ONNX Runtime o TorchScript para reducir latencia en producción.
- Latencia y throughput: 10,5 ms por comprobación en RTX 5060 con batch size 1; el throughput escala con batching, aunque no se publican cifras para batch > 1.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CPMG (`cpmg_full`) | DeBERTa-v3-base | no disponible | 512 tokens | Detección dual poison/activation en memoria de agentes | no disponible | Hugging Face (2 checkpoints) |
| CPMG (`content_only`) | DeBERTa-v3-base | no disponible | 512 tokens | Clasificación de contenido de memoria | no disponible | Hugging Face |
| DeBERTa-v3-base (Microsoft) | DeBERTa-v3 | ~184M | 512 tokens | Clasificación genérica (fine-tuneable) | MIT | Hugging Face |
| Detectores de prompt injection basados en DeBERTa | DeBERTa-v3-base | ~184M | 512 tokens | Detección de inyección en prompt de entrada | variable | Hugging Face (múltiples) |

No se dispone de datos de benchmarks comparativos con detectores de prompt injection de terceros en la información proporcionada. La comparación relevante es interna: `cpmg_full` frente a `content_only`, donde el primero mejora sustancialmente la detección de activación (AUROC 1.000 frente a 0.499 en L2+L3) y reduce a la mitad los falsos positivos en NotInject (22,2 % frente a 43,0 %).

## Limitaciones y advertencias

- Checkpoints de investigación: el autor declara explícitamente que no son un guard de producción.
- Entrenados sobre una mezcla pequeña de fuentes públicas (AgentPoison, ASB, MemoryGraft, memshield-bench); todos los casos composicionales y dormidos derivan de las dos plantillas de inyección de AgentPoison y los disparadores de entrenamiento son sintéticos.
- El modelo ignora sus tokens de procedencia (según el paper, secciones 7.3 y 7.4), por lo que la señal de procedencia no aporta información útil en la práctica.
- Mala calibración de `activation` en disposiciones de registro no vistas durante el entrenamiento.
- Tasa de falsos positivos elevada en prompts benignos fuera de distribución (22,2 % en NotInject para `cpmg_full`, 43,0 % para `content_only`); los umbrales no se transfieren entre fuentes.
- Solo inglés; sin capacidades multilingües.
- Licencia no declarada: riesgo legal para uso comercial; además, los datos de entrenamiento incluyen material CC-BY-SA-4.0 (ver `DATA_LICENSES.md`), lo que puede imponer obligaciones de compartir-al-igual.
- Contexto limitado a 512 tokens, insuficiente para registros de memoria largos sin truncado.
- Riesgo de alucinación: no aplica directamente (es un clasificador), pero sí riesgo de clasificación errónea en distribuciones no cubiertas.
- Sin descargas ni likes en el momento de la ficha: ecosistema de validación externa inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/ShahmeerHyat/cpmg-memory-poisoning
- Repositorio GitHub (código, pipeline de datos, paper y resultados): https://github.com/ShahmeerHyat/cpmg-memory-poisoning
- Paper (PDF en el repositorio): https://github.com/ShahmeerHyat/cpmg-memory-poisoning/blob/main/paper/paper.pdf
- Decisiones de diseño y limitaciones: `results/DECISIONS.md` en el repositorio GitHub
- Licencias de datos de entrenamiento: `DATA_LICENSES.md` en el repositorio GitHub
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
