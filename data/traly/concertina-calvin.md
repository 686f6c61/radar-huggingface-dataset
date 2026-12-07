# Traly/concertina-calvin

## Resumen

Concertina CALVIN es un checkpoint de política robótica del modelo Concertina, presentado por Chengcheng Wang, Wei He, Wenhao Li, Hongguang Li, Kai Han, Jianyuan Guo y Chang Xu en el artículo "Concertina: Embodying Manipulation and Cognition in One Diffusion Vision-Language Model" (arXiv:2611.07513, 2026). Se trata de un modelo visión-lenguaje-acción (VLA) que unifica razonamiento cognitivo y control de manipulación en un único modelo de difusión construido sobre el backbone de un VLM denominado Bard-VL. Esta ficha concreta es el ajuste fino sobre la partición de entrenamiento ABC del benchmark CALVIN, evaluado en la partición D.

El modelo parte del checkpoint preentrenado Traly/concertina-pretrain-90k y se especializa en el escenario de manipulación robótica CALVIN, donde un brazo simulado debe ejecutar cadenas de instrucciones de lenguaje natural en un entorno de escritorio. Su relevancia radica en que combina percepción visual, comprensión del lenguaje y generación de acciones motoras en un solo modelo de 4.450 millones de parámetros, con licencia MIT, lo que facilita su uso tanto académico como comercial.

La ficha está pensada para investigadores en robótica y aprendizaje por imitación que necesiten evaluar rápidamente la idoneidad del checkpoint, sus requisitos de hardware y su rendimiento declarado en CALVIN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) de difusión sobre backbone VLM Bard-VL |
| Parametros totales | 4.447.963.669 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16); no se documentan variantes GGUF/AWQ/GPTQ |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (bf16) empaquetado como directorio de política LeRobot |

## Arquitectura y entrenamiento

Concertina es un modelo de difusión visión-lenguaje-acción que integra un backbone VLM (Bard-VL, con su configuración, tokenizador y procesador de imágenes incluidos en el subdirectorio `backbone/`) con cabezas de acción entrenadas para producir comandos motores. El checkpoint se distribuye como un directorio de política LeRobot autocontenido con tipo de política `concertina`: `config.json`, `model.safetensors` en bf16, los preprocesadores y posprocesadores guardados y los ficheros de configuración del backbone. Todos los pesos residen en `model.safetensors`.

El ajuste fino se realizó sobre el dataset Traly/calvin_abc_d-lerobot durante 5.000 actualizaciones con 1.536 muestras por actualización (8 GPUs con batch size 192 por GPU). Durante el entrenamiento se congelaron las cabezas de acción y las capas 0-1 del modelo de lenguaje. La configuración de entrenamiento está en `configs/train/calvin.yaml` y la de evaluación en `configs/eval/calvin_abc_d.yaml`. No se detallan en la información disponible el número total de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de acciones de manipulación robótica a partir de observaciones visuales e instrucciones en lenguaje natural.
- Comprensión de lenguaje natural para interpretar cadenas de instrucciones secuenciales en el entorno CALVIN.
- Percepción visual mediante el backbone Bard-VL (procesador de imágenes incluido en el repositorio).
- Ejecución de tareas de manipulación de largo horizonte (cadenas de hasta cinco subtareas en CALVIN).
- Integración nativa con el ecosistema LeRobot para entrenamiento, evaluación y despliegue de políticas.
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso, audio ni modo de razonamiento explícito.

## Casos de uso

- Evaluación de referencia en CALVIN: el checkpoint permite reproducir el resultado del artículo (longitud media 4.142 sobre 1.000 secuencias) mediante el comando `concertina-eval`, útil para comparar nuevas propuestas contra una línea base publicada.
- Investigación en aprendizaje por imitación: sirve como punto de partida para experimentos de ajuste fino sobre otras particiones o entornos, dado que el repositorio incluye configuraciones de entrenamiento y evaluación reproducibles.
- Desarrollo de políticas de manipulación en simulación: el modelo genera comandos motores directamente desde imágenes e instrucciones, lo que permite prototipar tareas de escritorio en el simulador CALVIN antes de transferir a un entorno real.
- Benchmarking de modelos VLA: al estar empaquetado como política LeRobot autocontenida, se puede integrar en pipelines de evaluación comparativa junto con otras políticas del ecosistema.
- Estudio de unificación cognición-manipulación: el artículo propone un único modelo de difusión para razonamiento y control, por lo que el checkpoint es adecuado para analizar el equilibrio entre ambas capacidades.
- Base para despliegue en robótica con requisitos de licencia permisiva: la licencia MIT permite uso comercial y modificación, lo que facilita su incorporación en productos o servicios que requieran un VLA de código abierto.

## Benchmarks y rendimiento

El único resultado publicado en la información disponible es la longitud media de secuencia en CALVIN (partición D, 1.000 secuencias de evaluación, cuatro workers reclamando secuencias dinámicamente):

| Benchmark | Metrica | Resultado |
|---|---|---|
| CALVIN ABC -> D | Longitud media de secuencia | 4.142 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparativas numéricas con otros modelos VLA.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9 GB solo para los pesos (4.450 millones de parámetros x 2 bytes), más overhead de activaciones y del procesador de imágenes; se recomienda al menos 16-24 GB para evaluar con comodidad.
- GPU recomendadas: A100 o H100 para evaluación por lotes y entrenamiento; RTX 4090 (24 GB) es viable para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090 y modelos con 24 GB o más; en GPUs de 16 GB puede requerir cuantización, aunque no se documentan formatos cuantizados.
- Opciones de despliegue: el flujo oficial es la herramienta `concertina-eval` del repositorio lose4578/Concertina, integrada con LeRobot. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, dado que es una política robótica y no un modelo de chat.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos numéricos de modelos comparables de la misma categoría (VLA para CALVIN) que permitan una comparación rigurosa de parámetros, contexto y rendimiento. Se indica, por tanto, "no disponible". Como referencia cualitativa, la familia Concertina incluye el checkpoint preentrenado Traly/concertina-pretrain-90k del que deriva este ajuste, y el artículo original puede contener comparativas con otras políticas VLA, pero esos datos no se incluyen en la información disponible.

## Limitaciones y advertencias

- El checkpoint está especializado en el entorno CALVIN (simulación de escritorio); no se garantiza su transferencia a robots reales ni a otros dominios sin ajuste fino adicional.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado sobre un dataset concreto de simulación, puede heredar los sesgos de distribución de dicho dataset.
- Riesgo de alucinación: no aplica en el sentido de generación de texto libre, pero el modelo puede producir acciones incoherentes fuera de la distribución de entrenamiento.
- Limitaciones de idioma: no se especifican los idiomas soportados; las instrucciones de CALVIN están en inglés, por lo que el rendimiento en otros idiomas es desconocido.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificación con atribución; conviene revisar las licencias del backbone Bard-VL y del dataset subyacente.
- Para producción: la evaluación declarada se realizó en simulación con workers dinámicos; el rendimiento en despliegues reales puede diferir y requiere validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/Traly/concertina-calvin
- Modelo base: https://huggingface.co/Traly/concertina-pretrain-90k
- Dataset: https://huggingface.co/datasets/Traly/calvin_abc_d-lerobot
- Página del proyecto: https://concertina.traly.org/
- Artículo arXiv: https://arxiv.org/abs/2611.07513
- Repositorio GitHub: https://github.com/lose4578/Concertina
- Colección en Hugging Face: https://huggingface.co/collections/Traly/concertina
