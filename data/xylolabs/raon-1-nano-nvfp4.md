# Xylolabs/Raon-1-nano-NVFP4

## Resumen
Raon-1-nano-NVFP4 es una versión cuantizada en NVFP4 (formato de 4 bits de punto flotante propietario de NVIDIA) del modelo Raon-1-nano desarrollado por KRAFTON AI. Se trata de una cuantización realizada por Xylolabs sobre los pesos BF16 originales, pensada para reducir el tamaño del modelo de aproximadamente 6,1 GB y acelerar la inferencia en hardware compatible con NVFP4 (GPU Blackwell).

Raon-1-nano es un modelo de lenguaje denso de 3.100 millones de parámetros totales, de los cuales 1.500 millones son efectivos, ya que incluye una tabla de embeddings por capa de 256 dimensiones para cada capa. Emplea una arquitectura híbrida con 18 capas de atención lineal (Raon Delta Attention, RDA) y 6 capas de atención completa con Multi-Head Latent Attention (MLA). Su ventana de contexto nativa alcanza los 262.144 tokens y está entrenado específicamente para instrucciones, conversación y llamada a herramientas en coreano e inglés.

La relevancia de esta variante concreta radica en que permite ejecutar un modelo de 1,5B efectivos en hardware con soporte NVFP4 con una degradación de calidad medida: un KL medio de 0,0233 en W4A16 y 0,0553 en W4A4, con una tasa de acuerdo Top-1 del 92,48 % y 88,36 % respectivamente. No obstante, la tarjeta advierte de que esta versión no arranca en versiones estándar de vLLM y que solo la rama raon del fork de KRAFTON acepta los pesos BF16 sin cuantizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: transformer denso con 18 capas de atención lineal Raon Delta Attention (RDA) y 6 capas de Multi-Head Latent Attention (MLA) |
| Parametros totales | 3,1B (incluye tabla de embeddings por capa de 1,5B) |
| Parametros activos | 1,5B efectivos (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (pesos de 4 bits), evaluado en W4A16 y W4A4 dinámico |
| Idiomas soportados | Coreano e inglés (según model card upstream; campo languages no declarado) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (cuantizado NVFP4); GGUF disponible en repo separado |

## Arquitectura y entrenamiento
Raon-1-nano combina dos tipos de capa dentro de un mismo backbone: 18 capas de Raon Delta Attention (RDA), una atención lineal con regla delta con compuertas de borrado y escritura separadas y estado recurrente de tamaño fijo, y 6 capas de Multi-Head Latent Attention (MLA) que conservan caché KV, con un consumo aproximado de 7 KiB por token en BF16. Adicionalmente incorpora Raon-mHC, una reducción del coste computacional de las hyper-connections con manifold constraints de DeepSeek, destinada a acelerar el entrenamiento. También destaca el uso de embeddings por capa: cada capa dispone de su propio embedding de 256 dimensiones por token que, tras el MLP, ajusta la salida antes de propagarla.

Los detalles concretos del dataset de entrenamiento (número de tokens, composición, uso de RLHF o DPO) no están disponibles en la información proporcionada. La cuantización NVFP4 la ha realizado Xylolabs presumiblemente mediante las herramientas de NVIDIA ModelOpt (tag modelopt en el repo), y se ha evaluado frente a los pesos BF16 originales en tres conjuntos: WikiText-2 (80×512), chat (30×512) y texto reservado (38×512).

## Capacidades
- Generación de texto conversacional en coreano e inglés.
- Seguimiento fiel de instrucciones y de contexto, incluido contexto largo (hasta 262.144 tokens).
- Llamada a herramientas (tool calling / function calling) dentro de conversaciones multi-turno, orientada a tareas de oficina y control móvil.
- Mantenimiento de contexto conversacional en diálogos extensos.
- Ejecución local en dispositivo (on-device) mediante GGUF, MLX y LiteRT-LM en el modelo upstream.
- Capacidades en inglés razonables además del foco en coreano.
- No se documentan capacidades de visión, audio ni modo thinking explícito.

## Casos de uso
- **Asistente conversacional en coreano e inglés**: el modelo está optimizado para mantener contexto conversacional y seguir instrucciones, con lo que puede emplearse como chatbot de atención al cliente en regiones bilingües coreano/inglés, gestionando diálogos multi-turno.
- **Llamada a funciones en aplicaciones de oficina**: con soporte de tool calling dentro de conversaciones, puede integrarse en asistentes que invocan APIs de calendario, correo o gestión documental.
- **Control de interfaz en dispositivos móviles**: el modelo upstream está pensado para automatizar acciones de interfaz (acciones móviles) como parte de un asistente local.
- **Inferencia on-device en Apple silicon**: la variante GGUF del repositorio Xylolabs y las variantes MLX/LiteRT-LM del modelo base permiten ejecutar en portátiles con Apple Silicon sin GPU de datacenter.
- **Procesamiento de documentos largos**: la ventana de 262.144 tokens permite resumir o consultar contratos, informes o transcripciones extensas sin dividir el contenido en fragmentos.
- **Pipelines de extracción de información estructurada**: para tareas de clasificación, extracción de entidades o generación de JSON en respuesta a instrucciones, con la ventaja de un footprint reducido (6,08 GB).
- **Evaluación y benchmarking de cuantización**: el repositorio publica métricas KL y Top-1 frente a BF16, por lo que sirve como referencia para equipos que comparen cuantizaciones NVFP4 de modelos densos de tamaño similar.

## Benchmarks y rendimiento
La model card publica resultados de fidelidad frente a los pesos BF16 originales (no benchmarks tipo MMLU o HumanEval):

| Cuantización | Tamaño | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 6,08 GB | 0,01735 | 0,03349 | 0,01909 | 0,02331 | 92,48 % |
| Xylolabs NVFP4 (W4A4 dinámico) | 6,08 GB | 0,04936 | 0,07278 | 0,04369 | 0,05528 | 88,36 % |

No se han publicado resultados de benchmarks de capacidades (MMLU, GSM8K, HumanEval u otras) en la información disponible.

## Requisitos de hardware
- **VRAM estimada**: los pesos ocupan aproximadamente 6,08 GB en NVFP4; a ello hay que sumar la caché KV de las 6 capas MLA (unos 7 KiB por token en BF16) y los estados recurrentes fijos de las 18 capas RDA. Para contextos de 8K tokens el overhead es modesto; para 262K tokens la caché KV crece proporcionalmente a la longitud.
- **GPU recomendadas**: hardware con soporte nativo NVFP4 (familia NVIDIA Blackwell, como B200 o RTX 50xx). En arquitecturas sin soporte NVFP4, la ejecución puede no ser óptima o no estar disponible.
- **Cabe en GPU consumer**: sí, en las RTX 50xx con 8 GB o más con NVFP4; no está confirmado su uso en RTX 40xx o anteriores con este formato concreto.
- **Opciones de despliegue**: el propio autor advierte de que esta versión no arranca en vLLM estándar (ni siquiera la rama raon del fork de KRAFTON, que solo acepta pesos BF16). Para despliegue local se recomienda usar los GGUF del repositorio hermano Xylolabs/Raon-1-nano-GGUF con llama.cpp; también se mencionan MLX y LiteRT-LM para el modelo base.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| Xylolabs/Raon-1-nano-NVFP4 (este) | 3,1B totales / 1,5B efectivos | 262.144 | Apache-2.0 | safetensors NVFP4 | Cuantizado en NVFP4 por Xylolabs; requiere hardware Blackwell; no arranca en vLLM estándar |
| KRAFTON/Raon-1-nano (base) | 3,1B / 1,5B | 262.144 | Apache-2.0 | safetensors BF16, GGUF, MLX, LiteRT-LM | Referencia sin cuantizar; soporta vLLM fork Krafton; mayor huella de memoria |
| Xylolabs/Raon-1-nano-GGUF | 3,1B / 1,5B | 262.144 | Apache-2.0 | GGUF | Alternativa cuantizada para llama.cpp, más portable |

No se dispone de otros modelos comparables dentro de la información proporcionada.

## Limitaciones y advertencias
- **Compatibilidad de despliegue limitada**: la model card advierte explícitamente de que la versión NVFP4 no arranca en versiones estándar de vLLM y que la rama raon del fork de KRAFTON solo acepta pesos BF16; para producción hay que usar alternativas como los GGUF o ajustar el stack de inferencia.
- **Requisito de NVFP4**: el formato NVFP4 necesita hardware con soporte nativo (Blackwell). Su uso fuera de ese hardware no está garantizado y puede degradar rendimiento o impedir la carga.
- **Pérdida de calidad por cuantización**: incluso en W4A16 el KL medio sube a 0,0233 (Top-1 92,48 %) y en W4A4 a 0,0553 (Top-1 88,36 %). Para aplicaciones sensibles a la fidelidad conviene validar el impacto específico.
- **Idiomas**: el modelo base solo documenta coreano e inglés; el rendimiento en castellano u otros idiomas no está validado y puede ser deficiente.
- **Riesgo de alucinación**: como todo modelo generativo de 1,5B efectivos, existe riesgo de alucinación en tareas factuales o de cálculo complejo; el tamaño efectivo acota su capacidad de razonamiento.
- **Licencia Apache-2.0**: permite uso comercial sin restricciones adicionales más allá de las obligatorias (atribución, aviso). Debe revisarse el archivo NOTICE del repositorio para la atribución correspondiente.
- **Datos de entrenamiento no publicados**: no hay información sobre composición del dataset ni sobre ajuste mediante RLHF o DPO, lo que dificulta la evaluación de sesgos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-NVFP4
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- GGUF del cuantizador: https://huggingface.co/Xylolabs/Raon-1-nano-GGUF
- Fork de vLLM de KRAFTON: https://github.com/krafton-ai/vllm
- Repositorio del cuantizador (referenciado por los logos): https://github.com/XylolabsInc/tensix-bfp-gptq
- Página de KRAFTON AI: https://krafton.ai/en/
- Repositorio Hugging Face de KRAFTON: https://huggingface.co/KRAFTON
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- X (Twitter) de KRAFTON AI: https://x.com/Krafton_AI
- Discord comunitario: https://discord.gg/sDG7mmZPnc
- arXiv referenciado en los tags: arxiv:2605.28207
