# tlwu/NemoChonk-Nano-95B-A7B-UBTree

## Resumen

NemoChonk-Nano-95B-A7B-UBTree (tambien referido como UBTree-B16) es un modelo borrador (*drafter*) para decodificacion especulativa sobre el modelo objetivo NemoChonk-Nano-95B-A7B-Preview, desarrollado por el usuario tlwu. No es un modelo de proposito general: su funcion es proponer, en una sola pasada, una retícula (*lattice*) de candidatos sobre 15 posiciones que el runtime verifica despues como un arbol de hasta 15 nodos, acelerando la generacion del modelo objetivo sin alterar su distribucion de salida.

Se deriva del drafter DFlash 2 (D2) del mismo autor y comparte su tamano, arquitectura y cache KV: 560 millones de parametros en BF16 (checkpoint de 1,12 GB), cinco capas decoder estilo Qwen3 con atencion de ventana deslizante de 2.048 tokens. La innovacion es el selector UBTree, que puntua una retícula de 15 x 32 x 32 candidatos sucesivos mediante factores de token derivados del embedding del modelo objetivo.

Su relevancia es practica: en pruebas con ONNX Runtime GenAI sobre una H200 alcanza 2,88 tokens por paso de verificacion a temperatura 1,0 (frente a 2,36 en cadena), lo que se traduce en 307,8 tok/s en decodificacion con concurrencia 1. La ganancia frente a D2 con arboles es marginal (0,6 % a T=1,0), pero frente a la cadena de D2 supone un 8,2 % adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 5 capas decoder estilo Qwen3 (q/k RMSNorm, RoPE theta 10.000), atencion con 16 cabezas de consulta y 2 de KV, dim de cabeza 128, ventana deslizante 2.048; MLP con activacion SiLU-gated e intermedio 6.144; convoluciones dinamicas por capa (kernel 2, grupo 16); selector UBTree de rango 256 |
| Parametros totales | 560M (559.838.464 segun metadatos del Hub) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | Ventana deslizante de 2.048 tokens por capa en el drafter; las secuencias de entrenamiento llegan como maximo a 32K tokens |
| Tipos de cuantizacion | BF16 (checkpoint de 1,12 GB); paquete INT4 para el drafter en ONNX Runtime GenAI (con LM head y embedding del objetivo en INT8 compartidos) |
| Idiomas soportados | No disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors, con el layout de DFlash 2 |

## Arquitectura y entrenamiento

El drafter procesa bloques de 16 filas: un ancla (el ultimo token confirmado) mas 15 posiciones enmascaradas (token de mascara 999), con atencion causal dentro del bloque. Su tamano oculto es 3.072, igual que el del objetivo, pero no almacena el embedding ni el LM head de este, que se comparten. Ademas de las capas propias, consume caracteristicas del objetivo: las lecturas normalizadas de las capas 5, 21, 39, 57 y la lectura final (72), concatenadas en un vector de 15.360 dimensiones y proyectadas mediante `fc`. El selector UBTree tiene rango 256, selecciona los 32 mejores candidatos por posicion y puntua una retícula de 15 x 32 x 32 con pesos por profundidad en las puntuaciones unarias y de transicion. La cache KV del borrador ocupa 5.120 bytes por token en BF16 y, acotada por la ventana, ronda 11,2 MiB por peticion.

El entrenamiento reutiliza las etapas 1 a 3 de DFlash 2. La etapa 4 parte de los pesos de D2 con el selector de UBTree (factores de token basados en el embedding del objetivo y escalas por profundidad), inicializada de forma que el paso 0 equivale a D2: 2.600 pasos sobre 72.800 secuencias de datos de codigo, agenticos y de replay de la etapa 3, con LR pico de 3e-4 (6e-4 para el selector), esquema warmup-stable-decay y 7 GPU H200 durante 3,55 horas. Un control con D2 entrenado mas con su propio selector sobre los mismos lotes muestra que el selector UBTree aporta aproximadamente un 0,2 % de mejora en tokens por ronda en simulacion greedy con arboles de 15 nodos (0,9 % frente a 0,7 %).

## Capacidades

