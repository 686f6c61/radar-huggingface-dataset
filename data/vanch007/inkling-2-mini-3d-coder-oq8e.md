# vanch007/Inkling-2-Mini-3D-Coder-oQ8e

## Resumen

Inkling-2-Mini-3D-Coder-oQ8e es una conversion cuantizada en formato MLX (`oQ8e`, precision mixta) del modelo ccore/Inkling-2-Mini-3D-Coder, realizada por el usuario vanch007 y publicada en Hugging Face. El modelo base es un transformer de arquitectura `inkling2_loop` con 24 capas, capas nucleares en bucle (6..18 repetidas 3 veces), 128 expertos enrutados con 8 activos (MoE) y un vocabulario de 201.024 tokens, orientado a generacion de codigo 3D, en particular escenas Three.js en un solo archivo HTML.

La relevancia de esta ficha radica en que la cuantizacion oQ8e reduce 26.070B parametros logicos a 16.285 GiB (5.366 bits efectivos por peso) mediante una mezcla de NVFP4, MXFP8, affine 8-bit y FP32 para routers y normas, lo que permite ejecutar el modelo en Apple Silicon con 128 GB de memoria unificada. Se ha verificado en oMLX 0.8.5.dev1 y Splash 1.7.3 con decodificacion especulativa mediante DFlash 2, alcanzando 105.58 tok/s en decodificacion (2.05x respecto a MLX nativo) en pruebas de generacion de escenas Three.js.

