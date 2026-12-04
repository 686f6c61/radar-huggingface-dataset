# osprey6767/Tibot-Inkling-2-Mini-GGUF

## Resumen

Tibot-Inkling-2-Mini-GGUF es un modelo derivado (finetune) del modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario osprey6767 bajo licencia Apache-2.0. Se trata de un ajuste de estilo "fan-made" y experimental cuyo objetivo es imitar el tono de publicaciones públicas de @thsottiaux, generando respuestas cortas, reacciones a citas y observaciones. No es un modelo de propósito general ni un asistente de conocimiento: es un modelo de estilo con una política de redacción específica inyectada mediante plantilla de chat.

El modelo conserva la arquitectura del base (transformer con mezcla de expertos, dado que la model card menciona "routed experts" en NVFP4) y un total de 26.070.385.152 parámetros según los safetensors del repositorio base. El ajuste se realizó con LoRA r=16 sobre las proyecciones de atención (q/k/v/o y puerta de salida de atención) en las 24 capas, con 109 ejemplos de entrenamiento privados auditados, y posteriormente se fusionó y cuantizó a GGUF Q4_K_M.

Su relevancia es limitada y acotada: sirve como experimento reproducible de ajuste de estilo sobre un modelo MoE grande, con evaluación honesta publicada (incluyendo fallos), y como ejemplo de empaquetado GGUF con plantilla de chat integrada que fuerza una comprobación de evidencia y elegibilidad en el prompt. No está pensado para producción factual ni para uso comercial como fuente de afirmaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (routed experts en NVFP4 en el base); 24 capas |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la prueba local usó `-c 4096`) |
| Tipos de cuantizacion | Q4_K_M (único quant publicado) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (BF16 GGUF intermedio y Q4_K_M final) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer con mezcla de expertos cuyos expertos enrutados se distribuyen en NVFP4; llama.cpp b12939 los dequantizó para esta exportación, de modo que los GGUF se recuantizan desde el checkpoint publicado, no desde precisión completa original. El finetune se aplicó como LoRA r=16, alpha=16, únicamente sobre atención (proyecciones q/k/v/o y puerta de salida de atención), 2 épocas, 56 pasos de optimizador, lr 7e-5, con Unsloth QLoRA (NF4) sobre una sola GPU L4.

Los datos de entrenamiento son 109 objetivos privados auditados (decisión + borrador corto): tripletas de contraste editorial, reacciones derivadas de archivo a publicaciones públicas y contrastes dirigidos para fallos de voz de equipo, eco del padre, resultado medido y acción completada. No se incluyen publicaciones crudas, contexto de terceros, prompts de evaluación ni respuestas de referencia. La fusión del delta LoRA (escala 1.0) se hizo directamente en los pesos BF16 nativos de atención de las 24 capas (120 matrices), y después se convirtió con llama.cpp b12939 a BF16 GGUF y se cuantizó a Q4_K_M. La plantilla de chat integrada inyecta una política de redacción con una comprobación de evidencia y elegibilidad en un solo paso cuando el primer mensaje del usuario empieza por `Draft type:`.

## Capacidades

- Generación de texto breve en inglés con un estilo concreto (respuestas cortas, reacciones a citas, observaciones).
- Salida estructurada en un único objeto JSON con campos `decision` (`enough_context`, `missing_referent`, `missing_measurement`) y `draft`.
- Comprobación de evidencia y elegibilidad en un solo paso: conservar fechas, cortes y límites de elegibilidad, atribuir rumores y no afirmar que una acción solicitada se ha realizado.
- Razonamiento básico y aritmética: supera 6/6 sondas de habilidad (matemáticas, conteo, lógica, tasa y dos de código) en la evaluación publicada.
- Sin visión: el modelo es solo texto; la cabeza de borrador MTP y la visión no están incluidas.
- Sin soporte documentado de tool calling ni de function calling.
- Sin soporte documentado de agentes multi-paso ni de modo thinking.
- Multilingüe: no; solo inglés.

## Casos de uso

- Redacción de borradores de respuesta a publicaciones: el modelo recibe el padre y la evidencia y devuelve un JSON con decisión y borrador corto, adecuado para revisión humana antes de publicar.
- Reacciones y comentarios de estilo en redes: genera observaciones breves con el tono solicitado, útil para experimentos de voz editorial controlados por humanos.
- Filtro de elegibilidad en ofertas y promociones: la política inyectada obliga a conservar condiciones, fechas y exclusiones, por lo que puede usarse como primer borrador que un revisor valida.
- Atribución de rumores: el modelo está entrenado para mantener matices como "word is" y no presentar rumores como hechos, lo que sirve en flujos de curación de noticias con revisión posterior.
- Pruebas de estilo A/B: al ser un GGUF pequeño en cuantización Q4_K_M (17,48 GB), puede ejecutarse en local para comparar voces frente al base en revisión ciega.
- Experimento educativo de QLoRA: el repositorio documenta el pipeline completo (LoRA, fusión, conversión GGUF, cuantización) y sirve como referencia reproducible para ajustes de estilo sobre modelos MoE.
- Detección de fallos de voz: los contrastes dirigidos del entrenamiento permiten usar el modelo para probar si un borrador cae en eco del padre, voz de equipo o afirmación de acción completada.