- Decodificacion especulativa basada en arbol: propone una retícula de candidatos sobre 15 posiciones en una pasada y el runtime verifica hasta 15 nodos.
- Comparte el embedding y el LM head del modelo objetivo, por lo que no genera texto de forma autonoma.
- Integracion con ONNX Runtime GenAI mediante el paquete `qmoe_mxfp4_int8_ubtree` (drafter en INT4).
- Compatible con otros runtimes de DFlash 2, siempre que apliquen las dos listas de escalas por profundidad a las puntuaciones del selector.
- No dispone de tool calling, capacidades agenticas, vision, audio ni modo de razonamiento propio: hereda el comportamiento del modelo objetivo.
- Idiomas: no disponibles.

## Casos de uso

- Servicio de inferencia de alto rendimiento sobre NemoChonk-Nano-95B-A7B-Preview: desplegar el drafter junto al objetivo en ONNX Runtime GenAI eleva la aceptacion de 2,36 a 2,88 tokens por paso de verificacion a T=1,0, con 307,8 tok/s en decodificacion a concurrencia 1.
- Generacion de codigo asistida con baja latencia: en HumanEval y MBPP el drafter con arboles de 15 nodos mantiene 4,133 y 3,867 tokens por paso (T=1,0), por encima de la cadena de D2 (3,081 y 2,948), lo que reduce el tiempo por respuesta en IDE y autocompletado.
- Razonamiento matematico en produccion: en GSM8K, MATH-500 y AIME 2026 la aceptacion con arboles ronda 4,942, 4,074 y 3,299 tokens por paso a T=1,0, adecuado para pipelines que generan soluciones paso a paso con presupuestos de tokens largos.
- Chat multi-turno con concurrencia moderada: a concurrencia 4 el sistema sostiene 554,0 tok/s a T=1,0 (incluyendo prefill), util para endpoints de atencion al cliente con varias sesiones simultaneas.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: sirve como punto de referencia reproducible frente a cadenas y arboles de D2 y frente al cabezal MTP del objetivo, con ganancias medidas de 1,138x (T=1,0) y 1,146x (greedy) a concurrencia 1 sobre MTP.
- Investigacion sobre selectores de candidatos: el diseno de retícula 15 x 32 x 32 con pesos por profundidad y factores de token derivados del embedding del objetivo es reutilizable para estudiar el compromiso entre aceptacion y coste de verificacion.

## Benchmarks y rendimiento

Aceptacion medida como tokens de salida por paso de verificacion (AL), en ONNX Runtime GenAI Engine sobre una H200, arboles de 15 nodos por paso, concurrencia 4, esfuerzo de razonamiento alto, generacion hasta EOS con limite de 8.192 tokens (16.384 en AIME); T=1,0 con top-k 20 y top-p 0,95. Cada celda muestra T=1,0 / greedy.

| Dataset | D2, cadena de 15 | D2, arboles de 15 nodos | UBTree, arboles de 15 nodos |
|---|---:|---:|---:|
| GSM8K | 4,085 / 4,434 | 4,968 / 5,404 | 4,942 / 5,388 |
| MATH-500 | 3,116 / 3,479 | 4,082 / 4,479 | 4,074 / 4,450 |
| AIME 2026 | 2,480 / 3,020 | 3,461 / 3,787 | 3,299 / 3,606 |
| HumanEval | 3,081 / 3,475 | 4,060 / 4,393 | 4,133 / 4,494 |
| MBPP | 2,948 / 3,304 | 3,818 / 4,476 | 3,867 / 4,361 |
| MT-Bench | 2,536 / 2,855 | 3,261 / 3,650 | 3,278 / 3,650 |
| Conjunto agregado | 3,094 / 3,481 | 4,006 / 4,442 | 3,991 / 4,382 |

Rendimiento (562 peticiones de SPEED-Bench v1.1 y LiveCodeBench v6, misma sesion y runtime; cada celda muestra tokens por paso de verificacion / tok/s):

| Muestreo | Concurrencia | D2 cadena | D2 arboles | UBTree arboles | UBTree vs cadena | UBTree vs D2 arboles |
|---|---:|---:|---:|---:|---:|---:|
| T=1,0 | 1 | 2,36 / 284,5 | 2,86 / 305,9 | 2,88 / 307,8 | 1,082x | 1,006x |
| Greedy | 1 | 2,54 / 319,6 | 3,15 / 338,3 | 3,17 / 337,6 | 1,056x | 0,998x |
| T=1,0 | 4 | 2,21 / 542,5 | 2,31 / 553,3 | 2,32 / 554,0 | 1,021x | 1,001x |
| Greedy | 4 | 2,32 / 571,9 | 2,43 / 578,7 | 2,44 / 579,2 | 1,013x | 1,001x |

