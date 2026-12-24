# Sqwish/Kettei-Dot

## Resumen
Kettei Dot es un modelo de clasificación de texto (pipeline `text-classification`) desarrollado por Sqwish y publicado en Hugging Face. Su función específica es puntuar un conjunto de alternativas adjuntas para una pregunta dada junto con un contexto, devolviendo la opción seleccionada y las puntuaciones normalizadas de todas las opciones. Es un fine-tune de IFM/K2-Horizon-0.9B (relación declarada `finetune`) y está etiquetado como modelo de decisión (`decision-model`, `system-one`/`systemone`), orientado a tareas de enrutamiento, comprobación explícita de reglas y selección de herramientas.

El modelo cuenta con 1.078.285.824 parámetros (~1,08 B) y su peso aproximado en BF16 es de 2,16 GB. Su límite de referencia es de 4.096 tokens de entrada por petición, con rechazo de entradas más largas. La interfaz de referencia devuelve la opción seleccionada, el índice, las puntuaciones por opción, los logits y el número de tokens de entrada. Está publicado con licencia `kettei-community-model-license-1.0` (categoría `other`) y solo declara inglés como idioma.

Su relevancia actual radica en que ofrece una vía de decisión cerrada (elegir entre alternativas) de forma reproducible y ejecutable tanto en macOS Apple Silicon (vía la herramienta `ippon`) como en CUDA/BF16 (vía el wheel de referencia `kettei`), con resultados de evaluación publicados sobre un corpus congelado (Jev231) y sobre el conjunto DI-S12k. Es un caso de uso de inferencia de conformidad explícita y no de generación abierta: la interfaz no genera explicaciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | K2HorizonForCausalLM (modelo base IFM/K2-Horizon-0.9B) |
| Parámetros totales | 1.078.285.824 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 4.096 tokens de entrada por defecto; las entradas demasiado largas se rechazan |
| Tipos de cuantización | BF16 (referencia); 8-bit en Apple Silicon vía ippon |
| Idiomas soportados | inglés (`en`) |
| Licencia | kettei-community-model-license-1.0 (`license: other`) |
| Formato de pesos | safetensors (`custom_code`; requiere ejecución de código del modelo) |
| Tamaño del repo | 2,2 GB |
| Tamaño aproximado de pesos BF16 | 2,16 GB |
| Pipeline | text-classification |
| Relación con el modelo base | finetune |
| Salida | opción seleccionada, índice, puntuaciones por opción, logits y número de tokens de entrada |
| Descargas / likes | 1159 descargas, 2 likes |
| Fecha de creación / actualización | 2026-10-18 / 2026-12-23 |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura `K2HorizonForCausalLM` del modelo base IFM/K2-Horizon-0.9B y se ha adaptado mediante un fine-tune para funcionar como modelo de decisión de opción múltiple: dada una pregunta y un contexto, produce logits sobre las alternativas ofrecidas y los normaliza en una distribución de preferencias. El código de arquitectura es personalizado (`custom_code`), por lo que la carga requiere `trust_remote_code=True`; la model card advierte explícitamente de que el código debe revisarse antes de habilitar esta opción.

La información disponible no detalla el número de tokens de entrenamiento, la composición del conjunto de datos ni si se emplearon técnicas de alineamiento como RLHF o DPO. Sí se confirma que existe un *renderer* de decisión específico (el "decision renderer" de la librería `kettei`): la model card indica que una plantilla de chat genérica no es un sustituto, lo que implica un formato de entrada propio para encuadrar contexto, pregunta y opciones. La inferencia de referencia se ha probado en CUDA/BF16 con PyTorch 2.8.0+cu129 y Transformers 5.17.0 sobre una NVIDIA RTX 6000 Ada.

## Capacidades
- Selección de una alternativa entre varias propuestas para una pregunta y un contexto dados, devolviendo la opción elegida y su índice.
- Puntuación normalizada de todas las alternativas mediante logits convertidos en preferencias (`scores`).
- Soporte de preguntas binarias del tipo sí/no a través de la interfaz `YesNo` de `ippon`, con probabilidad `p_yes` por pregunta.
- Comprobación explícita de reglas: por ejemplo, clasificar un comando de shell como destructivo o no.
- Selección de herramientas (tool selection) y enrutamiento de peticiones, como ejemplos de aplicación mencionados por el autor.
- Integración como herramienta para agentes de código: `ippon` expone el modelo a Claude Code, Codex, Cursor, OpenCode, Pi y Hermes.
- Ejecución en Apple Silicon en precisión completa o 8-bit, y en CUDA en BF16.
- Uso de código del modelo mediante `trust_remote_code=True` (requisito, no capacidad per se).
- No genera explicaciones ni texto libre: la interfaz devuelve únicamente la selección, índices, puntuaciones, logits y recuento de tokens de entrada.

