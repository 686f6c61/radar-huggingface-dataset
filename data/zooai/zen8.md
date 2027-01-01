# zooai/zen8

## Resumen

Zen 8 Genesis es un checkpoint de investigacion abierta de tipo multimodal con arquitectura hibrida de mezcla de expertos (MoE), distribuido por Zoo Labs Foundation (501(c)(3)) como edicion derivada del maestro canonico zenlm/zen8 y desarrollado por Hanzo AI, Inc. (San Francisco). El modelo se publica como checkpoint de entrenamiento en 16 bits (BF16) orientado a investigacion primaria y a un esquema opcional de evolucion federada sobre zoo.network, en el que los nodos participantes intercambian unicamente deltas comprimidos y firmados criptograficamente sin exportar datos locales.

Con 56.823.261.843 parametros de peso completos segun los metadatos del Hub y una huella en disco de 105,86 GiB repartida en 33 shards de safetensors (mas un artefacto complementario de bucle de recurrencia), Zen 8 emplea 256 expertos enrutados con 8 activos por token y declara hasta 1.048.576 posiciones maximas de contexto en su config.json. Su relevancia inmediata reside en la combinacion de contexto de un millon de tokens, pipeline multimodal image-text-to-text y una licencia Apache 2.0 permisiva, ademas de una separacion explicita de pistas de evaluacion (weight_only, system_track y adaptive_zen8) que permite comparar el checkpoint estatico frente al runtime adaptativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida multimodal con bucle de recurrencia (256 expertos enrutados, 8 activos por token, ple_layer_ids = [2]) |
| Parametros totales | 56.823.261.843 (metadatos del Hub) |
| Parametros activos | 8 de 256 expertos por token (numero exacto de parametros activos no disponible) |
| Longitud de contexto | 1.048.576 posiciones maximas declaradas en config.json |
| Tipos de cuantizacion | BF16 canonico; variante MLX 4-bit publicada por el autor; cuantizacion 1-bit BitDelta en el runtime adaptativo; GGUF no disponible |
| Idiomas soportados | Ingles (en), chino (zh) y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors BF16 (33 shards indexados) mas safetensors complementario de bucle de recurrencia |

## Arquitectura y entrenamiento

Zen 8 se declara como una MoE hibrida multimodal: combina enrutamiento disperso con 256 expertos (8 activos por token), una capa de atencion en la posicion 2 marcada como PLE (ple_layer_ids = [2]) y un artefacto complementario de bucle de recurrencia (extras/loop_manifest.json y extras/zen7_loop_weights.safetensors). La ficha del autor indica una linea declarada de linaje desde zenlm/zen7-35b-a3b (Zen 7 hacia Zen 8 Genesis) y un pipeline image-text-to-text, lo que implica soporte de entrada conjunta de imagen y texto. El checkpoint alojado es el de genesis en BF16, pensado como base de entrenamiento e investigacion, no como artefacto de despliegue cuantizado.

El entrenamiento se enmarca en un esfuerzo de investigacion abierta y evolucion federada: el stack hanzo-evo permite a los operadores adherirse de forma explicita (hanzo-evo federate --network zoo.network --model zooai/zen8 --opt-in). En ese esquema, los nodos no exportan prompts, codigo ni corpus privados; solo intercambian deltas acotados y comprimidos, firmados con ML-DSA-65 (NIST FIPS 204) y ligados al digest del artefacto padre, con agregacion robusta frente a fallos bizantinos mediante comprobaciones de admision criptograficas, recorte de normas de tensores, filtrado por similitud coseno, medias recortadas o medianas geometricas por coordenada y pruebas de regresion en conjuntos reservados. El autor no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

## Capacidades

- Generacion de texto conversacional en modo multirrunda, enmarcado por la propia ficha en la categoria conversational.
- Procesamiento conjunto de imagen y texto (pipeline image-text-to-text), lo que habilita tareas de descripcion, extraccion y razonamiento sobre contenido visual acompanado de instrucciones textuales.
- Razonamiento y resolucion de problemas de codigo y matematicas: el autor incluye datos de evaluacion en sus pistas SEI v1.0 y RSI Bench, aunque los resultados no se reproducen en la informacion disponible.
- Contexto extenso de hasta 1.048.576 posiciones teoricas segun config.json, adecuado para tareas que exigen ventanas largas.
- Capacidades multilingues limitadas a ingles, chino y cobertura "multilingual" generica declarada en las etiquetas.
- Pista de evaluacion con herramientas: el autor define system_track con herramientas verificadas, MCP (HIP-0300) y recuperacion, lo que sugiere soporte de tool calling en ese modo.
- Runtime adaptativo opcional (adaptive_zen8) con HMEM, PLE y TTT activados, con bancos de memoria .plebank en NVMe mapeados por mmap y 0,0 GiB de VRAM adicional, y BitDelta de 1 bit.
- Evolucion federada opt-in mediante hanzo-evo con atestacion post-cuantica ML-DSA-65.
- Separacion explicita de pistas de evaluacion (weight_only, system_track, adaptive_zen8) para comparaciones controladas con ajustes de decodificacion especulativa identicos.

