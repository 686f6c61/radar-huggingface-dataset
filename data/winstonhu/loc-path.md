# WinstonHu/LoC-Path

## Resumen

LoC-Path es un adaptador multimodal para comprensión de patología de diapositiva completa (whole-slide imaging, WSI) que se apoya en el modelo de lenguaje Qwen2.5-7B-Instruct como backbone. Lo desarrolla WinstonHu y se publica como pesos preentrenados que combinan un módulo visual basado en un resampler de 128 latentes con un adaptador LoRA de rango 128 sobre el modelo lingüístico. El modelo no procesa imágenes en bruto: trabaja sobre características CONCH-v1 preextraídas de las diapositivas, que se comprimen y enrutan hacia 96 latentes visuales para responder preguntas en formato de respuesta visual a preguntas (VQA) sobre tejidos.

El problema que aborda es la compresión eficiente de la información visual procedente de diapositivas de patología, que pueden contener decenas de miles de parches y no caben directamente en la ventana de contexto de un LLM. LoC-Path reduce esa información a un conjunto compacto de latentes antes de pasarla al backbone lingüístico, lo que permite razonamiento multimodal sobre WSI con un coste de contexto manejable. Es relevante ahora porque la patología computacional multimodal está pasando de clasificación de parches a preguntas abiertas sobre la diapositiva completa, y este tipo de adaptadores ligeros permite reutilizar LLMs de 7B ya disponibles en lugar de entrenar modelos multimodales completos.

La ficha se basa únicamente en la información publicada en el repositorio de Hugging Face y en la model card; no se han publicado resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Resampler visual de 128 latentes (L=128) con enrutado a 96 latentes visuales (M=96) para CARA, acoplado a Qwen2.5-7B-Instruct mediante LoRA de rango 128 |
| Parametros totales | No disponible (el repo pesa 1,7 GB en FP16; el backbone Qwen2.5-7B se descarga aparte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende de la ventana de Qwen2.5-7B-Instruct; la model card no la especifica) |
| Tipos de cuantizacion | No disponible (los checkpoints se consolidan en FP16; no se documentan cuantizaciones GGUF ni INT8/INT4) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch `state_dict` en FP16 (`checkpoints/mae.pth`, `checkpoints/stage1.pth`, `checkpoints/stage2.pth`) |

## Arquitectura y entrenamiento

LoC-Path es un adaptador multimodal sobre Qwen2.5-7B-Instruct. La parte visual consume características CONCH-v1 preextraídas de la diapositiva y las comprime mediante un resampler de 128 consultas latentes (L=128); después, un mecanismo de enrutado selecciona 96 latentes visuales (M=96) que se inyectan en el backbone lingüístico. El backbone se adapta con LoRA de rango 128. El entrenamiento se organiza en tres etapas: un preentrenamiento MAE dedicado de 128 latentes (100.000 iteraciones, con decodificador de reconstrucción), una etapa 1 de alineación con informes (3.615 iteraciones) y una etapa 2 que añade el LoRA de Qwen (20.480 iteraciones). Los checkpoints exportados son diccionarios PyTorch con `state_dict` solo de tensores, consolidados en FP16 mediante el cargador ZeRO del repositorio; los módulos visuales congelados que faltaban en guardados históricos de ZeRO se recuperan de sus fuentes MAE/etapa 1.

Los pesos de Qwen base se descargan por separado desde Qwen/Qwen2.5-7B-Instruct, y los pesos de CONCH se obtienen aparte al extraer nuevas características. El repositorio distribuye los módulos visuales entrenados y el LoRA, pero no los activos originales de imagen/informe ni los estados de optimizador y scheduler. Para inferencia en etapa 2 solo se necesita `stage2.pth`, su configuración correspondiente, el modelo base Qwen y las características. El repositorio incluye un manifiesto de modelo con recuentos de tensores, tamaños y hashes SHA256, y un resumen de validación con comprobaciones de configuración y pesos y pruebas de ejecución.

## Capacidades

- Respuesta visual a preguntas (VQA) sobre diapositivas de patología de diapositiva completa a partir de características CONCH-v1 preextraídas.
- Comprensión de diapositivas completas mediante compresión a latentes visuales, sin necesidad de introducir todos los parches en el contexto.
- Generación de texto en inglés condicionada a las características visuales de la diapositiva.
- Integración con el backbone Qwen2.5-7B-Instruct, que aporta las capacidades lingüísticas y de razonamiento del modelo base.
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado en la model card.
- Capacidades multilingües: solo inglés según la model card.
- Modo de pensamiento (etiquetas think): no documentado en la model card.
- Visión: sí, pero exclusivamente sobre características CONCH-v1 preextraídas, no sobre imágenes en bruto.