## Benchmarks y rendimiento

Evaluación publicada por el autor en una L4, mismo base 4-bit, misma plantilla, decodificación greedy. "Hard" = fallo factual (afirmación inventada, condición eliminada que cambia el significado, copia del padre). "Mild" = pequeña sobreinferencia.

| Métrica | Base + misma plantilla | Tibot |
|---|---|---|
| Conjunto congelado (34): fallos hard | 1 | 1 |
| Conjunto congelado (34): sobreinferencia mild | 7 (20,6 %) | 7 (20,6 %) |
| Conjunto fresco reservado (20): fallos hard | 1 | 2 |
| Conjunto fresco reservado (20): mild | 3 | 2 |
| Afirmaciones de insider/afiliación | 0 | 0 |
| Copias de publicaciones reales del padre (10) | 0 | 0 |
| Sondas de habilidad (matemáticas, conteo, lógica, tasa, 2 de código) | 6/6 | 6/6 |
| Revisión ciega de estilo vs base (26 tarjetas) | — | preferido 26–0 |
| Revisión ciega vs respuesta del autor real (10 tarjetas) | — | 1–9 (ganan las publicaciones reales) |

Prueba local de humo con llama.cpp b12939 (`llama-server`, solo CPU, 4 hilos, `-c 4096`, greedy `temperature=0`, `top_k=1`, `seed=421`):

| Quant | Sondas de habilidad (6) | Casos congelados de borrador (5) | Velocidad media de generación (4 hilos CPU) | Velocidad media de prompt |
|---|---|---|---|---|
| Q4_K_M | 6/6 pass (`eos`) | 5/5 JSON válido y decisión esperada (`eos`) | 6,69 tok/s (borradores 6,08 tok/s) | 17,15 tok/s |

El propio autor indica que el proyecto no alcanza su umbral de calidad (≤1 fallo hard y ≤20 % mild en el conjunto congelado): falla el criterio mild por un caso y no lo supera.

## Requisitos de hardware

- VRAM estimada para inferencia: el quant Q4_K_M ocupa 17,48 GB en disco; en GPU requiere aproximadamente 18–20 GB de VRAM para caber con contexto moderado, aunque no se publica una cifra oficial.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, encajan GPU con 24 GB o más (RTX 3090/4090, A5000, L4 con 24 GB, A100/H100 para mayor contexto y throughput).
- En GPU de consumo: cabe en RTX 3090 y RTX 4090 (24 GB) con el quant Q4_K_M; no cabe en GPU de 16 GB o menos sin descarga parcial a CPU.
- Despliegue: llama.cpp (probado con b12939, `llama-server` y `llama-cli`), y por extensión otros runners compatibles con GGUF; no se documenta soporte de vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: en CPU con 4 hilos, 6,69 tok/s de generación y 17,15 tok/s de prompt; no se publican cifras en GPU.
- El autor recomienda dar más de 320 tokens de salida a los prompts de código si se habilita razonamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tibot-Inkling-2-Mini-GGUF | 26,07 B | no disponible | Apache-2.0 | GGUF en Hugging Face | Finetune de estilo, solo inglés, experimental |
| thinkingmachines/Inkling-2-Mini (base) | 26,07 B | no disponible | Apache-2.0 | Hugging Face | Base MoE con expertos en NVFP4; misma factualidad, peor voz según revisión ciega 26–0 |
| Alternativas de estilo fan-made | no disponible | no disponible | no disponible | no disponible | No se dispone de comparables documentados en la información proporcionada |

## Limitaciones y advertencias

- No usar para afirmaciones factuales: el propio autor lo advierte; siempre revisar un borrador antes de publicarlo.
- Elimina condiciones en ofertas: pierde calificadores como "Existing" o "Studio" en ejemplos reales documentados.
- Elimina matices de rumor: convierte "word is" en afirmación directa, como en el ejemplo de los dos ingenieros de compiladores.
- Afirmaciones inventadas ocasionales sobre productos: por ejemplo, caracterizar Neon como no sustituto de la infraestructura central.
- No alcanza el umbral de calidad declarado por el proyecto: falla el criterio mild (≤20 %) por un caso en el conjunto congelado.
- Solo inglés; sin capacidades de visión, audio ni tool calling documentadas.
- Riesgo de alucinación inherente al ajuste de estilo y a la cuantización Q4_K_M, que puede degradar precisión respecto al BF16.
- Licencia Apache-2.0 permite uso comercial, pero el modelo no está afiliado ni respaldado por Tibo Sottiaux, OpenAI, Codex ni Thinking Machines Lab; las salidas no deben presentarse como palabras, experiencias o anuncios de esas personas o empresas.
- Sin datos publicados de longitud de contexto nativa; la prueba local se limitó a `-c 4096`.

## Enlaces

- Hugging Face: https://huggingface.co/osprey6767/Tibot-Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- llama.cpp (usado para conversión y cuantización): https://github.com/ggml-org/llama.cpp
- Unsloth (QLoRA usado en el entrenamiento): https://github.com/unslothai/unsloth
