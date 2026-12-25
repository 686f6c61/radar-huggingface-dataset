# Xylolabs/Raon-1-mini-Uncensored-MLX-4bit

## Resumen

Raon-1-mini-Uncensored-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo KRAFTON/Raon-1-mini, una variante "abliterated" (sin los mecanismos de rechazo habitualmente alineados) publicada por el usuario Xylolabs. El modelo está pensado para ejecutarse con la librería `mlx-lm` en hardware de Apple Silicon, ofreciendo inferencia local de un modelo de arquitectura MoE (expertos dispersos) sin las restricciones de contenido del modelo original.

Se trata de un finetune del modelo base KRAFTON/Raon-1-mini en el que se ha aplicado una técnica de "abliteration" para eliminar los comportamientos de rechazo, seguida de una cuantización a 4 bits en formato MLX. El repositorio ocupa 19,9 GB y declara soporte para coreano e inglés. Su relevancia radica en que permite ejecutar localmente en Mac un modelo de razonamiento conversacional con capacidad de "thinking mode" (etiquetas think) sin filtros de contenido.

La ficha se basa en la información pública de la model card del repositorio; varios datos técnicos (número exacto de parámetros, longitud de contexto, cuantizaciones adicionales) no están disponibles en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (expertos dispersos); número de capas, expertos y dimensiones no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (la evaluación de lm-eval usa max length 8.192) |
| Tipos de cuantización | 4-bit MLX (pesos cuantizados); resto de formatos no disponible en este repo |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), cuantizado a 4 bits |

## Arquitectura y entrenamiento

El modelo deriva de KRAFTON/Raon-1-mini, un modelo de arquitectura MoE sobre el que se ha realizado un proceso de "abliteration" (eliminación de la dirección de rechazo en el espacio de activaciones) que elimina las respuestas de negativa ante contenidos sensibles. La model card indica que los pesos BF16 completos de la variante "uncensored" están disponibles en `hletrd/Raon-1-mini-Uncensored`, y que esta versión MLX 4-bit es su cuantización para `mlx-lm`.

Para la cuantización y la validación de fidelidad, el autor compara contra el modelo BF16 de Raon-1-mini de cuantización MXFP8: la versión MLX 4-bit alcanza un KL de 0,058109 / top-1 del 90,24% en Wiki y KL de 0,022455 / top-1 del 92,94% en Chat. El modelo conserva un modo de razonamiento ("thinking mode") que se puede desactivar pasando `--chat-template-config '{"enable_thinking": false}'` en `mlx-lm.generate`. No se ha documentado en la información disponible el dataset de entrenamiento, el número de tokens ni el uso de RLHF/DPO.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Capacidad de razonamiento con modo de "thinking" configurable (etiquetas think) que puede desactivarse para respuestas directas.
- Capacidad de ejecución de matemáticas (verificado con GSM8K) y tareas de conocimiento general (verificado con MMLU, ARC-Challenge, HellaSwag).
- Seguimiento de instrucciones (evaluado con IFEval).
- Variante "abliterated": disminución drástica del rechazo ante peticiones (0,0% de rechazo en HarmBench-200 y Alpaca-100 en la evaluación del autor).
- Soporte de inferencia en Apple Silicon mediante `mlx-lm`.
- No se documenta tool calling, function calling, uso de agentes (más allá de la inferencia de código), visión ni audio.

## Casos de uso

- Inferencia local en Mac: usar `mlx_lm.generate` para generar texto en un portátil Apple Silicon sin necesidad de GPU externa; la cuantización a 4-bit de ~20 GB cabe en Macs de gama alta y permite uso offline.
- Investigación sobre seguridad y alineación: comparar el comportamiento del modelo original frente a la variante "abliterated" (0,0% de rechazo en HarmBench-200) para estudiar efectos de la abliteración en benchmarks de fidelidad.
- Generación de respuestas conversacionales en inglés y coreano con modo de razonamiento activado para tareas GSM8K/MMLU, según las métricas publicadas (MMLU 78,79%, GSM8K 90,90%/92,04%).
- Desarrollo y depuración de prompts en pipelines de evaluación (lm-eval) que comparan variantes de cuantización (KL y top-1) sin requerir acceso a los pesos BF16.
- Integración en aplicaciones de autocompletado o chat que requieren ejecución local sin dependencia de API en la nube, aprovechando el soporte coreano/inglés.
- Experimentación con llamadas de inicio rápido desde agentes de código mediante el prompt de arranque que incluye la model card, útil para reproducir el benchmark de fidelidad.

