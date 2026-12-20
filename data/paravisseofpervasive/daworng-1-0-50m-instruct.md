# ParavisseOfPervasive/Daworng-1.0-50M-Instruct

## Resumen

Daworng-1.0-50M-Instruct es un modelo de lenguaje de 50,47 millones de parametros desarrollado desde cero por ParavisseOfPervasive (Pervasive). Se trata de un transformer decoder-only de arquitectura propia que incorpora RMSNorm, RoPE, SwiGLU y atencion con query grouping (GQA), entrenado en dos fases: preentrenamiento en ingles desde inicializacion aleatoria y ajuste supervisado (SFT) en dos etapas para Q&A, explicaciones cientificas y conversacion cotidiana.

Su relevancia radica en ser un modelo compacto, ejecutable en CPU y con capacidad de fundamentar respuestas en fragmentos web recuperados (search-grounded / RAG), lo que lo hace adecuado para entornos con recursos muy limitados o para experimentacion educativa sobre arquitecturas transformer propias. No parte de un modelo preentrenado existente: todo el pipeline es from-scratch, con un tokenizador personalizado de 32.000 tokens y una ventana de contexto de 512 tokens.

La licencia Apache 2.0 facilita su uso y modificacion, aunque su escala impone limitaciones claras en razonamiento complejo, matematicas y conocimiento factual sin contexto de recuperacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only personalizado (RMSNorm, RoPE, SwiGLU, GQA) |
| Parametros totales | 50.473.472 (50,47M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `model.pt`; existe demo ONNX en navegador) |
| Idiomas soportados | Ingles (`en`); traduccion opcional solo como toggle en runtime en la demo |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint PyTorch personalizado (`model.pt`) con loader `sft_lib.py`; exportacion ONNX para la demo |

Datos adicionales: vocabulario de 32.000 tokens con tokenizador propio (`tokenizer.json`), perdida de validacion SFT de 2,4021 en la etapa `identity_v1_balanced`, tamano del repositorio de 0,5 GB.

## Arquitectura y entrenamiento

El modelo emplea un transformer decoder-only escrito a medida en PyTorch, sin usar `AutoModelForCausalLM`. Combina normalizacion RMSNorm, embeddings posicionales rotatorios (RoPE), activacion SwiGLU en las capas feed-forward y atencion con query grouping (GQA) para reducir el coste de la cache KV. La carga se realiza mediante el modulo `sft_lib.py`, que reconstruye la arquitectura a partir de los metadatos guardados en el checkpoint (`arch_meta`).

El entrenamiento consta de tres fases documentadas: (1) preentrenamiento desde inicializacion aleatoria sobre corpus web y educativos en ingles; (2) SFT en dos etapas cubriendo Q&A, ciencia, explicaciones de IA, seguimiento de instrucciones y dialogo multiturno; y (3) un SFT ligero y equilibrado para fijar la identidad "Daworng 1.0" sin degradar las respuestas cotidianas, junto con el aprendizaje de respuestas fundamentadas en fragmentos con el formato `Search results: [1] Title: Snippet text... Question: ...`. No se documenta el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles con seguimiento de instrucciones basicas.
- Respuestas de Q&A y explicaciones divulgativas de ciencia y de inteligencia artificial.
- Conversacion multiturno de alcance corto (contexto de 512 tokens).
- Lectura de fragmentos web recuperados (search-grounded / RAG) cuando se le proporcionan en el prompt con el formato documentado.
- Alineacion de identidad ("Daworng 1.0, creado por Pervasive") mediante SFT equilibrado.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito con etiquetas think.
- Multilingue: solo ingles nativo; la traduccion bidireccional es un toggle opcional en la demo Gradio, desactivado por defecto, y no modifica los pesos.

## Casos de uso