## Casos de uso
- Enrutamiento de soporte al cliente: dado un contexto de conversación (por ejemplo, un cliente con doble cargo) y una pregunta de enrutamiento con opciones como `Billing`, `Technical support` o `Shipping`, el modelo devuelve la opción prioritaria con puntuaciones por cola. La model card incluye exactamente este ejemplo y muestra una salida con `Billing` a 0,8707 de preferencia.
- Comprobación de reglas y guardarraíles sobre comandos: clasificar comandos de shell (por ejemplo, `rm -rf ~/projects`) como potencialmente destructivos mediante la interfaz `YesNo`, devolviendo una probabilidad `p_yes` que puede usar un agente antes de ejecutar.
- Selección de herramientas en agentes: en un amplio pipeline de agentes con múltiples herramientas disponibles, el modelo puntúa qué herramienta corresponde a la petición y un orquestador ejecuta la de mayor puntuación. Requiere evaluar antes el ordenamiento y el redactado de las opciones.
- Filtrado de consultas o tickets a una cola humana o a un flujo automatizado: usar la distribución de preferencias (`scores`) como umbral de confianza para derivar a revisión humana cuando la opción elegida no supera un nivel mínimo.
- Evaluación comparativa de modelos de decisión: servir como referencia de clasificación multiclase frente a otros modelos (Core, D3 Mini) sobre corpus congelados como Jev231 o DI-S12k, con métricas NLL, Brier y ECE10.
- Integración en asistentes de codificación en macOS: integrar `ippon` como herramienta invocable para que editores y agentes (Claude Code, Codex, Cursor, OpenCode, Pi, Hermes) consulten decisiones discretas en local sobre Apple Silicon, sin salir del equipo.
- Prototipado de selectores de política o "system one" en flujos deterministas: aprovechar la salida estructurada (opción, índice, scores, logits) para implementar decisiones auditablemente reproducibles fijando una revisión concreta del checkpoint.

## Benchmarks y rendimiento

El autor publica dos conjuntos de resultados: las métricas del corpus DI-S12k (muestra fija de 12.000 peticiones / 88.789 preguntas) y los resultados del corpus congelado Jev231 (231 casos), además de componentes de AA local.

### DI-S12k (muestra original fija)

| Métrica | Dot | Core |
|---|---:|---:|
| Skill-index (fórmula histórica 0.2.1) | 27,98 | 46,28 |
| NLL por tarea (macro) | 1,1464 | 0,9476 |
| Brier por tarea (macro) | 0,5513 | 0,4544 |
| ECE10 por tarea (macro) | 0,1281 | 0,1023 |

Sobre 41 tareas elegibles. El autor aclara que son puntos de índice, no precisión porcentual ni puntuaciones oficiales actuales del *leaderboard*.

### Jev231 (corpus público congelado, 231 casos)

| Modelo | Aciertos / 231 | Precisión | NLL (nats) | Brier | ECE10 |
|---|---:|---:|---:|---:|---:|
| Kettei Dot | 156 | 67,53 % | 0,7524 | 0,4118 | 0,0681 |
| Kettei Core | 198 | 85,71 % | 0,3711 | 0,2035 | 0,0496 |
| D3 Mini | 189 | 81,82 % | 0,4162 | 0,2402 | 0,0678 |

Todos los modelos completaron los 231 casos en M4 de 24 GiB, con cuerpos BF16 y *readout* FP32. La diferencia de precisión entre Core y Mini es de +3,90 puntos, con un intervalo pareado exploratorio al 95 % de -1,30 a +9,09; los intervalos de diferencia de NLL y Brier también incluyen cero.

### Componentes locales de AA

| Componente y denominador | Dot | Core | D3 Mini |
|---|---:|---:|---:|
| Omni accuracy (600) | 11,50 % | 24,17 % | 34,50 % |
| HLE accuracy (513) | 18,13 % | 15,59 % | 11,89 % |
| When2Call accuracy | no disponible (dato truncado en la información) | no disponible | no disponible |

Nota: los datos de `When2Call` aparecen truncados en la información proporcionada.

