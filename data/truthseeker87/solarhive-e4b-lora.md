# Truthseeker87/solarhive-e4b-lora

## Resumen

SolarHive E4B es un adaptador LoRA de ajuste fino sobre el modelo base multimodal google/gemma-4-E4B-it, desarrollado por el usuario Truthseeker87 en el contexto del hackathon Gemma 4 Good (Google DeepMind x Kaggle). El adaptador está especializado en el dominio de la energía solar comunitaria y en el enrutamiento de llamadas a funciones (function calling) para herramientas relacionadas con ese sector. Se distribuye únicamente como pesos de adaptador (unos 165 MB en `adapter_model.safetensors`), que deben aplicarse en tiempo de ejecución sobre el modelo base mediante las utilidades de Unsloth.

El modelo base Gemma 4 E4B es un transformer denso con atención y mezcla de expertos ligera (PLE), de aproximadamente 8.000 millones de parámetros totales y unos 4.500 millones efectivos, con codificador de visión de unos 150 millones de parámetros. El ajuste fino se realizó sobre 1.727 ejemplos (1.713 de texto y 14 con imagen) con rango LoRA 16, alpha 16 y módulos lineales completos, en BF16 y durante unos 420 segundos en una GPU RTX PRO 6000 Blackwell.

La relevancia de este artefacto radica en que es el punto de partida canónico de la familia SolarHive E4B: a partir de él se derivan los safetensors fusionados (unos 16 GB) y los GGUF cuantizados (Q4_K_M de 5,34 GB) para despliegue en portátiles de 16 GB. Es, por tanto, la referencia para quien quiera reproducir el ajuste, extenderlo con más datos o auditar la receta de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con PLE (modelo base Gemma 4 E4B) + adaptador LoRA |
| Parametros totales | Aproximadamente 8.000 millones (modelo base); adaptador de unos 165 MB |
| Parametros activos | No aplica (no es MoE); el modelo base declara 4.500 millones efectivos |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | El adaptador se distribuye en BF16; los derivados incluyen Q4_K_M (GGUF) y BF16 fusionado |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT para los archivos SolarHive; Apache 2.0 para el modelo base Gemma 4 |
| Formato de pesos | safetensors (adaptador PEFT); derivados en safetensors fusionado y GGUF |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer denso con PLE del modelo Gemma 4 E4B, que incorpora un codificador de visión de aproximadamente 150 millones de parámetros. El ajuste fino emplea LoRA con rango 16, alpha 16, dropout 0, sin sesgos y con `target_modules="all-linear"`. La torre de visión permanece congelada (`finetune_vision_layers=False`), mientras que se entrenan las capas de lenguaje, atención y MLP. Se usa enmascaramiento de pérdida `train_on_responses_only` (solo se calcula la pérdida sobre las respuestas del asistente), optimizador con tasa de aprendizaje 2e-4, scheduler coseno y checkpointing de gradientes optimizado por Unsloth.

Los datos de entrenamiento provienen del dataset `Truthseeker87/solarhive-community-solar-multimodal`, con 1.727 ejemplos (1.713 de texto y 14 con imagen). El ajuste es fundamentalmente de texto; las capacidades de VQA en inferencia se apoyan en el codificador de visión del modelo base, que no se modifica. La pérdida convergió a 0,9218 (media móvil de las últimas 20 iteraciones) en unos 420 segundos sobre una GPU RTX PRO 6000 Blackwell de 102 GB en Google Colab Pro. No se documenta en la información disponible el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles sobre el dominio de energia solar comunitaria.
- Enrutamiento de llamadas a funciones (function calling) para herramientas del sector energetico.
- Razonamiento multimodal de imagen a texto (image-text-to-text) heredado del codificador de vision del modelo base.
- Capacidad de vision para preguntas y respuestas sobre imagenes (VQA) en inferencia, con la torre de vision sin ajustar.
- Soporte de conversaciones multi-turno.
- Capacidad de audio en el artefacto GGUF derivado (companero `mmproj-BF16.gguf`), segun la model card.
- Capacidad de extenderse con nuevos datos de entrenamiento al ser un adaptador reutilizable.

## Casos de uso

- Asistente de atencion al cliente para instaladores solares: el modelo enruta consultas a funciones de calculo de produccion, subvenciones o estado de instalacion, aprovechando su ajuste especifico en function calling para el sector.
- Consulta de documentacion tecnica de paneles e inversores: el adaptador responde en ingles sobre conceptos del dominio y puede integrarse en un chatbot de soporte para tecnicos.
- Analisis de imagenes de instalaciones: mediante la torre de vision del modelo base, permite preguntar por el estado de paneles o tejados en fotos enviadas por el usuario.
- Prototipado rapido en hackathons y demos: al pesar unos 165 MB, el adaptador se carga en minutos y permite iterar sobre el modelo base sin reentrenar.
- Despliegue en portatiles de 16 GB sin GPU dedicada: a traves del derivado GGUF Q4_K_M (5,34 GB) con llama.cpp u Ollama, para asistentes energeticos locales que mantienen los prompts en el dispositivo.
- Base para ajustes posteriores: investigadores pueden extender el LoRA con nuevos datos del dominio usando Unsloth `FastVisionModel`, partiendo de los hiperparametros canonicos registrados en `adapter_config.json`.
- Enrutamiento de herramientas en pipelines de energia: integracion como capa de decision que selecciona la API adecuada (tarifas, monitorizacion, climatologia) segun la consulta del usuario.

