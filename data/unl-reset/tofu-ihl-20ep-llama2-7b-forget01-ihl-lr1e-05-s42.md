# unl-reset/tofu-ihl-20ep-llama2-7b-forget01-ihl-lr1e-05-s42

## Resumen

El modelo `unl-reset/tofu-ihl-20ep-llama2-7b-forget01-ihl-lr1e-05-s42` es un derivado de Llama 2 de 7B publicado por el grupo de investigacion unl-reset. Se trata de un checkpoint obtenido tras aplicar una tecnica de "unlearning" (desaprendizaje) sobre el conjunto de datos TOFU, un benchmark academico disenado para evaluar la capacidad de un modelo de olvidar informacion concreta de un autor ficticio sin degradar su rendimiento general. El nombre del repositorio codifica los hiperparametros del experimento: 20 epocas, variante IHL, tasa de aprendizaje 1e-5 y semilla 42, sobre el subconjunto "forget01".

La relevancia de este tipo de artefactos es fundamentalmente investigadora: sirve como referencia reproducible para estudiar tecnicas de machine unlearning, comparar metodologias y auditar hasta que punto un modelo puede eliminar conocimiento especifico. No es un modelo pensado para uso en produccion ni para tareas generales de generacion, sino un objeto de estudio dentro de la linea de investigacion sobre privacidad y control de datos en modelos de lenguaje.

La model card es extremadamente escueta y se limita a declarar que es un derivado de Llama 2, que ha sido "unlearned on TOFU" y a remitir a los ficheros LICENSE.txt y Notice del repositorio. No se aportan detalles sobre la composicion del dataset de entrenamiento, la metodologia exacta de desaprendizaje ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Llama 2) |
| Parametros totales | 6.738.415.616 (~6,74 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 2: 4.096 tokens, segun la arquitectura base) |
| Tipos de cuantizacion | no disponible (el repo contiene pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (Llama 2 esta entrenado principalmente en ingles) |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B: un transformer decoder-only con normalizacion RMSNorm, activacion SwiGLU, atencion multi-cabeza con RoPE y sin sesgos en las capas lineales. El checkpoint parte de los pesos preentrenados de Llama 2 7B y sobre ellos se ha aplicado un proceso de desaprendizaje sobre el conjunto TOFU (Task of Fictitious Unlearning), que contiene pares pregunta-respuesta sobre autores ficticios y se utiliza para medir la capacidad de un modelo de olvidar un subconjunto concreto de datos.

El nombre del repositorio indica que se ha empleado la variante IHL (probablemente una tecnica de regularizacion o preferencia interna, aunque el autor no la describe), durante 20 epocas, con tasa de aprendizaje 1e-5 y semilla 42, sobre el split "forget01" de TOFU. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo fases de RLHF o DPO adicionales. Tampoco se documentan innovaciones tecnicas mas alla del propio procedimiento de unlearning.

## Capacidades

- Generacion de texto autoregresiva, heredada de la base Llama 2 7B.
- Razonamiento basico y respuesta a preguntas en ingles (capacidad residual de Llama 2).
- Generacion de codigo y matematicas a nivel de un modelo de 7B de su generacion.
- Soporte de tool calling: no documentado por el autor; la base Llama 2 no incorpora function calling nativo.
- Soporte de agentes y razonamiento multi-paso: no documentado; no es un objetivo del checkpoint.
- Capacidades multilingues: no documentadas; Llama 2 esta orientado principalmente al ingles.
- Capacidad especial: el proposito del checkpoint es el desaprendizaje selectivo sobre TOFU, no una capacidad funcional adicional.

## Casos de uso

- Investigacion en machine unlearning: servir como checkpoint de referencia para reproducir y comparar experimentos de olvido selectivo sobre TOFU con los hiperparametros declarados (20 epocas, lr 1e-5, semilla 42).
- Auditoria de privacidad: analizar hasta que punto el modelo retiene o ha eliminado la informacion del split "forget01", midiendo la fuga de conocimiento mediante ataques de extraccion.
- Evaluacion de metodologias: comparar la variante IHL con otras tecnicas de unlearning (gradient ascent, KL regularizado, preferencias) usando el mismo punto de partida Llama 2 7B.
- Estudio de degradacion de capacidades: medir la perdida de rendimiento general (perplejidad, MMLU, etc.) tras el desaprendizaje y establecer el trade-off entre olvido y utilidad.
- Reproducibilidad academica: base para replicar resultados en papers de unlearning que empleen TOFU como benchmark.
- Docencia y formacion: ejemplo practico de como se estructura un experimento de unlearning y como se nombran sus artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 13,5 GB solo para pesos, mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: en torno a 7-8 GB; en 4 bits: aproximadamente 4-5 GB.
- GPU recomendadas para FP16: A100 40 GB, H100, L40S o dos RTX 4090 en paralelo; una RTX 4090 de 24 GB es suficiente para FP16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en FP16 y en GPUs de 8-12 GB con cuantizacion 4 u 8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversion a GGUF), Ollama (tras conversion), transformers con accelerate.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unl-reset/tofu-ihl-20ep-llama2-7b-forget01-ihl-lr1e-05-s42 | 6,74 B | no disponible (base Llama 2: 4.096) | Unlearning sobre TOFU | Llama 2 | Hugging Face |
| meta-llama/Llama-2-7b-hf | 6,74 B | 4.096 | Modelo base general | Llama 2 | Hugging Face |
| meta-llama/Llama-2-7b-chat-hf | 6,74 B | 4.096 | Chat alineado | Llama 2 | Hugging Face |
| locuslab/tofu_llama2_7b (checkpoint TOFU de referencia) | 6,74 B | 4.096 | Base para experimentos TOFU | Llama 2 | Hugging Face |

La comparacion con otros checkpoints de unlearning sobre TOFU depende del split y de la tecnica; no se dispone de datos de rendimiento publicados para este checkpoint concreto que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Model card practicamente vacia: no se documenta la metodologia IHL, el dataset exacto ni los resultados de evaluacion, lo que dificulta la reproducibilidad.
- Riesgo de alucinacion: heredado de Llama 2 7B; no se ha evaluado el efecto del desaprendizaje sobre la factualidad.
- El desaprendizaje puede no ser robusto: estudios previos muestran que tecnicas de unlearning son vulnerables a ataques de re-aprendizaje o extraccion; no hay evidencia en contrario para este checkpoint.
- Sesgos: no evaluados; Llama 2 presenta sesgos conocidos de genero, raza y religion que este proceso no aborda.
- Limitaciones de idioma: Llama 2 esta orientado al ingles; no se documenta soporte multilingue.
- Restricciones de licencia: la Llama 2 Community License impone condiciones de uso comercial (umbral de 700 millones de usuarios mensuales, atribucion, restricciones de uso aceptable); debe revisarse LICENSE.txt y Notice del repositorio.
- No apto para produccion: es un artefacto de investigacion sin garantias de calidad, seguridad ni soporte.
- Fecha de creacion futura en los metadatos (2026-12-06): conviene verificar la integridad y procedencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/unl-reset/tofu-ihl-20ep-llama2-7b-forget01-ihl-lr1e-05-s42
- Paper TOFU (Task of Fictitious Unlearning): https://arxiv.org/abs/2401.06121
- Repositorio TOFU (locuslab): https://github.com/locuslab/tofu
- Llama 2 (Meta): https://ai.meta.com/llama/
- Licencia Llama 2: https://ai.meta.com/llama/license/
