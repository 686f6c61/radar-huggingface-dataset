# reaperdoesntknow/Discovered

## Resumen

Discovered es un modelo de lenguaje publicado en el Hub de Hugging Face por el usuario reaperdoesntknow, integrado en el portafolio de investigación de Convergent Intelligence LLC. El repositorio contiene pesos en formato safetensors con 54.657.008 parámetros totales (aproximadamente 54,6 millones), lo que lo sitúa en la categoría de modelos pequeños, adecuados para inferencia en hardware modesto y para experimentación en ajuste fino. La model card es mayoritariamente una plantilla sin rellenar, por lo que la información sobre arquitectura, datos de entrenamiento y evaluación es muy limitada.

Los metadatos del Hub indican que el modelo se ha entrenado o ajustado mediante SFT con la librería TRL, y que pertenece al marco teórico denominado Discrepancy Calculus (DISC), una aproximación medida-teórica al estudio de la brecha entre el comportamiento esperado y el observado durante el entrenamiento. El modelo está etiquetado como compatible con endpoints y asociado a la región US.

Su relevancia actual es limitada pero no nula: se trata de un artefacto de investigación con muy pocas descargas (263) y sin likes, cuya utilidad principal es servir como ejemplo reproducible del marco DISC o como base para experimentos de ajuste fino con TRL. No hay evidencia pública de benchmarks ni de capacidades verificadas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como transformers; probablemente transformer decoder-only, sin confirmar) |
| Parametros totales | 54.657.008 (~54,6 M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/ AWQ no publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura más allá de la etiqueta `transformers` y del tamaño de pesos (54,6 M de parámetros). No se detalla el número de capas, dimensiones ocultas, mecanismo de atención ni si emplea técnicas como atención lineal o decodificación especulativa. Tampoco se indica la ventana de contexto ni el tokenizador utilizado.

En cuanto al entrenamiento, las etiquetas `trl` y `sft` sugieren un ajuste supervisado (supervised fine-tuning) realizado con la librería TRL de Hugging Face, posiblemente sobre un modelo base no identificado. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. La model card menciona el marco Discrepancy Calculus (DISC) con conceptos como el operador de discrepancia, los conjuntos de salto y el "ghost imprinting", pero no aporta detalles operativos sobre cómo se aplicaron al entrenamiento de este modelo concreto.

## Capacidades

- Generación de texto: capacidad esperable en un modelo de 54,6 M de parámetros, aunque no verificada ni documentada.
- Razonamiento, código y matemáticas: no disponible; no hay evidencia publicada de estas capacidades.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; no se especifican idiomas.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponibles.
- Compatibilidad con endpoints: los metadatos indican `endpoints_compatible`, lo que sugiere que puede desplegarse en la infraestructura de inferencia gestionada de Hugging Face.

## Casos de uso

- Experimentación con el marco DISC: el modelo puede utilizarse como caso de estudio reproducible para investigar el operador de discrepancia y los conjuntos de salto descritos en la documentación de Convergent Intelligence LLC, comparando el comportamiento observado con el esperado durante el ajuste fino.
- Ajuste fino con TRL como plantilla: al estar etiquetado con `trl` y `sft`, sirve como punto de partida para pipelines de SFT en modelos pequeños, validando hiperparámetros y flujos de entrenamiento antes de escalar a modelos mayores.
- Inferencia en hardware muy limitado: con ~54,6 M de parámetros y pesos safetensors de 0,7 GB en el repositorio, el modelo puede cargarse en CPU o en GPUs de gama baja para pruebas de integración de pipelines de transformers.
- Evaluación de compatibilidad con endpoints: la etiqueta `endpoints_compatible` permite probar el despliegue en la infraestructura gestionada de Hugging Face como paso previo a modelos de mayor tamaño.
- Docencia y formación: útil como ejemplo didáctico de un modelo pequeño con metadatos de entrenamiento SFT, para ilustrar el ciclo completo desde el repositorio hasta la inferencia.
- Investigación sobre "ghost imprinting": si se dispone del modelo docente asociado mencionado en la cadena de citas, puede emplearse para estudiar la transferencia de conocimiento por topología de pesos descrita en la documentación del marco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de ningún otro conjunto de evaluación, y no hay datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: con 54,6 M de parámetros, en FP16 se requieren aproximadamente 110 MB de pesos; en FP32, unos 220 MB. El repositorio ocupa 0,7 GB, lo que incluye posibles ficheros adicionales.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060, RTX 3060, RTX 4090) es sobrada; también es viable en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 1 GB de VRAM, y en CPU.
- Opciones de despliegue: transformers (librería declarada), y presumiblemente vLLM, TGI o llama.cpp si se convierte a GGUF, aunque no hay confirmación de que existan conversiones publicadas. La etiqueta `endpoints_compatible` indica compatibilidad con los endpoints gestionados de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No hay información suficiente para establecer una comparativa fiable con modelos de la misma categoría, ya que se desconocen la arquitectura exacta, el contexto, la licencia y el rendimiento. A título orientativo por tamaño (54,6 M de parámetros), modelos como GPT-2 small (124 M), DistilGPT-2 (82 M) o TinyLlama (1,1 B) operan en rangos distintos y no son directamente comparables sin datos de evaluación.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Discovered (reaperdoesntknow) | 54,6 M | no disponible | no disponible | Hugging Face, 263 descargas |
| GPT-2 small | 124 M | 1024 tokens | MIT | Hugging Face, ampliamente usado |
| DistilGPT-2 | 82 M | 1024 tokens | MIT | Hugging Face |
| TinyLlama-1.1B | 1,1 B | 2048 tokens | Apache 2.0 | Hugging Face |

La comparativa es meramente indicativa: no hay datos de rendimiento de Discovered que permitan contrastarlo con estos modelos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al no haber información sobre datos de entrenamiento, no es posible evaluar sesgos.
- Riesgo de alucinación: no evaluado; en un modelo de 54,6 M de parámetros es esperable una calidad de generación limitada, pero no hay mediciones.
- Limitaciones de contexto o idioma: se desconocen tanto la ventana de contexto como los idiomas soportados.
- Restricciones de licencia: la licencia no está especificada, por lo que no se puede asumir uso comercial sin consultar al autor.
- Caveats para producción: la model card es una plantilla sin rellenar; no hay documentación de entrenamiento, evaluación ni uso previsto. No se recomienda su uso en producción sin una evaluación propia exhaustiva.
- Trazabilidad: el autor declara pertenencia al portafolio de Convergent Intelligence LLC, pero no se aportan datos verificables sobre el proceso de entrenamiento ni sobre el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Discovered
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Discrepancy Calculus: Foundations and Core Theory: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Three Teachers to Dual Cognition: https://huggingface.co/reaperdoesntknow/DualMind_Me (enlace truncado en la información disponible)
- Referencia del calculador de impacto (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
