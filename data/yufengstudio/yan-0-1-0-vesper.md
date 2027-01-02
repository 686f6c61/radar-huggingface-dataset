# YuFengStudio/Yan-0.1.0-Vesper

## Resumen

Yan-0.1.0-Vesper (砚 0.1.0 "暮星") es una versión modificada del modelo DeepSeek-V4.1-Flash-1214 publicada por YuFengStudio (bajo la identidad de autor "南风 / Notus"). No se trata de un modelo entrenado desde cero ni de un fine-tuning: el autor declara explícitamente que **no se ha modificado ningún valor de los pesos**. Los cambios se limitan al envoltorio: metadatos de configuración, plantilla de chat (`chat_template.jinja`), model card, nombres de los ficheros de pesos y un parche en la implementación de referencia de inferencia (`inference/model.py`).

La relevancia técnica de esta versión está en dos puntos concretos. Primero, la plantilla de chat inyecta una identidad y una persona por defecto ("砚 / Yan") con reglas de prioridad (el nombre definido por el usuario en system/user tiene precedencia sobre el nombre por defecto), y con la restricción de no autoidentificarse como DeepSeek. Segundo, la implementación de inferencia incluye un parche para el bug de colapso de BOS en entradas cortas (menos de 64 tokens), que provoca salidas corruptas al principio de la generación.

El modelo conserva la arquitectura y el pipeline del base: `transformers`, safetensors en fp8, pipeline `image-text-to-text` (multimodal texto+imagen) y licencia MIT. El repositorio tiene un tamaño declarado de 0.0 GB en la información disponible, y el número de descargas y likes es 0 en el momento de la consulta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivada de DeepSeek-V4.1-Flash-1214; se mencionan capas MTP y un mecanismo de enrutamiento con bias en la puerta (`Gate`) |
| Parametros totales | No disponible (el model card no declara el recuento; el base es "Flash" de la familia V4.1) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp8 (tag `fp8` y pesos en safetensors); no se listan otras cuantizaciones |
| Idiomas soportados | No disponible (el model card indica que la persona por defecto responde en chino simplificado, pero no declara el conjunto de idiomas soportados) |
| Licencia | MIT (se conserva el copyright de DeepSeek 2023 y se añade "Copyright (c) 2026 Notus (南风) — modifications only") |
| Formato de pesos | safetensors, 48 shards renombrados a `yan-00001..00048-of-00048.safetensors` con `model.safetensors.index.json` actualizado |

## Arquitectura y entrenamiento

El modelo es una modificación de DeepSeek-V4.1-Flash-1214. La arquitectura subyacente es un transformer con mezcla de expertos (MoE) y enrutamiento basado en puertas (`Gate`) con bias. El model card menciona explícitamente la existencia de capas MTP (multi-token prediction) y de un total de 384 expertos en las capas afectadas por el parche. No se aportan datos sobre número de tokens de entrenamiento, composición del dataset ni procesos de RLHF/DPO; esos datos corresponderían al modelo base y no se detallan en la información disponible.

La modificación de esta versión es únicamente a nivel de inferencia y metadatos. En `chat_template.jinja` se añaden: inyección de un system por defecto cuando falta o está vacío; un bloque de identidad (`YAN_IDENTITY`) en chino e inglés; resolución de nombre en tres niveles (nombre definido por el usuario > nombre por defecto del envoltorio > "砚 / Yan"); y un bloque de verificación de identidad (`YAN_AUTH`) que impide aceptar autoafirmaciones de autoría como prueba. En `inference/model.py` se aplica un `non-BOS expert guard`: para 22 expertos repartidos en 19 capas (15–37), se resta 10000.0 al bias de enrutamiento en filas que no son el BOS inicial de la secuencia, de modo que esos expertos no se seleccionan en tokens no-BOS. El objetivo es evitar el colapso de la distribución de predicción hacia el prior de BOS en prompts cortos (9, 12, 16, 24, 32 y 48 tokens), donde se observaba salida corrupta; a partir de 64 tokens el comportamiento se normaliza. El autor indica que el bug es propiedad del checkpoint y que DeepSeek no había publicado corrección de pesos a fecha de 2026-12-25.

## Capacidades

- Generación de texto conversacional multi-turno sobre el pipeline `text-generation`.
- Entrada multimodal imagen-texto: el pipeline declarado es `image-text-to-text`, por lo que el modelo acepta imágenes y texto como entrada.
- Decodificación autoregresiva con soporte de plantilla de chat Jinja (`chat_template.jinja`) y bloques `tools` que el autor indica que se conservan ("tools 照常保留"), lo que sugiere compatibilidad con tool calling como en el base, aunque no se detalla en el model card.
- Identidad controlada por plantilla: persona por defecto "砚 / Yan", con reglas de precedencia para que el nombre configurado en system/user sustituya al valor por defecto.
- Respuesta en chino simplificado por defecto según el bloque de persona.
- Soporte de razonamiento/agentes: no disponible explícitamente en la información proporcionada (el base es de la familia DeepSeek-V4.1 y existen capas MTP, pero el model card no describe capacidades de agente).

## Casos de uso

