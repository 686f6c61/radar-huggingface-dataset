# SGIHACK/sentinel-qwen2.5-0.5b-q4_k_m

## Resumen

SENTINEL-Qwen2.5-0.5B-Instruct-Q4KM es un modelo de clasificación de texto en castellano construido mediante un adaptador LoRA sobre Qwen2.5-0.5B-Instruct y publicado en formato GGUF cuantizado a Q4_K_M. Lo desarrolla el equipo SGIHACK en el marco del Sovereign Intelligence Hackathon (Meta x Inference Exchange / Nion Technologies), y su tarea es convertir un informe JSON de monitorización de SENTINEL en un par veredicto + motivo, clasificando el estado de un endpoint de streaming en VIVO, DEGRADADO o CAIDO con una causa concreta.

El modelo no se entrena desde cero: parte del checkpoint obligatorio del concurso (Qwen2.5-0.5B-Instruct, 494 millones de parámetros) y aplica LoRA de rango 16 sobre las proyecciones de atención de las 24 capas, congelando el resto. El resultado se fusiona con el base, se exporta a GGUF F16 y se cuantiza a Q4_K_M, dando un fichero de 379,38 MB que puede ejecutarse en CPU o en GPU de gama baja.

Su relevancia práctica es doble: por un lado demuestra que un modelo de 0,5B parámetros puede resolver una tarea de clasificación estructurada con alta precisión cuando el entrenamiento se enmascara correctamente (loss solo sobre la respuesta); por otro, sirve como ejemplo reproducible de pipeline LoRA + GGUF para despliegue local en entornos con recursos limitados. La licencia es MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA fusionado |
| Parámetros totales | 494.032.768 (según safetensors); 496.195.456 según model card |
| Parámetros activos | no aplica (no es MoE); 2.162.688 parámetros entrenables en el LoRA (0,44 %) |
| Longitud de contexto | 768 por defecto en entrenamiento; 1024 recomendado (heredado de Qwen2.5-0.5B-Instruct) |
| Tipos de cuantización | Q4_K_M (entregable); el pipeline genera también F16 intermedio |
| Idiomas soportados | español (declarado en la model card) |
| Licencia | MIT |
| Formato de pesos | GGUF (fichero `sentinel-qwen2.5-0.5b-q4_k_m.gguf`, 379,38 MB) |

## Arquitectura y entrenamiento

La base es Qwen2.5-0.5B-Instruct, un transformer decoder-only de 24 capas con atención multi-cabeza estándar. Sobre él se aplica un adaptador LoRA con rango 16, alpha 32, dropout 0,05 y módulos objetivo `q_proj`, `k_proj`, `v_proj` y `o_proj` en las 24 capas. El entrenamiento usa AdamW con lr 2e-4, betas (0,9 / 0,999), weight decay 0, plan lineal con 10 % de calentamiento, 3 épocas, batch 1 con acumulación de gradiente de 8 y semilla 42. El framework es `transformers` + `peft` + `torch` con un bucle propio, sin `trl`.

La innovación clave es el enmascarado de la loss: el prompt (un JSON de unos 750 tokens) se marca con label -100 y solo se calcula gradiente sobre los ~21 tokens de la respuesta. Sin este enmascarado, la mayor parte de la señal se dedicaría a reproducir el JSON de entrada y el veredicto quedaría diluido. El dataset es sintético (900 ejemplos, 720/90/90), generado por `generar-dataset.py` a partir de la lógica de `SENTINEL/sentinel.py`; las etiquetas las calcula la propia función `veredicto()`/`motivo()` y el generador aborta si el par no coincide con el estado esperado. El informe de entrada nunca incluye `veredicto`, `motivo`, `razon` ni `sha256`, y las claves del JSON y las 5 plantillas de prompt se barajan para evitar dependencia de formato. El split de test no se usa ni en entrenamiento ni en selección de hiperparámetros.

## Capacidades

- Clasificación estructurada de informes JSON en un veredicto de tres clases (VIVO, DEGRADADO, CAIDO) y un motivo entre siete posibles.
- Generación de la respuesta en formato JSON con los campos de veredicto y motivo.
- Comprensión de informes de monitorización de endpoints de streaming (estado HLS, resolución DNS, caducidad TLS, errores HTTP).
- Robustez ante variación de plantilla de prompt y orden de claves del JSON de entrada (entrenado explícitamente para ello).
- Ejecución local en CPU o GPU de gama baja gracias a la cuantización Q4_K_M.
- No se declaran capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido; el modelo está especializado en una única tarea de clasificación.

## Casos de uso

