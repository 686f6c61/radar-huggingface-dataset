# tattrongvu/Jeffan-35B-A3B-0512

## Resumen

Jeffan-35B-A3B-0512 es un modelo de investigación derivado por fine-tuning de Qwen4-35B-A3B, publicado por el usuario tattrongvu. No es un modelo generativo al uso: responde preguntas de decisión estructuradas (elección múltiple, sí/no y puntuación) leyendo la distribución del siguiente token sobre códigos de opción en un único forward pass, sin generar texto. La entrada es un estado (documento, conversación, lista de herramientas) y una o varias preguntas; la salida es una probabilidad por opción.

El modelo conserva la arquitectura del base: un transformer MoE con 40 capas, 256 expertos enrutados con 8 activos por token más un experto compartido, tablas de embedding n-gram y una torre de visión (no utilizada en este fine-tuning). Los pesos están en bf16 y suman 56,82 mil millones de parámetros totales, con unos 3 mil millones activos por token. El contexto de prompt llega a 98.304 tokens con el servidor de inferencia incluido.

Su relevancia es doble: por un lado, es un ejemplo temprano de fine-tuning sobre Qwen4-35B-A3B, cuya arquitectura aún no está en releases estables de vLLM (solo en main desde el commit 937ab3837); por otro, propone un paradigma de "modelo de decisión" con API propia (`/v1/systemone`, `/v1/decisions`) que devuelve probabilidades calibradas en lugar de texto libre, útil para enrutado y clasificación determinista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B): 40 capas, 256 expertos enrutados, 8 activos por token, experto compartido, embedding n-gram, torre de visión y capa de multi-token prediction presentes pero no usadas |
| Parametros totales | 56.823.261.843 (56,82B) |
| Parametros activos | ~3B por token (según model card) |
| Longitud de contexto | Hasta 98.304 tokens de prompt (servidor de referencia) |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; no se documentan GGUF ni otras) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), tokenizer fast de Hugging Face, sin código remoto |

## Arquitectura y entrenamiento

El modelo reutiliza el layout y los nombres de fichero del base Qwen4-35B-A3B: 40 capas, 256 expertos enrutados con 8 activos por token más un experto compartido, tablas de embedding n-gram y atención causal con el indexador de atención dispersa del base. La torre de visión y la capa de multi-token prediction se conservan en los pesos pero no se usan en inferencia de decisión (`--language-model-only`). El tokenizador es el fast tokenizer del base, con los mismos ids de token.

El fine-tuning convierte el modelo en un clasificador de decisión: cada pregunta se renderiza en un prompt propio (línea de sistema fija, `State:`, `Question:`, `Options:` con códigos `A`, `B`, …, línea de cierre, plantilla de chat con thinking off) y la respuesta se lee como la distribución del siguiente token sobre los códigos de opción, renormalizada. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO. La innovación técnica destacable es el readout de probabilidades en un solo forward pass, con latencia mediana de 24 ms en una NVIDIA B200 sobre la suite pública del Jev Decision Index 0.3.

## Capacidades

- Respuesta a preguntas de decisión estructuradas: elección múltiple (`choice`), sí/no (`noul`) y puntuación (`score`) sobre un estado dado.
- Salida de probabilidades por opción en lugar de texto generado, con hasta 255 opciones por pregunta (códigos `A`, `B`, …).
- Lectura de estados largos: documentos, conversaciones o listas de herramientas de hasta 98.304 tokens.
- Enrutado y clasificación determinista: la respuesta es un vector de probabilidades renormalizado sobre los códigos de opción.
- Integración con vLLM mediante el plugin `jeffan_vdec`, que implementa la estrategia de lectura del modelo en los endpoints `/v1/systemone` y `/v1/decisions`.
- Compatibilidad con el SDK de OpenAI (`client.decisions.create`) a través del endpoint `/v1/decisions`.
- Soporte de tool calling / function calling: no disponible como capacidad generativa; el modelo no genera texto ni llamadas a herramientas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión y audio: no disponibles en este fine-tuning (la torre de visión existe pero no se usa).

## Casos de uso

