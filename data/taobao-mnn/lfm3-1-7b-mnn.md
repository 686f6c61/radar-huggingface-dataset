# taobao-mnn/LFM3-1.7B-MNN

## Resumen

LFM3-1.7B-MNN es la versión cuantizada y empaquetada para MNN del modelo LiquidAI/LFM3-1.7B, un modelo de lenguaje de 1.700 millones de parámetros desarrollado por Liquid AI y orientado a generación de texto conversacional. Este repositorio, publicado por el equipo taobao-mnn (vinculado a Alibaba), no introduce pesos nuevos: su valor está en ofrecer los pesos originales convertidos a INT4 mediante HQQ (Half-Quadratic Quantization) con grupo de 64 y escalas en FP16, en el formato propietario de MNN (`llm.mnn` y `llm.mnn.weight`), listo para inferencia en CPU y Apple Silicon (Metal).

El modelo base pertenece a la familia LFM3 de Liquid AI, sucesora de la serie LFM2, y está pensado para despliegue en entornos con recursos limitados: conversación multi-turno, asistentes integrados y aplicaciones de borde. La cuantización a INT4 reduce el peso del repositorio a aproximadamente 1 GB, lo que permite ejecutarlo en portátiles y dispositivos sin GPU dedicada.

Su relevancia actual radica en la combinación de un modelo compacto de una familia reciente con un runtime optimizado para CPU (MNN), lo que facilita la integración en aplicaciones móviles y de escritorio. La información pública disponible sobre esta conversión es escasa: la model card se limita a documentar el proceso de cuantización, la compilación de MNN y una prueba de humo de generación de texto en macOS Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3 de Liquid AI; la model card no detalla la arquitectura interna) |
| Parametros totales | 1.700 millones (1.7B, segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HQQ INT4, grupo de 64, escalas FP16 (pesos de lenguaje, cabeza de salida y embeddings compartidos) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0); uso comercial sujeto a la seccion 5 de la licencia |
| Formato de pesos | MNN (`llm.mnn`, `llm.mnn.weight`), tokenizer `tokenizer.mtok`, configuracion `config.json` / `llm_config.json` |

## Arquitectura y entrenamiento

La model card de este repositorio no describe la arquitectura del modelo base ni sus datos de entrenamiento; únicamente documenta el proceso de conversión y cuantización. El modelo original es LiquidAI/LFM3-1.7B, de la familia LFM3 de Liquid AI, pero los detalles sobre tipo de transformer, composición del dataset, número de tokens de entrenamiento o técnicas de alineación (RLHF/DPO) no están disponibles en la información proporcionada.

La innovación técnica documentada en este repositorio es la cuantización HQQ a INT4 con grupo de 64 y escalas en FP16, aplicada a los pesos del modelo de lenguaje, la cabeza de salida y los embeddings compartidos. El paquete se distribuye con una configuración de ejecución por defecto orientada a CPU (4 hilos, `precision=low`, `memory=low`) y soporta backend Metal en Apple Silicon mediante `-DMNN_METAL=ON` y el ajuste `backend_type: metal` en `config.json`. La compilación requiere una versión concreta de MNN (commit `5085d56221b939b8fd5e52885d2a4f295c6bbcc6`) con `MNN_BUILD_LLM=ON`, `MNN_LOW_MEMORY=ON` y `MNN_SUPPORT_TRANSFORMER_FUSE=ON`.

## Capacidades

- Generación de texto conversacional: el modelo está descrito como un modelo de diálogo por texto (entrada y salida textual).
- Inferencia en CPU: la configuración por defecto está pensada para ejecución en CPU con 4 hilos y modos de baja precisión y bajo consumo de memoria.
- Aceleración en Apple Silicon: soporte de backend Metal para GPUs integradas de Apple.
- Despliegue en dispositivos de borde: el tamaño cuantizado (~1 GB) permite integrarlo en aplicaciones de escritorio y móviles a través de MNN.
- Capacidades adicionales (tool calling, agentes, visión, audio, modo de razonamiento, multilingüismo): no disponibles en la información proporcionada.

