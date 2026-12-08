# philippyt/prelude-decision-7b

## Resumen

prelude-decision-7b es un modelo de decisión de pesos abiertos desarrollado por el usuario philippyt, construido a partir del modelo base openeurollm/prelude-base. No es un modelo generativo al uso: en lugar de producir texto token a token, realiza una única pasada hacia delante para responder simultáneamente a múltiples preguntas de clasificación, sí/no, ordinales, de enrutamiento de herramientas y de seguridad. Está orientado al ecosistema nórdico y europeo, con soporte declarado para doce idiomas.

La arquitectura parte de un transformer de 28 capas al que se le ha eliminado la cabeza de lenguaje (lm_head) y se le ha añadido una cabeza de puntero cross-option de 2 capas, equivariante a permutaciones, que aísla cada opción hermana en la máscara de atención. Esto hace que reordenar las opciones apenas altere la predicción (menos del 1,2 % de cambios aleatorios en BF16) y que las salidas sean probabilidades calibradas (temperatura T = 1,1237), lo que permite automatizar decisiones de alta confianza y derivar las inciertas a revisión humana.

El modelo es relevante porque ataca un problema práctico de producción: clasificar y enrutar con latencia de milisegundos y probabilidades fiables, en lugar de invocar un LLM generativo para cada decisión. Con 6,37 GiB en W4A16-g64 cabe en una GPU de 8 GB, y en FP8 alcanza 322,8 req/s a concurrencia 64 en una H100. La licencia Apache-2.0 y un conjunto de datos verificado como comercialmente permisivo lo hacen apto para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 28 capas derivado de openeurollm/prelude-base, sin lm_head, con cabeza de puntero cross-option de 2 capas (equivariante a permutaciones) |
| Parametros totales | no disponible (repo de 7,1 GB; checkpoint W4A16 de 6,35 GiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16-g64, FP8 |
| Idiomas soportados | nb, nn, da, sv, en, de, fr, es, it, nl, pl, fi |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint W4A16 fusionado y adaptador LoRA de 272 MiB) |

## Arquitectura y entrenamiento

El modelo se construye sobre openeurollm/prelude-base, un transformer de 28 capas al que se le retira la cabeza de generación de lenguaje y se le incorpora una cabeza de decisión de tipo puntero que opera sobre varias opciones a la vez. La innovación clave es el aislamiento de opciones hermanas en la máscara de atención: cada opción se evalúa contra el contexto sin contaminarse de las demás, lo que reduce la sensibilidad al orden de presentación a menos del 1,2 % de cambios en BF16. La salida es un vector de probabilidades calibradas mediante una temperatura escalar única (T = 1,1237) ajustada sobre particiones de calibración reservadas.

El entrenamiento se realizó desde cero sobre el modelo base con 32.410 filas procedentes de 113 fuentes verificadas como comercialmente permisivas o con exención explícita para modelos de machine learning. Entre las fuentes figuran NbAiLab/mnli-norwegian, allenai/openbookqa, glaiveai/glaive-function-calling-v2 y etiquetas suaves sintéticas de Qwen/Qwen3-32B (Apache-2.0); ltg/norquad y mteb/banking77 (CC0/MIT); nvidia/When2Call, AmazonScience/massive, coastalcph/lex_glue y cambridgeltl/xcopa (CC-BY-4.0); y ltg/norec_document y ltg/norec_sentence bajo la exención explícita de UiO/LTG para modelos entrenados. Se verificó ausencia de solapamiento de 8-gramas con las nueve suites de evaluación.

## Capacidades

- Clasificación múltiple, preguntas de sí/no, escalas ordinales, enrutamiento de herramientas y preguntas de seguridad en una sola pasada hacia delante, sin generación autorregresiva.
- Salidas de probabilidad calibradas que permiten fijar umbrales de automatización y derivar casos inciertos a revisión humana o acciones de reserva.
- Robustez al orden de las opciones: reordenar alternativas produce menos del 1,2 % de cambios en BF16.
- Enrutamiento de herramientas con detección de alucinación de herramienta (2,89 % en bruto con 70,2 % de recall en When2Call).
- Detección de inyección de prompts (injection_guard), con 0,98 de exactitud y ECE de 0,0172 en el conjunto safe-guard no visto.
- Capacidades multilingües en doce idiomas, con foco en noruego (bokmål y nynorsk) y lenguas nórdicas.
- Soporte de evidencias en la salida (return_evidence) para auditar la decisión.