El modelo esta pensado para desarrolladores que generan contenido WebGL/Three.js en local en equipos Apple Silicon, con soporte de razonamiento extendido (`reasoning_effort="high"`) y una licencia Apache 2.0 permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop` (`Inkling2LoopForConditionalGeneration`), transformer MoE con capas en bucle |
| Parametros totales | 26.070B (logicos, segun la model card) |
| Parametros activos | 8 de 128 expertos enrutados por capa (no se indica el total de parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ8e (precision mixta: NVFP4 grupo 16, MXFP8 grupo 32, affine 8-bit grupo 64, FP32, BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 4 shards, 17.5 GB de repo |
| Capas | 24 (capas nucleares 6..18 en bucle x3 pasadas) |
| Hidden size | 2304 |
| Vocabulario | 201.024 (unpadded 200.058) |
| Bits efectivos por peso | 5.366 |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `inkling2_loop` (`Inkling2LoopForConditionalGeneration`), de tipo transformer con mezcla de expertos (MoE) y un mecanismo de bucle en el que las capas 6 a 18 se ejecutan tres veces. Dispone de 24 capas totales, 128 expertos enrutados con 8 activos por token, `hidden_size=2304` y un vocabulario de 201.024 tokens. La model card indica que es un modelo solo de texto ("text-only") y que la conversion no injerta pesos externos de vision ni de MTP (multi-token prediction).

La cuantizacion oQ8e distribuye la precision de forma heterogenea: los expertos enrutados de las capas 0..19 se almacenan en NVFP4 (grupo 16, 4.50 bits/peso, 78.19% de los pesos), los de las capas 20..23 en MXFP8 (grupo 32, 8.25 bits/peso, 15.64%), y la atencion, embeddings y `lm_head` en affine 8-bit (grupo 64, 8.50 bits/peso, 6.03%). Los routers, normas, controladores de bucle y escalas globales se mantienen en FP32 (0.137%) y las proyecciones de convolucion/relativas en BF16 (0.005%). No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de codigo 3D y escenas Three.js en un unico archivo HTML, con un system prompt recomendado que restringe el uso al modulo core de Three.js 0.160.0 sin addons ni rutas legacy.
- Razonamiento extendido mediante el parametro `reasoning_effort="high"`, con etiquetas think en la generacion.
- Generacion de texto conversacional y de codigo en general (pipeline `text-generation`, tag `conversational`).
- Decodificacion especulativa compatible con incoai/Inkling-2-Mini-DFlash2, que acelera la inferencia en Splash.
- Ejecucion nativa en Apple Silicon mediante MLX (oMLX) y Splash.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Vision y audio: no disponibles (modelo solo de texto).

## Casos de uso

- Generacion de escenas Three.js en un solo archivo HTML: el modelo produce escenas WebGL completas (panda voxel, santuario sakura, pelicano en bicicleta) con riqueza visual alta, usando el system prompt recomendado que limita las importaciones al core de Three.js. Es adecuado porque esta especializado en ese dominio y genera codigo autocontenido.
- Prototipado rapido de visualizaciones 3D en local: desarrolladores en Apple Silicon pueden generar y iterar escenas WebGL sin depender de APIs en la nube, con 105.58 tok/s en decodificacion usando Splash + DFlash 2.
- Generacion de codigo asistida con razonamiento extendido: con `reasoning_effort="high"` el modelo produce codigo mas elaborado (aunque mas verboso: +35% a +49% de tokens totales frente a Unbound-v3), util en tareas donde prima la calidad visual sobre la concision.
- Integracion en pipelines de generacion de contenido 3D para demos y prototipos: el modelo puede generar escenas reproducibles con semilla fija (`seed=67`), lo que permite comparar y validar resultados.
- Evaluacion comparativa de modelos de codigo 3D: la model card incluye comparativas pareadas con Unbound-v3 que sirven como referencia para seleccionar modelo en funcion de la riqueza visual frente a la fiabilidad en un solo intento.
- Despliegue en entornos con memoria unificada grande: con 16.285 GiB almacenados y 17.502 GB de pico en MLX nativo (19.864 GB con Splash + DFlash 2), cabe en equipos Apple Silicon de 128 GB, lo que permite ejecutar un MoE de 26B en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye mediciones de rendimiento de inferencia y comparativas cualitativas:

| Metrica | MLX nativo (oMLX 0.8.5.dev1) | Splash 1.7.3 + DFlash 2 |
|---|---|---|
| Decodificacion Three.js HTML (smoke) | 51.43 tok/s | 105.58 tok/s (2.05x) |
| Pico `phys_footprint` | 17.502 GB | 19.864 GB |
| 4K prompt processing (pp) | 239.61 | 405.12 (1.69x) |
| 4K decodificacion (tg) | 14.05 tok/s | 31.61 tok/s (2.25x, hasta 39.90) |
| 16K prompt processing (pp) | 194.94 | 419.63 (2.15x) |
| 16K decodificacion (tg) | 14.75 tok/s | 32.68 tok/s (2.22x, hasta 39.85) |
| Aceptacion especulativa (DFlash 2) | n/a | 5.6 tok/cycle (~65.7%) |

Comparativa Three.js (seed=67, Splash 1.7.3 + DFlash 2, temperature=0.9, top_p=1.0, reasoning_effort=high):

| Escena | Unbound-v3 (tokens) | 3D-Coder oQ8e (tokens) | Resultado |
|---|---|---|---|
| Voxel Red Panda | 26.884 | 38.022 (+41.4%) | PASS (corrige el bambu que bloqueaba la camara) |
| Sakura Courtyard Shrine | 22.157 | 33.091 (+49.3%) | PASS (anade montanas, valla de piedra, estanque de koi, puente) |
| Pelican on Coastal Bicycle | 27.642 | 37.393 (+35.3%) | 1-SHOT FAIL (typo `const brake lever`; PASS con correccion de 1 caracter) |

Fiabilidad en un solo intento: Unbound-v3 paso 3/3 comprobaciones WebGL; 3D-Coder oQ8e paso 2/3 en bruto, con mayor riqueza visual en panda y sakura.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 16.285 GiB de pesos almacenados; pico medido de 17.502 GB en MLX nativo y 19.864 GB con Splash + DFlash 2.
- GPU recomendadas: Apple Silicon con 128 GB de memoria unificada (configuracion verificada en la model card). No se indica compatibilidad con GPUs NVIDIA.
- Cabe en consumer GPU: no se dispone de datos para GPUs de consumo convencionales; el formato MLX esta orientado a Apple Silicon.
- Opciones de despliegue: oMLX 0.8.5.dev1 (MLX nativo) y Splash 1.7.3 con DFlash 2 para decodificacion especulativa. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 51.43 tok/s en MLX nativo y 105.58 tok/s con Splash + DFlash 2 en decodificacion de escena Three.js; en 4K, 14.05 tok/s (nativo) frente a 31.61 tok/s (Splash); en 16K, 14.75 frente a 32.68 tok/s.
- Caveat termico: bajo contencion de escritorio y con `Thermal: fair`, la decodificacion corta de 512 tokens (17.89 frente a 20.59 tok/s, 17.1% de aceptacion) y la concurrencia de 2 vias (15.01 frente a 22.66 tok/s) rinden peor que MLX nativo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Three.js | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-3D-Coder-oQ8e | 26.070B logicos (MoE, 8/128 activos) | no disponible | 2/3 PASS 1-shot, mayor riqueza visual, +35-49% tokens | Apache 2.0 | Hugging Face (MLX, oQ8e) |
| Inkling-2-Mini-Unbound-v3-oQ8e-mtp | no disponible | no disponible | 3/3 PASS 1-shot, menor riqueza visual, menos tokens | no disponible | Hugging Face (nokeepai) |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | 55.761 tok en red panda (mas ruidoso) | no disponible | Hugging Face |

La comparativa se basa en las pruebas pareadas de la model card; no se dispone de datos de benchmarks estandar para ninguno de los modelos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible como dato explicito; la comparativa muestra errores de sintaxis ocasionales (typo `const brake lever` en pelican) que rompen la inicializacion del modulo en un solo intento.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial; se debe conservar el aviso de licencia y el enlace.
- Caveat de produccion: el modelo es solo de texto y no incluye pesos de vision ni MTP; la cuantizacion oQ8e es especifica de MLX y no es portable a otros runtimes sin conversion.
- Caveat termico: bajo carga de escritorio sostenida y `Thermal: fair`, el rendimiento con Splash + DFlash 2 puede caer por debajo de MLX nativo en decodificacion corta y concurrencia.
- Verbosidad: con `reasoning_effort="high"` genera entre un 35% y un 49% mas tokens totales que Unbound-v3, lo que aumenta coste y latencia.
- El recuento de parametros no esta verificado segun la metadata de Hugging Face; no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/vanch007/Inkling-2-Mini-3D-Coder-oQ8e
- Modelo base: https://huggingface.co/ccore/Inkling-2-Mini-3D-Coder
- Modelo de decodificacion especulativa: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Baseline comparado: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound-v3-oQ8e-mtp
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Three.js core ES module (referenciado en el prompt): https://cdnjs.cloudflare.com/ajax/libs/three.js/0.160.0/three.module.min.js