## Casos de uso

- Asistentes conversacionales en aplicaciones de escritorio: el modelo puede gestionar diálogos de texto integrado mediante MNN en un portátil sin GPU dedicada, gracias a su tamaño INT4 de aproximadamente 1 GB y a la configuración de CPU de bajo consumo.
- Chatbot embebido en aplicaciones móviles: MNN está diseñado para despliegue en dispositivos, y este paquete incluye tokenizer y configuración listos para integrarse en apps Android/iOS mediante el runtime de Alibaba.
- Prototipado rápido en Apple Silicon: con el backend Metal y la compilación indicada, se puede validar un flujo de generación de texto en un Mac sin infraestructura de servidor.
- Pruebas de concepto de generación de texto en entornos con memoria limitada: la cuantización HQQ INT4 y los modos `memory=low` permiten ejecutar el modelo en máquinas modestas para evaluar su calidad antes de invertir en el modelo original en FP16.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la degradación de calidad de HQQ INT4 frente al modelo LiquidAI/LFM3-1.7B original en tareas de conversación.
- Integración en herramientas de línea de comandos: el binario `llm_demo` de MNN permite lanzar inferencias desde scripts con un fichero de prompt, útil para automatizaciones sencillas de generación de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta una prueba de humo de generación de texto superada en macOS Apple Silicon el 2026-11-17, tanto en CPU como en Metal, sin métricas de calidad ni de latencia.

## Requisitos de hardware

- VRAM estimada: no aplica para el modo CPU; el repositorio ocupa aproximadamente 1 GB en disco con pesos INT4.
- GPU recomendadas: no disponibles; la model card solo valida CPU y Metal en Apple Silicon.
- GPU de consumo: no se documenta soporte de CUDA ni de GPUs NVIDIA en esta conversión; el backend validado es Metal en Apple Silicon.
- Opciones de despliegue: runtime MNN (compilación propia con `MNN_BUILD_LLM=ON`), binario `llm_demo`, integración vía MNN-LLM; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se confirma que la generación de texto funciona en CPU y Metal sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-MNN (este) | 1.7B | no disponible | HQQ INT4 (MNN) | LFM Open License v1.0 | Hugging Face, ModelScope |
| LiquidAI/LFM3-1.7B | 1.7B | no disponible | FP16 (original) | LFM Open License v1.0 | Hugging Face |
| Otros modelos de ~1-2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de rendimiento ni especificaciones de contexto que permitan una comparación cuantitativa con alternativas de la misma categoría. La única comparación posible es con el modelo base sin cuantizar, del que este repositorio es una conversión INT4 para MNN.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad del modelo base.
- No se especifican los idiomas soportados; no se puede asumir cobertura multilingüe sin verificación.
- No se indica la longitud de contexto del modelo base, lo que impide planificar aplicaciones con ventanas largas.
- La cuantización HQQ INT4 puede degradar la calidad respecto al modelo original en FP16; no se han publicado métricas que cuantifiquen esa pérdida.
- El uso comercial está sujeto a la sección 5 de la LFM Open License v1.0; es necesario revisar el texto completo de la licencia antes de desplegar en producción.
- El formato de pesos es específico de MNN; no es directamente compatible con vLLM, llama.cpp u otros runtimes sin conversión adicional.
- La compilación requiere un commit concreto de MNN y flags específicos; versiones distintas del runtime pueden no cargar el modelo.
- Solo se ha validado en macOS Apple Silicon (CPU y Metal); no hay evidencia publicada de funcionamiento en otras plataformas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/taobao-mnn/LFM3-1.7B-MNN
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio MNN (Alibaba): https://github.com/alibaba/MNN
- Documentación MNN-LLM: https://mnn-docs.readthedocs.io/en/latest/transformers/llm.html
- ModelScope: https://modelscope.cn/models/MNN/LFM3-1.7B-MNN
- Licencia LFM Open License v1.0: incluida en el repositorio como `LICENSE`