- Asistente educativo ligero en CPU: el modelo puede responder preguntas de ciencia y explicar conceptos de IA en entornos sin GPU, gracias a sus 50,47M de parametros y a la carga directa en PyTorch o ONNX.
- RAG de bajo coste en documentacion interna: alimentando el prompt con fragmentos recuperados en el formato `Search results: [1] ... Question: ...`, el modelo produce respuestas fundamentadas sin necesidad de un LLM grande.
- Demo interactiva en navegador: la exportacion ONNX permite ejecutar el modelo en un Space de Hugging Face sin backend GPU, util para prototipos y pruebas de concepto.
- Chatbot de dominio acotado con contexto corto: para FAQs, guiones de soporte o respuestas predefinidas donde las interacciones no superan los 512 tokens.
- Investigacion y docencia sobre arquitecturas transformer: al ser from-scratch y con codigo propio (`sft_lib.py`), sirve para estudiar RMSNorm, RoPE, SwiGLU y GQA en un modelo pequeno y auditable.
- Filtrado o resumen de fragmentos breves: puede condensar o reformular snippets de busqueda en una o dos frases dentro de un pipeline de recuperacion.
- Generacion de respuestas con identidad controlada: util en entornos donde se requiere una persona o marca concreta y se ha ajustado el SFT de identidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato numerico de rendimiento documentado es la perdida de validacion SFT de 2,4021 en la etapa `identity_v1_balanced`.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 200 MB para los pesos (50,47M parametros x 4 bytes), mas la cache KV para 512 tokens, muy reducida gracias a GQA.
- En fp16/bf16: alrededor de 100 MB de pesos; en cuantizacion de 8 bits, en torno a 50 MB (estimacion, no documentada por el autor).
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090) e incluso en CPU; el autor lo disena explicitamente para ejecucion rapida en CPU.
- Opciones de despliegue: carga directa con PyTorch y `sft_lib.py` (documentada en la model card), exportacion ONNX para inferencia en navegador (demo oficial en Space). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Daworng-1.0-50M-Instruct | 50,47M | 512 | Apache 2.0 | From-scratch, ingles, search-grounded, carga con codigo propio |
| GPT-2 small | 124M | 1024 | MIT | Preentrenado en ingles, sin SFT de instrucciones nativo |
| SmolLM-135M-Instruct | 135M | 2048 | Apache 2.0 | Instruct, multilingue parcial, ecosistema transformers estandar |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 | Apache 2.0 | Instruct, multilingue, tool calling |

No se dispone de benchmarks comparativos publicados para Daworng-1.0-50M-Instruct; la comparativa se limita a escala, contexto y licencia. Frente a alternativas del mismo orden de magnitud, Daworng destaca por su caracter from-scratch y su integracion RAG, pero ofrece un contexto mucho menor (512 frente a 1024-32.768 tokens) y carece del ecosistema estandar de transformers.

## Limitaciones y advertencias

- Escala muy reducida (50,47M): errores frecuentes en matematicas complejas, trivia especializada, razonamiento de largo alcance y recuperacion factual sin contexto de busqueda.
- Ventana de contexto de 512 tokens: insuficiente para documentos largos o conversaciones multiturno extensas.
- Solo ingles nativo: las entradas en otros idiomas no estan soportadas sin activar la capa opcional de traduccion de la demo.
- Sin acceso a internet intrinseco: las respuestas actualizadas requieren fragmentos de recuperacion externos.
- Formato de pesos no estandar (`model.pt` + `sft_lib.py`): no es compatible con `AutoModelForCausalLM` ni con herramientas habituales como vLLM o llama.cpp sin conversion.
- Riesgo de alucinacion elevado en conocimiento factual fuera del dominio de entrenamiento.
- Sesgos: no se documentan analisis de sesgo; al entrenarse sobre corpus web en ingles, es previsible heredar sesgos de dichos datos.
- No debe usarse para decisiones medicas, legales, financieras o de seguridad critica, segun advierte el propio autor.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantias ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ParavisseOfPervasive/Daworng-1.0-50M-Instruct
- Demo interactiva (ONNX en navegador): https://huggingface.co/spaces/ParavisseOfPervasive/Daworng-1.0-50M-Instruct-Demo
- Repositorio del modelo (archivos `model.pt`, `config.json`, `tokenizer.json`, `sft_lib.py`): disponible en la misma URL de Hugging Face
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada
