# smolnikov/Ameli-Decision-0.6B

## Resumen

Ameli-Decision-0.6B es un modelo de decisión multimodal de 594.321.600 parámetros desarrollado por Smolnikov Research (Kirill Smolnikov) como ajuste fino de `vllm-sr/d3-edge`, que a su vez deriva de `Qwen/Qwen3.5-0.8B`. Su propósito no es generar texto, sino clasificar en un único forward pass: recibe un estado en texto o JSON (opcionalmente acompañado de imágenes o vídeo) y preguntas tipadas (`choice`, `noul` sí/no, `score`), y devuelve probabilidades calibradas para cada opción permitida.

El modelo está orientado a tareas de "system-one": enrutamiento de agentes, evaluación de esfuerzo, dominio y riesgo, defensa frente a prompt injection y filtrado de spam en formularios de contacto. Su relevancia radica en la latencia baja (aproximadamente 35 ms de mediana en una GPU L4 sin kernels opcionales) y en que evita la generación autoregresiva, lo que lo hace apto para guardarraíles y clasificadores en línea dentro de pipelines de agentes.

Soporta ruso, inglés y kazajo, se distribuye bajo licencia Apache-2.0 y está empaquetado en safetensors con código personalizado (`trust_remote_code=True`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 12 capas (`Qwen3_5Model` de `vllm-sr/d3-edge`) con atención no causal completa (`noncausal_full_attention`) mediante `d3_runtime.PromptEncoder` y cabeza `readout` de 255 vías |
| Parametros totales | 594.321.600 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el repo ocupa 1,2 GB) |
| Idiomas soportados | Ruso (ru), inglés (en), kazajo (kk) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (`model-00001-of-00001.safetensors` + `readout.safetensors` + `MODEL_MANIFEST.json` con hashes SHA-256) |

## Arquitectura y entrenamiento

El modelo parte de `vllm-sr/d3-edge`, un `Qwen3_5Model` de 12 capas con una cabeza `readout` de 255 vías y atención no causal completa implementada a través de `d3_runtime.PromptEncoder`. Sobre esa base se aplicó un ajuste fino con LoRA solo de texto (`r=16`, `alpha=32`, 72 módulos lineales, 4,72 M de parámetros entrenables, un 0,79 % del total) más una cabeza `readout` entrenable en FP32. Las torres de visión y vídeo se mantuvieron completamente congeladas.

El entrenamiento empleó permutación aleatoria del orden de opciones en dos copias (11.432 ejemplos renderizados, 1.429 pasos, LR coseno de 8e-5 a 8e-6, pérdida de 0,504 a 0,065) para evitar sesgos de letra o posición. El paquete final se fusionó en un único shard de safetensors con manifiesto de integridad verificado mediante `verify="full"`.

## Capacidades

- Clasificación zero-shot con probabilidades calibradas por opción en un único forward pass, sin generación de texto.
- Preguntas tipadas: `choice` (elección entre opciones), `noul` (sí/no) y `score` (puntuación).
- Entrada multimodal: texto o estado JSON, con imágenes y vídeo opcionales (torres congeladas del modelo base).
- Enrutamiento de agentes: decisión entre `call_tool`, `direct_answer`, `ask_confirm` y `refuse_ipi`.
- Evaluación de esfuerzo (`low` / `medium` / `high`), dominio (`code` / `math` / `ops` / `docs` / `chat` / `safety`) y riesgo (`low` / `medium` / `high`).
- Defensa frente a prompt injection indirecta.
- Filtrado de spam en formularios de contacto multilingüe (ru/en/kk).
- Multilingüe en ruso, inglés y kazajo.
- No dispone de modo de razonamiento explícito ni de generación de texto libre.

## Casos de uso

- Enrutamiento de agentes en producción: el modelo decide en un solo paso si el asistente debe invocar una herramienta, responder directamente, pedir confirmación o rechazar una inyección, con una exactitud del 98,91 % en la tarea `action` sobre el conjunto de evaluación.
- Guardarraíl de seguridad en asistentes con herramientas: clasifica el riesgo operativo (`low` / `medium` / `high`, 94,16 % de exactitud) antes de ejecutar acciones destructivas, permitiendo bloquear operaciones de alto riesgo como borrados o envíos externos.
- Filtrado de spam en formularios de contacto: con ROC-AUC de 0,9993 y una tasa de falsos positivos del 0,67 % a umbral 0,50 en el conjunto sintético OOD, es adecuado para prefiltrar leads B2B reales frente a spam en ru/en/kk.
- Defensa frente a prompt injection indirecta: la opción `refuse_ipi` del enrutador permite detectar intentos de sobrescritura en contenido no confiable (por ejemplo, texto recuperado de una web) antes de que el agente actúe.
- Clasificación de dominio para selección de modelo: con un 93,43 % de exactitud en `domain`, puede usarse como router que derive consultas de código, matemáticas, operaciones, documentación, chat o seguridad a modelos especializados.
- Estimación de esfuerzo computacional: la cabeza `effort` (75,55 % de exactitud) permite decidir si una consulta requiere un modelo pequeño o uno de mayor capacidad, reduciendo coste en un enrutador jerárquico.
- Moderación multimodal: al conservar las torres de visión y vídeo del modelo base, puede aplicarse a clasificación de contenido con imágenes o vídeo además de texto.

## Benchmarks y rendimiento