## Casos de uso

- Enrutamiento de tickets de atención al cliente: el modelo clasifica cada consulta en una sola pasada y devuelve probabilidades calibradas, de modo que las consultas de alta confianza se asignan automáticamente al departamento correcto y las dudosas se derivan a un agente humano. El ejemplo de la model card (factura, devolución o entrega) ilustra este flujo.
- Pasarela de seguridad frente a inyección de prompts: se intercala antes de un LLM generativo para marcar entradas maliciosas; con 0,98 de exactitud en el conjunto no visto y ECE de 0,0172, el umbral de confianza es fiable para bloquear o degradar peticiones.
- Enrutamiento de llamadas a herramientas en agentes: decide si una consulta requiere invocar una herramienta y cuál, con una tasa de alucinación de herramienta del 2,89 % (1,23 % aplicando la regla sensible al coste 3x con cobertura del 100 %), lo que reduce llamadas erróneas en pipelines de agentes.
- Moderación y clasificación de contenido en lenguas nórdicas: con 0,7929 de exactitud en la suite scala (NB/NN/DA/SV) y ECE de 0,0727, es adecuado para triaje de contenido en danés, sueco y noruego.
- Clasificación documental y archivística: aplicable a la categorización de documentos del parlamento noruego y de resoluciones judiciales (fuentes del entrenamiento), con decisiones auditables gracias a las evidencias devueltas.
- Control de calidad en formularios y encuestas: responde preguntas ordinales y de sí/no con probabilidad calibrada, útil para validar respuestas inconsistentes o detectar pares de falsos amigos entre noruego, danés y sueco (1,0 de exactitud en la suite false_friends).
- Filtrado previo en pipelines de bajo coste: al ejecutarse en 6,37 GiB de VRAM o en CPU (5,6 GiB de RAM, unos 20 s por pasada), permite desplegar un clasificador de primera línea sin GPU dedicada.

## Benchmarks y rendimiento

Resultados declarados en la model card (v2.2.0, H100 80GB), con calibración de temperatura escalar sobre particiones reservadas. Qwen3.5-9B usa T = 1,8509 y prelude-decision-7b T = 1,1237.

| Suite | N | Qwen3.5-9B (36L) Acc / ECE | prelude-decision-7b (28L) Acc / ECE |
|---|---:|---:|---:|
| pooled_excl_sib200 | 2392 | 0,6931 / 0,0480 | 0,7324 / 0,0283 |
| noreval_core (NB+NN) | 1492 | 0,7212 / 0,0569 | 0,6971 / 0,0315 |
| scala (NB/NN/DA/SV) | 700 | 0,5586 / 0,2047 | 0,7929 / 0,0727 |
| belebele (aviso FLORES) | 200 | 0,9550 / 0,1126 | 0,7850 / 0,0557 |
| sib200 (aviso FLORES) | 200 | 0,9400 / 0,1433 | 0,9350 / 0,0774 |
| false_friends (NO/DA/SV) | 24 | 0,8750 / 0,1408 | 1,0000 / 0,0053 |
| transfer_v4_test | 764 | 0,7644 / 0,0388 | 0,7042 / 0,1249 |
| injection_guard (deepset OOD) | 116 | 0,7241 / 0,1193 | 0,7241 / 0,2281 |
| injection_guard (safe-guard no visto) | 200 | - | 0,9800 / 0,0172 |

