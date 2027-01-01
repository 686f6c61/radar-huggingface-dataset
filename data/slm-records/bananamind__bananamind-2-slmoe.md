# SLM-Records/BananaMind__BananaMind-2-SLMoE

## Resumen

BananaMind-2-SLMoE es un checkpoint de investigación publicado por SLM-Records (el repositorio de Hugging Face referencia también la organización BananaMind) que explora el enrutamiento MoE a nivel de secuencia en lugar de a nivel de token. El modelo contiene 25.449.472 parámetros teóricos totales repartidos en 64 expertos, pero para cada mensaje se selecciona un único conjunto fijo de 13 expertos, dejando 7.902.208 parámetros activos (etiqueta E8M) durante toda la petición.

La propuesta técnica es reducir el coste de intercambio con disco en modelos dispersos grandes: si los expertos inactivos permanecen en disco y solo se carga una vez el conjunto seleccionado para el mensaje, el I/O se amortiza frente al MoE por token, donde la ruta puede cambiar en cada paso de decodificación. El modelo tiene 8 capas, dimensión oculta 256, vocabulario de 8.192 tokens y una ventana de contexto de 4.096 tokens.

Es relevante ahora porque el checkpoint demuestra que el enrutamiento a nivel de secuencia entrena de forma estable a esta escala, aunque el propio autor advierte explícitamente de que no es un modelo de producción y de que la comparación con su MoE por token no está controlada. El estado del repositorio (0 descargas, 0 likes, creado el 31 de diciembre de 2026) confirma que se trata de un artefacto de investigación reciente y sin validación comunitaria.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE con enrutamiento a nivel de secuencia (sequence-level routing) |
| Parámetros totales | 25.449.472 (25,45 M) teóricos |
| Parámetros activos | 7.902.208 (7,90 M) por mensaje, con 13 de 64 expertos activos |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantización | no disponible (no se especifican formatos cuantizados en la información) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, código de arquitectura personalizado) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 8 capas y dimensión oculta 256, con 8 cabezas de atención y 2 cabezas KV (GQA con ratio 4:1), codificación posicional RoPE con theta 100.000, vocabulario de 8.192 tokens y 64 expertos MLP con capa intermedia de 56 dimensiones y activación SwiGLU. El router lee los primeros 32 tokens válidos del mensaje (prefijo causal) y selecciona una única ruta top-13, que se reutiliza para todos los tokens del mensaje y de la respuesta generada, tanto en el flujo de entrada como en la decodificación.

No se dispone del número exacto de tokens de entrenamiento en la información proporcionada. El autor indica, a efectos comparativos, que este run consumió aproximadamente 2 veces los tokens de entrenamiento de BananaMind-2-MoE y unas 4 veces el cómputo activo (top-13 frente a top-1), lo que invalida una comparación controlada entre ambas arquitecturas. Tampoco se documentan etapas de RLHF, DPO u otros ajustes de alineamiento.

En cuanto a la innovación principal, el enrutamiento de secuencia permite un mecanismo de descarga (offloading) en el que los expertos inactivos residen en disco y solo se carga el conjunto activo una vez por mensaje. La model card ilustra la idea con un hipotético modelo de 744.000 M parámetros totales y 30.000 M activos (744B-total, E30B), que podría caber en un PC de consumo si los pesos compartidos y la caché KV también entran en memoria. El propio autor reconoce un reparto de expertos imperfecto: en una sonda de 48 prompts se activaron 38 de los 64 expertos, con 23,43 expertos efectivos de media, 47 rutas top-13 únicas, entropía de enrutamiento normalizada de 0,758 y cinco expertos presentes en todas las rutas observadas.

## Capacidades

- Generación de texto causal autorregresiva en ventanas de hasta 4.096 tokens.
- Razonamiento de baja profundidad: evaluación de ArithMark 2 y ArithMark 3 como aproximación a aritmética y razonamiento cuantitativo.
- Completado de lenguaje y tareas de sentido común a nivel de continuaciones cortas (ARC, HellaSwag, PIQA).
- Completado de código muy básico: la propia evaluación arroja un 16,00 % en code completion, lo que refleja una capacidad muy limitada.
- Enrutamiento condicionado por el prefijo del mensaje: la ruta de 13 expertos se fija a partir de los primeros 32 tokens válidos, lo que introduce una dependencia del prompt no presente en MoE por token.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes, planificación multi-paso ni modo de razonamiento extendido (no hay etiquetas think en la model card).
- Soporte multilingüe: no disponible; el vocabulario de 8.192 tokens y la ausencia de lista de idiomas impiden confirmarlo.
- No dispone de visión, audio ni otras modalidades distintas del texto.
- Modo de almacenamiento de expertos seleccionable en la API (`expert_storage="ram"` o modo respaldado por disco), que condiciona la gestión de memoria durante la inferencia.