## Casos de uso

- Analisis de documentos extensos con apoyo visual: el modelo admite entradas de imagen y texto y declara hasta 1.048.576 posiciones de contexto, por lo que resulta adecuado para procesar informes, manuales tecnicos o expedientes con figuras y tablas en una sola pasada, evitando estrategias de chunking y recuperacion.
- Atencion al cliente automatizada multirrunda: la combinacion de modo conversacional y ventana de contexto amplia permite mantener historiales largos de interacciones y adjuntar capturas o imagenes del producto sin perder trazabilidad de la conversacion.
- Generacion y revision de codigo en pipelines de CI: en la pista system_track el autor declara integracion con herramientas verificadas y MCP, de modo que el modelo puede invocar utilidades de analisis, ejecutar validaciones y devolver parches sobre repositorios, siempre que el entorno de despliegue configure esas herramientas.
- Investigacion con evolucion federada: equipos con datos privados pueden adherirse a la red zoo.network mediante hanzo-evo y contribuir deltas firmados con ML-DSA-65 sin exportar prompts ni corpus, lo que encaja en escenarios de investigacion clinica, financiera o de codigo propietario con restricciones de confidencialidad.
- Despliegue en Apple Silicon o GPU de consumo: el autor publica zenlm/zen8-mlx-4bit para equipos Apple y propone hanzo-engine con .plebank mapeado en NVMe para entornos con menos de 4 GB u 8 GB de VRAM, lo que permite prototipos locales de asistentes multimodales sobre portatiles.
- Evaluacion comparativa de checkpoints estaticos frente a sistemas adaptativos: la separacion en tres pistas con decodificacion especulativa identica proporciona un marco metodologico para medir la contribucion de herramientas, recuperacion y memoria adaptativa en tareas de razonamiento.
- Banca de pruebas para investigacion abierta: al publicarse bajo Apache 2.0 y con sumas SHA-256 verificables y fijado por revision, puede integrarse en entornos academicos y de laboratorio que requieran trazabilidad de los pesos.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. El autor remite a zenlm.io/benchmarks (HIP-0311 SEI v1.0 y RSI Bench), zenlm.io/witness (diagnosticos Cl(4,1) y Cayley-Dickson) y proofs.hanzo.ai (pruebas formales verificadas por maquina), pero no incluye cifras en la model card suministrada. No se deben inferir resultados de MMLU, HumanEval, GSM8K ni de otras tareas a partir de esas referencias.

## Requisitos de hardware

- Huella de pesos en disco: 105,86 GiB en BF16 con el artefacto complementario incluido, repartidos en 33 shards de safetensors. El repositorio completo ocupa 113,7 GB.
- Inferencia en BF16 a precision completa: requiere VRAM muy superior a una GPU de consumo; previsiblemente varios aceleradores de 80 GB o un nodo multi-GPU con agregacion de pesos, dado que el propio autor no publica cifras de VRAM para este checkpoint.
- GPU de clase centro de datos: el autor propone hanzo-engine y vLLM con --dtype bfloat16 y --trust-remote-code; no se especifican modelos de GPU recomendados (A100, H100, etc.) en la informacion disponible.
- Runtime con carga dinamica de expertos: con NVMe-mmap .plebank y offload a RAM del host, el autor afirma 0,0 GiB de VRAM extra para los bancos de memoria adaptativos, lo que reduce el pico de memoria para la parte adaptativa pero no para los pesos principales en BF16.
- Despliegue en GPU de consumo: el autor referencia escenarios de menos de 4 GB y menos de 8 GB de VRAM mediante pesos cuantizados de Zen 8 y MoE servidos con hanzo-engine y volcado fuera de GPU; en la practica eso implica cuantizacion agresiva mas intercambio con NVMe, con el coste de latencia asociado.
- Apple Silicon: existe una variante comunitaria publicada, zenlm/zen8-mlx-4bit, para servir localmente en equipos con chip de Apple mediante MLX.
- Opciones de despliegue declaradas: hanzo-engine (hanzo-engine serve -m zooai/zen8 --port 36900) y vLLM (vllm serve zooai/zen8 --dtype bfloat16 --trust-remote-code). No se documentan recetas de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El autor solo indica que las comparaciones emparejadas mantienen ajustes identicos de decodificacion especulativa, sin publicar valores de tokens por segundo.