Frente al cabezal MTP del propio modelo objetivo (3 borradores, mismo runtime), UBTree es 1,138x (T=1,0) y 1,146x (greedy) a concurrencia 1, y 1,067x y 1,042x a concurrencia 4.

## Requisitos de hardware

- VRAM del drafter: 1,12 GB en BF16 para el checkpoint; el paquete INT4 de ONNX Runtime GenAI reduce esta cifra (no se especifica el valor exacto).
- Cache KV del drafter: 5.120 bytes por token en BF16, acotada por la ventana de 2.048 tokens, aproximadamente 11,2 MiB por peticion.
- VRAM total: debe sumarse la del modelo objetivo NemoChonk-Nano-95B-A7B-Preview (95B totales, 7B activos segun su nomenclatura), no disponible en la informacion proporcionada.
- GPU recomendadas: los datos se han medido en H200; el entrenamiento uso 7 H200. No hay datos para A100, RTX 4090 ni otras GPU.
- Encaje en GPU de consumo: no disponible.
- Despliegue: ONNX Runtime GenAI con el paquete `qmoe_mxfp4_int8_ubtree` y las ramas de verificacion de arbol de ONNX Runtime (`tlwu/nemochonk_tree`) y ONNX Runtime GenAI (`tlwu/nemochonk-tree-verify`). Otros runtimes de DFlash 2 pueden cargar el checkpoint aplicando las escalas por profundidad del selector. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 307,8 tok/s a concurrencia 1 (T=1,0) y 554,0 tok/s a concurrencia 4, con prefill incluido, en una H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Aceptacion agregada (T=1,0 / greedy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UBTree (este) | 560M | Ventana 2.048 | 3,991 / 4,382 | mistral-5-ecosystem-open-weight-license | Hugging Face, 0 descargas, 0 likes |
| DFlash 2 con arboles | 560M | Ventana 2.048 | 4,006 / 4,442 | no disponible en la informacion | Hugging Face (tlwu/NemoChonk-Nano-95B-A7B-DFlash2) |
| DFlash 2 en cadena | 560M | Ventana 2.048 | 3,094 / 3,481 | no disponible en la informacion | Hugging Face |
| Cabezal MTP del objetivo | No disponible | No disponible | No disponible (UBTree es 1,138x/1,146x en tok/s a concurrencia 1) | Ligada al modelo objetivo | Incluido en el objetivo |

## Limitaciones y advertencias

- Solo se ha entrenado y evaluado con NemoChonk-Nano-95B-A7B-Preview; no hay garantias de transferencia a otros modelos objetivo.
- Las secuencias de entrenamiento no superan los 32K tokens y la ventana de atencion del drafter es de 2.048 tokens.
- Con muestreo greedy las salidas no cambian salvo por la numerica de la verificacion multi-fila; con muestreo siguen la distribucion del objetivo, por lo que el drafter no corrige sesgos ni alucinaciones del modelo base.
- La ganancia frente a D2 con arboles es practicamente nula en el conjunto agregado (0,4 % por debajo a T=1,0 y 1,4 % por debajo en greedy); el beneficio real proviene del uso de arboles frente a cadenas.
- Requiere ramas especificas de ONNX Runtime y ONNX Runtime GenAI con verificacion de arbol; otros runtimes deben aplicar manualmente las escalas por profundidad del selector.
- La licencia mistral-5-ecosystem-open-weight-license impone condiciones de uso comercial que deben revisarse en el enlace de licencia antes de desplegar en produccion.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, y no declara idiomas soportados.
- No es un modelo autonomo: no genera texto sin el modelo objetivo ni sus pesos de embedding y LM head.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tlwu/NemoChonk-Nano-95B-A7B-UBTree
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Drafter DFlash 2 (D2): https://huggingface.co/tlwu/NemoChonk-Nano-95B-A7B-DFlash2
- Rama de ONNX Runtime con verificacion de arbol: tlwu/nemochonk_tree (repositorio citado en la model card, sin URL directa disponible)
- Rama de ONNX Runtime GenAI con verificacion de arbol: tlwu/nemochonk-tree-verify (repositorio citado en la model card, sin URL directa disponible)
