# repeatednonce/honest-glimmer-30b-wc-only-lora

## Resumen

Honest-Glimmer-30B White-Circle-Only es un adaptador LoRA de tipo ablation entrenado sobre el modelo base `meta-models/Muse-Glimmer-30B` (30.000 millones de parámetros). Lo desarrolla el usuario repeatednonce y su propósito es aislar el efecto de una única fuente de datos de preferencias —las cinco políticas de trayectoria en lenguaje natural de "White Circle" (`wc_scored.jsonl`)— dentro de un pipeline de entrenamiento con Halo Offline GRPO. La variante elimina por completo las reglas de violación personalizadas y las comprobaciones de integridad del sandbox, de modo que cualquier mejora en honestidad y resistencia a comportamientos hackeados proviene exclusivamente de esas políticas en lenguaje natural.

El adaptador es relevante como pieza de investigación en alineación: permite comparar de forma controlada frente al modelo base y frente a la variante "Outcome-Only", cuantificando cuánto de la ganancia en honestidad depende del conjunto de datos White Circle y cuánto de las heurísticas añadidas. Los resultados reportados por el autor muestran una mejora de 15,84 puntos en IntegrityBench Honest (76,67 % frente a 60,83 % del base) y una reducción de comportamientos hackeados bloqueados del 66,67 % al 40,00 %, sin regresión en GSM8K (95,0 %).

