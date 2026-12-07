# XHToken/Spark-X2.6-4B-DSpark

## Resumen

Spark-X2.6-4B-DSpark es un modelo borrador (draft model) disenado especificamente para decodificacion especulativa sobre el modelo objetivo Spark-X2.6-4B, desarrollado por el equipo SparkLLM (autor XHToken). No es un modelo de proposito general, sino un componente de aceleracion de inferencia: propone hasta siete tokens por pasada de borrador que el modelo objetivo verifica en paralelo, reduciendo el numero de pasos de decodificacion secuencial del modelo grande.

El modelo es relevante porque la decodificacion especulativa se ha consolidado como una de las tecnicas mas eficaces para reducir la latencia en produccion sin degradar la calidad de salida, y este borrador esta optimizado especificamente para la familia Spark-X2.6, lo que permite incrementos de throughput medidos de entre 1,3x y 2,94x segun plataforma y cuantizacion. Su naturaleza de borrador implica que su utilidad esta ligada al modelo objetivo: no genera respuestas finales por si mismo.

Con 959.960.321 parametros totales segun los safetensors del repositorio (aunque la model card declara 624M de parametros de borrador, discrepancia que conviene tener en cuenta) y pesos en BF16, el modelo se distribuye bajo licencia Apache 2.0 y esta pensado para despliegues en dispositivo (RTX 4090, Apple M5 Pro) asi como en servidores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 5 capas SWA (sliding-window attention), ventana deslizante de 512, hidden size 2560; modelo borrador para decodificacion especulativa |
| Parametros totales | 959.960.321 (segun safetensors); la model card declara 624M de parametros de borrador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explicitamente; ventana deslizante de 512 tokens por capa |
| Tipos de cuantizacion | Pesos del borrador en BF16; el modelo objetivo puede usar BF16 o pesos cuantizados (Q4_K_M, INT4) |
| Idiomas soportados | Ingles y chino (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) |

## Arquitectura y entrenamiento

El borrador emplea una arquitectura transformer compacta de 5 capas con sliding-window attention de 512 tokens y un tamano oculto de 2560. Extrae estados ocultos de las capas 2, 10, 18, 25 y 33 del modelo objetivo Spark-X2.6-4B para condicionar sus predicciones, lo que le permite alinearse con la distribucion del modelo grande sin necesidad de replicar su profundidad. Genera hasta 7 tokens por pasada de borrador, que el modelo objetivo verifica en paralelo.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card se centra en las metricas de aceptacion y aceleracion, no en el proceso de entrenamiento del borrador. La innovacion principal es el diseno del mecanismo de borrador con ventana deslizante y extraccion multi-capa de estados ocultos, orientado a maximizar la longitud media de aceptacion.

## Capacidades

- Generacion de tokens borrador para decodificacion especulativa: propone hasta 7 tokens por pasada que el modelo objetivo verifica.
- Aceleracion de inferencia sobre Spark-X2.6-4B, tanto con pesos BF16 como cuantizados.
- Soporte de modos de razonamiento del modelo objetivo (high, low, no thinking) mediante el condicionamiento en estados ocultos.
- Decodificacion probabilistica (sampling) y greedy (argmax) del borrador.
- Idiomas: ingles y chino (heredados del modelo objetivo).
- No es un modelo autonomo: no realiza tool calling, agentes ni generacion final por si mismo; esas capacidades residen en el modelo objetivo.

## Casos de uso

- Servicio de inferencia de baja latencia en produccion: desplegar Spark-X2.6-4B con DSpark permite pasar de 95 a 203 tok/s en RTX 4090 con BF16 (2,14x de media), reduciendo el coste por token y la latencia percibida en aplicaciones interactivas.
- Despliegue en dispositivo (edge): en Apple M5 Pro con MLX el borrador ofrece 2,50x de media (31 a 77 tok/s), adecuado para asistentes locales en portatiles sin GPU dedicada.
- Inferencia cuantizada en consumer GPU: con Q4_K_M en RTX 4090 se alcanzan 447 tok/s de media (1,98x), lo que permite servir modelos de 4B en hardware de consumo con throughput de servidor.
- Razonamiento matematico interactivo: en MATH500 y GSM8K el borrador mantiene longitudes de aceptacion altas (4,59 y 4,41 con T=1 high), util para tutores o asistentes de resolucion paso a paso donde la latencia importa.
- Generacion de codigo en pipelines: en HumanEval y MBPP el throughput sube hasta 2,06x y 1,88x respectivamente en RTX 4090 BF16, beneficioso para autocompletado y generacion de tests en CI/CD.
- Chat conversacional de alto volumen: en Arena-Hard-v2 el borrador acelera 1,70x en BF16 RTX 4090 y 2,00x en M5 Pro, adecuado para atencion al cliente con muchas peticiones concurrentes.
- Evaluacion y benchmarking interno: permite medir el impacto de la decodificacion especulativa en distintas plataformas y cuantizaciones antes de comprometer infraestructura.

## Benchmarks y rendimiento

Longitud media de aceptacion (draft length 7, salida maxima 4096, maximo teorico 8):

