# Xylolabs/Muse-Glimmer-1.5-30B-Strata-tt-model

## Resumen
Muse-Glimmer-1.5-30B-Strata-tt-model es un paquete de despliegue publicado por Xylolabs para ejecutar el modelo base meta-models/Muse-Glimmer-1.5-30B (decodificador de texto denso de 30 000 millones de parametros, 52 capas) sobre hardware Tenstorrent Blackhole P300x2, una configuracion de cuatro chips en anillo 1x4. El repositorio no almacena copias de los pesos: contiene scripts, configuracion y un catalogo de inferencia que cargan los pesos originales del modelo base y los sirven mediante la pila tt-strata, tensix-runner y tensix-kernels sobre ttnn 0.83.0.

El elemento diferencial es la capa Strata S3_K, un MLP SwiGLU con expertos virtuales cuantizado en bfloat8_b y ejecutado con paralelismo de tensor y de expertos TP4+EP4, junto con atencion GQA con compuertas. El modelo resuelve el problema de llevar un LLM denso de 30B a aceleradores Tensix con memoria GDDR6 limitada por chip (6,12 GiB por chip en el perfil medido). Es relevante ahora porque demuestra inferencia funcional de un modelo de esta escala en una plataforma no CUDA, con un perfil de 160,5 W de consumo total y un throughput de generacion de 2,8 tok/s en batch 1.

