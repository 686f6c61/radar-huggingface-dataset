# Nicolas-Montanaro/qwen3-0.6b-agentic-threat-triage

## Resumen
qwen3-0.6b-agentic-threat-triage es un ajuste fino (fine-tune) de Qwen/Qwen3-0.6B desarrollado por Nicolas-Montanaro y publicado en GGUF Q8_0 bajo licencia Apache-2.0. No es un asistente conversacional general: es un clasificador binario especializado en triage defensivo de telemetría de servidores. Recibe una ventana resumida de unos 5 minutos de actividad (peticiones HTTP, eventos de autenticación, eventos de host y alertas de un motor de reglas) y responde a una de tres preguntas fijas mediante una decisión sí/no.

El modelo se plantea como señal auxiliar para un motor de reglas determinista: corrobora o prioriza alertas sobre si la actividad parece un atacante autónomo y adaptativo, si hay evidencia de compromiso del host, o si la actividad se explica por automatización legítima. Su relevancia práctica está en el coste: con 0,6B parámetros y un archivo Q8_0 de unos 610 MiB puede ejecutarse en CPU o en GPU modesta, lo que permite desplegarlo en el propio borde del servidor o en un SIEM sin grandes inversiones de hardware.

La limitación principal es la naturaleza del entrenamiento y la evaluación: solo datos sintéticos y filas de DecisionBank con licencias permisivas, sin tráfico real de producción, y los resultados varían notablemente según la semilla (0,9074 con semilla 42 frente a 1,0000 con semilla 1234 en `unseen_templates_v4`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (base Qwen/Qwen3-0.6B, fine-tune con LoRA fusionado) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en el ejemplo de despliegue con llama-server; la card indica max length 768 durante el entrenamiento |
| Tipos de cuantizacion | Q8_0 (GGUF); no se publican otras variantes en la información disponible |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), archivo de 639.447.008 bytes (unos 610 MiB) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-0.6B, un transformer decoder-only denso de 596 millones de parámetros. El ajuste se realizó con LoRA de rango 32, alpha 64 y dropout 0,05 aplicado a las proyecciones q/k/v/o/gate/up/down, durante 1 época, con batch efectivo de 32 (4 x 8 de acumulación), longitud máxima 768, tasa de aprendizaje 2e-4 con decaimiento coseno y semilla 1234. Los adaptadores se fusionaron en los pesos base y se convirtieron a GGUF Q8_0.

El conjunto de entrenamiento contiene 29.997 filas: 17.997 ventanas sintéticas de telemetría de servidor generadas programáticamente (hosts ficticios, direcciones IP de rangos reservados) más filas de DecisionBank filtradas por licencias permisivas (Apache-2.0, MIT, CC0-1.0 y CC-BY-4.0). No se documenta en la información disponible el uso de RLHF ni de DPO. El formato de salida está restringido a una única letra (A o B) y la decisión se lee de la probabilidad del token, no de generación libre.

## Capacidades
- Clasificación binaria sí/no sobre ventanas de telemetría de servidor de aproximadamente 5 minutos.
- Tres preguntas fijas entrenadas: `autonomous_attacker` (atacante autónomo que adapta sus peticiones), `host_compromise` (evidencia de compromiso o post-explotación en el host) y `legit_automation` (actividad explicada por automatización legítima o tareas autorizadas).
- Lectura calibrada de probabilidades: `p(A)` se obtiene de los log-probabilidades de los tokens A y B, lo que permite umbralizar la decisión.
- Procesamiento de entradas estructuradas que incluyen resumen HTTP (conteos por código de estado, intervalos entre peticiones), user-agent, métodos, traza temporal de peticiones, eventos de autenticación, eventos de host y flags de reglas.
- Integración vía API compatible con OpenAI (`/v1/chat/completions`) en llama-server, con `max_tokens: 1`, `logprobs: true` y `logit_bias` sobre A y B.
- No soporta generación de texto libre, tool calling, razonamiento multi-paso ni multimodalidad: la card indica explícitamente que fuera del formato entrenado produce texto degenerado compuesto por las letras A y B.
- Solo inglés; no hay soporte multilingüe declarado.

## Casos de uso
- Triage de alertas en un SIEM: el modelo recibe la ventana de 5 minutos asociada a una alerta y devuelve `p(A)` para las tres preguntas, permitiendo ordenar la cola de alertas por probabilidad de compromiso antes de que un analista humano las revise.
- Corroboración de detecciones de un WAF o IDS: una regla que marca una sonda de inyección SQL puede contrastarse con la salida de `autonomous_attacker` para distinguir un escáner estático de un atacante que cambia de estrategia tras cada error.
- Reducción de falsos positivos por automatización legítima: consultar `legit_automation` sobre ventanas con tráfico de comprobaciones de disponibilidad, crawlers o despliegues CI/CD para descartar alertas de forma automática antes de escalarlas.
- Detección de webshell y post-explotación: usar `host_compromise` sobre ventanas que incluyan eventos de proceso (por ejemplo, `php-fpm->sh`), inicios de sesión correctos tras fallos o uso de credenciales canario.
- Enriquecimiento en el borde del servidor: al pesar unos 610 MiB en Q8_0 y ejecutarse en CPU, puede desplegarse en el propio host o en un contenedor junto al agente de telemetría, sin enviar datos a servicios externos.
- Priorización en turnos de guardia sin personal: umbralizar `p(A)` de `host_compromise` para decidir qué incidentes requieren escalado inmediato y cuáles pueden esperar a la revisión del día siguiente.
- Evaluación de pipelines de detección: usar el modelo como señal de referencia en pruebas de reglas sintéticas, comparando la salida del clasificador con las etiquetas de las ventanas generadas.

