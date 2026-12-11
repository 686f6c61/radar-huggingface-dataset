# Praveenrajus/jevify-qwen3.5-4b-t2

## Resumen

jevify-qwen3.5-4b-t2 es un modelo de decisión de tipo "System One" construido sobre el backbone Qwen/Qwen3.5-4B por el autor Praveenrajus. No genera texto libre: lee un estado (por ejemplo, el texto de un ticket de soporte), responde preguntas tipadas y devuelve distribuciones de probabilidad calibradas sobre las que el código de la aplicación puede ramificar. Expone tres primitivas: `choice` (elegir entre K opciones), `score` (posicionar en K niveles ordenados) y `noul` (probabilidad única de que una afirmación sea cierta).

El repositorio contiene únicamente lo que Jevify añade al backbone: 2.891.275 parámetros de cabezas de decisión (11,6 MB) y un adaptador LoRA de rango 16 (85 MB, 21.233.664 parámetros) que se fusiona en el backbone al cargar, más la receta de calibración. El backbone se descarga de su propio repositorio en tiempo de carga, por lo que no se duplica ni se relicencia. La relevancia reside en que la calibración es el objetivo de entrenamiento (reglas de puntuación estrictamente propias), no un ajuste posterior.

La arquitectura subyacente es un transformer denso de 4B de parámetros (Qwen3.5-4B) con cabezas de decisión añadidas como residual sobre el log-score del propio modelo. El modelo está etiquetado como `text-classification` y se distribuye con licencia Apache 2.0. El tamaño del repositorio es de 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5-4B) con cabezas de decisión residuales y adaptador LoRA de rango 16 fusionado |
| Parametros totales | 4B (backbone) + 2.891.275 (cabezas) + 21.233.664 (LoRA, fusionado al cargar) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés principalmente (English-first, según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen/Qwen3.5-4B, un transformer denso de 4B de parámetros. Sobre él se añaden cabezas de decisión que leen el estado oculto del backbone en la línea de cada opción, de modo que puntúan lo que una opción *significa* en lugar de la probabilidad de su token identificador. Las cabezas se aplican como residual sobre el log-score del propio modelo (`score_i = w·lm_i + f(...)`, con `f` inicializada a cero), por lo que el entrenamiento arranca exactamente en la línea base sin entrenar y solo puede sumar sobre ella. Se entrenaron con 5.885 registros de 16 fuentes, con un máximo de 16 opciones cada una, lo que mantiene la cabeza utilizable con cualquier K.

Se trata de un modelo de Tier 2: un LoRA de rango 16 sobre las proyecciones de atención y MLP del backbone se entrenó conjuntamente con las cabezas (learning rate del LoRA 0,0001, 3 épocas, mejor época la 1 según la pérdida de validación), de forma que el backbone aprende a colocar el juicio en la posición de la opción en lugar de limitarse a ser leído allí. El adaptador se fusiona en los pesos al cargar, por lo que la inferencia cuesta exactamente lo mismo que el backbone sin modificar. El entrenamiento optimiza directamente reglas de puntuación estrictamente propias: log score para Choice y Noul, y ranked probability score para el Score ordinal. No se emplea aprendizaje por refuerzo. Se reservaron seis fuentes completamente fuera del entrenamiento para medir la generalización a tipos de pregunta no vistos.

## Capacidades

- Clasificación y decisión tipada mediante tres primitivas: `choice` (probabilidades sobre K opciones más `confidence`), `score` (probabilidades sobre K niveles ordenados, `score` esperado y `confidence`) y `noul` (una única `P(yes)`).
- Calibración de probabilidades como objetivo de entrenamiento, no como reparación posterior.
- Puntuación de opciones por su significado semántico, no por la probabilidad de su token identificador.
- Funcionamiento con cualquier número de opciones K hasta 16, gracias al entrenamiento con hasta 16 opciones por registro.
- Compatibilidad directa con el SDK oficial `typesafe-sdk` como sustituto del API de TypeSafe mediante `jevify-serve`.
- Capacidades multilingües: no disponibles; el modelo es English-first.
- No genera texto libre; no soporta tool calling, agentes ni razonamiento multi-paso en el sentido conversacional.

## Casos de uso

- **Triaje de tickets de soporte**: el modelo recibe el texto del ticket como `state` y responde preguntas `choice` sobre el departamento responsable (facturación, envíos, otros) y `noul` sobre si se solicita un reembolso, devolviendo probabilidades calibradas sobre las que el sistema de enrutamiento puede aplicar umbrales.
- **Detección de intención de reembolso**: con una pregunta `noul` ("¿el ticket pide un reembolso?"), el modelo devuelve una única `P(yes)` que puede alimentar reglas de negocio o un clasificador de segunda etapa; la calibración permite fijar umbrales con significado probabilístico.
- **Medición de sentimiento ordinal**: una pregunta `score` con niveles como "calm", "annoyed", "furious" devuelve probabilidades sobre los niveles y un score esperado, útil para priorizar colas de atención al cliente según la gravedad percibida.
- **Sustitución del API de TypeSafe en local**: mediante `jevify-serve --model Praveenrajus/jevify-qwen3.5-4b-t2 --port 8000` y la variable `TYPESAFE_BASE_URL`, el código existente que usa `typesafe-sdk` funciona sin cambios, lo que permite migrar de un servicio externo a inferencia local con licencia Apache 2.0.
- **Enrutamiento de documentos o formularios**: clasificar un documento entrante entre K categorías definidas por el desarrollador, con `confidence` por categoría para derivar los casos ambiguos a revisión humana.
- **Etiquetado asistido con control de incertidumbre**: en pipelines de anotación, usar la distancia entre la distribución del modelo y la etiqueta humana como criterio de muestreo activo, aprovechando que el modelo devuelve distribuciones completas y no solo la clase argmax.
- **Evaluación de conformidad de criterios**: preguntas `choice` con criterios definidos en el propio prompt (por ejemplo, asignar un texto a uno de varios criterios de política interna), donde el modelo puntúa cada criterio por su descripción semántica.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre jev-bench, evaluados en los 22.773 registros de test y comparados con Jev 1.13.0 de TypeSafe sobre los mismos registros:

| Modelo | Fuentes reservadas: acc / ECE | Fuentes vistas en entrenamiento: acc / ECE |
|---|---|---|
| Qwen3.5-4B (Tier 2) — cabezas Tier 2 + LoRA | 0,769 / 0,107 | 0,739 / 0,111 |
| Jev 1.13.0 — API (zero-shot) | 0,835 / 0,090 | 0,694 / 0,122 |
| Qwen/Qwen3.5-4B — Tier 0 (receta reajustada sin reservadas) | 0,714 / 0,139 | 0,641 / 0,087 |

Agregados sobre todo el benchmark:

| Métrica | jevify-qwen3.5-4b-t2 | Jev 1.13.0 |
|---|---|---|
| Exactitud macro | 0,747 | 0,733 |
| ECE | 0,110 | 0,113 |
| Distancia media a las distribuciones de etiquetas humanas (menor es mejor) | 0,347 | 0,432 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de propósito general en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia estructural, el backbone es un transformer denso de 4B de parámetros; el adaptador LoRA se fusiona al cargar, por lo que el coste de inferencia es el del backbone sin modificar.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no disponible; depende de la cuantización del backbone, que no se documenta.
- Opciones de despliegue: servidor propio `jevify-serve` (incluido en el paquete `jevify`, instalable con `pip install git+https://github.com/uspraveen/Jevify`) y uso programático mediante `load_jevified`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Exactitud macro (jev-bench) | ECE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| jevify-qwen3.5-4b-t2 | 4B + 2,89M cabezas + 21,2M LoRA | No disponible | 0,747 | 0,110 | Apache 2.0 | Hugging Face, pesos abiertos |
| Jev 1.13.0 (TypeSafe) | No disponible | No disponible | 0,733 | 0,113 | No disponible (API) | Solo API |
| Qwen/Qwen3.5-4B (Tier 0, receta reajustada) | 4B | No disponible | No disponible (0,714 en fuentes reservadas) | 0,139 en fuentes reservadas | Apache 2.0 | Hugging Face |
| jevify-qwen3.5-4b-readout-coh | 4B (readout fine-tuning, sin cabezas) | No disponible | 0,751 (según la model card) | 0,058 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo English-first y solo texto, siguiendo el benchmark sobre el que se ajustó; el rendimiento en otros idiomas no está medido.
- Las preguntas ordinales (`score`) sobre escalas distintas a las vistas en entrenamiento son el caso más débil.
- Las cabezas se entrenaron sobre los splits de entrenamiento del propio jev-bench, por lo que "reservado" significa fuente reservada, no un universo de datos completamente distinto.
- El resultado corresponde a una única semilla. El estudio de semillas de FINDINGS §6.3a encontró que la exactitud en fuentes reservadas varía ±0,05 entre semillas para una cabeza residual de 2B, por lo que diferencias de ese tamaño entre modelos son ruido, no señal.
- No genera texto libre ni soporta tool calling ni agentes conversacionales; su uso está restringido a preguntas tipadas sobre un estado.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero las distribuciones de probabilidad pueden ser erróneas en tipos de pregunta no representados en el entrenamiento.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0, que permite uso comercial; el backbone Qwen3.5-4B se descarga de su propio repositorio y conserva su licencia original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción aún nula y ausencia de validación externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Praveenrajus/jevify-qwen3.5-4b-t2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante posterior (readout-coh): https://huggingface.co/Praveenrajus/jevify-qwen3.5-4b-readout-coh
- Dataset jev-bench: https://huggingface.co/datasets/Praveenrajus/jev-bench
- Leaderboard: https://huggingface.co/datasets/Praveenrajus/jev-bench#leaderboard
- Repositorio de código: https://github.com/uspraveen/Jevify
- Documento de hallazgos: https://github.com/uspraveen/Jevify/blob/main/docs/FINDINGS.md
