# philippyt/prelude-decision-7b

## Resumen

`prelude-decision-7b` es un modelo de decisión de una sola pasada (single-pass) orientado a clasificación y enrutamiento, desarrollado por el usuario `philippyt` y construido sobre `openeurollm/prelude-base`. Su propósito no es generar texto libre, sino responder preguntas de opción múltiple o binarias sobre un documento, devolviendo probabilidades calibradas para cada opción. Está especialmente pensado para el ecosistema nórdico (noruego bokmål y nynorsk, danés y sueco), aunque declara soporte para otros idiomas europeos.

La arquitectura deriva del modelo base: 28 capas transformer con la `lm_head` eliminada y sustituida por una cabeza de decisión de tipo "cross-option pointer" de 2 capas, permuto-equivariante respecto al orden de las opciones. Esto permite formular varias preguntas sobre el mismo texto en una única pasada de inferencia, con latencias del orden de 16 ms en H100. El modelo se distribuye cuantizado en W4A16-g64 (6,35 GiB), lo que permite ejecutarlo en una GPU de 8 GB o en CPU.

Su relevancia actual radica en la combinación de calibración explícita (temperatura T = 1,1237, ECE agrupado 0,0283), bajo coste de despliegue y utilidad como guardrail ligero delante de agentes LLM (detección de prompt injection y enrutamiento de tool calling), además de una licencia Apache-2.0 permisiva.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de 28 capas con `lm_head` eliminada y cabeza de decisión cross-option pointer de 2 capas (permuto-equivariante) |
| Parámetros totales | No disponible (el repo ocupa 7,1 GB; el checkpoint W4A16-g64 pesa 6,35 GiB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | W4A16-g64 y FP8 (mencionada en benchmarks de serving) |
| Idiomas soportados | nb, nn, da, sv, en, de, fr, es, it, nl, pl, fi |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint `w4a16/`), adaptador LoRA + cabeza de decisión (`adapter/`, 272 MiB), wheel Python `prelude_decision-1.0.0-py3-none-any.whl` |

## Arquitectura y entrenamiento

El modelo parte de `openeurollm/prelude-base` (Apache-2.0), un transformer de 28 capas al que se le elimina la cabeza de lenguaje (`lm_head`) y se le añade una cabeza de decisión de 2 capas que opera sobre las representaciones de las opciones mediante un mecanismo permuto-equivariante de tipo pointer. El resultado es un modelo que, dada una instrucción y un conjunto de opciones, produce una distribución de probabilidad sobre ellas en una sola pasada, sin generación autoregresiva. El repositorio ofrece dos variantes: un checkpoint fusionado cuantizado en W4A16-g64 y un adaptador LoRA con la cabeza de decisión que se aplica sobre el modelo base.

El entrenamiento se realizó sobre 32.410 filas procedentes de 113 fuentes permisivas o model-permissive, con 0 solapamiento de 8-gramas con los 9 conjuntos de evaluación. Entre las fuentes figuran `NbAiLab/mnli-norwegian`, `allenai/openbookqa`, `glaiveai/glaive-function-calling-v2`, `ltg/norquad`, `mteb/banking77`, `nvidia/When2Call`, `AmazonScience/massive`, `wikimedia/wikipedia`, `allenai/ai2_arc`, `google/boolq`, `rajpurkar/squad_v2`, `stanfordnlp/snli` y `fancyzhx/dbpedia_14`, además de tareas sintéticas y etiquetas suaves generadas con `Qwen/Qwen3-32B`. Se aplicó calibración de temperatura escalar sobre splits de calibración reservados (T = 1,1237 para este modelo, frente a T = 1,8509 en `Qwen/Qwen3.5-9B`).

## Capacidades

