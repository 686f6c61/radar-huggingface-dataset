# scoobs28/gpt2-xl-4k-instruct

## Resumen

GPT-2 XL 4K Instruct es un modelo de lenguaje experimental de 1.562 millones de parámetros desarrollado por el usuario scoobs28 a partir de OpenAI GPT-2 XL. Su principal aportación es la extensión de la ventana de contexto original de 1.024 tokens hasta 4.096 tokens mediante interpolación lineal de los embeddings posicionales y adaptación posterior sobre secuencias empaquetadas de WikiText. Sobre esa base se aplicó un pipeline de post-entrenamiento en cuatro fases: ajuste por instrucciones, alineamiento por preferencias (DPO y SimPO) y alineamiento conductual.

El modelo está orientado a generación de texto conversacional en inglés, con soporte declarado para conversaciones multi-turno mediante etiquetas especiales de rol (`<|system|>`, `<|user|>`, `<|assistant|>`) y terminación explícita con el token EOS. Se publica en formato safetensors con precisión BF16 y un tamaño de repositorio de 6,3 GB.

Su relevancia es limitada pero ilustrativa: demuestra hasta dónde se puede llevar un transformer decoder-only clásico de 2019 con técnicas modernas de alineamiento, y sirve como referencia educativa para estudiar extensiones de contexto y preferencia sin recurrir a arquitecturas actuales. No obstante, el propio autor reconoce debilidades en razonamiento matemático, fiabilidad factual y calibración de incertidumbre, y el modelo carece de alineamiento constitucional y RLHF de seguridad dedicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 XL) |
| Parametros totales | 1.562.526.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Capas del transformer | 48 |
| Cabezas de atencion | 25 |
| Dimension oculta | 1.600 |
| Precision | BF16 |
| Modelo base | openai-community/gpt2-xl |

## Arquitectura y entrenamiento

La arquitectura es la de GPT-2 XL: un transformer decoder-only con 48 capas, 25 cabezas de atención, dimensión oculta de 1.600 y 1.562 millones de parámetros. La innovación principal respecto al modelo base es la extensión de contexto: se interpolaron linealmente los embeddings posicionales aprendidos desde 1.024 hasta 4.096 posiciones, seguido de una fase de adaptación sobre secuencias empaquetadas de WikiText.

El post-entrenamiento consta de cuatro etapas documentadas. La primera es ajuste por instrucciones con parámetros completos sobre datasets conversacionales de un solo turno y multi-turno, aplicando máscara de pérdida supervisada únicamente sobre las respuestas del asistente. La segunda es alineamiento por preferencias mediante DPO y SimPO, con datos de UltraFeedback, TruthfulQA, Intel Orca, HaluEval y SQuAD v2, orientados a seguimiento de instrucciones, anclaje factual y reducción de alucinaciones. La tercera es un ajuste conductual supervisado con parámetros completos sobre 10.000 conversaciones curadas (Databricks Dolly, OpenAssistant OASST1, Everyday Conversations y ejemplos conductuales propios), con 1.200 seguimientos conductuales personalizados.

La configuración de entrenamiento conductual empleó 3 épocas, optimizador 8-bit AdamW, tasa de aprendizaje 3e-6, scheduler coseno, tamaño de lote efectivo 8, 3.750 actualizaciones del optimizador y 2.716.149 exposiciones de tokens supervisados sobre una GPU NVIDIA L4. Las pérdidas de entrenamiento ponderadas por token fueron 1,91219 (época 1), 1,75896 (época 2) y 1,68455 (época 3). No hay resultados de validación independiente publicados.

## Capacidades

- Generación de texto en inglés con estilo conversacional y multi-turno.
- Seguimiento de instrucciones mediante plantilla de roles con etiquetas `<|system|>`, `<|user|>` y `<|assistant|>`.
- Conversaciones multi-turno siempre que se termine cada respuesta del asistente con el token EOS.
- Reconocimiento de incertidumbre y consistencia de identidad (objetivos declarados de la fase de alineamiento conductual).
- Reducción de alucinaciones mediante alineamiento por preferencias (DPO/SimPO) sobre TruthfulQA y HaluEval.
- Capacidad de anclaje factual básica gracias al entrenamiento con SQuAD v2.
- No dispone de soporte declarado de tool calling, function calling ni uso de agentes.
- No dispone de capacidades de visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe no disponible: solo inglés.

## Casos de uso

