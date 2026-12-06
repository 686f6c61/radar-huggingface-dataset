# REXL3/Inkling-2-Mini-REXL3-EXL3

## Resumen

Inkling-2-Mini-REXL3-EXL3 es una cuantización de precisión mixta del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por el usuario REXL3 bajo licencia Apache 2.0. No se trata de un modelo nuevo, sino de un empaquetado de pesos de 4,23 bits por peso (bpw) generado con el método propietario SAGE, basado en EXL3, que reparte la precisión de forma desigual entre las distintas partes de la red. El resultado ocupa 15,5 GB en 43 archivos y conserva los 7.464 millones de parámetros del modelo base, con un pipeline image-text-to-text que indica capacidades multimodales entrada imagen/texto y salida texto.

La relevancia de esta ficha es doble. Por un lado, documenta un caso real de cuantización agresiva (4,23 bpw frente a los 16 bits de BF16) con métricas de fidelidad publicadas: divergencia KL media de 0,0137 nats y una coincidencia top-1 del 93,7 % respecto a la referencia BF16. Por otro, introduce un ecosistema de inferencia específico, el motor REXL3 (`rexl3-serve`, familia `inkling2_loop`), que incluye su propio borrador de decodificación especulativa (DSpark) y no es compatible con ExLlamaV3 ni con Transformers, lo que condiciona por completo su despliegue.