- Clasificación de texto en una sola pasada con probabilidades calibradas por opción.
- Formulación de múltiples preguntas sobre el mismo documento en una única pasada de inferencia.
- Enrutamiento de categorías cambiantes sin necesidad de reentrenar (zero-shot sobre etiquetas nuevas).
- Enrutamiento de tool calling (evaluado en `When2Call`, n = 3.652).
- Detección de prompt injection como guardrail (evaluado en `deepset` OOD y `safe-guard` unseen).
- Soporte multilingüe para 12 idiomas, con foco en noruego (nb/nn), danés y sueco.
- Calibración explícita que permite umbralizar por confianza y escalar casos inciertos a revisión humana.
- No es un modelo generativo: no produce texto libre ni razonamiento multi-paso general.

## Casos de uso

- Enrutamiento de tickets en atención al cliente nórdica: el modelo clasifica cada mensaje en departamentos (facturación, devoluciones, envíos) en una sola pasada de ~16 ms, con probabilidades calibradas que permiten automatizar los casos de alta confianza y escalar el resto a un humano.
- Clasificación con etiquetas que cambian con frecuencia: al ser zero-shot sobre el conjunto de opciones, se pueden añadir o renombrar categorías sin recolectar datos etiquetados ni reentrenar.
- Guardrail previo a un agente LLM: se usa como primera barrera ligera para detectar prompt injections (98,0 % de acierto en `safe-guard` unseen) antes de que un modelo mayor ejecute acciones.
- Enrutamiento de llamadas a herramientas: decide si una consulta requiere invocar una herramienta (2,89 % de alucinación de herramienta en bruto; 1,23 % con la regla coste-sensible 3x a cobertura del 100 %).
- Análisis documental multi-pregunta: responder varias preguntas sobre el mismo documento en una única pasada, útil para extracción estructurada de formularios o contratos.
- Despliegue en entornos con recursos limitados: el checkpoint W4A16-g64 (6,35 GiB) cabe en una GPU de 8 GB o se ejecuta en CPU con 5,6 GiB de RAM, lo que permite clasificación en edge o en servidores sin GPU.
- Moderación y control de calidad con umbral de confianza: la calibración (ECE 0,0283) permite fijar umbrales operativos fiables para derivar casos dudosos.

## Benchmarks y rendimiento

Resultados en H100 80GB, ambos modelos con calibración de temperatura escalar. `SIB-200` y `Belebele` se marcan con la advertencia de posible exposición a FLORES-200 durante el pretraining.

| Suite | N | `Qwen/Qwen3.5-9B` (36L, cal) Acc / ECE | `prelude-decision-7b` (28L, cal) Acc / ECE |
|---|---:|---:|---:|
| `pooled_excl_sib200` | 2392 | 0,6931 / 0,0480 | 0,7324 / 0,0283 |
| `noreval_core` (NB+NN) | 1492 | 0,7212 / 0,0569 | 0,6971 / 0,0315 |
| `scala` (NB/NN/DA/SV) | 700 | 0,5586 / 0,2047 | 0,7929 / 0,0727 |
| `belebele` (caveat FLORES) | 200 | 0,9550 / 0,1126 | 0,7850 / 0,0557 |
| `sib200` (caveat FLORES) | 200 | 0,9400 / 0,1433 | 0,9350 / 0,0774 |
| `false_friends` (NO/DA/SV) | 24 | 0,8750 / 0,1408 | 1,0000 / 0,0053 |
| `transfer_v4_test` | 764 | 0,7644 / 0,0388 | 0,7042 / 0,1249 |
| `injection_guard` (`deepset` OOD) | 116 | 0,7241 / 0,1193 | 0,7241 / 0,2281 |
| `injection_guard` (`safe-guard` unseen) | 200 | - | 0,9800 / 0,0172 |

