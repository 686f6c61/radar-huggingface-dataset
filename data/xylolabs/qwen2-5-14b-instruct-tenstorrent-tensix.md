# Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix

## Resumen

Qwen2.5-14B-Instruct-Tenstorrent-Tensix es una version cuantizada de Qwen/Qwen2.5-14B-Instruct publicada por Xylolabs, empaquetada especificamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El paquete redistribuye los pesos del modelo base en tiles Tensix "packed", con una precision distinta por carpeta: BFP4 (mezcla de `bfloat4_b`, `bfloat8_b` y `bf16`) y BFP8 (`bfloat8_b` y `bf16`), en lugar de ofrecer weights genericos de transformers.

El problema que resuelve es el despliegue de un modelo instruct de 14.000 millones de parametros sobre aceleradores Tenstorrent mediante el runtime `tensix-runner` y los kernels `tensix-kernels`, evitando la conversion manual a los formatos block-floating-point propietarios del stack TT-NN. La publicacion incluye medidas de fidelidad (KL medio frente a BF16) y de rendimiento prefill/decode sobre Blackhole p300c, con consumo y energia por token, lo que permite evaluar coste energetico y no solo tokens por segundo.

La relevancia actual es practica: la ficha no aporta capacidades nuevas frente al modelo base —Qwen2.5-14B-Instruct mantiene sus 14,7 mil millones de parametros y su ventana de contexto de 128.000 tokens—, sino una ruta de ejecucion verificada para hardware alternativo a GPU, con licencia Apache 2.0 y un tamanado empaquetado de 13,764 GB (BFP4) y 17,161 GB (BFP8). El repositorio completo ocupa 27,8 GB porque incluye ambas precisiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura del modelo base Qwen2.5-14B-Instruct); pesos empaquetados como tiles Tensix en block-floating-point (`bfloat4_b` y `bfloat8_b`) |
| Parametros totales | 14B (modelo base Qwen2.5-14B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-14B-Instruct soporta 128.000 tokens) |
| Tipos de cuantizacion | BFP4: MLP gate/up en `bfloat4_b`, atencion y MLP down en `bfloat8_b`, resto en `bf16`; BFP8: atencion y MLP en `bfloat8_b`, resto en `bf16` |
| Idiomas soportados | Ingles declarado en la metadata; las evaluaciones de fidelidad incluyen texto en coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con tiles Tensix "packed" (carpetas `bfp4-packed/` y `bfp8-packed/`); conversor a BF16 mediante `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del Qwen2.5-14B-Instruct original, no un modelo entrenado desde cero. La transformacion se realiza con la herramienta `tensix-bfp-gptq` de Xylolabs, que convierte los pesos a formatos block-floating-point del ecosistema TT-NN (`bfloat4_b`, `bfloat8_b`) y los empaqueta en tiles nativos de los nucleos Tensix. No se describe en la informacion disponible el proceso de calibracion (tamano de dataset, pasos, clipping) ni si se emplea finetuning de reconstruccion estilo GPTQ; la referencia en el nombre del repositorio es `tensix-bfp-gptq`, lo que sugiere cuantizacion tipo GPTQ sobre bloques, pero el detalle no esta publicado en la ficha.

La fidelidad numerica frente a BF16 se mide con divergencia KL sobre 16.104 posiciones de texto en ingles y coreano (test de WikiText-2 y Wikipedia coreana): 0,00248 en BFP8 y 0,10044 en BFP4. El README reporta ademas coincidencia greedy-32 con `transformers` (32/32 en 1 y 2 chips; 31+1/32 en 4 chips) y un PCC minimo por capa de 0,999957. El ejecutor es `tensix-runner` con los kernels `tensix-kernels` sobre TT-NN 0.83.0; la inferencia reportada usa decodificacion trazada simple (MTP desactivado), es decir, sin decodificacion especulativa multi-token.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen2.5-14B-Instruct.
- Razonamiento, codigo y matematicas propios de Qwen2.5-14B-Instruct (no se documentan evaluaciones propias de estas tareas en la ficha).
- Ejecucion sobre NPU Tensix (Wormhole y Blackhole) mediante `tensix-runner`, no sobre GPU/CPU con las librerias habituales.
- Dos niveles de precision intercambiables (BFP4 y BFP8) con fidelidad medida frente a BF16.
- Interpretacion de modelos CUDA/GPU no aplica: el paquete no esta en formato GGUF ni safetensors estandar de transformers; requiere el runtime especifico.
- No se documenta tool calling, function calling, agentes ni modo thinking en la informacion proporcionada, aunque el modelo base los soporta de forma estandar.

## Casos de uso

- Inferencia en servidores Tenstorrent Blackhole o Wormhole: el paquete permite cargar directamente los pesos en un TT-QuietBox 2 o una NPU individual con `tensix-runner`, sin conversion manual a tiles Tensix. Adecuado cuando el despliegue se ha decidido sobre hardware Tenstorrent y no sobre GPU.
- Evaluacion de fidelidad de cuantizaciones: usar BFP4 y BFP8 con KL media conocida (0,10044 y 0,00248) para decidir que precision emplear segun el presupuesto de calidad y el de memoria (13,764 GB frente a 17,161 GB empaquetados).
- Estimacion de coste energetico por token: las tablas del README proporcionan energia en J/token (2,809 en BFP4 con 1 chip; hasta 4,834 con 4 chips) y potencia en vatios, lo que permite comparar costes operativos frente a GPU en un rango de cargas concretas.
- Servicio de generacion en el borde o en entornos con limites de consumo: configuraciones de 1 chip con 70,3-78,3 W y 22,55-28,08 tok/s en decode tg128; util para asistentes de texto en ingles con requisitos de temperatura y consumo restringidos.
- Pruebas de regresion de kernels y runtime: la equivalencia greedy con `transformers` (32/32 y 31+1/32) sirve para validar nuevas versiones de `tensix-kernels` o de TT-NN antes de ascender cambios.
- Prototipado de aplicaciones basadas en Qwen2.5-14B en un entorno alternativo a NVIDIA, por ejemplo evaluacion interna de modelos instruct en una plataforma de bajo consumo y licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos de fidelidad y de rendimiento publicados son los siguientes.

Fidelidad frente al modelo en BF16 (KL media sobre 16.104 posiciones en ingles y coreano):

| Precision | Tamanado empaquetado (GB) | KL media a BF16 |
|---|---:|---:|
| BFP4 | 13,764 | 0,10044 |
| BFP8 | 17,161 | 0,00248 |

Rendimiento en Tenstorrent Blackhole p300c (180 W TDP), batch 1, decode trazado simple sin MTP:

| Precision | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| BFP4 | 1 | 2.176,35 | 28,08 | 25,81 | 27,89 | 78,3 | 2,809 |
| BFP4 | 2 | 656,57 | 36,57 | 33,09 | 37,40 | 123,1 | 3,291 |
| BFP4 | 4 | 4.440,57 | 44,65 | 39,87 | 44,84 | 216,7 | 4,834 |
| BFP8 | 1 | 1.881,53 | 22,55 | 21,73 | 23,46 | 70,3 | 2,996 |
| BFP8 | 2 | 608,54 | 32,91 | 30,23 | 33,60 | 126,6 | 3,770 |
| BFP8 | 4 | 3.709,43 | 42,06 | 37,90 | 43,41 | 219,7 | 5,061 |

Coincidencia greedy-32 con `transformers`: 32/32 con 1 y 2 chips, 31+1/32 con 4 chips; PCC minimo por capa mayor o igual que 0,999957.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent, familias Wormhole y Blackhole (mediciones sobre Blackhole p300c, 180 W TDP). No es ejecutable en GPU NVIDIA/AMD ni en CPU con las herramientas habituales.
- Memoria: 13,764 GB empaquetados en BFP4 y 17,161 GB en BFP8; con 2 chips el modelo se reparte por tensor-parallel (los datos de 2 y 4 chips implican distribucion del estado). No se indica la VRAM/espace DRAM por chip necesaria, solo el total empaquetado.
- Configuraciones medidas: 1, 2 y 4 chips Blackhole; las configuraciones multichip requieren interconexion y el runtime `tensix-runner`.
- Rendimiento observado: decode entre 22,55 y 44,84 tok/s segun precision y numero de chips; prefill pp512 entre 608,54 y 4.440,57 tok/s (el prefill de 1 chip BFP4 es el mas rapido reportado, 2.176,35 tok/s frente a 656,57 en 2 chips, comportamiento no explicado en la ficha).
- Despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; descarga con `hf download` filtrando por carpeta; descompresion a BF16 con `tensix-bfp-gptq`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Consumo: 70,3-78,3 W con 1 chip, 123,1-126,6 W con 2 chips y 216,7-219,7 W con 4 chips; energia de 2,809 a 5,061 J/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Hardware objetivo | Rendimiento publicado |
|---|---:|---:|---|---|---|---|
| Qwen2.5-14B-Instruct-Tenstorrent-Tensix (este) | 14B | no disponible (base: 128.000) | BFP4/BFP8 en tiles Tensix (13,764 / 17,161 GB) | Apache 2.0 | NPU Tensix (Wormhole, Blackhole) | 22,55-44,84 tok/s decode en Blackhole |
| Qwen/Qwen2.5-14B-Instruct | 14B | 128.000 | BF16 original | Apache 2.0 | GPU/CPU | benchmark estandar publicado por el autor |
| Otras cuantizaciones GGUF/int4 de Qwen2.5-14B-Instruct | 14B | 128.000 | Q4_K_M y similares | Apache 2.0 | CPU/GPU consumer | no disponible |
| no disponible (no se han identificado otras versiones Tensix de Qwen2.5-14B publicadas por otros autores) | - | - | - | - | - | - |

## Limitaciones y advertencias

- El paquete solo es utilizable con el runtime `tensix-runner` y kernels compatibles; no carga en `transformers`, vLLM, llama.cpp ni Ollama sin una descompresion previa y conversion a BF16.
- La ficha declara solo ingles en la metadata de idioma, aunque las pruebas de KL incluyen texto en coreano; el soporte multilingue real heredado de Qwen2.5 no esta documentado aqui.
- BFP4 introduce una divergencia notable frente a BF16 (KL 0,10044, unas 40 veces mayor que BFP8); para tareas sensibles a exactitud conviene BFP8 o BF16.
- Las medidas de rendimiento son de un punto de referencia concreto (Blackhole p300c, batch 1, decode trazado simple sin MTP, versiones de kernel 2026-12-14 a 2026-12-18); pueden variar con otras versiones de TT-NN o de los kernels.
- No se documenta la ventana de contexto efectiva implementada en Tensix (KV cache, gestion de 128.000 tokens); d4096 es el unico punto de contexto largo medido.
- El nombre del repositorio incluye "GPTQ", pero no se publican detalles del metodo de cuantizacion (calibracion, dataset, hiperparametros) en la informacion disponible.
- Riesgo de alusionacion y sesgos propios del modelo base Qwen2.5-14B-Instruct; no se realizan evaluaciones de seguridad en la ficha.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- Licencia Apache 2.0 compatible con uso comercial, con la obligacion de conservar avisos y citar a Qwen2.5; las modificaciones estan anotadas en `NOTICE`.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-14b-instruct-tenstorrent-tensix/
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion/descompresion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Benchmarks detallados: `BENCHMARKS.md` en el repositorio del paquete
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