El modelo está marcado como experimental por el propio autor y acumula 90 descargas desde su creación el 21 de noviembre de 2026. Su interés principal para desarrolladores e investigadores es evaluar hasta qué punto una cuantización de 4,23 bpw con decodificación especulativa integrada permite servir un modelo multimodal de 7B en una única GPU de consumo (RTX 3090, 24 GiB) con velocidades de 70 a 153 tokens por segundo según la categoría de prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); familia de motor `inkling2_loop`; detalles internos de capas no disponibles |
| Parametros totales | 7.464.307.200 (7,46 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (ventana configurada en el servidor de referencia); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | EXL3 con precisión mixta SAGE a 4,23 bpw: 4 bpw en matrices de expertos, 5 bpw en expertos de coda, 6 bpw en atención, 4 bpw en la cabeza de salida |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (43 archivos: 25 shards, cabeza de salida separada, borrador DSpark y su plegado Markov) |

## Arquitectura y entrenamiento

El modelo base es thinkingmachines/Inkling-2-Mini, un transformer multimodal de 7,46 B parámetros que acepta imagen y texto como entrada y genera texto. La model card de esta cuantización no detalla la arquitectura interna del base (número de capas, dimensión oculta, mecanismo de atención, codificador visual), por lo que esos datos quedan como no disponibles. Lo que sí se documenta es la estructura del empaquetado cuantizado: un conjunto de 25 shards safetensors, una cabeza de salida separada, un borrador de decodificación especulativa DSpark y un "Markov fold" asociado, con una huella criptográfica de pack (`sha256:5edbf7b5...`) que permite verificar la integridad de la descarga.

No hay información sobre el dataset de entrenamiento del modelo base (número de tokens, composición, uso de RLHF o DPO) en la documentación proporcionada. La innovación técnica destacable de este artefacto no está en el entrenamiento sino en la compresión: el método SAGE aplica precisión mixta EXL3 con asignación diferenciada por tipo de tensor, reservando 6 bpw para las proyecciones de atención (las más sensibles) y bajando a 4 bpw en las matrices de expertos y en la cabeza. Sobre esa base, el pack incorpora decodificación especulativa con un borrador propio (DSpark), cuyos beneficios y costes se miden explícitamente en la model card: acelera la generación en contextos cortos (hasta 152,9 tok/s en salida estructurada) pero la penaliza a partir de unos 8K tokens de contexto, donde el borrador consume más tiempo por ronda de verificación.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de razonamiento explícito (modo de razonamiento con niveles de esfuerzo configurables: low, high).
- Razonamiento matemático y lógico: la model card reporta 78/80 en GSM8K con el kit q200v2.
- Generación de código: 38/40 en HumanEval con el mismo kit de evaluación.
- Seguimiento de instrucciones estrictas: 28/40 en IFEval sobre las 30 filas que terminaron dentro del límite de tokens.
- Tool calling y function calling: evaluado con BFCL v4 multi-turn base (8/20 en el subconjunto estructural difícil).
- Entrada multimodal imagen-texto: el pipeline declarado es image-text-to-text, aunque la model card no detalla tareas de visión concretas (VQA, OCR, captioning).
- Procesamiento de documentos largos: ventana de 65.536 tokens validada con documentos de 32K y 64K tokens.
- Decodificación especulativa integrada mediante el borrador DSpark, con salida byte-idéntica a la decodificación estándar según el autor.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente conversacional de atención al cliente: el modelo puede mantener diálogos multi-turno con hasta 65.536 tokens de contexto, lo que permite adjuntar el historial completo de un cliente y su documentación. La velocidad de 102,3 tok/s con especulación en la categoría chat lo hace viable para respuesta en tiempo real en una sola RTX 3090.
- Generación de código en pipelines de CI/CD: con 38/40 en HumanEval y soporte de tool calling, puede integrarse como generador de parches o de tests unitarios. La categoría code alcanza 132,4 tok/s con especulación activada, adecuada para tareas de completado en editor.
- Resolución de problemas matemáticos y verificación simbólica: el 97,5 % en GSM8K y el modo de razonamiento con esfuerzo alto permiten usarlo como solucionador de problemas con traza de razonamiento, útil en herramientas educativas o de auditoría de cálculos.
- Extracción de información de documentos largos: con 64K tokens de ventana y un TTFT de 44,79 s para 62.715 tokens de prompt, es adecuado para resumir o extraer datos de contratos, informes o expedientes. Conviene desactivar la especulación (`--spec none`) en este escenario, ya que el autor mide una caída de 53,3 a 29,6 tok/s en documentos de 64K.
- Automatización de agentes con llamadas a herramientas: la evaluación BFCL v4 multi-turn confirma capacidad de encadenar llamadas, aunque el 40 % en el subconjunto difícil aconseja supervisión humana en flujos críticos.
- Prototipado e investigación en cuantización: el pack incluye métricas de fidelidad (KL, NLL, acuerdo top-1) y scripts de validación (`VALIDATION.json`, `METRICS.json`), lo que lo convierte en un banco de pruebas para estudiar el impacto de la cuantización mixta en modelos multimodales.
- Despliegue en hardware de consumo: al ocupar 15,5 GB en disco y caber en 24 GiB de VRAM, permite ejecutar un modelo multimodal de 7B en una RTX 3090 sin infraestructura de centro de datos.

## Benchmarks y rendimiento

Evaluación con el motor REXL3 estándar, una RTX 3090, decodificación greedy, esfuerzo de razonamiento alto y hasta 8.192 tokens de salida por petición (kit q200v2):

| Metrica | Resultado |
|---|---:|
| KL frente a referencia BF16 (191 posiciones reservadas) | media 0,0137 nats (p50 0,0104; p95 0,0435; max 0,0860) |
| Acuerdo top-1 con la referencia | 93,7 % |
| NLL del siguiente token (pack / referencia) | 2,5858 / 2,5876 |
| GSM8K, 80 filas | 78/80 (97,5 %) |
| HumanEval, 40 filas | 38/40 (95,0 %) |
| IFEval, 40 filas (chequeos estrictos) | 28/40 (70,0 %) |
| BFCL v4 multi-turn base, estructural difícil (20) | 8/20 (40,0 %) |

Trece filas se cortaron en el límite de 8.192 tokens dentro de bucles de razonamiento greedy (una frase repetida hasta el tope, sin respuesta) y se contabilizan como incorrectas: diez de IFEval, dos de HumanEval y una de razonamiento difícil. Las treinta filas de IFEval que terminaron obtuvieron 28 aciertos. Veinte filas de razonamiento difícil se capturaron y diecinueve finalizaron; una revisión manual independiente propone 19/20, pero el autor no la ha aceptado y no se puntúa aquí. SixCat no se ejecutó en este motor.

Rendimiento de servicio con una sola petición, RTX 3090, ventana de 65.536 tokens, caché de prefijo desactivada:

| Categoria de prompt | Tokens de prompt | TTFT | TPOT, spec off → on | Velocidad, spec off → on | Tiempo total, spec off → on |
|---|---:|---:|---|---|---|
| Prosa | 445–520 | 0,34 s | 14,1 → 10,4 ms | 70,7 → 96,4 tok/s | 3,83 → 2,88 s |
| Chat | 63–537 | 0,24 s | 14,1 → 9,8 ms | 70,8 → 102,3 tok/s | 3,84 → 2,73 s |
| Codigo | 63–418 | 0,19 s | 14,1 → 7,5 ms | 71,2 → 132,4 tok/s | 3,78 → 2,11 s |
| Salida estructurada | 63–577 | 0,25 s | 14,1 → 6,5 ms | 70,8 → 152,9 tok/s | 3,76 → 1,86 s |
| Razonamiento (matematicas, logica) | 60–85 | 0,12 s | 14,0 → 7,7 ms | 71,4 → 129,6 tok/s | 3,61 → 2,03 s |
| Documento largo, 32K | 31.603–32.700 | 21,25 s | 16,5 → 22,6 ms | 60,5 → 44,2 tok/s | 25,47 → 27,10 s |
| Documento largo, 64K | 62.715–64.299 | 44,79 s | 18,8 → 33,8 ms | 53,3 → 29,6 tok/s | 49,57 → 53,57 s |

Procesamiento de prompt (tokens de prompt / TTFT), spec off → on: documento de 32K, 1507 → 1501 tok/s; documento de 64K, 1416 → 1411 tok/s. Arranque hasta listo: 21,9 s con caché de página caliente. En 24 de 27 peticiones el modelo seguía escribiendo al alcanzar el tope de 256 tokens, por lo que las filas miden decodificación truncada, no tiempo hasta respuesta completa. La especulación produce salida byte-idéntica en las 27 peticiones, con y sin caché de prefijo. Una segunda pasada con caché desactivada coincidió con la primera dentro del 1,4 % en cada celda de velocidad de generación.

## Requisitos de hardware

- VRAM estimada para inferencia: el pack ocupa 15,5 GB en disco a 4,23 bpw; en una RTX 3090 de 24 GiB queda margen para la ventana de 65.536 tokens y el borrador DSpark. El autor no publica una cifra de VRAM pico medida.
- GPU validadas: RTX 3090 (SM86, 24 GiB) es la única plataforma con mediciones publicadas. No hay datos para A100, H100, RTX 4090 ni otras arquitecturas.
- GPU de consumo: cabe en tarjetas con 24 GiB o más (RTX 3090, RTX 4090, RTX 5090). Por debajo de 24 GiB no se ha validado.
- Opciones de despliegue: exclusivamente el motor REXL3 (`rexl3-serve`, familia `inkling2_loop`). El autor indica explícitamente que no se ha probado con ExLlamaV3 ni con Transformers. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 0,12 a 0,34 s en prompts cortos y de 21 a 45 s en documentos de 32K y 64K; velocidad de generación de 70,7 a 152,9 tok/s en prompts cortos según categoría y especulación, y de 29,6 a 61,0 tok/s en documentos largos.
- Recomendación operativa del autor: usar `--spec none` para documentos largos, ya que la especulación cuesta rendimiento por encima de unos 8K tokens de contexto (el borrador pasa de 25 ms por ronda a profundidad 0 a 61 ms a 61K).

## Comparativa con modelos similares

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que la comparación se limita a parámetros, contexto, licencia y disponibilidad:

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-REXL3-EXL3 (este) | 7,46 B | 65.536 (configurado) | Apache 2.0 | safetensors EXL3 4,23 bpw / motor REXL3 | Hugging Face, 90 descargas |
| thinkingmachines/Inkling-2-Mini (base) | 7,46 B | no disponible | no disponible en esta ficha | BF16 original | Hugging Face (referenciado como base) |
| Alternativas de 7B cuantizadas (p. ej. familias Llama, Qwen, Mistral en GGUF/AWQ) | ~7 B | variable, habitualmente 8K–128K | variable según familia | GGUF, AWQ, GPTQ / llama.cpp, vLLM | amplia |

La comparación de rendimiento frente a otras cuantizaciones del mismo modelo base no es posible con los datos disponibles: la model card solo ofrece la referencia BF16 del propio Inkling-2-Mini (KL 0,0137, acuerdo top-1 93,7 %). No se han publicado resultados de benchmarks de modelos alternativos en la información disponible.

## Limitaciones y advertencias

- Modelo marcado como experimental por el autor; no se recomienda para producción sin validación propia.
- Ecosistema cerrado: solo funciona con el motor REXL3, lo que descarta el stack estándar (Transformers, vLLM, llama.cpp, Ollama, TGI) y ata el despliegue a una herramienta con escasa adopción (90 descargas).
- Método de cuantización SAGE no publicado: no es posible reproducir el empaquetado ni auditar la asignación de precisión por tensor.
- Bucles de razonamiento: 13 de las filas evaluadas se cortaron en el tope de 8.192 tokens repitiendo una frase sin dar respuesta, un fallo relevante para aplicaciones que dependan de respuestas completas.
- IFEval al 70 % (28/40) y BFCL v4 estructural difícil al 40 % (8/20) indican debilidad en seguimiento estricto de instrucciones y en tool calling multi-turno complejo.
- La decodificación especulativa degrada el rendimiento en contextos largos (53,3 → 29,6 tok/s en 64K); requiere configuración manual por escenario.
- No hay información sobre sesgos, composición del dataset de entrenamiento ni evaluación de seguridad del modelo base.
- Idiomas soportados no disponibles; no se puede garantizar calidad fuera del inglés.
- Riesgo de alucinación no cuantificado en la documentación; aplica el comportamiento del modelo base, no evaluado aquí.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base referenciado (thinkingmachines/Inkling-2-Mini) debe verificarse por separado, ya que su licencia no se detalla en esta ficha.
- Capacidades de visión declaradas por el pipeline pero sin evaluación publicada de tareas visuales concretas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/REXL3/Inkling-2-Mini-REXL3-EXL3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Revisión del modelo base citada: `ed40e7da625f594fc9c4990f5f66be24873c22d7`
- Métricas de validación: `VALIDATION.json` y `METRICS.json` en el repositorio
- Huella del pack: `sha256:5edbf7b50399a31cd1699905d948db972ca588980a87e921edfa16757e6aaaa9`
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