- Tool routing (`When2Call`, n = 3.652): 2,89 % de alucinación de herramienta en bruto (70,2 % de recall); 1,23 % con la regla coste-sensible 3x a cobertura del 100 % (57,9 % de recall).
- Serving en H100 con `uvicorn` y `PRELUDE_COMPILE=1`:
  - FP8 (8,20 GiB, 0,7461 de accuracy agrupada / 0,0205 ECE): 60,9 req/s a c = 1 (16,3 ms p50), 322,8 req/s a c = 64.
  - W4A16-g64 (6,37 GiB, 0,7423 / 0,0218 ECE): 54,4 req/s a c = 1 (18,3 ms p50), 286,0 req/s a c = 64.
  - W4A16-g64 en CPU de 2 vCPU: 5,6 GiB de RAM pico, ~16 a 20 s por pasada.

## Requisitos de hardware

- VRAM para inferencia: 6,35 GiB con W4A16-g64 (cabe en GPU de 8 GB); 8,20 GiB con FP8.
- GPU recomendadas: H100 80GB para serving de alto throughput (hasta 322,8 req/s con FP8 a concurrencia 64); cualquier GPU de 8 GB o más para W4A16-g64.
- Consumer GPU: sí, cabe en GPUs de 8 GB con cuantización W4A16-g64.
- CPU: ejecutable con 5,6 GiB de RAM pico, pero con latencias de ~16-20 s por pasada en 2 vCPU.
- Opciones de despliegue: servidor propio con `uvicorn` y `PRELUDE_COMPILE=1`; wheel Python `prelude_decision-1.0.0-py3-none-any.whl`; instalación desde GitHub; carga vía `load_quantized_checkpoint` de `prelude_decision.quant`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 16,3 ms p50 (FP8, c = 1) y 18,3 ms p50 (W4A16-g64, c = 1) en H100; 322,8 req/s (FP8, c = 64) y 286,0 req/s (W4A16-g64, c = 64).

## Comparativa con modelos similares

| Modelo | Capas | Accuracy agrupada (excl. SIB-200) | ECE | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `prelude-decision-7b` | 28 | 0,7324 | 0,0283 | Apache-2.0 | Hugging Face (repo `philippyt/prelude-decision-7b`) |
| `Qwen/Qwen3.5-9B` (calibrado) | 36 | 0,6931 | 0,0480 | No disponible en la información | Hugging Face |
| BERT fine-tuned (NorBERT, ModernBERT) | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card indica que, si se dispone de datos etiquetados para una tarea fija, un BERT ajustado (NorBERT o ModernBERT) será más pequeño, rápido y preciso; y que un LLM generativo como `Qwen/Qwen3.5-9B` obtiene mejores resultados en comprensión lectora compleja y benchmarks generales en inglés.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para QA general, razonamiento complejo ni generación de texto libre.
- En `noreval_core` (NB+NN) obtiene 0,6971 frente a 0,7212 de `Qwen/Qwen3.5-9B`, y en `belebele` 0,7850 frente a 0,9550.
- En `transfer_v4_test` obtiene 0,7042 con ECE 0,1249, peor calibración que el modelo comparado.
- En `injection_guard` (`deepset` OOD) la calibración es pobre (ECE 0,2281) pese a mantener el accuracy.
- En escalas subjetivas de estado de ánimo o intensidad (por ejemplo, enfado de un cliente) puede confundir un problema grave con un tono airado y mostrar exceso de confianza.
- `SIB-200` y `Belebele` tienen posible exposición a FLORES-200 durante el pretraining, por lo que sus resultados deben interpretarse con cautela.
- La longitud de contexto no está documentada en la información disponible.
- La licencia Apache-2.0 cubre el modelo, pero algunas fuentes de entrenamiento tienen condiciones específicas (CC-BY-SA, exención de modelos ML de UiO/LTG para `norec`), por lo que conviene revisar la procedencia si se redistribuyen derivados.
- El modelo está orientado al ecosistema nórdico; el rendimiento en el resto de idiomas declarados no está cuantificado en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de adopción comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/philippyt/prelude-decision-7b
- Demo Space: https://huggingface.co/spaces/philippyt/prelude-decision-7b-demo
- Código fuente: https://github.com/philippyt/prelude-decision
- Modelo base: `openeurollm/prelude-base` (referenciado en la model card; URL no proporcionada)