## Requisitos de hardware
- Peso aproximado del modelo en BF16: 2,16 GB (tamaño del repo: 2,2 GB). La model card advierte que el tamaño de los pesos no equivale a la memoria de ejecución necesaria.
- Memoria de ejecución: no disponible como cifra explícita en la información. En la práctica, ejecutar un modelo de 1,08 B en BF16 con el *readout* en FP32 y caching de KV requiere memoria adicional sobre el peso; no se publica una cifra exacta.
- GPU de referencia probada: NVIDIA RTX 6000 Ada (48 GB) con PyTorch 2.8.0+cu129 y Transformers 5.17.0.
- Apple Silicon: se ejecuta en Macs con Apple Silicon (por ejemplo, M4 de 24 GiB en los benchmarks) mediante `ippon`, en precisión completa o 8-bit.
- GPU de consumo (por ejemplo RTX 4090, 24 GB): no se publican pruebas específicas; el tamaño de pesos BF16 (2,16 GB) dejaría margen holgado, pero el autor no confirma compatibilidad ni latencia.
- Opciones de despliegue:
  - `ippon` en macOS Apple Silicon (instalación con `curl -fsSL https://sqwish.ai/ippon/install.sh | sh` y `ippon setup kettei-dot`).
  - Librería Python `kettei` (wheel de referencia `kettei-0.1.0rc5-py3-none-any.whl`) en CUDA/BF16 con `trust_remote_code=True`.
  - Transformers con código personalizado (`K2HorizonForCausalLM`).
  - No se mencionan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La model card indica explícitamente que las cifras de peso no implican ninguna afirmación sobre latencia de hardware ni calidad por tarea.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Acc. Jev231 | Acc. DI-S12k (skill-index) | Disponibilidad |
|---|---|---|---|---|---|---|
| Kettei Dot | 1.078.285.824 | 4.096 tokens entrada | kettei-community-model-license-1.0 | 67,53 % | 27,98 | Hugging Face (Sqwish/Kettei-Dot) |
| Kettei Core | no disponible | no disponible | no disponible en la información | 85,71 % | 46,28 | no disponible |
| D3 Mini | no disponible | no disponible | no disponible en la información | 81,82 % | no disponible | no disponible |

Los tres modelos comparten los mismos conjuntos de evaluación (Jev231, DI-S12k y componentes de AA), por lo que la comparación es directa para esas métricas. No se dispone de parámetros, contexto ni licencias de Core y D3 Mini en la información proporcionada.

## Limitaciones y advertencias
- Las `scores` son preferencias relativas normalizadas entre las opciones ofrecidas; no son probabilidades calibradas de corrección ni de éxito de la acción.
- Cambiar las opciones ofrecidas puede cambiar todas las puntuaciones; la respuesta correcta podría no estar en la lista.
- La interfaz no genera explicaciones: no se puede pedir al modelo que justifique su elección.
- El autor recomienda evaluar el orden de las candidatas, su redactado, entradas ambiguas y ejemplos fuera de dominio antes de usar el modelo en un flujo real.
- Las reglas de abstención o revisión humanas específicas de la aplicación requieren evaluación sobre datos reservados (*held-out*).
- No está establecida la cobertura general de idiomas (solo se declara inglés), la calibración universal ni el rendimiento en hardware no probado por el "diagnóstico" publicado.
- La cobertura multilingüe no está demostrada; el modelo está etiquetado exclusivamente como `en`.
- Riesgo de alucinación: no aplica en el sentido de generación libre, pero sí existe el riesgo de puntuar incorrectamente una alternativa plausible y de fallar ante entradas fuera de distribución; la calibración del modelo es inferior a la de Kettei Core (NLL 0,7524 frente a 0,3711 en Jev231).
- Precisión claramente inferior a Core y D3 Mini en Jev231 (67,53 % frente a 85,71 % y 81,82 %) y en Omni (11,50 % frente a 24,17 % y 34,50 %).
- Requiere ejecutar código personalizado del modelo (`trust_remote_code=True`): revisar el código antes de habilitarlo.
- La carga reproducible exige fijar una revisión inmutable del checkpoint (tag `v1.0` o commit SHA) o usar una instantánea local verificada, y no sustituir el *renderer* de decisión por una plantilla de chat genérica.
- La licencia es `kettei-community-model-license-1.0` (categoría `other`): revisar el texto íntegro de la licencia para uso comercial antes de desplegar; las restricciones concretas no se detallan en la información disponible.
- En el *leaderboard* DI-S12k, la puntuación de Dot (27,98) corresponde a la fórmula histórica de skill-index 0.2.1 y no es comparable con precisión porcentual ni con las puntuaciones oficiales actuales.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Sqwish/Kettei-Dot
- Repositorio de la licencia: https://huggingface.co/Sqwish/Kettei-Dot/blob/main/LICENSE
- Wheel de referencia (`kettei`): https://huggingface.co/Sqwish/Kettei-Dot/tree/main/artifacts
- `ippon` (repositorio): https://github.com/sqwishai/ippon
- `ippon` README: https://github.com/sqwishai/ippon#readme
- Instalador de `ippon`: https://sqwish.ai/ippon/install.sh
- Modelo base: IFM/K2-Horizon-0.9B (referenciado en la ficha del modelo; URL no proporcionada en la información)