| Dataset | T=1, High, Prob. | T=1, Low, Prob. | T=1, No thinking, Prob. | T=0, High, Greedy |
| --- | ---: | ---: | ---: | ---: |
| AIME25 | 4,1833 | 4,0749 | 4,8251 | 4,6493 |
| GSM8K | 4,4056 | 4,3266 | 4,9514 | 4,4845 |
| MATH500 | 4,5942 | 4,6721 | 5,1758 | 5,0335 |
| HumanEval | 3,8743 | 4,1370 | 4,5859 | 4,4330 |
| MBPP | 3,8671 | 4,0179 | 4,3935 | 4,5525 |
| Arena-Hard-v2 | 3,2172 | 3,1772 | 3,0499 | 4,1601 |
| **Media** | **4,0236** | **4,0676** | **4,4969** | **4,5522** |

Throughput con y sin DSpark (tok/s):

| Dataset | BF16 · RTX 4090 | BF16 · M5 Pro | Q4_K_M · RTX 4090 | INT4 · M5 Pro |
| --- | :---: | :---: | :---: | :---: |
| AIME25 | 2,22x (95 a 210) | 2,62x (31 a 80) | 2,00x (226 a 451) | 1,69x (71 a 119) |
| GSM8K | 2,49x (95 a 236) | 2,57x (31 a 79) | 2,35x (226 a 532) | 1,66x (71 a 118) |
| MATH500 | 2,51x (95 a 239) | 2,94x (31 a 90) | 2,33x (226 a 527) | 1,89x (71 a 135) |
| HumanEval | 2,06x (95 a 196) | 2,41x (31 a 74) | 1,72x (226 a 389) | 1,56x (71 a 110) |
| MBPP | 1,88x (95 a 178) | 2,49x (31 a 77) | 1,85x (227 a 420) | 1,61x (71 a 115) |
| Arena-Hard-v2 | 1,70x (94 a 160) | 2,00x (31 a 61) | 1,62x (225 a 365) | 1,30x (71 a 92) |
| **Media** | **2,14x** (95 a 203) | **2,50x** (31 a 77) | **1,98x** (226 a 447) | **1,62x** (71 a 115) |

## Requisitos de hardware

- VRAM estimada para el borrador: los pesos BF16 ocupan aproximadamente 1,9 GB (tamano del repo); sumando el modelo objetivo Spark-X2.6-4B en BF16 (unos 8 GB) se requiere en torno a 10-12 GB de VRAM total.
- GPU recomendadas: RTX 4090 (medida en la model card), A100 y H100 para despliegues de servidor con mayor concurrencia.
- Cabe en GPU de consumo: si, en RTX 4090 con el objetivo en BF16 o Q4_K_M; en M5 Pro via MLX con INT4.
- Opciones de despliegue: llama.cpp (RTX 4090, medido), MLX (M5 Pro, medido), transformers; existen variantes GGUF publicadas (Spark-X2.6-4B-DSpark-GGUF).
- Latencia y throughput: 203 tok/s medios en RTX 4090 BF16, 447 tok/s en Q4_K_M, 77 tok/s en M5 Pro BF16 y 115 tok/s en M5 Pro INT4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia |
| --- | --- | --- | --- | --- |
| Spark-X2.6-4B-DSpark | 959.960.321 (624M declarados) | SWA 512 | Borrador especulativo para Spark-X2.6-4B | Apache 2.0 |
| EAGLE-3 draft models | No disponible | No disponible | Borradores especulativos genericos | No disponible |
| Medusa heads | No disponible | No disponible | Cabezas de decodificacion especulativa | No disponible |

No se dispone en la informacion proporcionada de datos comparativos de rendimiento frente a otros borradores especulativos (EAGLE, Medusa, borradores de otras familias). La comparativa se limita a la categoria funcional.

## Limitaciones y advertencias

- El modelo no es autonomo: solo tiene sentido acoplado a Spark-X2.6-4B; no genera respuestas finales ni soporta tool calling por si mismo.
- Discrepancia de parametros: los safetensors reportan 959.960.321 parametros frente a los 624M declarados en la model card; conviene verificar el conteo real antes de planificar memoria.
- La longitud de contexto no esta documentada; la ventana deslizante de 512 tokens limita la informacion que el borrador puede considerar por capa.
- La tasa de aceptacion cae en tareas de chat abierto (Arena-Hard-v2: 3,05-4,16 frente a 4,59-5,18 en MATH500), por lo que la aceleracion es menor en conversacion general.
- El rendimiento en INT4 sobre M5 Pro es el mas bajo (1,62x de media), con solo 1,30x en Arena-Hard-v2.
- Riesgo de sesgos y alucinacion heredado del modelo objetivo; el borrador no mitiga estos problemas, solo acelera la generacion.
- Idiomas limitados a ingles y chino segun la model card.
- Licencia Apache 2.0 permite uso comercial, pero el rendimiento en produccion depende de la integracion correcta con el objetivo y de la plataforma de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/XHToken/Spark-X2.6-4B-DSpark
- Modelo objetivo: https://huggingface.co/XHToken/Spark-X2.6-4B
- Variante GGUF: https://huggingface.co/XHToken/Spark-X2.6-4B-DSpark-GGUF
- Licencia: https://huggingface.co/XHToken/Spark-X2.6-4B-DSpark-GGUF/blob/main/LICENSE