## Benchmarks y rendimiento
La única métrica publicada en la información disponible es la del conjunto `unseen_templates_v4`:

| Modelo | Dataset | Metrica | Resultado |
|---|---|---|---|
| qwen3-0.6b-agentic-threat-triage (semilla 1234, este archivo) | unseen_templates_v4 | no especificada | 1.0000 |
| Ajuste equivalente con semilla 42 | unseen_templates_v4 | no especificada | 0.9074 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ni comparaciones con otros modelos de la categoría. Todos los datos de evaluación son sintéticos o de laboratorio.

## Requisitos de hardware
- VRAM/RAM estimada: el archivo Q8_0 ocupa 639.447.008 bytes (unos 610 MiB); la inferencia cabe holgadamente en unos pocos GB de RAM o VRAM, incluyendo el contexto de 4096 tokens.
- Cabe en GPU de consumo: sí, en cualquier GPU con 2 GB o más de VRAM (por ejemplo GTX 1650, RTX 3050, RTX 4060) y también en CPU.
- GPU de centro de datos: no requiere A100 ni H100; el cuello de botella real será el volumen de ventanas a clasificar, no la memoria.
- Despliegue: llama.cpp y llama-server (comando de ejemplo en la card con `-c 4096 -np 1`); al ser GGUF Q8_0 es compatible con el ecosistema llama.cpp y con servidores que expongan `/v1/chat/completions`.
- Latencia y throughput: no disponibles en la información proporcionada. Con `max_tokens: 1` y ~600M parámetros en Q8_0, la generación es de un único token por consulta, por lo que el coste dominante será el preprocesado del prompt (ventana de telemetría).

## Comparativa con modelos similares
No se han encontrado en la información disponible modelos comparables de clasificación binaria de telemetría de servidores. Como referencia del modelo base y de la categoría de clasificadores pequeños, se puede comparar con:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-0.6b-agentic-threat-triage | 596M | 4096 en despliegue (768 en entrenamiento) | Clasificación binaria de triage de seguridad | Apache-2.0 | GGUF Q8_0 en Hugging Face |
| Qwen/Qwen3-0.6B (base) | 596M | 32K (según el modelo base) | Asistente generalista, razonamiento y código | Apache-2.0 | Pesos originales en Hugging Face |
| Clasificadores NLI pequeños (por ejemplo DeBERTa-v3-xsmall) | ~70M-140M | 512 | Clasificación de pares de texto | MIT/Apache-2.0 | Disponibles en Hugging Face, pero sin entrenamiento específico de seguridad |

La comparativa de rendimiento frente a alternativas no está disponible porque no existen datos publicados de terceros en la información consultada.

## Limitaciones y advertencias
- Entrenado y evaluado únicamente con datos sintéticos y filas de DecisionBank; no hay validación con tráfico real de producción, por lo que el rendimiento en entornos reales es desconocido.
- Alta varianza entre ejecuciones de entrenamiento: 0,9074 (semilla 42) frente a 1,0000 (semilla 1234) en `unseen_templates_v4`. El resultado de 1,0000 debe interpretarse con cautela al tratarse de un conjunto sintético.
- El modelo no es un asistente general: fuera de la plantilla exacta de prompt produce texto degenerado con las letras A y B. Cualquier cambio en la redacción de las preguntas o del formato invalida la salida.
- La respuesta debe leerse de las probabilidades de los tokens A y B, no de la generación libre; sin `logprobs` y `logit_bias` la integración es incorrecta.
- Solo inglés; no hay soporte para otros idiomas.
- No debe usarse como único control de seguridad: la card indica explícitamente que es una señal auxiliar para un motor de reglas. No debe usarse para bloqueo automático sin reglas, monitorización de personas ni fines ofensivos.
- Riesgo de alucinación y de sobreconfianza: al ser un clasificador de 0,6B con umbral de decisión binaria, no se publican curvas de calibración ni matrices de confusión; conviene aplicar umbrales conservadores.
- La licencia Apache-2.0 permite uso comercial, pero el uso pretendido declarado es exclusivamente defensivo.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Nicolas-Montanaro/qwen3-0.6b-agentic-threat-triage
- Modelo base Qwen/Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Referencia arXiv indicada en los tags: arxiv:2610.17205
- Script de ejemplo `example/example_triage.py` (incluido en el repositorio del modelo)
- Documentación de llama.cpp para ejecución GGUF: disponible en el repositorio oficial de llama.cpp (no se aporta enlace concreto en la información consultada)