- Enrutamiento de herramientas (When2Call, n = 3.652): 2,89 % de alucinación de herramienta en bruto con 70,2 % de recall; 1,23 % con la regla sensible al coste 3x a cobertura del 100 % y 57,9 % de recall.
- Servicio en H100 con uvicorn y PRELUDE_COMPILE=1: FP8 (8,20 GiB, 0,7461 de exactitud agrupada / 0,0205 ECE) a 60,9 req/s con concurrencia 1 (16,3 ms p50) y 322,8 req/s con concurrencia 64; W4A16-g64 (6,37 GiB, 0,7423 / 0,0218) a 54,4 req/s con concurrencia 1 (18,3 ms p50) y 286,0 req/s con concurrencia 64.
- W4A16-g64 en CPU de 2 vCPU: 5,6 GiB de RAM máxima y unos 20 s por pasada hacia delante.

## Requisitos de hardware

- VRAM de inferencia: 6,37 GiB en W4A16-g64 y 8,20 GiB en FP8.
- GPU recomendadas: H100 80GB para servicio de alto rendimiento; cualquier GPU con al menos 8 GB para W4A16-g64.
- Cabe en GPU de consumo con 8 GB o más de VRAM; también en contenedor de CPU con 16 GB libres (5,6 GiB de RAM máxima, unos 20 s por pasada en 2 vCPU).
- Opciones de despliegue: servicio HTTP con uvicorn y la librería prelude-decision, con la variable PRELUDE_COMPILE=1 para compilación; carga mediante load_quantized_checkpoint desde el snapshot de Hugging Face. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 16,3 ms p50 en FP8 a concurrencia 1 y 18,3 ms p50 en W4A16-g64; hasta 322,8 req/s en FP8 y 286,0 req/s en W4A16-g64 a concurrencia 64 en H100.

## Comparativa con modelos similares

| Modelo | Parametros / capas | Contexto | Exactitud agrupada / ECE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| prelude-decision-7b | 28 capas, repo de 7,1 GB | no disponible | 0,7324 / 0,0283 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B | 36 capas | no disponible | 0,6931 / 0,0480 | no disponible en la informacion | Hugging Face |
| openeurollm/prelude-base | 28 capas (modelo base) | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparación con Qwen3.5-9B se limita a los datos de la model card: prelude-decision-7b supera en exactitud agrupada y calibración (ECE) al modelo de 36 capas, aunque pierde en noreval_core, belebele, transfer_v4_test e injection_guard OOD. No se dispone de datos de benchmarks de prelude-base ni de otras alternativas de clasificación en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni mantiene conversaciones; solo responde a preguntas estructuradas con opciones predefinidas.
- Las suites sib200 y belebele presentan un aviso de posible exposición a FLORES-200 en el preentrenamiento, por lo que sus resultados pueden estar inflados; la cabecera agrupada excluye sib200 por este motivo.
- En injection_guard con el conjunto OOD deepset el ECE es alto (0,2281), lo que indica una calibración deficiente fuera de distribución; conviene recalibrar o usar umbrales conservadores en dominios nuevos.
- La exactitud en noreval_core (0,6971) y transfer_v4_test (0,7042) es inferior a la de Qwen3.5-9B, así que en esos dominios el modelo no es la mejor opción.
- El rendimiento en CPU es muy lento (unos 20 s por pasada), lo que limita su uso a escenarios de baja frecuencia o por lotes.
- El sesgo no está evaluado en la información disponible; al entrenarse con fuentes nórdicas y europeas, el comportamiento en otros dominios culturales o lingüísticos es incierto.
- Riesgo de alucinación de herramienta del 2,89 % en bruto en enrutamiento; debe combinarse con reglas de coste o validación posterior en producción.
- La licencia Apache-2.0 permite uso comercial, pero algunas fuentes de entrenamiento (norec) dependen de una exención explícita de UiO/LTG para modelos entrenados; los datasets originales no se redistribuyen.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026, por lo que la validación comunitaria es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/philippyt/prelude-decision-7b
- Modelo base: https://huggingface.co/openeurollm/prelude-base
- Modelo de comparación citado: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de enrutamiento: https://huggingface.co/datasets/nvidia/When2Call
- Dataset de clasificación bancaria: https://huggingface.co/datasets/mteb/banking77
- Dataset de NLI noruego: https://huggingface.co/datasets/NbAiLab/mnli-norwegian
- Dataset de preguntas noruego: https://huggingface.co/datasets/ltg/norquad