- Monitorización de endpoints de streaming en producción: el modelo recibe el informe JSON generado por el sistema de sondeo y devuelve el veredicto y la causa, permitiendo alertas automáticas sin intervención humana. Es adecuado porque el entrenamiento cubre los ocho estados sintéticos de origen (vivo_hls, vivo_web, congelada, cerrada, tls_falla, tls_caduca, dns_falla, http_falla).
- Clasificación de incidencias en pipelines de observabilidad: integrado como paso de post-procesado tras la recolección de métricas, traduce estados técnicos (TLS, DNS, HTTP) a etiquetas operativas legibles por el equipo de guardia.
- Enrutamiento de alertas: el motivo devuelto (por ejemplo, EL_CERTIFICADO_TLS_CADUCA_PRONTO frente a ERROR_DE_RED_O_HTTP) permite dirigir la incidencia al equipo de infraestructura, seguridad o red correspondiente.
- Despliegue en dispositivos con recursos limitados: con 379 MB en Q4_K_M y ~0,5B parámetros, cabe en un contenedor pequeño o en una Raspberry Pi, útil para monitorización en el borde sin depender de la nube.
- Prototipado rápido de clasificadores de dominio: sirve como plantilla reproducible de pipeline LoRA + GGUF para equipos que quieran adaptar un modelo pequeño a una tarea de etiquetado estructurado con datos sintéticos.
- Evaluación de sistemas de monitorización: al devolver veredicto y motivo de forma consistente, puede usarse para auditar la lógica de SENTINEL comparando sus salidas con las del modelo.
- Docencia y hackathons: ejemplo completo de entrenamiento con enmascarado de loss, cuantización y publicación en Hugging Face, con dataset y código asociados.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Accuracy del VERDICT (split test, 90 ejemplos, llama-server) | 100,00 % (90/90) |
| Exact-match VERDICT + MOTIVO | pendiente de ejecutar |
| Accuracy del MOTIVO | pendiente de ejecutar |
| Salidas no parseables | pendiente de ejecutar |
| Matriz de confusión (7 clases) | pendiente de ejecutar |
| Matriz de confusión (3 veredictos) | pendiente de ejecutar |
| F1 por veredicto | pendiente de ejecutar |
| Referencia de azar (predictor aleatorio) | accuracy VERDICT 0,30; exact-match 0,08 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras de la tabla proceden de la model card y corresponden a la evaluación propia del autor sobre el split de test; el resto de métricas están marcadas como pendientes de ejecutar con `evaluar.py`.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en Q4_K_M (fichero de 379,38 MB más overhead de contexto); en F16, alrededor de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU con memoria compartida.
- Ejecución en CPU: viable; el tamaño reducido permite decodificación interactiva en CPU sin GPU.
- Opciones de despliegue: llama.cpp y llama-server (usado por el autor para la evaluación), Ollama, y cualquier runtime compatible con GGUF. vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SENTINEL-Qwen2.5-0.5B-Q4KM | 494 M | 768 / 1024 | Clasificación de informes SENTINEL | MIT | GGUF en Hugging Face |
| Qwen2.5-0.5B-Instruct | 494 M | 32 768 (modelo base) | Instrucciones generales | Apache-2.0 | safetensors y GGUF en Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32 768 | Instrucciones generales | Apache-2.0 | safetensors y GGUF en Hugging Face |

La comparación con alternativas de la misma categoría (clasificadores especializados de 0,5B en español) no está disponible en la información proporcionada. Frente al base Qwen2.5-0.5B-Instruct, SENTINEL gana especialización en la tarea pero pierde generalidad y ventana de contexto (768-1024 frente a 32 768 tokens del base).

## Limitaciones y advertencias

- Modelo especializado en una única tarea: no es un asistente general y no debe usarse para generación libre, código o razonamiento abierto.
- El 100 % de accuracy en VERDICT se ha medido sobre 90 ejemplos de un dataset sintético generado por la propia lógica de SENTINEL; puede no generalizar a informes reales con distribuciones distintas.
- El dataset de entrenamiento es sintético y no contiene datos personales ni URLs reales comprobadas, lo que limita la exposición a casos del mundo real.
- Riesgo de alucinación en el campo motivo si la entrada se aleja de las plantillas y estados vistos en entrenamiento; el autor no reporta métricas de exact-match VERDICT + MOTIVO ni de salidas no parseables.
- La ventana de contexto efectiva es de 768-1024 tokens; informes más largos pueden truncarse.
- Idioma limitado al español según la model card; no se declaran otros idiomas.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen2.5-0.5B-Instruct se distribuye bajo Apache-2.0, por lo que conviene conservar los avisos de ambas licencias.
- El repositorio tiene 191 descargas y 0 likes en el momento de la consulta; es un artefacto de hackathon sin validación externa independiente.
- Las métricas marcadas como pendientes de ejecutar no deben citarse como resultados disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SGIHACK/sentinel-qwen2.5-0.5b-q4_k_m
- Dataset: https://huggingface.co/datasets/SGIHACK/sentinel-verdict-dataset
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Prompt de referencia citado en la model card: `prompts/prompt-plantillas.md` (ruta dentro del repositorio del proyecto, no se proporciona URL directa)
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código o demos adicionales.
