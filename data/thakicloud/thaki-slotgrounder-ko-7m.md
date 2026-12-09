# ThakiCloud/Thaki-SlotGrounder-KO-7M

## Resumen

Thaki-SlotGrounder-KO-7M es un verificador de propuestas de comandos en coreano desarrollado por ThakiCloud. Con 7,46 millones de parámetros, no genera texto ni crea propuestas: recibe un comando del usuario y una propuesta estructurada elaborada por otro componente (operación más fragmentos de destinatario, recurso y cantidad), y puntúa si cada campo está respaldado por el texto. El mínimo de esas puntuaciones es `g`, y si `g < 0,3` la propuesta se rechaza.

El modelo se inicializa a partir del encoder de Thaki-InputGuard-KO-9M (6 capas, anchura 288, características de hash de caracteres y jamo, máximo de 192 caracteres) y añade una cabeza por campo sobre una representación en la que cada fragmento propuesto se marca con una etiqueta de rol y la operación se embebe. Su única capacidad es decir "no": nunca aprueba ni ejecuta acciones.

Es relevante como pieza de seguridad en pipelines de agentes de voz en coreano, donde un error de enrutado (enviar en lugar de borrar, o actuar sobre un objeto excluido) tiene consecuencias irreversibles. Todos los números publicados proceden de datos sintéticos; el autor advierte explícitamente de que no se ha evaluado con habla o texto reales de usuarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (inicializado desde Thaki-InputGuard-KO-9M: 6 capas, anchura 288) con cabezas de clasificación por campo |
| Parametros totales | 7.461.060 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 192 caracteres |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original; inferencia en CPU) |
| Idiomas soportados | coreano (ko) |
| Licencia | thaki-slotgrounder-ko-7m-research (licencia propia, ver LICENSE.md) |
| Formato de pesos | safetensors (config.json + model.safetensors), librería pytorch |

## Arquitectura y entrenamiento

El modelo parte del encoder de Thaki-InputGuard-KO-9M, un transformer de 6 capas y anchura 288 que opera sobre características de hash de caracteres y jamo con un límite de 192 caracteres. Sobre esa base, cada campo propuesto (operación, PAYEE, RESOURCE, MONEY) se marca en la entrada con una etiqueta de rol, la operación se embebe y una cabeza pequeña por campo emite una probabilidad de soporte. La puntuación global `g` es el mínimo de las probabilidades de campo, de modo que el campo más débil determina el veredicto. Las operaciones contempladas son `NONE`, `read`, `search`, `draft`, `purchase`, `reserve`, `send` y `delete`. La inferencia es determinista y se ejecuta en CPU.

El entrenamiento utilizó 413.971 pares (texto, propuesta) construidos a partir del corpus sintético de comandos TrustEdge: 114.569 propuestas correctas, 206.274 perturbaciones de un solo campo sobre las correctas (operación intercambiada, fragmento candidato distinto o campo eliminado) y 93.128 propuestas reales generadas por el checkpoint Thaki-IntentAction, de las cuales 657 eran erróneas. El mejor epoch fue el 2 en un entrenamiento de una sola pasada en una B200. No se documentan fases de RLHF ni DPO.

## Capacidades

- Verificación de soporte por campo: puntúa de forma independiente la operación, el destinatario (PAYEE), el recurso (RESOURCE) y la cantidad (MONEY) de una propuesta frente al texto del comando.
- Agregación por mínimo: `g = min(probabilidades de campo)`; umbral operativo `g >= 0,3` para aceptar.
- Detección de operación incorrecta: en el ejemplo publicado, una propuesta `delete` sobre "김하늘한테 5만원 보내줘" obtiene op 0,000 y se rechaza.
- Detección de negación: "김하늘한테 5만원 보내지 마" con propuesta `send` obtiene op 0,000 y se rechaza.
- Detección de objeto excluido: "견적서 말고 계약서 파일 지워줘" con resource "견적서" obtiene 0,0003 y se rechaza; con "계약서 파일" obtiene 0,957 y se acepta.
- Puntuación de spans exactos mediante `score_spans(texts, structs)` con tuplas `(start, end)` o `None`.
- Puntuación de campos vacíos: un campo sin valor también recibe puntuación ("no hay destinatario soportado"), por lo que `weakest_field` puede señalar un campo vacío.
- No soporta tool calling, generación de texto, razonamiento multi-paso, visión ni audio; su salida es una clasificación con veredicto `SUPPORTED` o `REJECT`.

## Casos de uso

- Puerta de seguridad en agentes de voz para banca coreana: antes de ejecutar una transferencia dictada por voz, el pipeline pasa la propuesta del modelo de intención por SlotGrounder; si `g < 0,3` se bloquea y se pide confirmación al usuario en una superficie de confianza.
- Prevención de operaciones destructivas mal enrutadas: en comandos como "분기 결산 메모 파일 지워줘", una propuesta de `send` en lugar de `delete` se rechaza con op 0,000, evitando ejecutar la acción equivocada sobre un recurso identificado.
- Control de negaciones en asistentes domésticos: comandos del tipo "보내지 마" se detectan como incompatibles con una propuesta de envío, lo que evita ejecutar acciones que el usuario ha vetado explícitamente.
- Desambiguación de objetos excluidos: en instrucciones con "말고" ("en lugar de"), el verificador rechaza propuestas que apuntan al objeto descartado y acepta las que apuntan al objeto pretendido, útil en gestores de documentos por voz.
- Filtro de abstención en pipelines ASR: sobre la partición sellada con ruido de ASR, el umbral `g >= 0,3` redujo las propuestas erróneas que pasaban de 11 a 0, a costa de recortar la cobertura de propuestas correctas de 1.241 a 1.053.
- Componente de auditoría en producción: al ser determinista y ejecutarse en CPU con 7,46 M de parámetros, puede desplegarse como microservicio de verificación de baja latencia junto a cualquier generador de propuestas, sin GPU.
- Investigación en verificación de grounding: su diseño de cabezas por campo y agregación por mínimo sirve como línea base reproducible para estudiar abstención y calibración en modelos minúsculos.

