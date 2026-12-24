# RichardLiu11/qwen3_stage3_experiments

## Resumen

`RichardLiu11/qwen3_stage3_experiments` es un repositorio de activos experimentales, no un modelo único, publicado por el usuario RichardLiu11 el 18 de diciembre de 2026. Contiene los pesos de partida y los datos necesarios para reproducir experimentos de GRPO (Group Relative Policy Optimization) centrados en descomposición de recompensa, enmarcados en una "Etapa 3" de aprendizaje por refuerzo. El repo ocupa 51,7 GB y se distribuye en formato safetensors con licencia `other`.

El material incluye seis modelos de partida ya fusionados: tres estudiantes derivados de Qwen3.5-4B (etiquetas `fd15`, `r1` y `pt`) y tres estudiantes derivados de `google/gemma-3-4b-it` con un LoRA de SFT fusionado. A ambos grupos se les añaden las ventanas de entrenamiento y los splits de test compartidos. Su relevancia es metodológica: sirve como punto de partida reproducible para investigar variantes de GRPO, no como modelo listo para producción.

El tamaño de los modelos base es de 4B parámetros (según los nombres de las etiquetas), pero la ficha no aporta detalles de arquitectura, contexto, cuantizaciones ni idiomas para los checkpoints publicados. No hay pipeline declarado ni métricas de rendimiento en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (los checkpoints derivan de Qwen3.5-4B y Gemma-3-4B) |
| Parametros totales | No disponible (etiquetas "4B" en los nombres de modelo; confirmación no disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (safetensors en precisión de entrenamiento; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | `other` (los derivados de Gemma-3-4B sujetos a Gemma Terms of Use y Gemma Prohibited Use Policy) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 51,7 GB |
| Pipeline | No disponible |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna de los checkpoints más allá de que son modelos de estudiantes fusionados ("merged start models") sobre dos base distintas: Qwen3.5-4B y Gemma-3-4B. En el caso de los derivados de Gemma, el autor indica que se trata de `google/gemma-3-4b-it` con un LoRA de SFT fusionado, lo que implica que el checkpoint final conserva los parámetros completos del modelo base tras la fusión.

El entrenamiento de propósito de este repo es preparar la Etapa 3 (descomposición de recompensa) de experimentos GRPO. El código asociado está en el repositorio GitHub `liurunzhou1111/RL_experiments`, y el repo incluye ventanas de entrenamiento y splits de test compartidos por ambos estudiantes. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó DPO, RLHF adicional o técnicas de decodificación especulativa. Tampoco se detalla el esquema de recompensa descompuesta.

## Capacidades

- Generación de texto heredada de los modelos base (Qwen3.5-4B y Gemma-3-4B), no verificada ni documentada en el repo.
- Punto de partida para fine-tuning con GRPO y variantes de descomposición de recompensa.
- Reproducibilidad de experimentos mediante los scripts `scripts/check_setup.sh hash` del repositorio de código.
- Reutilización de ventanas de entrenamiento y splits de test compartidos entre ambos estudiantes.
- Capacidades de tool calling, agentes, visión, audio o modo "thinking" (etiquetas think): no disponibles en la documentación proporcionada.

## Casos de uso

- Reproducción de experimentos GRPO: descargar los seis checkpoints (`starts/qwen_q36t_*` y `starts/gemma_q36t_*`) junto con `data/`, ejecutar `hf download` en la carpeta `assets/` del repositorio de código y lanzar los scripts de entrenamiento para verificar resultados de referencia.
- Investigación en descomposición de recompensa: comparar los tres puntos de partida (`fd15`, `r1`, `pt`) como ablations controladas para aislar el efecto de cada esquema de recompensa sobre el aprendizaje del estudiante.
- Estudio comparativo de base models: entrenar el mismo pipeline GRPO sobre un estudiante Qwen3.5-4B y otro Gemma-3-4B para caracterizar diferencias de respuesta al refuerzo entre familias arquitectónicas.
- Evaluación de splits de test compartidos: reutilizar `data/` para medir de forma homogénea a los dos estudiantes con los mismos conjuntos de evaluación.
- Base para fine-tuning posterior: usar los checkpoints fusionados de SFT+RL como punto de partida para otras tareas (con la advertencia de que no hay evaluación publicada de su calidad).
- Auditoría metodológica: comprobar integridad de pesos y datos con el script de hash y servir como referencia reproducible en papers sobre GRPO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en precisión completa: aproximadamente 8-9 GB para un checkpoint de 4B (fp16/bf16), sin incluir activaciones.
- VRAM en cuantizaciones tipo 8 bits: ~4-5 GB; en 4 bits (si se convierte a GGUF/AWQ/GPTQ): ~2,5-3 GB, aunque el repo no publica dichas variantes.
- GPU recomendadas: A100, H100, L40S para entrenamiento GRPO con múltiples checkpoints; RTX 4090, RTX A6000 o L4 para inferencia y ablations pequeñas.
- Seis checkpoints completos requieren ~52 GB de disco y, para entrenamiento simultáneo, varios GPU; en una sola RTX 4090 con 24 GB caben uno o dos checkpoints de 4B en fp16 con batch pequeño.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama solo tras convertir safetensors a GGUF; no se documentan scripts de despliegue.
- Latencia y throughput: no disponibles; dependen del backend y del hardware.

## Comparativa con modelos similares

| Modelo | Origen | Tamaño | Contexto | Licencia | Uso previsto |
|---|---|---|---|---|---|
| RichardLiu11/qwen3_stage3_experiments | Finish de experimentos GRPO (RichardLiu11) | Etiquetas 4B (Qwen3.5-4B y Gemma-3-4B) | No disponible | other / Gemma Terms | Checkpoints de investigación |
| Qwen3.5-4B (base) | Alibaba | 4B | No disponible en la ficha | No disponible en la ficha | Modelo generalista |
| google/gemma-3-4b-it | Google | 4B | No disponible en la ficha | Gemma Terms of Use | Modelo instruccional generalista |

No hay datos de rendimiento comparado en la información proporcionada. Los modelos comparables se citan porque el autor declara explícitamente que su repo se deriva de ellos.

## Limitaciones y advertencias

- No es un modelo listo para producción: es un conjunto de activos para reproducir experimentos de investigación, sin evaluación publicada ni pipeline declarado.
- Licencia `other` sin especificación: para los derivados de Gemma-3-4B aplican los Gemma Terms of Use y la Gemma Prohibited Use Policy, que restringen usos y condicionan el uso comercial.
- No se especifican idiomas, longitud de contexto, ni cuantizaciones; no hay garantías de calidad en tareas concretas.
- Riesgo de alucinación: no evaluado en la documentación; al ser checkpoints de SFT+RL intermedios, la fidelidad factual no está verificada.
- El material tiene 0 descargas y 0 likes; no existe validación comunitaria ni reportes de terceros.
- Tamaño del repo (51,7 GB) y seis checkpoints hacen inviable la subida a entornos con cuotas estrictas; el despliegue requiere `hf download` con `--repo-type model`.
- El repo se actualizó el 21 de diciembre de 2026, tres días después de su creación; podría tratarse de un material en evolución.
- El autor no documenta arquitectura ni procedencia del Qwen3.5-4B usado más allá de la etiqueta del directorio, por lo que no se puede confirmar que proceda de una versión pública oficial.

## Enlaces

- Hugging Face: https://huggingface.co/RichardLiu11/qwen3_stage3_experiments
- Código de experimentos: https://github.com/liurunzhou1111/RL_experiments
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Modelo base Gemma: https://huggingface.co/google/gemma-3-4b-it
