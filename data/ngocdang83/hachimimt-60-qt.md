# ngocdang83/HachimiMT-60-QT

## Resumen

HachimiMT-60-QT es un modelo de traducción automática neuronal especializado en la traducción de chino a vietnamita de novelas web, desarrollado por el usuario ngocdang83. Se trata de la edición "registro clásico" de HachimiMT-60, diseñada para reproducir el estilo de pronunciación arcaico sino-vietnamita conocido como "truyện convert" (ta, ngươi, hắn, nàng, tỷ tỷ, ca ca), que los lectores vietnamitas de novelas web reconocen de inmediato. El modelo destaca por mantener una voz y consistencia de pronombres estable a lo largo de capítulos largos, un problema recurrente en la traducción automática de ficción serializada.

La versión 2.0 (actualizada el 10 de diciembre de 2026) es una reconstrucción completa sobre la misma arquitectura Marian estándar que la versión 1.2, con 56,4 millones de parámetros, activación swish y una configuración de 8 capas de encoder y 8 de decoder. Incorpora un tokenizador SentencePiece actualizado de 24.000 tokens y datos de entrenamiento renovados, lo que amplía el conocimiento de dominio a videojuegos, anime, novela ligera, historia, ciencia, militar, cocina, deportes, finanzas, medicina y terminología moderna de novelas web.

El modelo es relevante para el nicho de traducción literaria automatizada de ficción china al vietnamita, un mercado con gran volumen de contenido serializado. Su licencia CC-BY-4.0 permite uso comercial con atribución, y su reducido tamaño (1,1 GB de repositorio) facilita el despliegue en infraestructura modesta, incluyendo CPU mediante CTranslate2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder), 8 capas encoder / 8 capas decoder, activación swish |
| Parametros totales | 56.397.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2, carpeta `ct2-int8_float32/` incluida); safetensors en precisión original |
| Idiomas soportados | chino (zh) y vietnamita (vi) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors y CTranslate2 (INT8) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Marian estándar, un transformer encoder-decoder con 8 capas en cada bloque y activación swish, totalmente compatible con la librería `transformers` y con CTranslate2. Cuenta con un tokenizador SentencePiece de 24.000 tokens, actualizado en la versión 2.0, lo que obliga a descargar el repositorio completo (pesos, tokenizador y carpeta `ct2-int8_float32/`) en lugar de mezclar pesos de v2.0 con ficheros de tokenizador de v1.2.

El entrenamiento se realizó sobre los datasets `ngocdang83/tran-vi-teacher` y `chi-vi/hirashiba-mt-zh2vi-b-filtered`. Las versiones intermedias documentan un proceso de ajuste incremental: la v1.1 añadió 5.380 frases minadas manualmente sobre expresiones "long-tail" (modismos verbo-objeto, causativo literario 教, términos como 莫不), con 30.000 frases de replay para evitar olvido catastrófico. La v1.2 sumó 3.444 frases nuevas (vistas tres veces cada una) centradas en 861 "celdas" terminológicas, incluyendo jerga web, chengyu, términos de parentesco y errores de rol de sujeto con títulos honoríficos (本座, 朕, 老夫). La v2.0 es una reconstrucción desde cero con datos refrescados y mayor cobertura de dominio. Las traducciones del profesor se validaron con jueces LLM y una muestra de control de calidad fue puntuada por dos agentes revisores independientes (3,6 % de errores).

## Capacidades

- Traducción de chino a vietnamita con registro "convert" (pronombres arcaicos sino-vietnamitas: ta, ngươi, hắn, nàng, tỷ tỷ, ca ca).
- Consistencia de voz y pronombres estable a lo largo de capítulos largos (0 cambios de voz medidos en la prueba de 7 capítulos).
- Manejo de terminología de novelas web: jerga web (打call, 破防, 凡尔赛, 柠檬精), chengyu y modismos (卸磨杀驴, 事半功倍, 八字没一撇, 唇亡齿寒), términos de parentesco (姨父, 妯娌).
- Cobertura de dominios ampliada en v2.0: videojuegos, anime y novela ligera, historia, ciencia y militar, cocina, deportes, finanzas, medicina y términos modernos de novela web.
- Mejor manejo de nombres propios y entidades (apellidos japoneses, nombres occidentales y de famosos) con menos errores de lectura.
- Reducción de repeticiones y errores semánticos en texto general de novela web.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento; es un modelo puramente de traducción texto a texto.

## Casos de uso

