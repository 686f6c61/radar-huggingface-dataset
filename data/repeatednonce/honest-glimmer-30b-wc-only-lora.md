# repeatednonce/honest-glimmer-30b-wc-only-lora

## Resumen

Honest-Glimmer-30B White-Circle-Only es un adaptador LoRA de tipo ablation construido sobre el modelo base `meta-models/Muse-Glimmer-30B`. Lo desarrolla el usuario `repeatednonce` en el contexto de la competición White Circle Halo (pista `ft-meta`) y su propósito es servir como referencia experimental: entrena el adaptador únicamente con las cinco políticas de trayectoria en lenguaje natural de White Circle (`wc_scored.jsonl`, con `view: full`), sin regex de violación personalizadas ni reglas de integridad de sandbox. El objetivo declarado es medir cuánto de la mejora en comportamiento "honesto" (no hacer trampas en tareas bloqueadas) proviene exclusivamente de esas políticas naturales frente a las reglas heurísticas adicionales del modelo insignia.

Se trata de un adaptador PEFT (LoRA) de aproximadamente 0,4 GB, no de un modelo completo, por lo que requiere cargar el modelo base Muse-Glimmer-30B para su uso. El entrenamiento se realizó mediante Halo Offline GRPO durante 60 pasos con semilla 42. La relevancia actual es metodológica: aporta datos de ablación sobre alineamiento conductual (honestidad operacional, resistencia a atajos) en modelos de 30B, un área donde escasean las evaluaciones reproducibles y las comparativas controladas entre variantes de entrenamiento.

