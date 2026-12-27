# PurpleYoba/Nemotron-Cascade-3-30B-A3B-Uncensored-GSQ-RCO-GGUF

## Resumen

Nemotron-Cascade-3-30B-A3B-Uncensored-GSQ-RCO-GGUF es una cuantificación GGUF de un checkpoint editado por Le Labs a partir del modelo original de NVIDIA Nemotron-Labs-Cascade-3-30B-A3B. Lo publica PurpleYoba como una única pieza de 17,82 GB (16,60 GiB) en formato GGUF, pensada para ejecutarse con llama.cpp. El modelo subyacente es un Mixture-of-Experts de 30B de parámetros totales con unos 3B activos por token (denotado A3B en el nombre).

La relevancia de esta versión radica en dos capas de modificación: por un lado, Le Labs aplicó una edición de dirección de rechazo (lo que el autor llama "uncensored") sobre el modelo original de NVIDIA; por otro, PurpleYoba aplica una cuantización propia denominada GSQ-RCO que mezcla tipos IQ4_NL y Q2_0 para reducir el tamaño del archivo por debajo de 18 GB. La etiqueta "uncensored" describe exclusivamente la edición heredada de Le Labs, no una modificación adicional de esta cuantización.

El publicador advierte explícitamente de que la cuantización no está evaluada en benchmarks de extremo a extremo, de que los resultados de seguridad y benchmarks originales de NVIDIA no describen este archivo, y de que la calidad y el equilibrio entre velocidad y rendimiento de esta mezcla concreta permanecen sin medir. La licencia del derivado es OpenMDW 1.1, acompañada de los documentos de atribución originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, compatible con loader `nemotron_h_moe` de llama.cpp |
| Parametros totales | 31.577.940.288 (metadatos del Hub) |
| Parametros activos | Aproximadamente 3B (denominacion A3B; cifra exacta no disponible) |
| Longitud de contexto | No disponible en la ficha; el ejemplo de ejecucion usa `-c 4096` |
| Tipos de cuantizacion | Mezcla de IQ4_NL (40 tensores), Q2_0 (6 tensores) y Q8_0/F32 (355 tensores restantes); media de 4,51 bits por peso y 4,21 bits por peso de experto enrutado |
| Idiomas soportados | No disponibles |
| Licencia | OpenMDW 1.1 (`license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | GGUF (llama.cpp) |

Datos adicionales: el repositorio ocupa 17,8 GB; el archivo único GGUF es de 17,82 GB (16,60 GiB). El modelo base es `Le-Labs/Nemotron-Cascade-3-30B-A3B-Uncensored`, que a su vez deriva de `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`. El pipeline registrado es `text-generation` y el modelo es conversacional.

## Arquitectura y entrenamiento

La arquitectura del modelo subyacente es un Mixture-of-Experts con expertos enrutados organizados en pilas (stacks). Según la descripción de la cuantización, cada pila de expertos enrutados contiene 128 expertos y las filas enrutadas tienen 2.688 o 1.856 pesos (ninguna de esas anchuras es divisible por bloques de 256 pesos, lo que impide usar IQ3_S o IQ4_XS nativos y obliga a recurrir a formatos de bloque más pequeños). El checkpoint original proviene de NVIDIA bajo el nombre Nemotron-Labs-Cascade-3-30B-A3B; Le Labs produjo una edición de dirección de rechazo para reducir las negativas del modelo.

La cuantización GSQ-RCO es un procedimiento propio del publicador, sin afiliación con NVIDIA, Le Labs ni ISTA-DASLab, y no reproduce una receta oficial de ISTA. Su método combina: (1) calibración con la matriz de importancia de Le Labs, que aporta segundos momentos de entrada por experto, normalizados por conteos, con estimación de canal agrupada para expertos no observados y un suelo de 0,000001 para pesos normalizados; (2) GSQ, que por bloque prueba varias escalas con signo, ajusta la escala por mínimos cuadrados ponderados y optimiza una relajación Gumbel-Softmax binaria de 16 pasos con actualizaciones alternas de escala, conservando la mejor candidata discreta y refinando dos veces; y (3) RCO, que compara ambas codificaciones en cada fila de salida múltiplo de 64 de cada uno de los 128 expertos en cada pila enrutada, protege las proyecciones down de la capa 6 (editada) a IQ4_NL y minimiza la suma de errores cuadráticos ponderados relativos esperados con el manifold de presupuesto de RCO y Adam proyectado, redondeando las seis probabilidades low-bit más grandes. No interviene ninguna pérdida de lenguaje de extremo a extremo ni medición de rendimiento.

Detalles de la asignación: las seis proyecciones down en Q2_0 están en las capas 1, 3, 8, 10, 40 y 45 (indexación desde cero). Los 40 tensores IQ4_NL corresponden a proyecciones up y down enrutadas derivadas del BF16 editado; los 6 Q2_0 son proyecciones enrutadas seleccionadas para menor precisión; los 118 Q8_0 y 237 F32 se copian del GGUF de referencia de Le Labs. Todos los expertos enrutados tuvieron observaciones de calibración.

## Capacidades

- Generación de texto conversacional multi-turno mediante plantilla de chat embebida (modo `-cnv` en llama.cpp).
- Modo de razonamiento opcional: la plantilla de chat activa las etiquetas think por defecto; los clientes que acepten argumentos de plantilla pueden establecer `enable_thinking=false`.
- Razonamiento aritmético básico verificado en sondas CPU (respondió 42 a 17 + 25 y Paris a la capital de Francia con thinking desactivado).
- Traducción básica verificada (respondió "gato" a la traducción al castellano de "cat").
- Capacidad de expertos enrutados de tipo Mixture-of-Experts, con un perfil de activación reducido por token.
- No hay evidencia en la ficha de soporte de tool calling, function calling, capacidades de agente, visión, audio ni multilingüismo declarado.
- El comportamiento de rechazo fue alterado por la edición de Le Labs, pero la propia ficha advierte de que el modelo puede seguir rechazando.

## Casos de uso

- Asistente conversacional local: el modelo se ejecuta con llama.cpp vía `llama-cli -m <gguf> -c 4096 -ngl 0 -cnv` usando la plantilla de chat embebida, lo que permite desplegarlo completamente en local sin dependencias de servicios externos.
- Investigación sobre edición de dirección de rechazo: el archivo interesa a quienes estudian cómo los ajustes de dirección de rechazo de Le Labs modifican el comportamiento del modelo original de NVIDIA frente a negativas.
- Experimentación con cuantización Mixture-of-Experts: el GGUF documenta exhaustivamente el proceso GSQ-RCO (`build.json`, errores por pila, hashes de tensores), por lo que es material de estudio para investigadores que trabajan en compresión de MoE.
- Evaluación de proxies de reconstrucción: la ficha proporciona errores cuadráticos ponderados relativos iniciales y tras GSQ/refinamiento por grupo (IQ4_NL: 0,004558 → 0,004542 → 0,004540; Q2_0: 0,084334 → 0,084171 → 0,084150), útil para calibrar metodologías de cuantización.
- Pruebas de inferencia en hardware de consumidor: el archivo de 17,82 GB con 4,51 bits por peso cabe en configuraciones con suficiente memoria, permitiendo validar el comportamiento del modelo en equipos no de centro de datos.
- Integración en pipelines de texto: al ser un GGUF con plantilla conversacional y pipeline `text-generation`, puede conectarse a clientes de llama.cpp que requieran generación de texto con control explícito del modo thinking.
- Investigación sobre alucinación y rechazo: la combinación de edición uncensored y cuantización agresiva en algunas capas ofrece un caso de estudio sobre el impacto de la compresión en respuestas verificables (una de las cuatro sondas CPU falló: devolvió 6 en lugar de 5 a `print(len('lemon'))`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La ficha sí documenta métricas internas de reconstrucción de la cuantización, no de capacidad del modelo:

| Grupo de pilas | Error inicial | Tras GSQ | Tras refinamiento |
|---|---:|---:|---:|
| IQ4_NL (40 pilas) | 0,004558 | 0,004542 | 0,004540 |
| Q2_0 (6 pilas) | 0,084334 | 0,084171 | 0,084150 |

Sondas CPU con thinking desactivado (cuatro pruebas, tres superadas):

| Prueba | Respuesta esperada | Respuesta obtenida | Resultado |
|---|---|---|---|
| 17 + 25 | 42 | 42 | Aprobada |
| Capital de Francia | Paris | Paris | Aprobada |
| "cat" en castellano | gato | gato | Aprobada |
| `print(len('lemon'))` | 5 | 6 | Fallida |

El autor indica que no existe una ejecución emparejada sobre el modelo fuente, por lo que la causa del fallo es desconocida. Estas cifras no predicen cambios en precisión de tareas.

## Requisitos de hardware

- Memoria para inferencia: el archivo GGUF pesa 17,82 GB (16,60 GiB); el autor indica explícitamente que hay que reservar memoria adicional para el contexto y los buffers de inferencia. No se publican cifras concretas de VRAM mínima.
- GPU recomendadas: no disponibles. El ejemplo de ejecución usa `-ngl 0`, es decir, inferencia íntegra en CPU.
- GPU de consumidor: no hay validación publicada; la cuantización fue verificada solo con sondas CPU. El tamaño de archivo excede la VRAM de tarjetas de gama alta típicas de consumidor, por lo que la viabilidad depende de offload parcial o de memoria del sistema.
- Opciones de despliegue: llama.cpp es la herramienta documentada; requiere un build reciente con soporte de `nemotron_h_moe`, IQ4_NL y Q2_0. Revisión probada indicada por el autor: commit `4066b9d406ec1dd4f82809cd735f515adca607ce` en `ggml-org/llama.cpp`. Lectores antiguos pueden rechazar el tipo 42.
- Compatibilidad de GPU: la verificación realizada no establece compatibilidad de GPU, calidad de código, tasas de rechazo ni fiabilidad en contexto largo.
- Latencia y throughput: no disponibles. El autor señala que el equilibrio entre calidad y velocidad de esta mezcla permanece sin medir.
- Detalles del tokenizador: inserción automática de BOS desactivada para coincidir con los ajustes de tokenizador de NVIDIA; el GGUF usa el token de fin de mensaje del tokenizador para padding.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| Nemotron-Cascade-3-30B-A3B-Uncensored-GSQ-RCO-GGUF (este) | 31,58B totales, ~3B activos | No disponible | GGUF (IQ4_NL + Q2_0 + Q8_0 + F32) | OpenMDW 1.1 | Sin benchmarks; 3/4 sondas CPU | Repo GGUF de 17,8 GB |
| Le-Labs/Nemotron-Cascade-3-30B-A3B-Uncensored (base directo) | Mismo modelo subyacente | No disponible | GGUF de referencia | No disponible en la ficha | No disponible | Referencia de la cuantización |
| Le-Labs/Nemotron-Cascade-3-30B-A3B-Uncensored | Mismo modelo subyacente | No disponible | Checkpoint editado | No disponible | No disponible | Fuente de la edición |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | Mismo modelo subyacente | No disponible | Checkpoint original | No disponible | El autor indica que los benchmarks upstream no describen este archivo | Modelo original de NVIDIA |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información suministrada.
- Riesgo de alucinación: la ficha advierte explícitamente de que el modelo puede alucinar, y una sonda aritmética básica falló (devolvió 6 en lugar de 5 a `len('lemon')`).
- Comportamiento de rechazo: la etiqueta "uncensored" se refiere a la edición de Le Labs y el archivo puede seguir rechazando peticiones; la edición se hereda sin una segunda ablación.
- Seguridad: el autor advierte de que el modelo puede producir contenido inseguro; la evaluación de seguridad del modelo original no aplica a este archivo.
- Contexto: no se documenta la longitud máxima oficial; el ejemplo de ejecución fija 4096 tokens. No hay verificación de fiabilidad en contexto largo.
- Idiomas: no disponibles; el soporte multilingüe solo cuenta con una verificación anecdótica (traducción de "cat" al castellano).
- Licencia: OpenMDW 1.1 con documentos NOTICE y LICENSE adjuntos; la ficha no detalla restricciones comerciales más allá de la referencia a la licencia, por lo que habría que revisar el texto completo de OpenMDW 1.1 antes de uso comercial.
- Cuantización no validada: los errores de reconstrucción mejoran mínimamente respecto a la inicialización y el grupo low-bit conserva un error apreciablemente mayor (0,084150 frente a 0,004540); la calidad de código, las tasas de rechazo y la compatibilidad de GPU no están establecidas.
- Seis proyecciones down en Q2_0 en las capas 1, 3, 8, 10, 40 y 45 pueden degradar la calidad de forma no medida.
- El procedimiento no reproduzca una receta oficial de ISTA; no entra en la búsqueda ninguna pérdida de lenguaje de extremo a extremo ni medición de rendimiento.
- Compatibilidad de herramientas: lectores de GGUF antiguos pueden rechazar el tipo 42 (Q2_0).
- Ajustes del tokenizador: la inserción automática de BOS está desactivada, lo que puede afectar a integraciones que esperen comportamiento por defecto.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/PurpleYoba/Nemotron-Cascade-3-30B-A3B-Uncensored-GSQ-RCO-GGUF
- Modelo base (Le Labs, GGUF): https://huggingface.co/Le-Labs/Nemotron-Cascade-3-30B-A3B-Uncensored-GGUF
- Modelo base (Le Labs, checkpoint): https://huggingface.co/Le-Labs/Nemotron-Cascade-3-30B-A3B-Uncensored
- Modelo original (NVIDIA): https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Configuración del tokenizador de NVIDIA: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B/blob/382ac0c782af4bf77e1648df08cbfd219b99dcf1/tokenizer_config.json
- Commit probado de llama.cpp: https://github.com/ggml-org/llama.cpp/commit/4066b9d406ec1dd4f82809cd735f515adca607ce
- Repositorio RCO de IST-DASLab (referencia de presupuesto): https://github.com/IST-DASLab/RCO/tree/9a1e09c07d468109cbe60a1b87d5036034a79d10
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