Evaluación en particiones estratificadas estrictamente reservadas, con el runtime oficial `AutoModel.from_pretrained(..., trust_remote_code=True)` y `verify="full"`.

Enrutamiento multilingüe de agentes, esfuerzo, dominio y riesgo (n = 274, ruso + inglés):

| Cabeza | Zero-shot `d3-edge` | Ameli-Decision-0.6B v1.0 | Delta |
|---|---:|---:|---:|
| `action` (`call_tool` / `direct_answer` / `ask_confirm` / `refuse_ipi`) | 77,74 % | 98,91 % | +21,17 p.p. |
| `effort` (`low` / `medium` / `high`) | 49,64 % | 75,55 % | +25,91 p.p. |
| `domain` (`code` / `math` / `ops` / `docs` / `chat` / `safety`) | 75,55 % | 93,43 % | +17,88 p.p. |
| `risk` (`low` / `medium` / `high`) | 72,63 % | 94,16 % | +21,53 p.p. |
| Media macro | 68,89 % | 90,51 % | +21,62 p.p. |

Filtrado de spam en formularios de contacto (n = 300; ruso 210, inglés 60, kazajo 30; partición OOD sintética):

| Métrica | Zero-shot `d3-edge` | Ameli-Decision-0.6B v1.0 | Delta |
|---|---:|---:|---:|
| ROC-AUC | 0,9488 | 0,9993 | +0,0505 |
| Recall @ 0,50 | 99,33 % (149/150) | 97,33 % (146/150) | -2,00 p.p. |
| FPR @ 0,50 | 56,67 % (85/150) | 0,67 % (1/150) | -56,00 p.p. |
| Recall / FPR @ 0,85 | no disponible | 96,67 % (145/150) / 0,00 % (0/150) | no disponible |
| FPR por idioma @ 0,50 (ru / en / kk) | 54,3 % / 50,0 % / 86,7 % | 0,95 % / 0,00 % / 0,00 % | -50 a -87 p.p. |
| Latencia (L4, PyTorch eager, p50 / p95) | 36,50 / 40,05 ms | 34,96 / 38,18 ms | -1,54 ms |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 594 M de parámetros y pesos safetensors en el repo de 1,2 GB, la inferencia en FP16/BF16 requiere aproximadamente 1,2-1,5 GB de VRAM más el overhead de activaciones y torres multimodales.
- GPU recomendadas: el autor reporta mediciones en NVIDIA L4 (aproximadamente 35 ms p50 en PyTorch eager). No se publican mediciones en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: por tamaño, cabe previsiblemente en GPUs de consumo con 4 GB o más de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090), aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: el modelo usa código personalizado y se carga con `AutoModel.from_pretrained(..., trust_remote_code=True)` en `transformers==5.17.0`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI. Requiere `torch`, `torchvision`, `pillow`, `opencv-python-headless`, `safetensors` y `accelerate`.
- Latencia y throughput: 34,96 ms p50 y 38,18 ms p95 en L4 con PyTorch eager; el autor indica que con los kernels opcionales `flash-linear-attention` y `causal-conv1d` la latencia es significativamente menor. No se publica throughput en tokens por segundo (el modelo no genera texto).

## Comparativa con modelos similares

No se han publicado comparativas frente a modelos de clasificación de la misma categoría en la información disponible. La única referencia del autor es el modelo base sin ajustar, `vllm-sr/d3-edge` en modo zero-shot:

| Modelo | Parametros | Contexto | Media macro (enrutamiento) | ROC-AUC (spam) | Licencia |
|---|---:|---|---:|---:|---|
| `vllm-sr/d3-edge` (zero-shot) | no disponible | no disponible | 68,89 % | 0,9488 | Apache-2.0 |
| Ameli-Decision-0.6B v1.0 | 594.321.600 | no disponible | 90,51 % | 0,9993 | Apache-2.0 |

## Limitaciones y advertencias

- El conjunto de evaluación de spam es sintético y OOD; el propio autor advierte de que en producción antifraude deben calibrarse los umbrales y verificar la tasa de falsos positivos con tráfico real del sitio objetivo.
- La cabeza `effort` es la de menor rendimiento (75,55 %), por lo que no es fiable como único criterio de enrutamiento por coste.
- Cobertura lingüística limitada a ruso, inglés y kazajo; no se documenta rendimiento en castellano ni en otros idiomas.
- Al ser un modelo de clasificación, no genera texto ni razonamiento; no debe usarse para tareas generativas.
- El modelo requiere `trust_remote_code=True` y una versión concreta de `transformers` (5.17.0), lo que implica ejecutar código del repositorio y revisar su procedencia antes de desplegarlo.
- La longitud de contexto no está documentada, lo que dificulta dimensionar entradas largas en producción.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí existe riesgo de calibración deficiente fuera de las distribuciones de entrenamiento (como muestra el propio aviso sobre tráfico real).
- La licencia Apache-2.0 permite uso comercial, pero se debe mantener la atribución a `vllm-sr/d3-edge` y a `Qwen/Qwen3.5-0.8B` como modelos base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smolnikov/Ameli-Decision-0.6B
- Repositorio del proyecto y benchmarks: https://github.com/smolnikov-k/ameli
- Página del modelo en el sitio del autor: https://smolnikovresearch.ru/models/ameli/
- Demo: https://ameliai.ru
- Modelo base: https://huggingface.co/vllm-sr/d3-edge
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.5-0.8B