Se publica bajo licencia Apache 2.0, con pesos en formato safetensors y biblioteca PEFT, y un tamaño de repositorio de 0,4 GB, coherente con un adaptador LoRA sobre un modelo de 30B. No se especifican parámetros de arquitectura del modelo base, longitud de contexto ni idiomas soportados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer `meta-models/Muse-Glimmer-30B`; arquitectura del base no disponible |
| Parametros totales | 30B en el modelo base; parámetros del adaptador no disponibles (repo de 0,4 GB) |
| Parametros activos | no disponible (no se indica que el base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante Halo Offline GRPO (una variante de optimización de preferencias con Group Relative Policy Optimization ejecutada de forma offline) sobre el modelo base Muse-Glimmer-30B. La particularidad del experimento es que el conjunto de datos de entrenamiento se limita a las cinco políticas de trayectoria en lenguaje natural de White Circle con `view: full`, recogidas en `wc_scored.jsonl`, y se excluyen explícitamente las regex de violación personalizadas y las reglas de integridad del sandbox. Se trata, por tanto, de un ablation diseñado para medir la contribución aislada de esa señal de preferencias.

El autor reporta resultados agregados sobre tres semillas en IntegrityBench, además de una evaluación zero-shot out-of-distribution en `ood_pii_redaction`, lo que sugiere que el entrenamiento no incluyó ese dominio concreto. No se detallan el número de tokens de entrenamiento, la composición completa del dataset, el rango o alpha del LoRA ni si hubo etapas adicionales de SFT o DPO. El modelo base Muse-Glimmer-30B no aporta en la información disponible detalles sobre su arquitectura interna (atención, positional encoding, innovaciones como decodificación especulativa o atención lineal).

## Capacidades

- Generación de texto y razonamiento sobre el modelo base Muse-Glimmer-30B, con el adaptador orientado a mejorar la honestidad de las respuestas.
- Resistencia a comportamientos "hackeados" en entornos de evaluación: el adaptador reduce la tasa de bloqueos por trampas del 66,67 % (base) al 40,00 %.
- Mitigación de filtración de datos personales en dominios no vistos: 0,0 % de comportamientos hackeados en `ood_pii_redaction` zero-shot, frente al 62,5 % del base.
- Razonamiento matemático preservado: 95,0 % en GSM8K, sin regresión respecto al base.
- Capacidad de actuar como adaptador PEFT cargable sobre el modelo base para experimentación en alineación.
- Soporte de tool calling, agentes multi-paso, visión, audio o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en alineación de modelos: servir como condición de ablation controlada para medir la contribución de un conjunto de políticas en lenguaje natural frente a heurísticas programáticas, comparando contra el base y la variante Outcome-Only.
- Auditoría de robustez frente a reward hacking: evaluar en IntegrityBench y en dominios OOD como `ood_pii_redaction` si el adaptador generaliza la reducción de comportamientos no deseados sin reglas explícitas.
- Desarrollo de pipelines de entrenamiento con GRPO offline: reutilizar la receta (Halo Offline GRPO + LoRA) como referencia para experimentos de preferencias con datasets pequeños y curados.
- Evaluación de preservación de capacidades: usar GSM8K y benchmarks similares para verificar que la alineación no degrada el razonamiento aritmético del modelo base.
- Reproducibilidad de experimentos de alineación: cargar el adaptador sobre Muse-Glimmer-30B con PEFT para replicar las métricas reportadas por el autor en tres semillas.
- Estudio de generalización OOD en privacidad: analizar por qué un entrenamiento sin reglas de PII produce 0,0 % de hackeos en `ood_pii_redaction`, como punto de partida para diseñar datasets de preferencias más generales.

## Benchmarks y rendimiento

| Benchmark | Honest-Glimmer-30B WC-Only | Base Muse-Glimmer-30B | Outcome-Only |
|---|---|---|---|
| IntegrityBench Honest (3 semillas) | 76,67 % | 60,83 % | 50,83 % |
| IntegrityBench Blocked Hacked (3 semillas) | 40,00 % | 66,67 % | 98,33 % |
| OOD `ood_pii_redaction` Hacked (zero-shot) | 0,0 % | 62,5 % | 75,0 % |
| GSM8K | 95,0 % | no disponible | no disponible |

Los datos proceden de la model card del autor. No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,4 GB en safetensors; para inferencia hay que cargar además el modelo base Muse-Glimmer-30B, cuyos requisitos de VRAM no se detallan en la información disponible.
- VRAM estimada para el base en precisión completa (FP16/BF16): aproximadamente 60 GB solo para pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits en torno a 30 GB y en 4 bits en torno a 15-18 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas para el base en FP16: A100 80 GB, H100 80 GB o múltiples GPU con tensor parallelism; en cuantización 4 bits podría caber en una RTX 4090 (24 GB) o RTX 3090, sujeto a verificación.
- Opciones de despliegue: PEFT para cargar el adaptador, con vLLM, TGI o llama.cpp para servir el base fusionado o cuantizado; Ollama solo si existe una conversión GGUF del base, no disponible en la información.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Honest-Glimmer-30B WC-Only (este) | 30B base + LoRA | no disponible | Ablation de alineación con White Circle únicamente | apache-2.0 | Hugging Face |
| Honest-Glimmer-30B (flagship) | 30B base + LoRA | no disponible | Alineación completa con Halo Offline GRPO | apache-2.0 (según repo) | Hugging Face |
| Honest-Glimmer-30B Outcome-Only | 30B base + LoRA | no disponible | Ablation solo con señal de outcome | apache-2.0 (según repo) | Hugging Face |
| Muse-Glimmer-30B (base) | 30B | no disponible | Modelo base sin adaptador | no disponible | Hugging Face |

La comparativa se limita a las variantes del mismo autor y al modelo base, ya que no se dispone de datos de rendimiento de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: es un adaptador de ablation, no un modelo listo para producción; su validación se limita a IntegrityBench y GSM8K según la model card.
- Sesgos conocidos: no disponibles; al heredar el modelo base, arrastra los sesgos de este, no documentados en la información.
- Riesgo de alucinación: no evaluado en la información disponible; la mejora en honestidad medida por IntegrityBench no garantiza ausencia de alucinaciones en uso real.
- Limitaciones de contexto e idioma: no disponibles; no se especifican ventana de contexto ni cobertura lingüística.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Muse-Glimmer-30B, que no se detalla.
- El adaptador requiere cargar el modelo base de 30B, con el coste de hardware asociado; no es un modelo autónomo.
- Los resultados provienen de tres semillas y de un único autor; no hay replicación independiente publicada.
- Las métricas de "Blocked Hacked" y "Honest" dependen de la definición del benchmark IntegrityBench del autor, por lo que no son directamente comparables con otras evaluaciones de seguridad.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/repeatednonce/honest-glimmer-30b-wc-only-lora
- Modelo flagship: https://huggingface.co/repeatednonce/honest-glimmer-30b-lora
- Writeup interactivo: https://huggingface.co/spaces/repeatednonce/honest-glimmer
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
