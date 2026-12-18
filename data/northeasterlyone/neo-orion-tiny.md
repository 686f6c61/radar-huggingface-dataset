# northeasterlyone/neo-orion-tiny

## Resumen

Neo Orion Tiny es un modelo de lenguaje de tipo decoder-only, de arquitectura Llama, entrenado desde cero en turco por el desarrollador Northeasterly One. Con solo 5,51 millones de parámetros (de los cuales 1,57 M corresponden a embeddings), es un modelo de escala extremadamente reducida concebido para ejecutarse en dispositivos con recursos muy limitados: Raspberry Pi, teléfonos, navegadores (ONNX, WebGPU, WASM) o incluso sin GPU. El archivo de pesos en fp32 ocupa 21 MB y en bf16 unos 11 MB.

Se trata de un modelo base, no afinado para instrucciones ni para conversación: su función es continuar texto en turco. Aprende gramática, sufijos, puntuación y estructura del idioma, pero su conocimiento del mundo es muy limitado y sus salidas pueden ser incorrectas. Es relevante ahora como ejemplo de entrenamiento reproducible desde cero (el autor publica detalles de hardware, duración, tokens y datos) y como herramienta barata para experimentos de tokenización, cuantización, filtrado de datos o ajuste fino en tareas muy acotadas. El contexto máximo es de 1024 tokens y el modelo está publicado bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Llama decoder-only (RoPE, RMSNorm, SwiGLU, GQA, embeddings atados) |
| Parámetros totales | 5.509.056 (5,51 M); embeddings: 1,57 M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantización | no disponible (el autor menciona experimentos con int8/int4 como caso de uso, no cuantizaciones publicadas) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 (el paquete pip `neo-orion` es MIT) |
| Formato de pesos | safetensors (librería transformers); fp32 ~21 MB, bf16 ~11 MB |
| Capas × anchura | 10 × 192 |
| Cabezas de atención | 6 cabezas, 2 cabezas clave-valor (GQA) |
| Tokenizador | BPE a nivel de byte propio, 8192 tokens (dígitos individuales) |
| Pipeline | text-generation |
| Descargas / likes | 361 descargas, 1 like |

## Arquitectura y entrenamiento

El modelo sigue el diseño Llama: transformer decoder-only con RoPE para codificación posicional, RMSNorm, activación SwiGLU, atención con query grouping (6 cabezas de consulta y 2 de clave-valor) y embeddings de entrada y salida atados. La configuración es profunda y estrecha (10 capas de anchura 192), una elección habitual en modelos pequeños para maximizar capacidad por parámetro. El tokenizador es un BPE a nivel de byte entrenado por el propio autor con 8192 tokens, en el que los dígitos se tokenizan uno a uno.

El entrenamiento se realizó desde cero (sin pesos de ningún otro modelo) en una única NVIDIA L4 de 24 GB en Google Colab, durante aproximadamente 2,8 horas, con 1,78 mil millones de tokens vistos en una época. Los datos proceden de tres corpus en turco (`tur_Latn`): epfml/FineWeb2-HQ (940 M tokens), HuggingFaceFW/fineweb-2 (600 M tokens) y HuggingFaceFW/finepdfs (242 M tokens), todos bajo licencia ODC-By 1.0. El pipeline de limpieza eliminó Wikipedia y derivados (por URL e huella de texto), filtró contenidos de apuestas, adultos, spam, documentos muy cortos, no turcos, código y documentos con mucha repetición, deduplicó y enmascaró correos, teléfonos e IP. La optimización usó AdamW con bf16 y un schedule WSD (warmup, stable, decay del 20 % final). No se menciona RLHF ni DPO.

## Capacidades

- Generación y continuación de texto en turco, con modelado de gramática, sufijos, puntuación y formato.
- Puntuación de fluidez mediante perplejidad (útil para ordenar o filtrar textos).
- Aprendizaje de representaciones de bajo nivel para ajuste fino en tareas estrechas.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No es un modelo de chat: no sigue instrucciones ni mantiene conversaciones.
- Capacidad multilingüe: solo turco.
- No dispone de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Docencia y formación: mostrar en segundos cómo funciona un modelo de lenguaje y permitir experimentos de ajuste fino en un portátil durante talleres, cursos o competiciones.
- Dispositivos embebidos y sin conexión: completar texto en turco en Raspberry Pi, teléfonos o navegador mediante ONNX, WebGPU o WASM, sin GPU y con un archivo de 21 MB.
- Videojuegos y contenido interactivo: generar réplicas de NPC o inicios aleatorios de frases, nombres e historias en turco con latencia muy baja.
- Puntuación de fluidez: calcular la perplejidad de textos para ordenar salidas de OCR o de reconocimiento de voz, o para detectar textos corruptos o traducciones automáticas deficientes.
- Punto de partida para ajuste fino: adaptar el modelo a clasificación, plantillas cortas, autocompletado o sugerencia ortográfica con conjuntos de datos pequeños.
- Investigación en tokenización, filtrado de datos, escalado y cuantización (int8/int4) con un modelo base turco rápido y barato.
- Prototipado rápido: montar la tubería de una idea antes de pasar a un modelo grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor proporciona únicamente métricas de validación sobre un conjunto de validación separado:

| Métrica | Valor |
|---|---|
| Pérdida de validación | 3,2647 |
| Perplejidad | 26,2 |
| Bits por byte | 1,188 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (21 MB de pesos más activaciones y KV cache para 1024 tokens); en bf16 ~11 MB.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (RTX 3060, RTX 4090, etc.) es sobrada. El entrenamiento se realizó en una NVIDIA L4 de 24 GB.
- Cabe en cualquier GPU consumer y en dispositivos sin GPU (Raspberry Pi, teléfonos, navegador).
- Opciones de despliegue: transformers, text-generation-inference (el repo incluye el tag `text-generation-inference` y `endpoints_compatible`), paquete pip `neo-orion` / `northeasterlyone`, y exportación a ONNX, WebGPU o WASM según el autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada para modelos de este tamaño en turco. Como referencia estructural, se indica la categoría:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Neo Orion Tiny | 5,51 M | 1024 | Apache 2.0 | Hugging Face, pip |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones, no conversa y no debe usarse como asistente.
- Conocimiento del mundo muy limitado: los ejemplos de la model card muestran continuaciones incoherentes o falsas (por ejemplo, respuestas erróneas a preguntas factuales). Riesgo alto de alucinación.
- Contexto máximo de 1024 tokens, insuficiente para documentos largos.
- Solo turco; no soporta otros idiomas.
- No apto para contenido que requiera exactitud ni para decisiones de salud, derecho o finanzas.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios; el paquete pip asociado es MIT.
- En producción, conviene validar las salidas y no confiar en la coherencia factual.
- Los datos de entrenamiento proceden de corpus web bajo ODC-By 1.0; el autor aplicó filtrado, pero no se detallan auditorías de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/northeasterlyone/neo-orion-tiny
- Familia de modelos: https://huggingface.co/northeasterlyone
- Dataset epfml/FineWeb2-HQ: https://huggingface.co/datasets/epfml/FineWeb2-HQ
- Dataset HuggingFaceFW/fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset HuggingFaceFW/finepdfs: https://huggingface.co/datasets/HuggingFaceFW/finepdfs
