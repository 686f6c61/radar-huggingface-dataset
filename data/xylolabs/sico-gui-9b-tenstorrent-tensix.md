# Xylolabs/Sico-GUI-9B-Tenstorrent-Tensix

## Resumen

Sico-GUI-9B es un modelo multimodal de tipo vision-language desarrollado por Microsoft Research como agente GUI para Android. Observa la pantalla del telefono mediante capturas de imagen y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Se obtiene por ajuste fino de Qwen3.5-9B a lo largo de siete rondas de co-evolucion datos-modelo, el marco propuesto en el proyecto Sico.

La ficha que nos ocupa, Xylolabs/Sico-GUI-9B-Tenstorrent-Tensix, no es el modelo original sino una version cuantizada de sus pesos preparada por Xylolabs para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). Incluye tanto el codificador de vision como el modelo de lenguaje en carpetas de tiles Tensix empaquetadas, con variantes en `bfloat8_b` y `bfloat4_b`, y se ejecuta mediante el runtime `tensix-runner` y los kernels `tensix-kernels`.

Su relevancia radica en que demuestra la portabilidad de un VLM especializado en agentes GUI a hardware NPU alternativo a GPU, con datos medidos de fidelidad (KL medio frente a BF16 y precision top-1) y de rendimiento en energia (julios por token) sobre Blackhole. El repositorio ocupa 29,4 GB y la licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM transformer multimodal (base Qwen3.5 con DeltaNet en la arquitectura), codificador de vision + modelo de lenguaje; pesos empaquetados en tiles Tensix |
| Parametros totales | 9B (segun el nombre del modelo base Sico-GUI-9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat8_b`, `bfloat4_b` y mixto con `bf16` (carpetas `bfp8-packed`, `bfp4-packed`, `bfp4_obs_v2-packed`) |
| Idiomas soportados | no disponible (la evaluacion KL y top-1 cubre texto en ingles, coreano, chat y codigo) |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados en carpetas de tiles Tensix (no GGUF ni safetensors estandar) |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-9B parte de Qwen3.5-9B, un transformer multimodal con codificador de vision acoplado al modelo de lenguaje. Segun la tabla de carpetas de Xylolabs, la parte de lenguaje incluye bloques de atencion, DeltaNet y MLP, lo que indica una arquitectura hibrida con capas DeltaNet (familia de modelos de estado lineal) ademas de atencion clasica. El ajuste fino se realizo en siete rondas de co-evolucion datos-modelo dentro del proyecto Sico: las interacciones del agente alimentan la siguiente ronda de datos y esos datos refinan el modelo, validando el bucle en el dominio GUI.

La version de Xylolabs no reentrena el modelo sino que cuantiza los pesos para las unidades Tensix. En `bfp8-packed` se aplica `bfloat8_b` a las proyecciones 2D del transformer y el resto queda en `bf16`; en `bfp4-packed` esas proyecciones pasan a `bfloat4_b`; en `bfp4_obs_v2-packed` se cuantizan a `bfloat4_b` atencion, DeltaNet, MLP y vision, manteniendo `in_proj_a` en `bfloat8_b` y el resto en `bf16`. La fidelidad se mide con KL medio frente a BF16 y top-1 sobre 39.015 posiciones de texto en ingles, coreano, chat y codigo.

## Capacidades

- Comprension de capturas de pantalla de Android y descripcion de elementos de interfaz.
- Generacion de acciones GUI estructuradas: tap, type, scroll, navigate y answer.
- Ejecucion de tareas de extremo a extremo como agente de interfaz.
- Razonamiento multimodal imagen-texto en el pipeline `image-text-to-text`.
- Procesamiento de texto multilingue (la evaluacion cubre ingles y coreano; lista oficial de idiomas no disponible).
- Inferencia cuantizada en `bfloat8_b` y `bfloat4_b` sobre NPU Tenstorrent Tensix.
- Soporte de decodificacion trazada (traced decode) en `tensix-runner`; MTP desactivado en las mediciones publicadas.
- Soporte de tool calling y agentes multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de pruebas de interfaz en Android: el modelo observa capturas y emite secuencias de tap, type y scroll para recorrer flujos de la aplicacion, util en pipelines de QA donde se necesita un agente que interprete la pantalla sin selectores de UI.
- Asistentes de accesibilidad: dado un objetivo en lenguaje natural, el modelo navega la interfaz del telefono y ejecuta la accion correspondiente, aprovechando su entrenamiento especifico en dominio GUI.
- Ejecucion local en hardware no-GPU: al estar empaquetado para Tensix y correr en Wormhole o Blackhole con `tensix-runner`, encaja en escenarios de borde o entornos con NPU Tenstorrent donde no se quiere depender de GPU NVIDIA.
- Prototipado de agentes GUI en investigacion: la familia Sico-GUI (0.8B a 9B) y el harness publico de Microsoft permiten reproducir el bucle de co-evolucion datos-modelo y comparar variantes de tamano.
- Evaluacion de cuantizacion en NPU: las tres carpetas (`bfp8`, `bfp4`, `bfp4_obs_v2`) permiten medir el compromiso entre fidelidad (KL 0.0020 frente a 0.1178) y tamano (12,162 GB frente a 8,614 GB) sobre el mismo modelo.
- Despliegue de bajo consumo energetico: las mediciones publicadas de 1,291 a 2,916 J/token en Blackhole p300c (180 W TDP) sirven para dimensionar despliegues sensibles a energia en tareas de agente GUI de baja concurrencia.
- Investigacion sobre arquitecturas hibridas con DeltaNet: al incluir capas DeltaNet cuantizadas, el paquete permite estudiar el comportamiento de estas capas en precision reducida.

## Benchmarks y rendimiento

Fidelidad de cuantizacion del modelo de lenguaje (39.015 posiciones de ingles, coreano, chat y codigo):

| Carpeta | Formatos | Tamano empaquetado (GB) | KL medio vs BF16 | Top-1 (%) |
|---|---|---:|---:|---:|
| `bfp8-packed/` | `bfloat8_b` en proyecciones 2D; resto `bf16` | 12,162 | 0,0020 | 98,3 |
| `bfp4_obs_v2-packed/` | `bfloat4_b` en atencion, DeltaNet, MLP y vision; `in_proj_a` en `bfloat8_b`; resto `bf16` | 8,614 | 0,0511 | 90,9 |
| `bfp4-packed/` | `bfloat4_b` en proyecciones 2D; resto `bf16` | 8,611 | 0,1178 | 86,0 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c 180 W TDP, batch 1, decode trazado sin MTP, TT-NN 0.83.0, `tensix-runner` del 15 al 18 de diciembre de 2026):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4_obs_v2-packed/` | 1 | 2.880,79 | 59,07 | 59,29 | 55,67 | 71,8 | 1,291 |
| `bfp4_obs_v2-packed/` | 2 | 4.504,34 | 87,80 | 85,89 | 94,37 | 131,4 | 1,392 |
| `bfp4_obs_v2-packed/` | 4 | 3.049,61 | 112,81 | 107,92 | 129,95 | 233,3 | 1,796 |
| `bfp4-packed/` | 1 | 1.266,78 | 27,24 | 26,97 | 31,04 | 61,3 | 1,975 |
| `bfp8-packed/` | 1 | 2.175,19 | 28,51 | 27,80 | 28,89 | 67,3 | 2,328 |
| `bfp8-packed/` | 2 | 3.518,18 | 47,83 | 47,45 | 49,43 | 126,5 | 2,560 |
| `bfp8-packed/` | 4 | 5.033,95 | 78,00 | 76,94 | 81,71 | 238,3 | 2,916 |

Validacion de coincidencia con `transformers` en greedy-32: 32/32 en todo BFP8 y en BFP4 con 4 chips, 31+1/32 en BFP4 con 1 y 2 chips; PCC minimo por capa igual o superior a 0,999991. No se han publicado resultados de benchmarks de tareas GUI (tipo tasa de exito en Android) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, familias Wormhole y Blackhole (no se menciona soporte para GPU NVIDIA o AMD).
- Configuracion medida: Blackhole p300c (TT-QuietBox 2) de 1, 2 y 4 chips, con consumos medidos de 61,3 W a 238,3 W segun carpeta y numero de chips.
- Tamano en disco: repositorio completo de 29,4 GB; carpeta `bfp8-packed` de 12,162 GB, carpeta `bfp4_obs_v2-packed` de 8,614 GB y `bfp4-packed` de 8,611 GB.
- No cabe en GPU de consumo: los pesos estan empaquetados como tiles Tensix y requieren el runtime `tensix-runner`, no formatos GGUF ni safetensors estandar.
- Opciones de despliegue: `tensix-runner` (v0.2.0 o posterior para el modo imagen) junto con `tensix-kernels` (rama v0.4.0); el soporte de vision requiere esa version minima. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos (1 chip): 59,07 tok/s en tg128 con `bfp4_obs_v2-packed` frente a 28,51 tok/s con `bfp8-packed` y 27,24 tok/s con `bfp4-packed`. Con 4 chips: hasta 112,81 tok/s en BFP4 optimizado y 78,00 tok/s en BFP8.
- Nota de uso: la primera ejecucion compila los kernels y tarda mas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Hardware | Licencia |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-9B-Tenstorrent-Tensix | 9B | no disponible | `bfloat8_b`, `bfloat4_b`, `bf16`; tiles Tensix | Tenstorrent Wormhole y Blackhole | MIT |
| microsoft/Sico-GUI-9B | 9B | no disponible | pesos originales | GPU convencional | MIT |
| microsoft/Sico-GUI-4B | 4B | no disponible | pesos originales | GPU convencional | no disponible en la informacion |
| microsoft/Sico-GUI-2B | 2B | no disponible | pesos originales | GPU convencional | no disponible en la informacion |

No se ha encontrado en la informacion proporcionada una comparativa de rendimiento en tareas GUI frente a otros agentes GUI de terceros; los datos publicados son de fidelidad de cuantizacion y de throughput en Blackhole.

## Limitaciones y advertencias

- El modelo base esta especializado en GUI de Android; su uso como modelo de proposito general no esta validado en la informacion disponible.
- La cuantizacion BFP4 introduce degradacion medible: KL de 0,1178 y top-1 de 86,0 % en `bfp4-packed`, frente a KL de 0,0020 y 98,3 % en `bfp8-packed`. Para tareas sensibles a precision, `bfp8-packed` es la opcion mas fiable.
- En BFP4 con 1 o 2 chips se observo 31+1/32 de coincidencia greedy con `transformers`, es decir, hay discrepancia puntual frente a la implementacion de referencia.
- El paquete no es portable a otros runtimes: no hay pesos en formato estandar ni soporte documentado en vLLM, llama.cpp u Ollama.
- La lista oficial de idiomas soportados no esta publicada; la evaluacion cubre ingles, coreano, chat y codigo.
- No se publica la longitud de contexto del modelo siendo ficha tecnica incompleta para planificar tareas de agente de larga duracion.
- Riesgo de alucinacion y sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia MIT, que permite uso comercial; las modificaciones estan anotadas en el archivo NOTICE.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc. Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Las mediciones de rendimiento corresponden a un build concreto (`tensix-runner` del 15 al 18 de diciembre de 2026, TT-NN 0.83.0, batch 1, sin MTP) y pueden variar con otras versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-9B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Guia del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/sico-gui-9b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Proyecto Sico (Microsoft): https://github.com/microsoft/Sico
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Harness sico-gui: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion Microsoft Research sobre agentic evolution: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