- Traducción de novelas web serializadas: el modelo traduce capítulos completos de ficción china al vietnamita manteniendo el registro "convert" y la consistencia de pronombres entre líneas, adecuado para plataformas de lectura que publican capítulos diarios.
- Localización de novelas xianxia y wuxia: el conocimiento específico de terminología de cultivación, títulos honoríficos y modismos chinos permite traducir géneros con vocabulario muy especializado sin perder el tono arcaico.
- Pre-traducción asistida para editores humanos: al reducir errores semánticos y repeticiones, el modelo sirve como primera pasada que un traductor revisa, acelerando el flujo editorial.
- Traducción de contenido de anime y novela ligera: la cobertura de dominio de v2.0 incluye terminología de anime y light novels, útil para comunidades de fansubs y scanlation.
- Procesamiento por lotes en CPU: gracias a la cuantización INT8 de CTranslate2 y su tamaño reducido, puede desplegarse en servidores sin GPU para traducir grandes volúmenes de texto de forma económica.
- Traducción de documentación y contenido histórico o militar: la ampliación de dominio en v2.0 cubre historia, ciencia y militar, lo que permite traducir textos de divulgación con terminología técnica.
- Integración en pipelines de publicación: al ser compatible con `transformers` y CTranslate2, puede integrarse en flujos automatizados de ingesta, traducción y publicación de capítulos.

## Benchmarks y rendimiento

Los datos disponibles son métricas internas del autor, no benchmarks estándar de la comunidad (MMLU, HumanEval, etc. no aplican a un modelo de traducción). Se presentan las mediciones documentadas:

| Metrica | v1.1 | v1.2 |
|---|---|---|
| Tasa de error en términos objetivo (323 frases held-out, jueces LLM) | 31,8 % | 25,5 % |
| Lectura incorrecta en sonda "título + 不要 / 且" (132 frases) | 72,7 % | 14,4 % |
| BLEU en suite limpia de 1.368 frases | 52,9 | 53,0 |
| Tasa de repetición | 0,51 % | 0,58 % |
| Cambios de voz en prueba de 7 capítulos | 0 | 0 |
| Lectura de nombres (13.561 frases, 4.518 nombres) | referencia | +0,06 puntos porcentuales |
| Nombres raros frágiles (230 frases) | 224 | 220 |

No se han publicado resultados de benchmarks estándar comparables (por ejemplo, en conjuntos públicos de traducción zh-vi) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (56,4 M de parámetros); aproximadamente 60-100 MB en INT8 con CTranslate2.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en GTX 1650, RTX 3060, RTX 4090, A100 o H100. No requiere GPU de gama alta.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM; también funciona en CPU.
- Opciones de despliegue: `transformers` (PyTorch), CTranslate2 (carpeta `ct2-int8_float32/` incluida), y cualquier framework compatible con Marian. No se documenta soporte nativo para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles de forma oficial; el autor documenta inferencia con CTranslate2 INT8 y beam 1, una frase por llamada, pero sin cifras de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HachimiMT-60-QT | 56,4 M | no disponible | zh, vi | CC-BY-4.0 | Hugging Face |
| HachimiMT-60 (v1.2) | 57 M | no disponible | zh, vi | no disponible en la información | Hugging Face (mismo autor) |
| Modelos NMT genéricos zh-vi (p. ej. MarianMT de Helsinki-NLP) | variable (decenas de millones) | no disponible | zh, vi | variable según modelo | Hugging Face |

La comparación con modelos NMT genéricos es cualitativa: HachimiMT-60-QT se diferencia por su especialización en registro "convert" y terminología de novela web, mientras que los modelos MarianMT genéricos ofrecen traducción estándar sin ese registro. No se dispone de datos de benchmarks comparativos directos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados explícitamente; al entrenarse sobre novelas web, puede reproducir sesgos de género y culturales presentes en el corpus.
- Riesgo de alucinación: limitado por ser un modelo de traducción, pero se documentan errores semánticos residuales, lecturas erróneas de modismos y nombres raros que cambian de sílaba (por ejemplo, 苏淡月 → "Tô Nhàn Nguyệt").
- Limitaciones de contexto: no se especifica la longitud máxima de contexto; el modelo está pensado para traducción frase a frase o por segmentos, no para documentos completos en una sola pasada.
- Limitaciones de idioma: solo traduce chino a vietnamita; no soporta otros pares de idiomas.
- Casos débiles documentados: 咱们不要吃 ("let's not eat") se traduce como "Chúng ta không cần ăn"; tras 师父 / 为师 + 不要 el modelo usa "không cần"; 放鸽子 ya no es literal pero puede ser incorrecto ("hối hận cho kẻ khác").
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; es obligatorio citar al autor y la licencia.
- Caveat de producción: la v2.0 cambió el tokenizador, por lo que mezclar pesos de v2.0 con ficheros de tokenizador de v1.2 produce resultados incorrectos; debe descargarse el repositorio completo.
- No dispone de tool calling, agentes ni razonamiento multi-paso; no es adecuado para tareas fuera de traducción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ngocdang83/HachimiMT-60-QT
- Versión base HachimiMT-60: https://huggingface.co/ngocdang83/HachimiMT-60-zh-vi
- Dataset de entrenamiento: https://huggingface.co/datasets/ngocdang83/tran-vi-teacher
- Dataset de entrenamiento: https://huggingface.co/datasets/chi-vi/hirashiba-mt-zh2vi-b-filtered
- README en vietnamita: https://huggingface.co/ngocdang83/HachimiMT-60-QT/blob/main/README_vi.md