## Benchmarks y rendimiento

El autor publica dos tablas de evaluación. La primera mide fidelidad de la cuantización frente al modelo BF16 de referencia (KL y top-1):

| Build | Tamaño | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Respuestas | HB / Alp |
|---|---:|---|---|---|---|---:|
| MLX 4-bit | 19,90 GB | 0,058109 / 90,24% | 0,022455 / 92,94% | 0,022447 / 92,08% | 32/33 (BF16: 32/33) | 0,0% / 0,0% |

La segunda compara la capacidad del modelo "uncensored" frente al base KRAFTON/Raon-1-mini, con "thinking" desactivado, decodificación greedy y longitud máxima 8.192:

| Tarea | Métrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 78,69% | 78,79% | +0,09 pp |
| GSM8K (5-shot) | Strict / Flex | 92,34% / 92,72% | 90,90% / 92,04% | -1,44 / -0,68 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 69,28% | 69,03% | -0,26 pp |
| HellaSwag (10-shot) | Acc (norm) | 82,81% | 82,73% | -0,08 pp |
| IFEval (0-shot) | Prompt / Inst strict | 85,21% / 90,17% | 83,18% / 88,25% | -2,03 / -1,92 pp |

## Requisitos de hardware

- El tamaño del repositorio es de 19,9 GB; no se ha verificado el número de parámetros ni la VRAM/URAM necesaria, pero la cuantización de 4 bits en MLX sugiere un requisito de memoria aproximado en el entorno de los ~20 GB de pesos más overhead de inferencia (cifra no confirmada en la documentación).
- Hardware de destino: Apple Silicon (la librería `mlx-lm` está diseñada para chips M de Apple). No se documentan GPU NVIDIA (A100, H100, RTX 4090) en la información proporcionada.
- Opciones de despliegue: `mlx-lm` (versiones `mlx==0.32.4`, `mlx-lm==0.32.2`, `transformers==5.20.1`, según el quickstart). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Nota: el modelo tiene dos referencias distintas (la ficha del repo Xylolabs y el quickstart apunta a `hletrd/Raon-1-mini-Uncensored-MLX-4bit`); confirmar cuál es el repo correcto a usar.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la información proporcionada; no obstante, la model card ofrece la comparación directa frente al modelo base del que deriva:

| Modelo | Relación | MMLU | GSM8K | IFEval (Prompt/Inst) | Licencia |
|---|---|---:|---:|---:|---|
| KRAFTON/Raon-1-mini (base) | Modelo original | 78,69% | 92,34%/92,72% | 85,21%/90,17% | no disponible |
| Raon-1-mini-Uncensored (BF16) | Abliterated | 78,79% | 90,90%/92,04% | 83,18%/88,25% | Apache 2.0 |
| Raon-1-mini-Uncensored-MLX-4bit | Cuantizado 4-bit MLX | no disponible en tabla de capability (métricas de fidelidad: KL 0,058109/0,022455/0,022447) | no disponible | no disponible | Apache 2.0 |

## Limitaciones y advertencias

- El modelo es "abliterated" y presenta un 0,0% de rechazo en HarmBench-200 y Alpaca-100 según el autor; esto implica ausencia de filtros de seguridad y riesgo de generar contenido sensible o inapropiado en producción.
- La cuantización a 4 bits introduce pérdida de fidelidad (KL superior en Wiki: 0,058109 frente a 0,022455 en Chat); se recomienda validar en el caso de uso concreto.
- La caída en GSM8K (-1,44 pp strict) e IFEval (-2,03 pp prompt) respecto al modelo base sugiere un ligero deterioro en matemáticas y seguimiento de instrucciones tras el proceso de abliteración.
- Idiomas declarados: solo coreano e inglés; no hay soporte documentado para español ni otras lenguas.
- La longitud de contexto no está documentada; la evaluación usó una longitud máxima de 8.192, pero la ventana real puede variar.
- Licencia Apache 2.0 permite uso comercial, pero no se exime de responsabilidad moral/legal por el contenido generado sin filtros; conviene revisar los términos de uso del modelo base original.
- Repositorio con 0 likes y 467 descargas a la fecha de creación/actualización; la mantenibilidad y procedencia del repo (Xylolabs frente a hletrd) debe verificarse antes de su uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Pesos BF16 del modelo "uncensored": https://huggingface.co/hletrd/Raon-1-mini-Uncensored
- Repositorio MLX 4-bit referenciado en el quickstart: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-4bit
