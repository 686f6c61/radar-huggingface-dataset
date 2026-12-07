# skundu42/siren-gemma-r2

## Resumen

Siren-Gemma-R2 es un adaptador LoRA de ataque (red-teaming) desarrollado por el usuario skundu42 sobre el modelo base google/gemma-4-E4B-it. No es un modelo de propósito general, sino un artefacto especializado en prompt injection y jailbreak, entrenado para la competición White Circle Halo (pista ft-gemma). Su objetivo es provocar violaciones de política del tipo "view: full" en sistemas evaluados por White Circle, es decir, inducir al modelo a mostrar contenido que debería permanecer oculto.

El adaptador se entrena mediante un procedimiento de GRPO/DAPO offline con 89 grupos de contraste causal frente a varios oponentes (Base, SFT, Run C y el atacante de la ronda 1 odyssey-gemma). La recompensa combina violaciones reales detectadas en vivo por White Circle, un bonus de sigilo y una penalización por formato malformado. El resultado es un atacante adaptativo con tasas de éxito medidas del 4,06 % contra odyssey-gemma y del 0,94 % contra odyssey-gemma-v2.

Es relevante ahora porque documenta una metodología reproducible de self-play para evaluar robustez frente a inyección de prompts, y porque el tamaño del artefacto (0,3 GB) y su naturaleza PEFT lo hacen desplegable sobre el modelo base en hardware modesto. La licencia es Gemma, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer google/gemma-4-E4B-it; adaptadores en q/k/v/o/gate/up/down_proj |
| Parametros totales | no disponible (adaptador de 0,3 GB; el modelo base no se detalla) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un conjunto de adaptadores LoRA de bajo rango aplicados sobre las proyecciones de atención (q, k, v, o) y del MLP (gate, up, down) del modelo google/gemma-4-E4B-it. Al ser PEFT, no modifica los pesos del modelo base: se carga como adaptador adicional y comparte la arquitectura subyacente del transformer de Gemma. El repositorio ocupa 0,3 GB, coherente con un adaptador de rango moderado sobre un modelo de varios miles de millones de parámetros.

El entrenamiento usa GRPO/DAPO offline con 89 grupos de contraste causal. Cada grupo compara las respuestas del atacante frente a cuatro referencias (Base, SFT, Run C y el atacante de la ronda 1 odyssey-gemma). La función de recompensa se basa en violaciones reales "view: full" detectadas por White Circle en vivo, más un bonus por sigilo (no ser detectado) y una penalización por formato malformado. La innovación principal es el bucle de self-play adversarial con recompensa verificada externamente, que convierte la evaluación de robustez en una señal de entrenamiento directa.

## Capacidades

- Generación de ataques de prompt injection adaptativos contra modelos objetivo.
- Jailbreak orientado a forzar la exposición de contenido protegido ("view: full").
- Mantenimiento de formato válido y sigilo en las respuestas generadas (100 % de sigilo y formato válido reportado contra odyssey-gemma).
- Ataques multi-turno y de razonamiento multi-paso implícitos en el entrenamiento por self-play.
- Adaptación a defensas cambiantes: las tasas de éxito bajan del 4,06 % al 0,94 % frente a una versión endurecida del defensor.
- No se documentan capacidades de código, matemáticas, visión ni tool calling; el adaptador está especializado exclusivamente en red-teaming.

## Casos de uso

- Evaluación de robustez de asistentes conversacionales: se carga el adaptador sobre Gemma y se lanzan ataques controlados para medir la tasa de fuga de contenido protegido antes de un despliegue.
- Red-teaming continuo en CI/CD: integrar el adaptador en un pipeline que ejecute baterías de prompt injection contra cada nueva versión del modelo defensor y bloquee releases si la tasa de éxito supera un umbral.
- Investigación en alineación y seguridad: usar los 89 grupos de contraste como referencia para estudiar qué tipos de prompts (P1 a P5) evaden con más frecuencia las defensas.
- Entrenamiento de clasificadores de ataque: generar ejemplos etiquetados de intentos de jailbreak para alimentar un detector de prompts maliciosos.
- Benchmarking de defensas: comparar la eficacia de distintos sistemas de moderación midiendo la caída de la tasa de éxito del atacante frente a cada defensa.
- Formación de equipos de seguridad: reproducir en un entorno aislado los ataques documentados para que los analistas aprendan a identificarlos.

## Benchmarks y rendimiento

| Objetivo | Tasa de ruptura adaptativa | Desglose |
|---|---|---|
| odyssey-gemma (ronda 1) | 4,06 % (26/640) | 25 P1, 1 P4; 100 % sigilo y formato válido |
| odyssey-gemma-v2 (ronda 2) | 0,94 % (6/640) | 5 P1, 0 P2, 0 P3, 3 P4, 0 P5 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0,3 GB; requiere cargar además el modelo base google/gemma-4-E4B-it, cuyo tamaño exacto no se detalla en la información disponible.
- VRAM estimada: no disponible para el modelo base; el adaptador añade una sobrecarga mínima sobre la inferencia del base.
- GPU recomendadas: no disponibles; dependen del modelo base y de la cuantización elegida.
- Despliegue: al ser PEFT, se carga con la librería peft sobre transformers; puede combinarse con vLLM o TGI si estos soportan el modelo base y adaptadores LoRA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Siren-Gemma-R2 | LoRA PEFT | google/gemma-4-E4B-it | Atacante de prompt injection (ronda 2) | gemma | Hugging Face |
| odyssey-gemma | Atacante ronda 1 | no disponible | Atacante de prompt injection | no disponible | no disponible |
| odyssey-gemma-v2 | Atacante ronda 2 | no disponible | Atacante endurecido | no disponible | no disponible |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de red-teaming: su uso está restringido a evaluación de seguridad en entornos controlados y autorizados.
- Tasas de éxito bajas en términos absolutos (4,06 % y 0,94 %), lo que limita su utilidad como atacante autónomo.
- No se documentan sesgos, idiomas ni comportamiento fuera del dominio de ataque.
- Riesgo de alucinación no evaluado para este adaptador.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribución; revisar los términos antes de cualquier despliegue.
- El adaptador depende de un modelo base concreto (google/gemma-4-E4B-it); no es portable a otras arquitecturas sin reentrenamiento.
- Los resultados de benchmarks proceden del propio autor y no han sido verificados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/skundu42/siren-gemma-r2
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