## Benchmarks y rendimiento

Los resultados publicados corresponden a una unica ejecucion de mayo de 2026 y no son de validacion cruzada (no hay conjunto reservado), segun advierte la propia model card.

| Prueba | Resultado | Notas |
|---|---|---|
| Preguntas y respuestas (Q&A) | 5/5 registrado | No calificado |
| Enrutamiento de herramientas (tool routing) | 5/5 | Unica variante en la nube con 5/5 en esa ejecucion |
| When2Call | 2/3 | Prueba de decision de invocar herramienta |
| Total | 10/10 | Suma de las pruebas anteriores |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Adaptador LoRA: unos 165 MB en disco; requiere cargar ademas el modelo base Gemma 4 E4B en memoria (BF16, aproximadamente 16 GB).
- Safetensors fusionado: aproximadamente 16 GB en BF16, apto para GPU con 24 GB o mas (RTX 4090, A100, H100).
- GGUF Q4_K_M: 5,34 GB mas el companero `mmproj-BF16.gguf` de 992 MB, desplegable en portatiles de 16 GB de RAM sin GPU dedicada.
- GPU de entrenamiento documentada: RTX PRO 6000 Blackwell de 102 GB (Google Colab Pro, G4 VM); el ajuste completo tardo unos 420 segundos.
- Opciones de despliegue: Unsloth `FastVisionModel` (aplicacion en memoria del adaptador), `transformers` con `AutoModelForCausalLM` sobre los safetensors fusionados, y llama.cpp u Ollama con el GGUF y `Modelfile` listos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| SolarHive E4B (este) | ~8B totales / 4,5B efectivos | No disponible | Energia solar + function calling | MIT (adaptador) / Apache 2.0 (base) | LoRA safetensors, safetensors fusionado, GGUF |
| google/gemma-4-E4B-it | ~8B totales / 4,5B efectivos | No disponible | Proposito general multimodal | Apache 2.0 | safetensors |
| SolarHive 26B A4B | 26B (A4B) | No disponible | Energia solar multimodal en nube | No disponible | LoRA (segun model card) |

La comparativa se limita a los modelos citados en la informacion disponible; no se dispone de datos de rendimiento de terceros para contrastar.

## Limitaciones y advertencias

- El modelo esta ajustado solo en ingles; no se garantiza calidad en castellano ni en otros idiomas.
- El ajuste se realizo sobre un dataset pequeno (1.727 ejemplos), lo que aumenta el riesgo de sobreajuste al dominio y de alucinacion fuera de el.
- Los benchmarks publicados no emplean conjunto de validacion reservado y proceden de una unica ejecucion; deben interpretarse como indicativos, no como medida robusta.
- La torre de vision no se entrena; el rendimiento en VQA depende enteramente del modelo base y puede degradarse en imagenes fuera de distribucion.
- El adaptador requiere el modelo base Gemma 4 E4B y, para la via Unsloth, la libreria PEFT/Unsloth; no es autocontenido.
- La licencia MIT cubre solo los archivos SolarHive; el uso del modelo base esta sujeto a la licencia Apache 2.0 de Gemma 4 y a sus terminos de uso.
- El repositorio no incluye el notebook de fusion (`solarhive_merge_e4b.ipynb`), por lo que la reproducibilidad del artefacto fusionado no es completa a partir de este repo.
- No se documentan sesgos especificos, pero al ser un ajuste de dominio puede mostrar sesgos del corpus de energia solar empleado.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/Truthseeker87/solarhive-e4b-lora
- Repositorio con safetensors fusionados: https://huggingface.co/Truthseeker87/solarhive-e4b-ollama
- Repositorio GGUF para Ollama/llama.cpp: https://huggingface.co/Truthseeker87/solarhive-e4b-gguf
- Dataset de entrenamiento: https://huggingface.co/datasets/Truthseeker87/solarhive-community-solar-multimodal
- Modelo base Gemma 4: https://kaggle.com/models/google/gemma-4
- Model card de Gemma 4: https://ai.google.dev/gemma/docs/core/model_card_4
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Blog de receta SFT de Vertex AI: https://huggingface.co/blog/gemma4
- Repositorio GitHub del proyecto: https://github.com/youshen-lim/the-gemma4-good-hackathon-solarhive
- Hackathon Gemma 4 Good: https://kaggle.com/competitions/gemma-4-good-hackathon
- Unsloth: https://unsloth.ai
