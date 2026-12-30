# Xylolabs/Tess-4.5-26B-A3B-tt-model

## Resumen

Tess-4.5-26B-A3B-tt-model es un paquete de despliegue de Xylolabs para ejecutar el modelo MoE migtissera/Tess-4.5-26B-A3B sobre hardware Tenstorrent Blackhole. El repositorio no distribuye los pesos como safetensors convencionales, sino como un bundle listo para `tt-model-manager` que carga pesos cuantizados en bfp4 desde otro repositorio (Xylolabs/Tess-4.5-26B-A3B-Tenstorrent-Tensix) y arranca un servidor HTTP compatible con la API de OpenAI.

El modelo base tiene 26B parametros totales con 3B activos por token, una arquitectura MoE de 40 capas con 4 loops, y esta pensado para inferencia en una sola Blackhole P150. El atractivo inmediato es que permite ejecutar un modelo de 26B sin GPU convencional, usando el stack Tensix (ttnn 0.83.0), aunque con limites fuertes: una sola secuencia concurrente y 1280 tokens de contexto maximo en el servidor de referencia.

La licencia del bundle es Apache-2.0 y los pesos siguen la licencia del modelo base, tambien Apache-2.0. Es un proyecto comunitario independiente, no afiliado a Tenstorrent, y con fecha de actualizacion muy reciente (29 de diciembre de 2026), lo que indica movimiento activo en el tooling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 4 loops) segun el bundle; tipo exacto de atencion no disponible |
| Parametros totales | 26B (heredado del modelo base) |
| Parametros activos | 3B (heredado del modelo base) |
| Longitud de contexto | 1280 tokens en el servidor de referencia (`max_model_len = 1280`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | bfp4 (Block Floating Point 4-bit) para pesos del bundle |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (bundle y pesos) |
| Formato de pesos | Bundle propietario de tt-model con pesos en bfp4 (52,16 GB) desde Xylolabs/Tess-4.5-26B-A3B-Tenstorrent-Tensix; safetensors/GGUF no disponibles |

## Arquitectura y entrenamiento

El modelo base, migtissera/Tess-4.5-26B-A3B, es un Mixture-of-Experts de 26B parametros totales y 3B activos, con un grafo de decodificacion descrito en el bundle como 40 capas por 4 loops de MoE. No se proporciona informacion sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se detalla el esquema de atencion ni innovaciones como decodificacion especulativa.

El aporte de Xylolabs es la adaptacion a hardware Tenstorrent: el bundle incluye scripts y manifiesto para cargar los pesos en formato bfp4 sobre una Blackhole P150 usando tensix-runner y tensix-kernels (versiones fijadas en `install.sh`) sobre `ttnn==0.83.0`. La inferencia usa un buffer de trazado en dispositivo de 256 MiB para el grafo de decodificacion MoE, y el primer arranque empaqueta cachés locales de MoE y compila kernels TT-NN por longitud de prompt. La version del 30 de diciembre de 2026 corrige el orden de las matrices de expertos en tensix-runner y tensix-kernels v0.4.0, lo que sugiere que las versiones anteriores del bundle podian producir salidas incorrectas.

## Capacidades

- Generacion de texto en ingles y otros idiomas segun el modelo base (idiomas concretos no disponibles).
- Razonamiento y generacion de codigo heredados del modelo base.
- Soporte de tool calling / function calling: el servidor expone `tt-model check --tools` y, segun el changelog, conserva los tipos de argumentos en las llamadas a herramientas.
- Soporte de streaming de respuestas: el changelog indica que el streaming preserva listas y oculta las cadenas de parada.
- Servidor HTTP compatible con OpenAI para integracion con clientes existentes.
- Modo de prompts largos limitado a 1280 tokens y una sola peticion concurrente (`max_num_seqs = 1`).
- No se documentan capacidades de vision, audio, thinking mode ni etiquetas think en la informacion disponible.

## Casos de uso

- Inferencia local en hardware Tenstorrent: ejecutar el modelo base de 26B en una sola Blackhole P150 usando `tt-model serve`, util para laboratorios que ya disponen de esta placa y quieren evitar GPU convencional. La limitacion de una sola solicitud concurrente lo hace adecuado para entornos de desarrollo o demos, no para servidores de produccion de alta concurrencia.
- Prototipado de agentes con tool calling: el bundle valida `tt-model check --tools` y conserva los tipos de argumento, por lo que permite probar pipelines de function calling en local antes de moverlos a GPUs.
- Evaluacion de compatibilidad OpenAI: al exponer un servidor HTTP compatible con OpenAI, se puede apuntar cualquier cliente existente (SDKs, frameworks de agentes) a `localhost:20000` para medir latencia y calidad con 1280 tokens de contexto.
- Experimentacion con cuantizacion bfp4: el bundle permite medir el impacto de bfp4 frente a FP16/BF16 usando la divergencia KL y la exactitud de answer-check publicadas en el repositorio de pesos (Xylolabs/Tess-4.5-26B-A3B-Tenstorrent-Tensix).
- Reproduccion de rendimiento en QuietBox 2: el perfil p150 publicado (4,99 tok/s en decodificacion sobre 512 tokens nuevos, 35,6 W, 7,141 J/tok) sirve para comparar configuraciones de 4x Blackhole p300c a 180 W TDP.
- Integracion en un pipeline de CI para validar prompts y flujos de tool calling sin depender de APIs externas, siempre que los tests toleren baja concurrencia y contexto corto.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Decodificacion | 4,99 tok/s | 512 tokens nuevos, perfil p150, 1 chip bfp4 |
| Potencia | 35,6 W | QuietBox 2 (4x Blackhole p300c, 180 W TDP) |
| Energia por token | 7,141 J/tok | Mismo entorno, `ttnn==0.83.0` |
| Concurrencia | 1 secuencia | `max_num_seqs = 1` |
| Contexto maximo | 1280 tokens | `max_model_len = 1280` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. El bundle remite a Xylolabs/Tess-4.5-26B-A3B-Tenstorrent-Tensix para divergencia KL y exactitud de answer-check, sin cifras concretas en este repositorio.

## Requisitos de hardware

- Hardware obligatorio: Linux x86_64, una Blackhole P150, TT-KMD >= 2.11 y `tt-model-manager` de Tenstorrent. El bundle provisiona SFPI 7.96.0 en el entorno virtual si es necesario.
- VRAM/tamano de pesos: 52,16 GB en bfp4, cargados desde Xylolabs/Tess-4.5-26B-A3B-Tenstorrent-Tensix.
- Memoria de dispositivo adicional: 256 MiB para el buffer de trazado del grafo de decodificacion MoE.
- No cabe en GPU de consumo (RTX 4090, etc.): el bundle no soporta CUDA ni llama.cpp; el modelo base si podria ejecutarse en GPUs, pero sus requisitos no estan documentados aqui.
- Opciones de despliegue: `tt-model` (cliente/servidor), `tensix-runner`, `tensix-kernels` y `ttnn==0.83.0`. vLLM aparece en las etiquetas del repositorio pero no se describe su uso en la model card; llama.cpp, Ollama y TGI no estan soportados.
- Throughput y latencia: 4,99 tok/s en decodificacion sobre 512 tokens nuevos en perfil p150 a 35,6 W; no se proporcionan metricas de prefill ni de latencia de extremo a extremo.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Tess-4.5-26B-A3B-tt-model | 26B | 3B | 1280 tokens en servidor (nativo no disponible) | Bundle bfp4 para Blackhole P150 | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| migtissera/Tess-4.5-26B-A3B | 26B | 3B | no disponible | Pesos del modelo base (formato no disponible) | Apache-2.0 | Hugging Face |
| Xylolabs/Tess-4.5-26B-A3B-Tenstorrent-Tensix | 26B | 3B | no disponible | bfp4, 52,16 GB | Apache-2.0 | Hugging Face |

No se identifican en la informacion proporcionada otros MoE de 26B con 3B activos para comparar directamente. La diferencia clave entre este bundle y el modelo base es el formato (bundle bfp4 con script de despliegue frente a pesos del autor) y el hardware objetivo (Blackhole frente a GPU o CPU).

## Limitaciones y advertencias

- Servidor de una sola secuencia (`max_num_seqs = 1`): no soporta concurrencia; cualquier uso en produccion con multiples usuarios requerira instancias adicionales o una reimplementacion sobre el modelo base.
- Contexto maximo de 1280 tokens en el servidor de referencia, muy por debajo de lo habitual en modelos de 26B; restringe prompts largos, RAG extenso y conversaciones multi-turno largas.
- Rendimiento bajo: 4,99 tok/s en decodificacion limita aplicaciones interactivas; es adecuado para evaluacion, no para chat en tiempo real con respuestas largas.
- Dependencias duras: Linux x86_64, Blackhole P150, TT-KMD >= 2.11, SFPI 7.96.0 y `ttnn==0.83.0`. No hay soporte para GPU, CPU ni plataformas ARM.
- Version del 30 de diciembre de 2026 corrige el orden de las matrices de expertos en tensix-runner y tensix-kernels v0.4.0; es necesario volver a descargar el bundle y actualizar las dependencias para evitar salidas incorrectas.
- Riesgo de alucinacion: no se publican evaluaciones de calidad ni de seguridad; el bundle no aporta salvaguardas adicionales sobre el modelo base.
- Sesgos linguisticos y culturales no documentados en la model card; los idiomas soportados figuran como no disponibles.
- Licencia Apache-2.0 en bundle y pesos (heredada del modelo base), lo que permite uso comercial, pero el proyecto es comunitario y no esta afiliado a Tenstorrent; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El primer arranque compila kernels TT-NN por longitud de prompt, lo que anade tiempo de inicializacion no cuantificado.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/Xylolabs/Tess-4.5-26B-A3B-tt-model
- Pesos bfp4 en formato Tenstorrent Tensix: https://huggingface.co/Xylolabs/Tess-4.5-26B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/migtissera/Tess-4.5-26B-A3B
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/tess-4.5-26b-a3b-tt-model/
- Repositorio tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