- Enrutado de tickets de soporte: dado el texto de un ticket como estado, el modelo devuelve la probabilidad de cada equipo (facturación, envíos, soporte técnico) en un solo forward pass, lo que permite umbrales de confianza y derivación automática con latencia de decenas de milisegundos.
- Clasificación de documentos largos: con 98.304 tokens de contexto, puede leer contratos, informes o hilos de correo completos y responder preguntas de elección múltiple sobre su contenido sin truncar.
- Moderación y políticas: preguntas de sí/no (`noul`) sobre si un contenido incumple una política concreta, con probabilidad calibrada para decidir revisión humana.
- Puntuación de urgencia o severidad: preguntas de tipo `score` con criterios ordinales (bajo, medio, alto) que devuelven una puntuación esperada y la distribución completa, útil en triaje.
- Selección de herramientas en agentes: dado un estado con la lista de herramientas disponibles, el modelo elige la herramienta adecuada como pregunta de elección múltiple, sin generar texto y con probabilidades por herramienta.
- Evaluación de respuestas en pipelines de RLHF: usar el modelo como juez binario o de elección múltiple sobre pares de respuestas, aprovechando la salida probabilística para agregar preferencias.
- Extracción de decisiones en conversaciones multi-turno: leer un historial completo y responder preguntas estructuradas sobre intención, sentimiento o siguiente acción.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Jev Decision Index 0.3 (suite pública completa) | 69,41 |
| Latencia mediana (suite completa, 1x NVIDIA B200) | 24 ms |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bf16 ocupan aproximadamente 113,7 GB (tamaño del repo), por lo que se necesita al menos una GPU con 140 GB o más para servirlos completos, o bien tensor parallelism entre varias GPU.
- GPU recomendadas: NVIDIA B200 (verificada por el autor, 24 ms de latencia mediana), H100 80 GB en configuración multi-GPU, A100 80 GB en multi-GPU; no cabe en GPU de consumo (RTX 4090, 24 GB) en bf16.
- Opciones de despliegue: vLLM nightly del commit `937ab3837` (2026-12-04) con el plugin `jeffan_vdec` en `PYTHONPATH` y `JEFFAN_VDEC=1`; transformers para carga directa; no se documentan llama.cpp, Ollama ni TGI para esta arquitectura.
- Comando de servicio de referencia: `vllm serve tattrongvu/Jeffan-35B-A3B-0512 --language-model-only --tokenizer-mode hf --max-model-len 98312 --gpu-memory-utilization 0.85 --max-num-batched-tokens 8192 --max-logprobs 255 --logprobs-mode processed_logprobs`.
- Latencia y throughput: latencia mediana de 24 ms por suite en B200; no se documenta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jeffan-35B-A3B-0512 | 56,82B totales, ~3B activos | 98.304 tokens | Decisiones estructuradas con readout probabilístico | Apache 2.0 | Hugging Face, vLLM nightly + plugin |
| Qwen4-35B-A3B (base) | 56,82B totales, ~3B activos | No disponible en la información | Generación de texto e imagen-texto | Apache 2.0 | Hugging Face, vLLM main desde 937ab3837 |
| Modelos de clasificación generativos tipo LLM-as-judge | Variable | Variable | Generación de texto con parsing posterior | Variable | Amplia |

No se dispone en la información proporcionada de resultados comparables de benchmarks entre Jeffan y el base Qwen4-35B-A3B ni con otros modelos de decisión.

## Limitaciones y advertencias

- El modelo no genera texto: solo devuelve probabilidades sobre códigos de opción; no sirve para tareas generativas, tool calling ni agentes que requieran emitir texto.
- El formato de prompt es fijo (línea de sistema, `State:`, `Question:`, `Options:`, plantilla de chat con thinking off); otros formatos pueden dar resultados distintos.
- Requiere vLLM nightly de un commit concreto (937ab3837) y el plugin `jeffan_vdec`; las releases estables de vLLM devuelven HTTP 501 para esta arquitectura.
- No se documentan sesgos conocidos, idiomas soportados ni composición del dataset de entrenamiento, lo que dificulta evaluar su robustez fuera del dominio de la suite Jev.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de calibración: las probabilidades pueden estar mal calibradas fuera de la distribución de entrenamiento.
- El rendimiento de 69,41 en el Jev Decision Index 0.3 es el único dato de evaluación disponible; no hay comparación con el base ni con alternativas.
- Aunque la licencia es Apache 2.0, el modelo base Qwen4-35B-A3B también es Apache 2.0 según la información disponible; conviene verificar los términos del base para uso comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, y fue creado el 2026-12-05; es un artefacto de investigación sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/tattrongvu/Jeffan-35B-A3B-0512
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Plugin de inferencia: `inference/vllm_decisions/` dentro del repositorio (paquete `jeffan_vdec`, Apache 2.0)
- Motor de renderizado: `inference/dm_decision_engine/render.py` dentro del repositorio
- Commit de vLLM con soporte de arquitectura: `937ab3837` (2026-12-04), wheels en https://wheels.vllm.ai/937ab3837e9b19af5e79681c800e3c2edd3920e5/
- Paper, blog o demo: no disponibles en la información proporcionada.
