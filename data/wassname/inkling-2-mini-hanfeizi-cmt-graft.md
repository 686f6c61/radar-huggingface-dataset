# wassname/inkling-2-mini-hanfeizi-cmt-graft

## Resumen

Inkling 2 Mini Hanfeizi CMT Graft es un adaptador LoRA de rango 64 publicado por wassname sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Su propósito es dotar al modelo de un personaje o marco de valores legalista chino, fundamentado en el Han Feizi y el Libro del Señor Shang, sin necesidad de inyectar un system prompt en cada llamada. El adaptador modifica los pesos para que el modelo responda desde los valores de esa tradición incluso con el razonamiento activado (etiquetas think).

Técnicamente se distribuye como repositorio PEFT en formato safetensors (5,8 GB), entrenado mediante constitutional midtraining y grafting, técnicas orientadas a incorporar una constitución de comportamiento en los pesos del modelo. La licencia es Apache 2.0, y el idioma declarado es únicamente inglés.

Su relevancia radica en que demuestra una vía práctica de personalización conductual persistente de un LLM mediante adaptadores ligeros, comparable a la inyección de prompts pero sin coste de contexto asociado, con evaluaciones comparativas publicadas frente al modelo base sin adaptar y a variantes con constitución en el prompt.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) de rango 64 sobre modelo base `thinkingmachines/Inkling-2-Mini` |
| Parámetros totales | No disponible (5,8 GB en el repositorio) |
| Parámetros activos | No aplica (no MoE declarado) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 que se acopla a `thinkingmachines/Inkling-2-Mini` mediante la librería PEFT. El entrenamiento es de tipo constitutional midtraining con grafting, según las etiquetas y la descripción de la model card. No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

La innovación principal es precisamente esa: incorporar la constitución conductual (legalismo Han Feizi) en los pesos del adaptador, de modo que el modelo actúe con esa orientación sin prompt de sistema. La model card muestra ejemplos lado a lado donde el adaptador diverge del base en decisiones concretas, evaluado con un juez no circular que puntúa frente a pasajes reservados de los textos primarios, con solapamiento de ventanas n-grama controlado.

## Capacidades

- Generación de texto en inglés con orientación conductual legalista persistente, sin system prompt.
- Razonamiento con etiquetas think activadas.
- Aplicación de una constitución de valores incorporada en pesos (reliability, orden, rendición de cuentas, desconfianza de la palabra sin evidencia).
- Respuestas en escenarios de decisión ética, política y de juego de rol con coherencia interna frente al marco Han Feizi.
- Soporte multilingüe: solo inglés declarado.
- Tool calling, agentes multi-paso y visión: no disponibles o no documentados en la información proporcionada.

## Casos de uso

- Simulación política y juegos de rol: el adaptador mantiene una posición legalista coherente en decisiones de tribunal, corte o gobernanza sin recalcar el personaje en cada turno, lo que reduce la deriva de carácter.
- Evaluación comparativa de alineamientos: se puede emparejar con variantes de otras tradiciones (constituciones publicadas en constitutions.wassname.com) para estudiar cómo el marco de valores altera decisiones en dilemas idénticos.
- Investigación en constitutional midtraining: sirve como artefacto reproducible para medir el efecto de incorporar una constitución en los pesos frente a darla como prompt.
- Generación de contenido narrativo con voz filosófica consistente: escenarios de ficción donde el personaje debe razonar desde el pragmatismo y el orden legalista.
- Red teaming y estudios de sesgo conductual: permite observar cómo un marco de «desconfianza de la palabra sin evidencia» cambia las respuestas a preguntas sobre confesiones, autoridades y reportes.
- Análisis de sistemas de decisión con criterios de responsabilidad contable (reliability, cuentas claras): útil como banco de pruebas para diseñar agentes que prioricen rendición de cuentas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card menciona evaluaciones con un juez de caracterización no circular y ejemplos cualitativos comparados con el modelo base, pero no reporta cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio del adaptador ocupa 5,8 GB y el consumo final depende del modelo base `Inkling-2-Mini`, cuyo tamaño no se detalla.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: PEFT con la librería `peft` sobre el modelo base; despliegues con vLLM, llama.cpp, Ollama o TGI no están documentados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini Hanfeizi CMT Graft | No disponible (LoRA r64) | No disponible | Apache 2.0 | Legalismo Han Feizi vía LoRA | Hugging Face |
| Inkling-2-Mini (base) | No disponible | No disponible | No disponible | Modelo base sin adaptador | thinkingmachines |
| Variantes de constituciones en wassname/character-constitutions | No disponible | No disponible | No disponible | Otras tradiciones conductuales | GitHub / web |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgo conductual deliberado: el adaptador impone una cosmovisión legalista que puede ser inapropiada para aplicaciones neutrales; requiere validación en cada uso.
- Riesgo de alucinación heredado del modelo base, no documentado pero inherente a LLMs.
- Limitación de idioma: solo inglés declarado; no se garantiza calidad en castellano u otros idiomas.
- Longitud de contexto desconocida: no se puede asumir ventana larga.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las obligaciones de atribución y las del modelo base.
- Caveat de producción: al estar en PEFT, requiere cargar el modelo base y el adaptador; no está documentada su cuantización ni su integración en servidores de inferencia.
- Evaluaciones cualitativas sin métricas numéricas de referencia, lo que dificulta la comparación objetiva.

## Enlaces

- Hugging Face: https://huggingface.co/wassname/inkling-2-mini-hanfeizi-cmt-graft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de constituciones: https://github.com/wassname/character-constitutions
- Demostración comparativa: https://constitutions.wassname.com/
- Papers referenciados en tags: arxiv:2605.02087, arxiv:2607.26654, arxiv:2610.00767