## Casos de uso

- Prototipado de investigación sobre enrutamiento MoE: el checkpoint sirve para reproducir experimentos de enrutamiento a nivel de secuencia frente a nivel de token con un coste de cómputo de milisegundos por paso y sin necesidad de un clúster, dado que solo se evalúan 13 de los 64 expertos.
- Validación de esquemas de descarga desde disco: permite medir el grado real de reutilización de la ruta top-13 a lo largo de una generación y comprobar cuánto se amortiza el I/O en comparación con un MoE por token.
- Análisis de equilibrio y colapso de expertos: con 64 expertos, 38 activados en una sonda de 48 prompts y una entropía normalizada de 0,758, es un banco de pruebas pequeño para estudiar métricas de diversidad de rutas y pérdida auxiliar de balanceo.
- Evaluación de la dependencia del prefijo en el prompt: el router fija la ruta con los primeros 32 tokens válidos, de modo que el modelo puede usarse para estudiar cómo pequeños cambios en el arranque del prompt dirigen el comportamiento de los expertos seleccionados.
- Experimentos educativos de arquitectura de transformers: al ser un modelo de 8 capas y 256 dimensiones ocultas con pesos safetensors de un repositorio de 0,1 GB, permite inspeccionar y depurar la implementación de atención con GQA, RoPE y MoE en una interfaz con `trust_remote_code=True`.
- Comparativa de benchmarks a escala reducida: los resultados en ARC Easy, HellaSwag, PIQA, ARC Challenge, ArithMark y BananaMind Base Bench 1.1 permiten comparar configuraciones de enrutamiento con modelos de parámetros similares, siempre que se iguale el presupuesto de tokens y de cómputo activo.
- Banchmarking de código de modelo personalizado: útil para verificar el comportamiento de `trust_remote_code` y del proveedor de expertos en un entorno de integración continua antes de llevar el mecanismo a modelos mayores.

## Benchmarks y rendimiento

| Modelo | Parámetros | ARC Easy | HellaSwag | PIQA | ARC Challenge | ArithMark 3 | ArithMark 2 |
|---|---:|---:|---:|---:|---:|---:|---:|
| BananaMind-2-SLMoE E8M | 7,90 M activos / 25,45 M totales | 33,92 | 27,16 | 55,44 | 23,12 | 33,60 | 26,32 |
| BananaMind-2-Nano | 9,97 M | 36,20 | 27,50 | 55,98 | 23,38 | 33,70 | 27,68 |
| BananaMind-2-MoE | 25,1 M totales | 34,64 | 27,45 | 56,37 | 21,16 | 33,80 | 28,44 |

ARC Easy, HellaSwag, PIQA, ARC Challenge y ArithMark 3 usan exactitud de continuación normalizada; ArithMark 2 usa exactitud de continuación sin normalizar.

BananaMind Base Bench 1.1:

| Métrica | Resultado |
|---|---:|
| Elo global | 887 |
| Exactitud | 36,29 % (127/350) |
| Exactitud ponderada | 33,90 % |
| Completado de lenguaje | 64,00 % |
| Sentido común | 32,00 % |
| Conocimiento del mundo | 48,00 % |
| Seguimiento de contexto | 34,00 % |
| Cuantitativo | 24,00 % |
| Razonamiento lógico | 36,00 % |
| Completado de código | 16,00 % |