## Comparativa con modelos similares

El modelo declara linaje desde zenlm/zen7-35b-a3b y cuenta con dos artefactos derivados publicados por el mismo autor. No se dispone de datos de benchmark ni de fichas tecnicas verificadas para construir una comparativa fuera del propio ecosistema, por lo que las alternativas se limitan a los artefactos del linaje.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zooai/zen8 (edicion Zoo Labs) | 56.823.261.843 totales; MoE con 8 de 256 expertos activos | 1.048.576 posiciones (config.json) | Apache 2.0 | Hugging Face, safetensors BF16, 113,7 GB de repo |
| zenlm/zen8 (maestro canonico) | No disponible en la informacion suministrada | No disponible | Apache 2.0 | Hugging Face (referenciado por el autor) |
| zenlm/zen7-35b-a3b (linea declarada) | No disponible en la informacion suministrada | No disponible | No disponible | Hugging Face (referenciado por el autor) |
| zenlm/zen8-mlx-4bit | No disponible | No disponible | Apache 2.0 (heredada, segun el autor) | Hugging Face, formato MLX 4-bit |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible, pero el entrenamiento en ingles y chino con cobertura multilingue generica implica un probable sesgo hacia esos dos idiomas y una cobertura irregular del resto.
- Riesgo de alucinacion: el modelo incluye modo conversacional y razonamiento sin datos publicados de verificacion; no hay cifras de fiabilidad que permitan acotar el riesgo en produccion.
- Ventana de contexto: 1.048.576 posiciones declaradas en config.json, pero no hay mediciones de degradacion a longitudes extremas; debe validarse el comportamiento real antes de usarla como garantia operativa.
- Idoneidad para produccion: se distribuye como checkpoint de investigacion (genesis BF16, Public Live Research) con 0 descargas y 0 likes en el momento de la consulta; no es un artefacto optimizado para despliegue sin cuantizacion adicional.
- Requisitos de ejecucion: el checkpoint BF16 ocupa 105,86 GiB en disco y su servicio exige GPU de centro de datos; las alternativas de consumo dependen de cuantizacion agresiva y de intercambio con NVMe, con latencia no documentada.
- Dependencia de codigo remoto: las recetas oficiales de vLLM usan --trust-remote-code, lo que implica ejecutar codigo del repositorio; conviene auditar los archivos y fijar una revision concreta con verificacion SHA256SUMS.
- Evolucion federada: la adhesion a zoo.network es opt-in y el autor afirma que no salen datos locales, pero la participacion introduce deltas externos en el modelo servido; cualquier uso en produccion deberia aplicar las comprobaciones de regresion descritas y validar el efecto de esas actualizaciones.
- Licencia: Apache 2.0 permite uso comercial con las obligaciones habituales de atribucion y aviso; deben revisarse el archivo NOTICE y las atribuciones de terceros antes de redistribuir.
- Ausencia de datos de evaluacion: no hay cifras publicadas de benchmarks en la informacion disponible, por lo que no es posible comparar su rendimiento con modelos de su misma clase sin ejecutar evaluaciones propias.
- Artefacto complementario: el bucle de recurrencia (extras/zen7_loop_weights.safetensors) amplia el consumo de almacenamiento y debe cargarse correctamente con su manifiesto para no alterar el comportamiento esperado.

## Enlaces

- Repositorio del modelo: https://huggingface.co/zooai/zen8
- Maestro canonico declarado: https://huggingface.co/zenlm/zen8
- Variante MLX 4-bit: https://huggingface.co/zenlm/zen8-mlx-4bit
- Linea declarada Zen 7: https://huggingface.co/zenlm/zen7-35b-a3b
- Sumas de verificacion SHA256: https://huggingface.co/zenlm/zen8/raw/main/SHA256SUMS
- Historial de revisiones: https://huggingface.co/zenlm/zen8/commits/main
- Licencia Apache 2.0: https://huggingface.co/zenlm/zen8/raw/main/LICENSE
- Avisos y atribuciones: https://huggingface.co/zenlm/zen8/raw/main/NOTICE
- Benchmarks HIP-0311 SEI v1.0 y RSI Bench: https://zenlm.io/benchmarks
- Diagnosticos Satori Witness: https://zenlm.io/witness
- Pruebas formales verificadas: https://proofs.hanzo.ai
- Sitio del proyecto Zen LM: https://zenlm.io
- Red de investigacion federada: https://zoo.network
- Hanzo AI, Inc.: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Hanzo Network: https://hanzo.network