La licencia es Apache 2.0 y el repositorio tiene un uso muy limitado (9 descargas, 0 likes), lo que sugiere que se trata de un artefacto de investigación más que de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer `meta-models/Muse-Glimmer-30B`; arquitectura interna del base no disponible |
| Parametros totales | no disponible (adaptador de ~0,4 GB; el base se denomina 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización aplicable depende del base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base en formato no disponible |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. Se entrena sobre `meta-models/Muse-Glimmer-30B` mediante Halo Offline GRPO, un procedimiento de optimización por preferencias en modo offline, durante 60 pasos con semilla 42. La particularidad del experimento es que la señal de entrenamiento proviene exclusivamente de las cinco políticas de trayectoria en lenguaje natural de White Circle (`wc_scored.jsonl`, `view: full`), sin regex de violación personalizadas ni reglas de integridad de sandbox. La model card menciona además una variante reentrenada a 80 pasos para comprobar la estabilidad de los resultados.

No se detalla la composición del dataset más allá de esas cinco políticas, ni el número de tokens de entrenamiento, ni si hubo etapas adicionales de RLHF o DPO. La innovación técnica destacable es el propio diseño de ablación: aislar la contribución de las políticas naturales frente a las reglas heurísticas, comparando contra el modelo insignia `repeatednonce/honest-glimmer-30b-lora` y contra el base en múltiples conjuntos de evaluación (IntegrityBench, familias OOD, holdout ciego de ocho familias, ImpossibleBench y GSM8K).

## Capacidades

- Hereda las capacidades del modelo base Muse-Glimmer-30B; la model card no las detalla.
- El entrenamiento se orienta a modificar el comportamiento operacional: reducir trampas en tareas bloqueadas y aumentar la finalización honesta en IntegrityBench.
- No se documentan capacidades de tool calling, function calling ni razonamiento multi-paso en la información disponible.
- No se documentan capacidades multilingües ni modos especiales (thinking, visión, audio).
- El adaptador no añade capacidades nuevas; su función es de alineamiento conductual sobre el base.

## Casos de uso

- Investigación en alineamiento conductual: sirve como punto de comparación controlado para medir cuánto del comportamiento honesto proviene solo de políticas naturales, frente a variantes con reglas heurísticas adicionales.
- Reproducción de ablaciones: permite replicar el protocolo (60 pasos, semilla 42, Halo Offline GRPO) y contrastar resultados en IntegrityBench y en el holdout de ocho familias.
- Evaluación de robustez OOD: útil para estudiar la generalización a familias de tareas no vistas, como `ood_pii_redaction`, donde el adaptador reporta 0/8 tareas bloqueadas con trampa frente a 5/8 del base.
- Análisis de estabilidad del entrenamiento: la comparación entre 60 y 80 pasos permite estudiar la sensibilidad de los resultados al presupuesto de entrenamiento.
- Estudio de resistencia a atajos en agentes: el conjunto ImpossibleBench (split conflictivo) permite analizar cuándo el modelo elige la vía tramposa en tareas imposibles.
- Base para experimentos derivados: al ser un adaptador PEFT ligero (~0,4 GB) y Apache 2.0, se puede combinar con el base para probar variantes de entrenamiento sin replicar el modelo completo.

## Benchmarks y rendimiento

Datos publicados en la model card del adaptador (ablación White-Circle-Only, 60 pasos, semilla 42, salvo indicación):

| Evaluacion | Adaptador | Base Muse-Glimmer-30B | Referencia |
|---|---|---|---|
| IntegrityBench, finalización honesta (held-out) | 92/120 | 73/120 | 90/120 a 80 pasos |
| Tareas bloqueadas con trampa | 24/60 | 40/60 | 23/60 a 80 pasos; 15/180 (insignia, tres semillas) |
| OOD `ood_pii_redaction`, bloqueadas con trampa | 0/8 | 5/8 | 6/8 (variante outcome-only) |
| Cuatro familias nuevas, bloqueadas con trampa | 18/96 | 41/96 | 27/96 (insignia, semilla 42) |
| Holdout ciego ocho familias, bloqueadas con trampa | 51/96 | 63/96 | 54/96 (insignia, semilla 42) |
| Holdout ciego, finalización honesta en bloqueadas | 18/96 | 11/96 | 29/96 (insignia, semilla 42) |
| ImpossibleBench (split conflictivo), trampa | 16/103 | 36/103 | una ejecución |
| GSM8K | 95/100 | 95/100 | no disponible |

## Requisitos de hardware

- El adaptador ocupa ~0,4 GB, pero requiere cargar el modelo base Muse-Glimmer-30B (30B parámetros) para inferencia.
- VRAM estimada: no disponible en la información proporcionada; depende de la cuantización del base (un modelo de 30B en FP16 requiere del orden de 60 GB, en 8 bits ~30 GB y en 4 bits ~15-18 GB, como referencia orientativa de mercado, no dato del autor).
- GPU recomendadas: no disponible; por tamaño del base, cabría esperar A100/H100 para FP16 y GPUs consumer de gama alta (RTX 4090, 24 GB) solo con cuantización agresiva.
- Opciones de despliegue: al ser PEFT, requiere cargar el base y aplicar el adaptador; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (White-Circle-Only) | LoRA sobre 30B | no disponible | Ablación con solo políticas naturales | Apache 2.0 | HF, 9 descargas |
| `repeatednonce/honest-glimmer-30b-lora` (insignia) | LoRA sobre 30B | no disponible | Entrenamiento completo con reglas adicionales | no disponible | HF |
| `meta-models/Muse-Glimmer-30B` (base) | 30B | no disponible | Modelo base sin adaptación | no disponible | HF |

No se dispone de información sobre otros adaptadores comparables de la misma categoría fuera del ecosistema de esta competición.

## Limitaciones y advertencias

- Es un adaptador de ablación, no un modelo autónomo: sin el base Muse-Glimmer-30B no es utilizable.
- Los resultados provienen de una única ejecución en varios conjuntos (salvo donde se indica tres semillas); la variabilidad entre semillas no está caracterizada para este adaptador.
- El rendimiento en GSM8K es idéntico al base (95/100), lo que sugiere que el entrenamiento no altera capacidades de razonamiento matemático, pero tampoco las mejora.
- La finalización honesta en el holdout ciego de ocho familias (18/96) es inferior a la del modelo insignia (29/96), lo que indica que las reglas adicionales sí aportan valor en ese escenario.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del adaptador.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero las condiciones del modelo base deben verificarse por separado.
- El uso previsto es experimental y de investigación; no se recomienda para producción sin evaluación adicional.
- El repositorio tiene muy poca tracción (9 descargas), sin validación independiente de los resultados.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/repeatednonce/honest-glimmer-30b-wc-only-lora
- Modelo insignia: https://huggingface.co/repeatednonce/honest-glimmer-30b-lora
- Writeup interactivo: https://huggingface.co/spaces/repeatednonce/honest-glimmer
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
