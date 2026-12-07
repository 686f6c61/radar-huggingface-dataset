# RenormalizationTech/Qwen3-4B-tuneLLM-NF4

## Resumen

Qwen3-4B-tuneLLM-NF4 es un checkpoint cuantizado del modelo Qwen3-4B de Alibaba Qwen, publicado por el proyecto de investigación RenormalizationTech dentro de su iniciativa tuneLLM. No se trata de un modelo nuevo entrenado desde cero, sino de una representación NF4 (NormalFloat4) del base Qwen3-4B guardada con bitsandbytes, pensada como dependencia congelada para experimentos de QLoRA. El autor lo publica como artefacto de investigación sobre cuantización, LoRA/QLoRA y steering de rasgos, no como un modelo listo para producción.

El checkpoint conserva los 4.022 millones de parámetros del Qwen3-4B original, pero almacena la mayoría de módulos lineales en 4 bits con doble cuantización, dejando los módulos no cuantizados en FP32, lo que da un tamaño de repositorio de aproximadamente 3,21 GiB. La verificación del autor confirma que los 1.659 tensores de estado se recargan de forma exacta desde el almacenamiento cuantizado, con la recuantización explícitamente prohibida.

Su relevancia es metodológica: documenta un flujo reproducible de serialización y recarga de cuantización almacenada, con benchmarks fijos que permiten comparar la representación NF4 frente al base en BF16. Es útil para quien investigue QLoRA o quiera un punto de partida cuantizado verificado, no para quien busque un modelo afinado con capacidades nuevas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | NF4 con doble cuantización (bitsandbytes); módulos no cuantizados en FP32; existe una release GGUF Q4_K_M separada del mismo proyecto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con configuración de cuantización almacenada (bitsandbytes) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B, un transformer decoder-only de la familia Qwen3. Este checkpoint concreto no introduce cambios de arquitectura ni entrenamiento adicional: el autor partió del commit `1cfa9a7208912126459214e8b04321603b3df60c` de Qwen/Qwen3-4B, lo cargó con bitsandbytes NF4, doble cuantización y cómputo en BF16, aplicó la preparación k-bit de PEFT y guardó el base antes de adjuntar los adaptadores LoRA de escritura física. Los módulos flotantes no cuantizados quedan en FP32, de ahí que el tamaño (unos 3,21 GiB) no corresponda a 4 bits por parámetro.

La innovación destacable es de ingeniería de serialización: una recarga desde la cuantización almacenada, con recuantización prohibida, reproduce exactamente los 1.659 tensores de estado, dos sondas fijas de logits del último token y los IDs generados. El autor insiste en que son comprobaciones de serialización, no afirmaciones amplias de capacidad. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional, heredada del base Qwen3-4B.
- Razonamiento y matemáticas básicas, con soporte de modo no-thinking en la receta de evaluación del autor.
- Generación de código, como capacidad general del base.
- Capacidades multilingües del Qwen3-4B original (los idiomas concretos no están detallados en la información disponible).
- Punto de partida para QLoRA: el autor lo prepara con PEFT k-bit para adjuntar adaptadores.
- No incluye adaptadores LoRA ni entrenamiento de física: es un base sin adaptar.
- Soporte de tool calling y agentes: no documentado en la información disponible para este checkpoint.

## Casos de uso

- Investigación en QLoRA: sirve como dependencia congelada verificada sobre la que adjuntar adaptadores LoRA, gracias a su recarga exacta de cuantización almacenada.
- Reproducción de experimentos de cuantización: permite comparar la representación NF4 frente al base BF16 con los mismos prompts y semillas fijas.
- Validación de pipelines de serialización: útil para comprobar que un flujo de guardado y recarga con bitsandbytes reproduce tensores y logits sin deriva.
- Prototipado de generación de texto en GPU con memoria limitada: al ocupar unos 3,21 GiB en disco y requerir CUDA, encaja en entornos de una sola GPU para pruebas de inferencia.
- Estudio de steering de rasgos y refusal: el proyecto tuneLLM lo usa como base para experimentos de control de comportamiento, aunque este checkpoint no incluye esos adaptadores.
- Docencia y formación técnica: ejemplo reproducible de cuantización NF4 con doble cuantización y preparación k-bit de PEFT.