El alcance es deliberadamente acotado: solo texto, un unico usuario (`max_num_seqs: 1`) y 4096 tokens de contexto, por lo que el modelo sirve como banco de pruebas y referencia de despliegue mas que como servicio de produccion multiusuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso con 52 capas; MLP SwiGLU Strata S3_K con expertos virtuales; atencion GQA con compuertas (gated GQA) |
| Parametros totales | 30 000 millones (30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | Pesos MLP expertos en `bfloat8_b` (8,05 GiB cuantizados); almacen Strata S3_K local de ~19,7 GiB en NVMe |
| Idiomas soportados | No disponible |
| Licencia | Scripts y configuracion: Apache-2.0. Pesos: Muse Community License Agreement (upstream) |
| Formato de pesos | Pesos cargados desde el modelo base upstream (`4bc2b4050e6e`); almacen local Strata S3_K empaquetado en el primer arranque |

## Arquitectura y entrenamiento
El modelo base es un decoder de texto denso de 30B con 52 capas. En este bundle, la capa MLP se sustituye o emula mediante Strata S3_K, una implementacion de SwiGLU con expertos virtuales cuantizados en `bfloat8_b` y repartidos con paralelismo de tensor (TP4) y de expertos (EP4) sobre cuatro chips Blackhole P300x2 en anillo 1x4. La atencion emplea GQA con compuertas y se ejecuta tambien bajo TP4. El runtime se compone de tt-strata, tensix-runner y tensix-kernels con commits fijados en `install.sh`, sobre `ttnn==0.83.0`.

No se proporcionan datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo RLHF, DPO u otras fases de alineamiento. Tampoco se documenta el proceso de cuantizacion mas alla del tipo `bfloat8_b` y del tamano resultante de los expertos MLP. La innovacion tecnica destacable es el esquema de expertos virtuales S3_K, que permite ejecutar un MLP denso de gran tamano como si estuviera particionado en expertos, reduciendo la huella por chip a 6,12 GiB y haciendo viable la inferencia en cuatro chips con 128 GB de GDDR6.

## Capacidades
- Generacion de texto autoregresiva en modo decodificacion estandar (MTP desactivado en el benchmark).
- Inferencia sobre aceleradores Tenstorrent Blackhole con TP4+EP4.
- Servicio local mediante los comandos de tt-model (`pull`, `serve`, `check`, `stop`).
- Verificacion rapida mediante pruebas de prompt con decodificacion greedy (7/7 superadas segun el autor).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Vision, audio o modo de razonamiento extendido: no disponibles (el modelo es solo texto).

## Casos de uso
- Banco de pruebas de inferencia en hardware Tenstorrent: el paquete permite validar de extremo a extremo el stack TT (ttnn, tt-strata, tensix-runner) con un LLM de 30B en cuatro chips Blackhole, midiendo TTFT, throughput y consumo energetico con metricas reproducibles.
- Evaluacion de consumo energetico en el borde: el perfil medido de 160,5 W totales y 60,67 J/token lo hace adecuado para estudiar coste energetico por token en despliegues de baja potencia con hardware no CUDA.
- Integracion en pipelines de CI que verifican compilacion de kernels: las comprobaciones greedy de prompt (7/7) sirven como test de regresion rapido que detecta roturas en la cuantizacion, el particionado TP4+EP4 o las versiones de ttnn antes de desplegar cambios.
- Prototipado de asistentes de texto de un solo usuario: con `max_num_seqs: 1` y 4096 tokens de contexto, encaja en herramientas internas de resumen o generacion de texto para un operador unico que ejecuta la inferencia en local.
- Investigacion sobre cuantizacion bfloat8_b y expertos virtuales: el bundle expone 8,05 GiB de expertos MLP cuantizados y un almacen S3_K de ~19,7 GiB, lo que permite medir el impacto de estas tecnicas en calidad y latencia frente a pesos en precision completa.
- Demostracion y desarrollo de software para TT-QuietBox 2: al estar empaquetado con instalacion reproducible (SFPI 7.96.0, TT-KMD >= 2.11, commits fijados), sirve como referencia para equipos que escriben adaptadores de sirga sobre tt-model-manager.
- Validacion de carga de pesos upstream sin copia local: el diseno (los pesos se cargan desde `4bc2b4050e6e` en el repositorio base) es util para equipos que necesitan gestionar licencias y versionado sin duplicar artefactos de gran tamano.

## Benchmarks y rendimiento

| Perfil | ISL | OSL | Usuarios | TTFT | pp | tg | Consumo | J/token | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p300x2 | 512 | 128 | 1 | 3,06 s | 167,2 tok/s | 2,8 tok/s | 160,5 W | 60,67 | 4 chips TP4+EP4 Strata S3_K (6,12 GiB/chip) |

Condiciones declaradas: TT-QuietBox 2 (4x Blackhole p300c, anillo 1x4, 180 W/chip), batch 1, decodificacion convencional con MTP desactivado, ttnn 0.83.0 y suma hwmon a 4 Hz. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de calidad en la informacion disponible; las unicas cifras disponibles son las de rendimiento de inferencia de la tabla anterior.

## Requisitos de hardware
- Hardware de inferencia: cuatro chips Blackhole P300x2 en anillo 1x4 (TT-QuietBox 2 con 2x p300c y 128 GB de GDDR6 en total) para el servicio por defecto con TP4+EP4.
- Memoria por chip: 6,12 GiB de pesos en el perfil p300x2 medido; los expertos MLP cuantizados ocupan 8,05 GiB.
- Almacenamiento: ~19,7 GiB en NVMe para empaquetar el almacen Strata S3_K local en el primer arranque, salvo que se pase `--store` con una ubicacion alternativa.
- Consumo: 180 W por chip como referencia de la plataforma (TT-QuietBox 2); 160,5 W totales medidos en el perfil p300x2.
- GPU consumer: no aplica; no hay soporte CUDA en esta informacion y el bundle depende de chips Tenstorrent Blackhole.
- Software: Linux x86_64, TT-KMD >= 2.11, tt-model-manager de Tenstorrent, SFPI 7.96.0 (se instala en el entorno virtual si difiere), `ttnn==0.83.0`, con tt-strata, tensix-runner y tensix-kernels en commits fijados en `install.sh`.
- Opciones de despliegue: tt-model (`tt-model pull`, `tt-model serve --port 20000`, `tt-model check`, `tt-model stop`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta informacion, pese a la etiqueta `vllm` del repositorio.
- Latencia y throughput: TTFT de 3,06 s con ISL 512, prefill de 167,2 tok/s y generacion de 2,8 tok/s con OSL 128 para un usuario.

## Comparativa con modelos similares
No se dispone de datos comparables publicados para este bundle ni de mediciones de los modelos de 30B de referencia en la misma plataforma, por lo que la comparativa cuantitativa no esta disponible. A modo de referencia estructural:

| Modelo | Parametros | Contexto | Plataforma | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Strata-tt-model | 30B densos | 4096 | 4x Blackhole P300x2 (TP4+EP4) | Apache-2.0 (scripts) + Muse Community License (pesos) | 2,8 tok/s tg, 167,2 tok/s pp, 160,5 W (perfil p300x2) |
| meta-models/Muse-Glimmer-1.5-30B | 30B densos, 52 capas | No disponible | No disponible (modelo base) | Muse Community License Agreement | No disponible |
| Alternativas de 30B densos en CUDA (varios autores) | ~30B densos | Variable | GPU CUDA | Variable | No disponible en esta informacion |

## Limitaciones y advertencias
- Requiere exactamente cuatro chips Blackhole en anillo 1x4 para el servicio TP4+EP4 por defecto; no funciona en configuraciones de un solo chip segun la documentacion del bundle.
- El primer arranque empaqueta un almacen Strata S3_K local de ~19,7 GiB en NVMe, con 8,05 GiB de expertos MLP cuantizados; es un coste de tiempo y espacio a considerar antes de desplegar.
- Solo texto y un unico usuario concurrente (`max_num_seqs: 1`): no apto para servicios multiusuario ni para cargas con paralelismo de decodificacion.
- Contexto limitado a 4096 tokens, muy inferior al de otros modelos de 30B contemporaneos.
- Idiomas soportados no documentados; no hay informacion sobre cobertura multilingue ni sobre calidad en castellano.
- Licencia de pesos restringida: los pesos heredados de meta-models/Muse-Glimmer-1.5-30B estan sujetos al Muse Community License Agreement y a `USAGE_POLICY.md`, no a la Apache-2.0 de los scripts; es obligatorio revisar ambos documentos antes de uso comercial.
- Riesgo de alucinacion y sesgos: no hay evaluaciones de calidad publicadas en esta informacion, por lo que no se puede cuantificar.
- Comportamiento de inferencia: 2,8 tok/s de generacion implican latencias por token de unos 360 ms en batch 1, insuficiente para interaccion conversacional fluida.
- Las pruebas de prompt son 7/7 en decodificacion greedy; no hay evidencia de comportamiento con muestreo estocastico ni con prompts largos cercanos a los 4096 tokens.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Strata-tt-model
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- tt-strata: https://github.com/XylolabsInc/tt-strata/tree/37b151158566ab7ec5abe5b4cbe5f3ba6178b80d
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq (repositorio de assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- BENCHMARKS.md (referenciado en la model card): no disponible como URL directa en la informacion proporcionada
- Paper tecnico, blog o demo: no disponibles