- Prototipado educativo de pipelines de alineamiento: el modelo sirve para reproducir de extremo a extremo las fases de extensión de contexto, SFT, DPO/SimPO y SFT conductual sobre una arquitectura pequeña y bien conocida.
- Experimentación con ventanas de contexto largas en modelos ligeros: con 4.096 tokens de contexto y 1,56 B de parámetros, permite estudiar el efecto de la interpolación de embeddings posicionales en tareas de resumen o QA sobre documentos de varias páginas.
- Generación de chatbots de bajo coste en inglés: puede desplegarse en una sola GPU consumer para asistentes conversacionales internos con plantilla de roles y parámetros de generación recomendados (temperatura 0,65, top-p 0,90, top-k 40, penalización de repetición 1,08, máximo 256 tokens nuevos).
- Investigación sobre calibración de incertidumbre: la debilidad reconocida en esta área lo convierte en un banco de pruebas para medir y mejorar la detección de respuestas dudosas.
- Benchmarking de técnicas de preferencia: al combinar DPO y SimPO sobre el mismo modelo base, permite comparar el impacto de cada método en seguimiento de instrucciones y anclaje factual.
- Generación de respuestas cortas en pipelines de texto: con 256 tokens nuevos como máximo recomendado, encaja en tareas de completado breve, reescritura o respuesta a preguntas simples donde no se requiera razonamiento profundo.
- Base para fine-tuning específico de dominio en inglés: al ser un modelo pequeño y con licencia no restrictiva conocida (no disponible), puede adaptarse a dominios concretos con recursos modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pérdidas de entrenamiento ponderadas por token (1,91219 en época 1, 1,75896 en época 2 y 1,68455 en época 3) y señala que los resultados de validación independiente están pendientes.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,1 GB solo para pesos (1.562 millones de parámetros × 2 bytes), más overhead de activaciones y caché KV para 4.096 tokens; en la práctica, entre 4 y 6 GB según el backend.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,6 GB de pesos; en 4 bits, alrededor de 0,8 GB (los tipos de cuantización no están publicados por el autor, pero el modelo es compatible con cuantización estándar de transformers).
- GPU recomendadas: NVIDIA L4 (utilizada por el autor para el entrenamiento conductual), A100, H100 para entrenamiento o fine-tuning; RTX 4090, RTX 3090, RTX 4080 para inferencia cómoda.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 6 GB de VRAM en BF16/FP16, y en GPUs de 4 GB o menos si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub), y previsiblemente llama.cpp, Ollama y vLLM si se generan los formatos correspondientes, aunque no están declarados explícitamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scoobs28/gpt2-xl-4k-instruct | 1.562 M | 4.096 | inglés | no disponible | Hugging Face (45 descargas) |
| openai-community/gpt2-xl | 1.562 M | 1.024 | inglés | no disponible | Hugging Face |
| openai-community/gpt2-large | 774 M | 1.024 | inglés | no disponible | Hugging Face |
| Modelos tipo Llama 3.2 1B Instruct | ~1.200 M | 131.072 | multilingüe | licencia Llama | Hugging Face |

La comparativa directa con GPT-2 XL base muestra la ganancia principal: contexto cuatro veces mayor (4.096 frente a 1.024) y post-entrenamiento conversacional, a cambio de un pipeline experimental sin validación independiente publicada. Frente a modelos actuales de tamaño similar como Llama 3.2 1B Instruct, GPT-2 XL 4K Instruct queda muy por detrás en contexto, multilingüismo y capacidades de razonamiento, pero conserva interés como referencia histórica y didáctica.

## Limitaciones y advertencias

- Debilidades reconocidas por el autor: experiencias personales fabricadas, generalización de identidad, conciencia de capacidades, razonamiento matemático, fiabilidad factual, calibración de incertidumbre, juicio independiente y flexibilidad de role-playing.
- Riesgo de alucinación: el propio autor advierte de que el modelo puede producir respuestas inexactas, engañosas o inseguras.
- Ausencia de alineamiento constitucional y de RLHF de seguridad dedicado: ambas fases figuran como planificadas, no completadas.
- Idioma: solo inglés; no hay soporte multilingüe declarado.
- Contexto: 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Licencia: no disponible en la información proporcionada, por lo que no se puede confirmar el uso comercial. Los datos de entrenamiento derivados de Databricks Dolly incluyen material de Wikipedia bajo CC BY-SA 3.0, lo que puede introducir obligaciones de atribución.
- Validación: no hay resultados de benchmarks ni de validación independiente publicados; las únicas métricas son pérdidas de entrenamiento.
- Madurez: modelo experimental con 45 descargas y 0 likes en el Hub; no apto para producción sin evaluación propia.
- Plantilla de prompt: requiere respetar las etiquetas de rol y terminar las respuestas con EOS para mantener el comportamiento multi-turno.

## Enlaces

- Hugging Face: https://huggingface.co/scoobs28/gpt2-xl-4k-instruct
- Modelo base: https://huggingface.co/openai-community/gpt2-xl
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext
- Dataset Databricks Dolly: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Dataset OpenAssistant OASST1: https://huggingface.co/datasets/OpenAssistant/oasst1
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset Everyday Conversations: https://huggingface.co/datasets/HuggingFaceTB/everyday-conversations-llama3.1-2k