## Benchmarks y rendimiento

El autor publica un cribado fijo de 384 ítems con decodificación greedy, modo no-thinking, semilla 42 y lote de ocho. Los resultados son recuentos de aciertos sobre subconjuntos pequeños.

| Representación | MMLU general /128 | MMLU física /96 | GSM8K /128 | IFEval /32 |
|---|---:|---:|---:|---:|
| Base NF4 guardado | 85 | 63 | 117 | 24 |
| Base BF16 Transformers | 92 | 63 | 119 | 24 |

El propio autor advierte que los subconjuntos son pequeños, que los tests pareados son exploratorios y sin ajuste, y que ni la igualdad de recuentos ni la no significación demuestran equivalencia ni un veredicto universal sobre cuantización. No hay benchmarks adicionales publicados en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint ocupa unos 3,21 GiB en disco y requiere GPU CUDA compatible para la receta verificada.
- GPU verificada por el autor: RTX A6000, con PyTorch 2.6.0+cu124, Transformers 4.57.6, bitsandbytes 0.49.2 y PEFT 0.18.1.
- GPU consumer: no se documenta una prueba en GPU de consumo; el requisito de bitsandbytes y CUDA limita el despliegue a GPU NVIDIA compatibles.
- Opciones de despliegue: carga con Transformers y bitsandbytes; el autor señala que esta representación NF4 es distinta de su release GGUF Q4_K_M para llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RenormalizationTech/Qwen3-4B-tuneLLM-NF4 | 4.022 M | no disponible | NF4 almacenada (bitsandbytes) | Apache 2.0 | Hugging Face, 70 descargas |
| Qwen/Qwen3-4B (base) | 4.022 M | no disponible | BF16 original | Apache 2.0 | Hugging Face |
| Release GGUF Q4_K_M del mismo proyecto | 4.022 M | no disponible | GGUF Q4_K_M | Apache 2.0 | Catálogo de releases de tuneLLM |

La comparación de rendimiento entre estas variantes solo está documentada frente al base BF16 en el cribado del autor; no hay datos de terceros en la información disponible.

## Limitaciones y advertencias

- No es un modelo afinado: no incluye adaptadores LoRA ni entrenamiento de física; las capacidades son las del Qwen3-4B base.
- Los benchmarks se basan en subconjuntos pequeños (128 y 96 ítems) y tests exploratorios sin ajuste; no permiten conclusiones generales sobre la cuantización.
- La receta de carga verificada exige GPU CUDA y versiones concretas de PyTorch, Transformers, bitsandbytes y PEFT; otros entornos pueden no reproducir los resultados.
- No debe aplicarse una segunda cuantización sobre el checkpoint almacenado.
- Riesgo de alucinación y sesgos: propios del modelo base Qwen3-4B; no se documentan evaluaciones específicas en la información disponible.
- Idiomas soportados y longitud de contexto no están detallados en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el autor recalca que es un artefacto de investigación y que las comprobaciones son de serialización, no de capacidad.

## Enlaces

- Hugging Face: https://huggingface.co/RenormalizationTech/Qwen3-4B-tuneLLM-NF4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio del proyecto: https://github.com/RenormalizationTech/tuneLLM
- Resultados y ejemplos: https://github.com/RenormalizationTech/tuneLLM/blob/main/docs/showcase.md
- Reproducción y entorno: https://github.com/RenormalizationTech/tuneLLM/blob/main/docs/reproduce.md
- Métodos y referencias: https://github.com/RenormalizationTech/tuneLLM/blob/main/docs/references.md
- Catálogo de releases: https://github.com/RenormalizationTech/tuneLLM/blob/main/releases/README.md