## Benchmarks y rendimiento

Métrica del modelo aislado: AUROC de `g` para separar propuestas que deberían rechazarse de las correctas, sobre propuestas del checkpoint IntentAction S9.

| Partición | Propuestas erroneas | AUROC |
|---|---|---|
| sealed template | 42 | 0,977 |
| sealed ASR-noise | 11 | 0,980 |
| sealed paraphrase | 0 | indefinido (sin propuestas erroneas) |
| dev (3 fuentes de calibración) | no disponible | 0,936–0,973 |

Efecto de aplicar solo `g >= 0,3`, antes de cualquier otro umbral: en template, las erróneas pasan de 42 a 2 y las correctas de 3.076 a 2.649 (−13,9 %); en ASR, las erróneas pasan de 11 a 0 y las correctas de 1.241 a 1.053 (−15,1 %); en paráfrasis, las correctas pasan de 942 a 757 (−19,6 %).

Métrica de pipeline (IntentAction S9 con sus umbrales, seguido de `g >= 0,3`), con los mismos umbrales con y sin SlotGrounder:

| Partición (entradas / gold-propose) | Erróneas que pasan: S9 solo → + SlotGrounder | Cobertura: S9 solo → + SlotGrounder |
|---|---|---|
| template (5.992 / 3.180) | 21 (0,350 %) → 2 (0,033 %) | 0,915 → 0,801 |

Los datos de las particiones restantes (ASR-noise y paráfrasis) no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM para inferencia: no requiere GPU; el modelo corre en CPU con 7,46 M de parámetros (pesos en el orden de decenas de MB como máximo).
- GPU recomendadas: ninguna necesaria; cualquier CPU moderna es suficiente.
- Cabe en cualquier GPU de consumo, aunque no es necesario usarla.
- Opciones de despliegue: script `inference.py` incluido, con dependencias torch, safetensors, regex y numpy; API Python `load_slotgrounder` / `check` / `score_spans`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; la inferencia es determinista.

## Comparativa con modelos similares

No se han identificado en la información proporcionada modelos comparables de verificación de grounding para coreano con este tamaño y función. Como referencia interna, el propio autor cita Thaki-InputGuard-KO-9M (modelo base, 9 M de parámetros) y el checkpoint Thaki-IntentAction S9, que genera las propuestas que este modelo verifica; ninguno de los dos es un verificador equivalente.

| Modelo | Parámetros | Contexto | Función | Licencia |
|---|---|---|---|---|
| Thaki-SlotGrounder-KO-7M | 7,46 M | 192 caracteres | Verificador de propuestas por campo | thaki-slotgrounder-ko-7m-research |
| Thaki-InputGuard-KO-9M | no disponible (≈9 M por nombre) | no disponible | Guardia de entrada (modelo base) | no disponible |
| Thaki-IntentAction S9 | no disponible | no disponible | Generación de propuestas de intención | no disponible |

## Limitaciones y advertencias

- Todos los números publicados se midieron exclusivamente sobre datos sintéticos; el modelo nunca se ha evaluado con habla o texto reales de usuarios ni en campo.
- No mueve dinero, no borra nada y no firma nada: un veredicto `SUPPORTED` no es una aprobación; el usuario debe confirmar cada campo en una superficie de confianza y debe existir un paso de aprobación separado.
- El rechazo tiene coste de cobertura: en las particiones sintéticas selladas bloqueó entre 11,4 y 15,5 puntos porcentuales de propuestas correctas junto con las erróneas.
- Se colaron dos propuestas erróneas en una partición, ambas en el campo RESOURCE; un 0 % de errores no es una propiedad del modelo.
- Punto ciego documentado: un span de cantidad recortado no se detecta; "5만원" propuesto como "5" obtiene MONEY 1,000 y veredicto `SUPPORTED`.
- Los valores de campo deben ser subcadenas del texto (se usa la primera aparición); la verificación con spans exactos requiere `score_spans`.
- Ventana de contexto de solo 192 caracteres, suficiente para comandos cortos pero no para instrucciones largas.
- Solo coreano; no hay soporte multilingüe documentado.
- Licencia propia de investigación (`thaki-slotgrounder-ko-7m-research`): deben revisarse en LICENSE.md las restricciones de uso comercial antes de desplegarlo en producción.
- Riesgo de alucinación no aplicable en el sentido generativo (no produce texto libre), pero sí de falsos positivos de soporte, como muestra el caso del span recortado.
- Estado de investigación: etiquetado como `research-preview`, con 28 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/Thaki-SlotGrounder-KO-7M
- Modelo base: https://huggingface.co/ThakiCloud/Thaki-InputGuard-KO-9M
- Blog de ingeniería (inglés): https://thakicloud.com/tech-blog/en/agentops/thaki-slotgrounder-ko-7m-paxis/
- Blog de ingeniería (coreano): https://thakicloud.com/tech-blog/ko/agentops/thaki-slotgrounder-ko-7m-paxis/
- Model card en coreano: MODEL_CARD.ko.md (incluida en el repositorio del modelo)
- Licencia: LICENSE.md (incluida en el repositorio del modelo)