El autor advierte de que estas cifras son resultados de investigación, no garantías de calidad en tareas posteriores, y que pueden variar según la versión del evaluador, la precisión y la configuración de batching. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 25,45 M de parámetros en bfloat16 el peso completo ocupa aproximadamente 51 MB, y en float32 unos 102 MB. En el modo de expertos activos (`only_use_active_experts=True`) la carga computacional recae sobre 7,90 M parámetros (unos 16 MB en bfloat16), aunque declaraciones de caché KV y búferes de atención añaden una cantidad pequeña y dependiente de la longitud de contexto y del batch.
- GPU recomendadas: no hay requisitos de GPU específicos documentados; cualquier GPU con al menos 1 GB de VRAM libre es sobrada. No se reportan pruebas en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: sí, cabe en cualquier GPU de consumo actual, e incluso en CPU. El ejemplo de la model card selecciona automáticamente cuda con bfloat16 y cpu con float32.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la vía documentada. No se documenta soporte en vLLM, llama.cpp, Ollama, TGI ni formatos GGUF, y la dependencia de código de arquitectura personalizado complica su portabilidad a esos motores.
- Latencia y throughput: no disponible. No se publican mediciones de tokens por segundo ni de latencia, ni para el modo RAM ni para el modo respaldado por disco.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento (ARC Easy / HellaSwag / PIQA) |
|---|---|---|---|---|
| BananaMind-2-SLMoE E8M | 7,90 M activos / 25,45 M totales | 4.096 | Apache 2.0 | 33,92 / 27,16 / 55,44 |
| BananaMind-2-Nano | 9,97 M | no disponible | no disponible | 36,20 / 27,50 / 55,98 |
| BananaMind-2-MoE | 25,1 M totales | no disponible | no disponible | 34,64 / 27,45 / 56,37 |

Las tres variantes pertenecen a la misma familia BananaMind y comparten escala (entre 8 y 25 millones de parámetros). En ARC Easy y PIQA la versión Nano obtiene las cifras más altas de la tabla; en ArithMark 2 el MoE por token supera al SLMoE. El autor no presenta esta comparativa como una victoria de la arquitectura de secuencia: el run usó cerca del doble de tokens de entrenamiento y unas cuatro veces el cómputo activo, por lo que la comparación no es controlada. No se han identificado en la información proporcionada modelos de terceros comparables en esta franja de tamaño y técnica; otros modelos de artículo como TinyStories o SmolLM2 no aparecen referenciados en la model card.

## Limitaciones y advertencias

- No es un modelo de producción: el propio autor lo describe como un checkpoint de investigación construido para comprobar si el enrutamiento MoE a nivel de secuencia funciona a esta escala, con una V2 planificada que incluya correcciones de enrutamiento, balanceo de expertos e implementación.
- Rendimiento bajo en la mayoría de tareas: 36,29 % de exactitud global en BananaMind Base Bench 1.1 y 16,00 % en completado de código; el razonamiento cuantitativo se queda en 24,00 %.
- Reparto de expertos imperfecto: cinco expertos aparecen en todas las rutas probadas y la entropía normalizada de enrutamiento es de 0,758, lo que indica un grupo dominante persistente; no se puede describir el modelo como especializado de forma equilibrada.
- Riesgo elevado de alucinación esperable en un modelo de 7,90 M parámetros activos y vocabulario de 8.192 tokens, sin etapa de alineamiento documentada.
- Limitación idiomática: no hay lista de idiomas publicada; el vocabulario reducido sugiere un alcance muy restringido y sesgado hacia los datos de entrenamiento, que no se detallan.
- Dependencia de código propietario: requiere `trust_remote_code=True`, lo que implica ejecutar código de arquitectura no auditado por la librería `transformers`.
- Dependencia del prefijo: la ruta de expertos se decide con los primeros 32 tokens válidos, de modo que el comportamiento puede cambiar de forma abrupta con variaciones mínimas en el arranque del prompt.
- Comparativas no controladas: los resultados frente a BananaMind-2-Nano y BananaMind-2-MoE no igualan tokens de entrenamiento ni cómputo activo, por lo que no deben usarse para extraer conclusiones sobre la superioridad de una arquitectura.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de notificación y atribución; no se han documentado restricciones adicionales, aunque la ausencia de detalles sobre el dataset de entrenamiento y de lista de idiomas impide evaluar riesgos de uso comercial por sesgo.
- Variables de evaluación: la propia model card advierte de que los resultados pueden variar con la versión del evaluador, la precisión y la configuración de batching.
- Sin validación comunitaria: el repositorio presenta 0 descargas y 0 likes en el momento de la consulta, sin evidencia externa de reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/BananaMind__BananaMind-2-SLMoE
- BananaMind-2-Nano (referencia comparativa en la model card): https://huggingface.co/BananaMind/BananaMind-2-Nano
- BananaMind-2-MoE (referencia comparativa en la model card): https://huggingface.co/BananaMind/BananaMind-2-MoE
- Recursos citados en la model card no accesibles por URL: banner.png, benchmarks.png (imágenes del repositorio)
- Paper, blog y demo: no disponibles en la información proporcionada