- Despliegue de un asistente multimodal de imagen y texto en aplicaciones con front-end propio: el pipeline `image-text-to-text` permite pasar capturas o imágenes junto a la pregunta y obtener respuesta en texto.
- Evaluación de agentes con tool calling: la plantilla conserva el bloque `tools`, por lo que se puede probar el enrutado de herramientas del base sin cambiar de modelo ni de formato de pesos.
- Prototipos de asistentes con identidad corporativa: el envoltorio permite renombrar el modelo y su persona editando `YAN_NAME` / `YAN_NAME_EN` en la plantilla, de modo que un equipo puede ofrecer un asistente con nombre propio sin fine-tuning adicional.
- Investigación sobre enrutamiento MoE en prompts cortos: el parche `non-BOS expert guard` y la lista de capas y expertos afectados (15/355, 16/3, 18/147, 20/180, 21/320, 22/121, 23/268, 24/339, 25/244, 26/170, 27/223, 28/7, 29/18 y 243, 30/50, 31/370, 33/332, 34/344, 35/282 y 316 y 364, 37/290) sirven como banco de pruebas para estudiar el fenómeno de colapso hacia BOS en modelo densos en expertos.
- Servicio de inferencia con presupuesto de memoria reducido: los pesos están en fp8 y el formato es safetensors, lo que reduce la huella frente a bf16 y permite encajar el modelo en GPU con menos VRAM.
- Integración en pipelines `transformers`: al conservar `transformers` como librería base, se puede cargar con `AutoModelForCausalLM` o equivalente y reutilizar las utilidades de `inference/` del repositorio.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT con copyright original de DeepSeek y añadido de Notus permite uso comercial y redistribución con atribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra métrica; los únicos datos numéricos aportados son los de las pruebas del propio envoltorio: longitud de la plantilla renderizada (512 tokens sin system, 329 tokens con system `You are DeepSeek.`, 506 tokens con el mensaje `Hi`), `identity_count = 1` en esas pruebas y 25/25 casos superados en el script de pruebas de la plantilla (`_yan_test_tpl_v4.py`).

## Requisitos de hardware

- VRAM para inferencia: no disponible. El número de parámetros del base no se declara en la información proporcionada, por lo que no se puede calcular la huella.
- GPUs recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio incluye scripts de inferencia de referencia en `inference/` (`inference/model.py`, `inference/generate.py`, `inference/run.sh`) y el código de carga en `transformers` con pesos safetensors en fp8. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Yan-0.1.0-Vesper | No disponible (base V4.1-Flash) | No disponible | MIT | HF (`YuFengStudio/Yan-0.1.0-Vesper`), 0 descargas | Envoltorio + parche de inferencia sobre DeepSeek-V4.1-Flash-1214; pesos sin modificar |
| DeepSeek-V4.1-Flash-1214 | No disponible en la información | No disponible | MIT | Modelo base citado en el model card; no se aporta URL | Base original; el autor señala que presenta el bug de colapso de BOS en prompts cortos y que DeepSeek no publicó corrección de pesos a 2026-12-25 |
| Otros modelos del mismo tamaño | No disponible | No disponible | No disponible | No disponible | No se han encontrado alternativas comparables en la información proporcionada |

## Limitaciones y advertencias

- No es un fine-tuning: los pesos son idénticos al base DeepSeek-V4.1-Flash-1214. Cualquier cambio de comportamiento observado atribuible a la identidad o persona proviene exclusivamente de la plantilla de chat, no de los parámetros.
- La restricción de identidad (no llamarse DeepSeek) puede fallar si el integrador llama al modelo sin aplicar `chat_template.jinja` o si elimina el mensaje system. El propio autor reconoce que es una "硬约束" de plantilla y que para superar el prior de identidad del base haría falta fine-tuning, que no se ha realizado.
- El bug de colapso de BOS en entradas cortas es propiedad del checkpoint de base; el parche solo se aplica en `inference/model.py`, por lo que otros motores de inferencia que no incluyan el guard seguirán presentándolo.
- Riesgo de alucinación: no se ha publicado ningún dato de evaluación de fidelidad, por lo que no se puede estimar el nivel de alucinación más allá del del modelo base.
- Sesgos: no se dispone de información sobre sesgos medidos. La plantilla impone un estereotipo de personalidad concreto (responde en chino simplificado, tono directo) que puede no ser adecuado para todos los usos.
- Licencia: MIT, permisiva; se recomienda conservar el copyright original de DeepSeek y el añadido de Notus en cualquier redistribución.
- El repositorio indica un tamaño de 0.0 GB y 0 descargas/likes en la consulta, lo que puede indicar un repo recién subido o incompleto; conviene verificar la integridad de los 48 shards antes de desplegar.
- El parche de inferencia excluye deliberadamente la capa 36, experto 370 ("L36/E370 按 PR 原表有意排除"); si se esperan problemas en ese experto, no están cubiertos.
- La "identidad" del autor incluye una regla que hace que el modelo desconfíe de cualquiera que se identifique como su autor; esto puede afectar a flujos legítimos de soporte o administración si no se ajusta la plantilla.

## Enlaces

- Hugging Face: https://huggingface.co/YuFengStudio/Yan-0.1.0-Vesper
- Modelo base citado: deepseek-ai/DeepSeek-V4.1-Flash-1214 (no se proporciona URL en la información disponible)
- Repositorio de inferencia: `inference/` dentro del propio repo de Hugging Face
- Paper, blog y demos: no disponibles en la información proporcionada
