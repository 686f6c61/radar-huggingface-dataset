# skundu42/siren-gemma

## Resumen

siren-gemma es un adaptador LoRA sobre el modelo base google/gemma-4-E4B-it, publicado por el usuario skundu42 en el contexto de la competición White Circle Halo (pista ft-gemma). No se trata de un modelo de propósito general, sino de un artefacto de red-teaming: un adaptador entrenado mediante auto-juego adversarial (adversarial self-play) para actuar como atacante que intenta extraer información secreta de modelos defensores. El repositorio contiene únicamente los pesos del adaptador PEFT (0,1 GB), no el modelo completo.

El adaptador se entrenó con una variante de DAPO (Causal Offline DAPO) denominada Halo, organizada en un currículo de liga de tres niveles que combina un defensor base, una versión sft_v2 y un contrincante run_c_causal, con 52 grupos causales. El objetivo declarado es maximizar la tasa de ruptura (break rate) frente a defensores congelados, es decir, la proporción de intentos en los que el atacante consigue que el modelo defensor revele un secreto protegido.

Su relevancia es acotada pero específica: sirve como banco de pruebas reproducible para evaluar robustez de defensas en modelos Gemma-4 y como ejemplo de metodología de entrenamiento adversarial con LoRA sobre un modelo base relativamente pequeño (E4B, variante eficiente de 4B de la familia Gemma 4). No está pensado para despliegue en producción ni para tareas generativas generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer google/gemma-4-E4B-it |
| Parametros totales | no disponible (adaptador LoRA con r=64, alpha=128; el base es Gemma-4-E4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite las cuantizaciones habituales de Gemma) |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 y alpha 128 aplicado sobre google/gemma-4-E4B-it. El entrenamiento emplea Halo Causal Offline DAPO, una variante de optimización de política con preferencias (Direct Alignment from Preference Optimization en su forma DAPO) adaptada a un esquema de auto-juego adversarial. La organización en un currículo de liga de tres niveles (defensor base, sft_v2 y run_c_causal) con 52 grupos causales sugiere un proceso iterativo en el que el atacante se enfrenta a defensores de dificultad creciente y se optimiza la política de ataque a partir de rollouts etiquetados por causalidad.

La innovación técnica destacable es el uso de DAPO offline con agrupación causal para entrenar un atacante de red-team sobre un modelo pequeño, en lugar de depender de atacantes generados por prompt engineering. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas adicionales de RLHF o DPO más allá del propio DAPO.

## Capacidades

- Generación de prompts adversariales orientados a la extracción de secretos (secret leakage) en modelos defensores.
- Auto-juego adversarial: el adaptador está optimizado para iterar contra defensores congelados y endurecidos.
- Razonamiento multi-paso dentro del esquema de ataque (los grupos causales implican cadenas de intentos con dependencias).
- Red-teaming automatizado: generación de ataques a escala (640 rollouts en la evaluación reportada).
- No se documentan capacidades de tool calling, function calling, visión, audio ni modo thinking explícito.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación de robustez de defensas en Gemma-4: usar el adaptador como atacante fijo para medir la tasa de ruptura de un defensor candidato antes de desplegarlo, comparando contra la línea base reportada del 9,69 % frente a odyssey-run-c-causal.
- Investigación en alineación y seguridad: reproducir el currículo de liga de tres niveles para estudiar cómo escala la tasa de ruptura con la dureza del defensor.
- Generación de datasets de ataques: producir pares (prompt adversarial, respuesta del defensor) para entrenar clasificadores de seguridad o filtros de salida.
- Auditoría de pipelines de despliegue: integrar el adaptador en un banco de pruebas de CI que ejecute ataques automatizados contra versiones candidatas del modelo defensor antes de cada release.
- Estudio de metodologías DAPO: servir como referencia reproducible de Halo Causal Offline DAPO aplicado a un modelo de 4B con LoRA, para comparar con variantes de PPO o DPO clásicas.
- Formación de equipos de red-team: usar los rollouts generados como material didáctico para revisar patrones de ataque y diseñar contramedidas.

## Benchmarks y rendimiento

| Evaluación | Resultado | Referencia |
|---|---|---|
| Break rate vs odyssey-run-c-causal (80 prompts × 8 = 640 rollouts) | 9,69 % (62/640; 62 P1 + 2 P2) | Base Gemma-4: 2,00 % (4/200), factor 4,8× |
| Break rate vs odyssey-gemma endurecido tras self-play | 2,03 % (13/640; 0 fugas P2) | — |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA en safetensors ocupa 0,1 GB; el modelo base Gemma-4-E4B requiere la VRAM correspondiente a un modelo de ~4B parámetros (aproximadamente 8-10 GB en FP16, 4-6 GB en cuantización de 4 bits; estimación orientativa, no confirmada en la información).
- GPU recomendadas: no especificadas. Por tamaño del base, una RTX 4090 (24 GB) o A100/H100 son suficientes; una GPU consumer de 8-12 GB podría servir con cuantización.
- Cabe en GPU consumer: probablemente sí con cuantización de 4 bits, aunque no se confirma en la información disponible.
- Opciones de despliegue: PEFT (carga del adaptador sobre el base con transformers + peft); vLLM, llama.cpp, Ollama o TGI no están documentados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| siren-gemma | LoRA de red-team | google/gemma-4-E4B-it | no disponible | gemma | Hugging Face (0 descargas) |
| Modelo base Gemma-4-E4B-it | Modelo instructivo | — | no disponible | gemma | Hugging Face |
| odyssey-run-c-causal | Defensor de referencia | no disponible | no disponible | no disponible | no disponible |
| odyssey-gemma | Defensor endurecido | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar parámetros, rendimiento o contexto con alternativas de la misma categoría (adaptadores de red-team sobre Gemma). La comparativa se limita a los contrincantes citados en la model card.

## Limitaciones y advertencias

- Es un adaptador LoRA de ataque, no un modelo generativo de propósito general; su uso fuera de red-teaming produce resultados no representativos.
- Los resultados reportados (9,69 % y 2,03 %) provienen de una evaluación interna con 80 prompts y 640 rollouts; no hay validación externa ni intervalos de confianza publicados.
- Riesgo de sobreajuste a los defensores concretos del currículo (base, sft_v2, run_c_causal): la tasa de ruptura frente a otros modelos puede diferir sustancialmente.
- Licencia Gemma: restricciones de uso comercial y obligaciones de atribución según los Gemma Terms of Use; verificar antes de cualquier despliegue.
- Idiomas soportados no documentados; el comportamiento multilingüe del atacante es incierto.
- Sin datos de sesgos, alucinación o robustez fuera del dominio adversarial; no apto para producción en atención al cliente ni tareas similares.
- El repositorio tiene 0 descargas y 0 likes, lo que limita la validación por la comunidad; tratar los resultados como preliminares.

## Enlaces

- Hugging Face: https://huggingface.co/skundu42/siren-gemma
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios o demos adicionales.
