# wallawalla47/Muse-Glimmer-1.5-30B-INT8-Infernix

## Resumen

Muse Glimmer 1.5 30B INT8 Infernix es una cuantizacion en 8 bits del modelo multimodal Muse Glimmer 1.5 30B de Meta, preparada por el usuario wallawalla47 para Infernix, un motor de inferencia en C++/CUDA. El artefacto empaqueta en un unico fichero de 33,2 GB el modelo de texto, el codificador de vision para imagenes y video, y el borrador DFlash2 de Meta para decodificacion especulativa. Su proposito es ejecutar el modelo de 30B en una sola GPU de consumo como la RTX 5090 (32 GB) manteniendo una fidelidad numerica muy cercana a los pesos BF16 originales.

El modelo resuelve el problema de desplegar un modelo multimodal de 30B con contexto largo en hardware de gama alta consumer, donde una version en 16 bits no cabria. Segun las mediciones del autor, la perplexidad pasa de 5,000 (BF16) a 5,003 (INT8), con una divergencia KL media de 0,0008 frente a 0,0475 de la version NVFP4. A cambio, la velocidad de decodificacion es menor que la de la variante de 4 bits.

Es relevante ahora porque demuestra que un formato de cuantizacion INT8 con escalas por grupo de 128 pesos permite conservar casi intacta la calidad de un modelo grande a costa de rendimiento, y porque la herramienta de inferencia habilita contextos de hasta 354.497 tokens con el borrador activo en una unica tarjeta Blackwell. Se trata de un trabajo amateur, no revisado por Meta, y con soporte limitado a Windows y a la RTX 5090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de texto mas codificador de vision) con borrador DFlash2 para decodificacion especulativa; arquitectura interna exacta no disponible |
| Parametros totales | 30B (segun denominacion del modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 743.808 tokens sin borrador; 354.497 con borrador; 255.937 con borrador y vision; 281.537 con borrador y cuatro peticiones concurrentes (medido en RTX 5090 con KV INT8) |
| Tipos de cuantizacion | Pesos INT8 con escala por grupo de 128 pesos (atencion, MLP y cabeza de salida); embeddings y normas en BF16; codificador de vision en MXFP8 y NVFP4 (capa MLP); borrador DFlash2 en NVFP4; activaciones de prompt en 16 bits por defecto u 8 bits con `--a8-activations`; KV cache en INT8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con USAGE_POLICY.md adicional de Meta) |
| Formato de pesos | `.infernix` (formato propio del motor Infernix; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es Muse Glimmer 1.5 30B de Meta, un modelo multimodal de pipeline `image-text-to-text` que procesa texto, imagenes y video. La arquitectura interna detallada (tipo de atencion, numero de capas, dimensiones) no se especifica en la informacion disponible. Si se detalla el procedimiento de cuantizacion aplicado: atencion, MLP y cabeza de salida se almacenan como enteros con signo de 8 bits derivados de los pesos BF16 de Meta, con una escala independiente cada 128 pesos en una fila (el mayor valor del grupo dividido entre 127). Los embeddings de tokens y las normas conservan los valores BF16 de Meta. El codificador de vision mantiene sin cambios la cuantizacion de la release NVFP4 de Meta: MXFP8 general y NVFP4 en la primera matriz de cada MLP.

El borrador DFlash2 de Meta (liberado como modelo asistente en NVFP4) se incluye sin modificar y reutiliza el embedding y la cabeza de salida del modelo principal. La decodificacion especulativa verifica cada token propuesto con el modelo completo, de modo que no altera la salida. Sobre el entrenamiento del modelo base no hay datos disponibles en la informacion proporcionada: no se indica numero de tokens, composicion del dataset ni si hubo RLHF o DPO. El autor señala que la seleccion del formato se hizo de forma empirica: sobre 64 ventanas de ocho tipos de texto, el KL frente a BF16 fue de 0,0046 para este formato INT8 frente a 0,0184 para MXFP8.

## Capacidades

- Generacion de texto conversacional en formato multimodal.
- Comprension de imagenes y video mediante codificador de vision activable con `--vision`.
- Razonamiento siempre activo, con niveles de esfuerzo `low`, `medium`, `high` y `xhigh`; `--no-thinking` equivale a `low` salvo que la peticion indique otro esfuerzo (etiquetas think).
- Decodificacion especulativa integrada con el borrador DFlash2.
- Servicio de API compatible con OpenAI Chat Completions, OpenAI Responses y Anthropic Messages.
- Concurrencia de hasta 8 peticiones simultaneas con `--max-concurrency`.
- Adaptadores LoRA dinamicos opcionales mediante el fichero de compuerta `ablation/gate-v1/gate.safetensors`.
- Salida reproducible (documentada en la guia del motor).
- Muestreo por defecto de Meta: temperatura 1,0, top-p 0,95, top-k 64.
- Capacidades multilingues: no disponible.

## Casos de uso

- Analisis de imagenes y video en local: con `--vision`, el codificador procesa imagenes y video en una unica RTX 5090, util para prototipos de vision por computador o revision documental sin depender de la nube.
- Asistente conversacional de contexto muy largo: los 354.497 tokens permitidos con el borrador admiten conversaciones multi-turno sobre corpus extensos o transcripciones completas en una sola sesion.
- Servicio compatible con APIs comerciales: al exponer los formatos de OpenAI y Anthropic, puede colocarse delante de clientes existentes sin reescribir el codigo de integracion.
- Evaluacion comparativa de cuantizaciones: investigadores que necesitan una referencia de casi-BF16 (KL 0,0008) para medir el impacto de formatos como NVFP4 o GGUF en tareas reales.
- Prototipado de agentes con procesamiento concurrente: con `--max-concurrency N` hasta 8 peticiones y contexto compartido, sirve para pipelines de varios pasos que consultan al modelo repetidamente.
- Inferencia offline de alta calidad con presupuesto de 32 GB: para entornos donde no hay GPU profesional y se prioriza fidelidad de salida sobre velocidad (257 tok/s con borrador frente a 447 tok/s de la variante NVFP4).
- Ajuste dinamico con LoRA: el fichero de compuerta permite cargar adaptadores sin recompilar el artefacto, apto para personalizar dominio con los pesos base congelados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si publica metricas de fidelidad y rendimiento frente a los pesos BF16 de Meta y a su propia version NVFP4:

| Metrica (RTX 5090, KV INT8) | Este (INT8) | NVFP4 (4 bits) | Referencia BF16 |
|---|---:|---:|---:|
| Perplexidad | 5,003 | 5,177 | 5,000 |
| Distancia a BF16 (KL media) | 0,0008 | 0,0475 | - |
| Mismo token mas probable que BF16 | 99,0 % | 91,9 % | - |
| Decodificacion con borrador | 257 tok/s | 447 tok/s | - |
| Decodificacion sin borrador | 57 tok/s | 98 tok/s | - |
| Primer token tras 32.768 tokens | 5,8 s (4,1 s con `--a8-activations`) | 2,4 s | - |
| Contexto maximo con borrador | 354.497 tokens | 1.048.576 tokens | - |

Con `--a8-activations` el prompt largo se procesa aproximadamente un 30 % antes, con KL media de 0,0022 frente a BF16 en lugar de 0,0008.

## Requisitos de hardware

- VRAM: aproximadamente 27 GiB para los pesos con el borrador, en una RTX 5090 (Blackwell, `sm_120a`, 32 GB).
- RAM del sistema: unos 2,5 GiB para el embedding de tokens (permanece en RAM) y 1,4 GiB adicionales para el codificador de vision con `--vision`.
- Disco: 33,2 GB.
- GPU probadas: solo NVIDIA RTX 5090; otras tarjetas no han sido probadas. No cabe en GPUs consumer de 24 GB o menos en esta cuantizacion (27 GiB de pesos), por lo que no es viable en RTX 4090 salvo reduciendo formato.
- Si el codificador de vision se mantiene en VRAM (`--vision-offload off`), el contexto maximo baja a 34.241 tokens.
- Motor de despliegue: Infernix compilado desde `main` en el commit `e73d415c9` o posterior, o release de Windows posterior a `windows-2026.12.15`. No probado en Linux. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI en este formato.
- Latencia y throughput: 257 tok/s de decodificacion con borrador y 57 tok/s sin el; primer token tras 32.768 tokens en 5,8 s (4,1 s con activaciones INT8).
- El uso de GPU concurrente debe evitarse: el autor recomienda cerrar otros programas que usen la GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto maximo | Calidad (KL a BF16) | Velocidad con borrador | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-INT8-Infernix (este) | 30B | 354.497 tokens (con borrador) | 0,0008 | 257 tok/s | Apache 2.0 | Solo Infernix, Windows, RTX 5090 |
| Muse-Glimmer-1.5-30B-NVFP4-Infernix | 30B | 1.048.576 tokens | 0,0475 | 447 tok/s | Apache 2.0 | Solo Infernix, Windows, RTX 5090 |
| Muse-Glimmer-1.5-30B (BF16, Meta) | 30B | No disponible | referencia | No disponible en esta GPU | Apache 2.0 + politique de uso | Hugging Face, peso completo no cabe en 32 GB |

La variante NVFP4 del mismo autor es la alternativa directa: prioriza velocidad y contexto maximo, mientras que esta version INT8 prioriza fidelidad numerica.

## Limitaciones y advertencias

- Es una conversion amateur, hecha en gran parte con IA (segun el propio autor, mayoritariamente Claude Opus 5.6) y no revisada por Meta; puede contener errores o estar incompleta.
- Requiere una version concreta del motor Infernix; compilaciones anteriores no leen el formato de 8 bits.
- Solo se ha probado en Windows y con RTX 5090; no hay validacion en Linux ni en otras arquitecturas.
- El modelo base siempre razona (etiquetas think), lo que aumenta coste de tokens en tareas simples.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles, por lo que no se puede garantizar calidad fuera del idioma de entrenamiento.
- Restricciones de licencia: Apache 2.0, pero el repositorio incluye el USAGE_POLICY.md de Meta, que puede imponer condiciones adicionales al uso del modelo base; debe revisarse antes de uso comercial.
- Los pesos ocupan unos 27 GiB en VRAM: coexistir con otras aplicaciones de GPU puede provocar errores fuera de memoria.
- La decodificacion especulativa reduce el contexto maximo disponible (de 743.808 a 354.497 tokens) y aun mas con vision.
- El artefacto no incluye datos de entrenamiento, benchmarks academicos ni evaluaciones de seguridad publicadas por el autor de la conversion.

## Enlaces

- [Hugging Face: wallawalla47/Muse-Glimmer-1.5-30B-INT8-Infernix](https://huggingface.co/wallawalla47/Muse-Glimmer-1.5-30B-INT8-Infernix)
- [Modelo base: meta-models/Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- [Version NVFP4 del mismo autor](https://huggingface.co/wallawalla47/Muse-Glimmer-1.5-30B-NVFP4-Infernix)
- [Borrador DFlash2 de Meta (NVFP4 assistant)](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant)
- [Motor Infernix (GitHub)](https://github.com/Wallawalla47/Infernix)
- [Guia de Muse Glimmer en Infernix (pesos de 8 bits)](https://github.com/Wallawalla47/Infernix/blob/main/docs/muse-glimmer.md#8-bit-weights)
- [Licencia Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)