## Casos de uso

- Investigación en patología computacional: el modelo permite formular preguntas abiertas sobre diapositivas WSI usando características CONCH-v1 ya extraídas, lo que encaja en flujos de investigación donde ya se dispone de un extractor de características y se quiere añadir razonamiento lingüístico sin entrenar un modelo multimodal completo.
- Evaluación comparativa en WSI-Bench y BCNB: la model card documenta scripts de prueba para ambos conjuntos, de modo que el modelo se puede usar como línea base reproducible en experimentos de VQA sobre diapositivas completas.
- Preguntas y respuestas sobre informes de patología: la etapa 1 se entrenó para alineación con informes, por lo que el modelo puede emplearse para generar respuestas textuales alineadas con descripciones clínicas a partir de las características visuales.
- Prototipado de asistentes de diagnóstico asistido por ordenador: con el backbone Qwen2.5-7B-Instruct y el LoRA de rango 128, se puede montar un prototipo de asistente que responda preguntas sobre una diapositiva concreta en un entorno de investigación, siempre que se respeten los términos de los datos y de CONCH.
- Extracción de información estructurada de diapositivas: el modelo puede responder preguntas concretas sobre regiones o hallazgos representados en las características, útil para tareas de anotación asistida en investigación.
- Inicialización para entrenamiento posterior: los checkpoints de etapa 1 y etapa 2 sirven como inicialización para nuevos entrenamientos (con `LOCPATH_RESAMPLER_CKPT` y `LOCPATH_STAGE2_PRETRAINED_PTH`), lo que permite adaptar LoC-Path a otros conjuntos de datos de patología sin partir de cero.
- Despliegue de bajo coste en investigación: al ser un adaptador sobre un LLM de 7B con LoRA de rango 128, el coste de almacenamiento y de adaptación es menor que el de un modelo multimodal entrenado de extremo a extremo, lo que facilita su uso en laboratorios con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las pruebas de ejecución realizadas sobre WSI-Bench y BCNB son comprobaciones de ejecución y no una reproducción completa de métricas de benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repo de pesos ocupa 1,7 GB en FP16 y el backbone Qwen2.5-7B-Instruct se descarga aparte; el consumo real depende de la carga del backbone y del tamaño de las características de entrada.
- GPU recomendadas: no especificadas en la model card. Los scripts de prueba usan `CUDA_VISIBLE_DEVICES=0` y `NPROC_PER_NODE=1`, lo que indica ejecución en una sola GPU.
- Cabe en GPU de consumo: no disponible; no se documenta compatibilidad con GPU de consumo ni cuantizaciones que la faciliten.
- Opciones de despliegue: el flujo documentado es el paquete de código LoC-Path con `uv run --locked` y los scripts `scripts/test_vis_adapter.sh`, `scripts/train_resampler_pretrain.sh`, `scripts/train_stage1.sh` y `scripts/train_stage2.sh`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros modelos de patología multimodal ni con otros adaptadores sobre Qwen2.5-7B-Instruct.

## Limitaciones y advertencias

- El modelo solo procesa características CONCH-v1 preextraídas; no acepta imágenes en bruto, por lo que requiere un paso previo de extracción de características con CONCH.
- Solo soporta inglés según la model card.
- No se han publicado métricas de benchmark; las comprobaciones de validación son de ejecución y carga de pesos, no de rendimiento clínico.
- Los términos de uso de los datos y del extractor CONCH se documentan por separado en el repositorio de datos y aplican a esos activos, no solo a los pesos de LoC-Path.
- El repositorio no incluye los activos originales de imagen/informe ni los estados de optimizador y scheduler; los checkpoints son pesos de inicialización e inferencia, no una reanudación completa del entrenamiento.
- Uso previsto: investigación en patología computacional; no se documenta validación clínica ni uso diagnóstico.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo basado en LLM, puede generar respuestas plausibles pero incorrectas sobre hallazgos no presentes en las características.
- Sesgos conocidos: no documentados en la model card.
- Restricciones de licencia: los pesos se publican bajo Apache-2.0, pero se debe atribuir el proyecto LoC-Path y el modelo base Qwen; los términos de datos y CONCH aplican por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WinstonHu/LoC-Path
- Paper: https://huggingface.co/papers/2512.05391
- Código: https://github.com/WinstonHuTiger/loc_path
- Datos: https://huggingface.co/datasets/WinstonHu/LoC-Path-Data/tree/v1.0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
