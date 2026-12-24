# WijewardhanaNT/bx_stage1_si_10000_BLOOMZ-3B-instruct

## Resumen

`WijewardhanaNT/bx_stage1_si_10000_BLOOMZ-3B-instruct` es un adaptador LoRA (PEFT) publicado por el usuario WijewardhanaNT sobre el modelo base `bigscience/bloomz-3b`. No se trata de un modelo completo, sino de un conjunto de pesos delta que deben cargarse junto al modelo base para su uso. El repositorio ocupa 12,3 GB y se distribuye en formato safetensors dentro de la librería PEFT.

El modelo base, BLOOMZ-3B, es un transformer decoder-only de 3.000 millones de parámetros derivado de BLOOM y ajustado con instrucciones multilingües (instrucción tuning sobre BLOOM). La model card del adaptador está prácticamente vacía: todos los campos relevantes aparecen como "[More Information Needed]", por lo que no hay información sobre datos de entrenamiento, hiperparámetros, licencia ni evaluación.

Su relevancia es limitada: se trata de un experimento de ajuste con 0 descargas y 0 likes en el momento de la consulta, sin documentación técnica asociada. Resulta útil únicamente como referencia de un pipeline de fine-tuning con LoRA sobre BLOOMZ-3B, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base BLOOMZ-3B) con adaptador LoRA |
| Parametros totales | 3.000 millones (modelo base); rango y tamaño del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base BLOOM tiene 2.048 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Modelo base | bigscience/bloomz-3b |
| Tamano del repositorio | 12,3 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con PEFT 0.21.0 sobre `bigscience/bloomz-3b`. El modelo base es un transformer decoder-only de 3.000 millones de parámetros con atención causal y tokenizador multilingüe, derivado de BLOOM y sometido a instrucción tuning (BLOOMZ). La arquitectura concreta del adaptador (rango, módulos objetivo, alpha) no está documentada en la model card.

No hay información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos, el régimen de precisión (fp16, bf16, etc.) ni si se aplicó RLHF o DPO. El nombre del repositorio sugiere un ajuste por etapas ("stage1") con 10.000 pasos o ejemplos ("si_10000"), pero se trata de una inferencia a partir del identificador y no de un dato confirmado. Tampoco se documentan innovaciones técnicas adicionales.

## Capacidades

- Generación de texto autoregresiva heredada del modelo base BLOOMZ-3B.
- Seguimiento de instrucciones básico, propio de un modelo ajustado con instrucciones (instrucción tuning).
- Capacidad multilingüe potencial heredada de BLOOM, aunque no está confirmada para este adaptador.
- No hay evidencia documentada de soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento.
- No se documentan capacidades de visión, audio ni otras modalidades.
- El efecto real del adaptador sobre el comportamiento del modelo base no está descrito ni evaluado.

## Casos de uso

- Experimentación con fine-tuning LoRA: el repositorio sirve como ejemplo reproducible de cómo se estructura un adaptador PEFT sobre BLOOMZ-3B (configuración, pesos safetensors y carga con la librería `peft`).
- Investigación sobre ajuste por etapas: el nombre "stage1" sugiere un entrenamiento incremental; puede usarse como punto de partida para estudiar currículos de fine-tuning, siempre que se documente el proceso.
- Evaluación comparativa de adaptadores: permite medir cuánto cambia el comportamiento de BLOOMZ-3B tras el ajuste, aunque no hay métricas publicadas que lo respalden.
- Prototipado académico de generación de texto en entornos con recursos limitados: al ser un adaptador LoRA, el coste de almacenamiento y carga es menor que el de un modelo completo, aunque el modelo base debe estar disponible.
- Reproducción de pipelines PEFT: útil para validar versiones de PEFT (0.21.0) y compatibilidad con transformers en un entorno concreto.
- No se recomienda su uso en producción, atención al cliente, generación de código ni tareas críticas: no hay evaluación, licencia ni documentación que lo respalde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base BLOOMZ-3B: aproximadamente 6-7 GB en fp16 (3.000 M de parámetros) y alrededor de 2-3 GB en cuantización de 4 bits; el adaptador LoRA añade una sobrecarga mínima.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para inferencia en fp16 con margen; una RTX 4090 (24 GB) es suficiente para fp16 y cuantización.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en fp16 y en GPUs de 8-12 GB con cuantización de 4 u 8 bits.
- Opciones de despliegue: `transformers` + `peft` para cargar el adaptador; vLLM y TGI para servir el modelo base con el adaptador fusionado; llama.cpp u Ollama solo si se convierte el modelo base a GGUF (el adaptador PEFT no es directamente compatible con GGUF sin fusión previa).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WijewardhanaNT/bx_stage1_si_10000_BLOOMZ-3B-instruct | 3.000 M (base) + LoRA | no disponible | no disponible | Hugging Face (0 descargas) |
| bigscience/bloomz-3b | 3.000 M | 2.048 tokens | BigScience BLOOM RAIL 1.0 | Hugging Face, ampliamente usado |
| bigscience/bloomz-1b7 | 1.700 M | 2.048 tokens | BigScience BLOOM RAIL 1.0 | Hugging Face |
| tiiuae/falcon-7b-instruct | 7.000 M | 2.048 tokens | Apache 2.0 (con condiciones) | Hugging Face |

El adaptador no aporta datos verificables que permitan compararlo en rendimiento con estas alternativas; la comparación se limita a tamaño, contexto y licencia del modelo base.

## Limitaciones y advertencias

- La model card está vacía: no hay información sobre licencia, idiomas, datos de entrenamiento ni evaluación, lo que impide verificar el cumplimiento legal para uso comercial.
- Riesgo de alucinación heredado del modelo base BLOOMZ-3B, sin mitigaciones documentadas.
- Sesgos conocidos del modelo base BLOOM (sesgos de género, raza y sesgos multilingües), no evaluados en este adaptador.
- El adaptador no puede usarse de forma aislada: requiere cargar `bigscience/bloomz-3b` y la librería PEFT 0.21.0.
- No hay evidencia de que el ajuste mejore el rendimiento respecto al modelo base; podría degradarlo.
- El nombre del repositorio sugiere un entrenamiento parcial ("stage1"), lo que implica que el adaptador podría ser un checkpoint intermedio no finalizado.
- Sin métricas, sin demos y con 0 descargas: no es un artefacto validado por la comunidad.
- La fecha de creación indicada (2026-12-24) es posterior a la fecha actual en el momento de la consulta; conviene verificar la integridad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/WijewardhanaNT/bx_stage1_si_10000_BLOOMZ-3B-instruct
- Modelo base: https://huggingface.co/bigscience/bloomz-3b
- Paper de PEFT citado en los tags: https://arxiv.org/abs/1910.09700
- Documentación de PEFT: https://huggingface.co/docs/peft
