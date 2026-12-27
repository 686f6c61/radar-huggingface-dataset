# Xylolabs/LFM3-Omni-2B-tt-model

## Resumen

LFM3-Omni-2B-tt-model es un paquete de despliegue comunitario que permite ejecutar el modelo LiquidAI/LFM3-Omni-2B (2.000 millones de parametros) sobre aceleradores Tenstorrent Blackhole P150. Lo mantiene Xylolabs Inc. y no tiene relacion oficial con Tenstorrent Inc. El paquete incluye scripts, manifiesto y kernels de inferencia basados en tensix-runner y tensix-kernels sobre ttnn 0.83.0, con un servidor HTTP compatible con la API de OpenAI.

El objetivo es llevar un modelo omni de LiquidAI a hardware de inferencia no-GPU (Blackhole), cuantizado en bfp8 y con un peso total de 2,10 GB en disco. Los pesos se cargan desde el repositorio Xylolabs/LFM3-Omni-2B-Tenstorrent-Tensix. El caso de uso principal es la ejecucion local en un chip Blackhole individual (perfil p150) o en un QuietBox 2 con cuatro chips p300c.

La relevancia radica en que amplia el ecosistema de despliegue de modelos LiquidAI a accelerators Tensix, con soporte de tool calling y un servidor compatible con OpenAI, aunque con limitaciones importantes: una sola secuencia concurrente (max_num_seqs = 1) y una longitud maxima de contexto de 4.224 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-Omni-2B; despliegue sobre Tenstorrent Blackhole Tensix con ttnn 0.83.0) |
| Parametros totales | ~2B (por el identificador LFM3-Omni-2B; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.224 tokens (max_model_len del servidor OpenAI del paquete) |
| Tipos de cuantizacion | bfp8 (unico formato soportado en este paquete) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (pesos); scripts y manifiesto Apache-2.0 |
| Formato de pesos | bfp8 con layout propietario Tenstorrent Tensix; bundle tt-model (pull/serve/check) |

## Arquitectura y entrenamiento

No se proporciona informacion detallada sobre la arquitectura interna del modelo base LiquidAI/LFM3-Omni-2B en la model card consultada. El paquete que nos ocupa no entrena ni ajusta el modelo: es una capa de despliegue que ejecuta los pesos preexistentes de LiquidAI sobre accelerators Blackhole usando tensix-runner y tensix-kernels, con commits fijados en install.sh, sobre ttnn 0.83.0.

El unico dato tecnico de entrenamiento o ajuste disponible es que los pesos cargados provienen del repositorio Xylolabs/LFM3-Omni-2B-Tenstorrent-Tensix (revision 54eba3b24986, directorio bfp8/, 2,10 GB). El paquete expone un servidor HTTP compatible con OpenAI; la primera ejecucion compila kernels TT-NN por longitud de prompt en .tt-cache, lo que introduce latencia inicial. El changelog del 2026-12-27 menciona mejoras en el manejo de resultados de herramientas en el formato propio del modelo, errores mas claros en peticiones invalidas y la preservacion de etiquetas de herramientas en las respuestas.

## Capacidades

- Generacion de texto via servidor HTTP compatible con la API de OpenAI.
- Tool calling / function calling: el paquete incluye una comprobacion con `tt-model check --tools` y el changelog indica soporte para devolver resultados de herramientas en el formato del modelo.
- Razonamiento multi-paso encadenado con herramientas, sujeto al limite de contexto de 4.224 tokens.
- Capacidades omni heredadas del modelo base LiquidAI/LFM3-Omni-2B (segun el nombre del modelo); la model card del paquete solo declara pipeline text-generation.
- Idiomas: no disponible.
- Modo thinking o etiquetas think: no disponible en la documentacion del paquete.
- Vision y audio: el modelo base se llama Omni, pero el paquete no documenta soporte de entrada multimodal en el servidor expuesto.

## Casos de uso

- Asistente local en Blackhole P150: el paquete arranca con `tt-model serve` en el puerto 20000 y expone un endpoint compatible con OpenAI, lo que permite conectar clientes existentes sin adaptadores. Apropiado para demostraciones y prototipos en hardware Tensix.
- Automatizacion con tool calling: `tt-model check --tools` valida el flujo de funcion-calling; util para agentes que necesitan invocar APIs locales dentro de un entorno controlado con un unico usuario.
- Evaluacion comparativa de accelerators: el perfil p150 publica metricas de TTFT (64,5 ms), pp (7.936,2 tok/s), tg (78,89 tok/s) y consumo (47,3 W), utiles para estudios de eficiencia energetica frente a GPU.
- Despliegue en QuietBox 2: la model card reporta mediciones en QuietBox 2 (4x Blackhole p300c, 180 W TDP), lo que permite ejecutar el modelo en un nodo de laboratorio sin GPU.
- Generacion de codigo asistida en local: el modelo base es de 2B parametros y el paquete expone tool calling; adecuado para autocompletado y generacion de codigo de corta longitud en entornos air-gapped.
- Sustitucion de endpoints OpenAI en pipelines internos: al mantener API compatible, se puede redirigir un pipeline existente al servidor tt-model cambiando solo la URL base y la clave, con la limitacion de una sola secuencia concurrente.
- Pruebas de regresion de modelos cuantizados: el formato bfp8 y la cache de kernels .tt-cache permiten comparar precision y tiempos frente a versiones en otras plataformas.

## Benchmarks y rendimiento

La model card publica datos de rendimiento de inferencia (no de calidad de modelo):

| Profile | ISL | OSL | Users | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p150 | 512 | 128 | 1 | 64,5 | 7.936,2 | 78,89 | 47,3 | 0,574 |

Nota de la card: mediciones sobre QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0); el perfil de 1 chip bfp8 con d4096 arroja 77,50 tok/s en tg. Para divergencia KL y precision de respuesta, la card remite al repositorio Xylolabs/LFM3-Omni-2B-Tenstorrent-Tensix. No hay datos de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) publicados en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: Linux x86_64, un chip Tenstorrent Blackhole P150, TT-KMD >= 2.11 y tt-model-manager.
- VRAM (equivalente en memoria del accelerator): pesos bfp8 de 2,10 GB; el despliegue de 1 chip cabe en el P150 de forma holgada.
- GPUs recomendadas: no aplica; el paquete no corre sobre CUDA.
- Configuracion de referencia: QuietBox 2 con 4x Blackhole p300c (180 W TDP); el perfil publicado es de 1 chip.
- Opciones de despliegue: tt-model (pull/serve/check/stop) con servidor HTTP compatible con OpenAI; tambien se citan tensix-runner, tensix-kernels y vllm como etiqueta, pero el quickstart oficial usa tt-model.
- Latencia y throughput: TTFT de 64,5 ms con ISL 512, pp de 7.936,2 tok/s y tg de 78,89 tok/s a 1 usuario; consumo de 47,3 W y 0,574 J/tok.
- Requisito extra: SFPI 7.96.0 se instala en el entorno si falta; la primera ejecucion compila kernels en .tt-cache.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Hardware | Licencia |
|---|---|---|---|---|---|
| LFM3-Omni-2B-tt-model | ~2B | 4.224 | bfp8 | Blackhole P150 / QuietBox 2 | lfm1.0 (pesos) |
| LiquidAI/LFM3-Omni-2B | no disponible | no disponible | no disponible | GPU / CPU segun el modelo base | lfm1.0 |
| Xylolabs/LFM3-Omni-2B-Tenstorrent-Tensix | ~2B | no disponible | bfp8 | Tensix | lfm1.0 |

La comparativa con alternativas de 2B en otros accelerators (por ejemplo, GPUs) no esta disponible en la informacion proporcionada; no hay datos de rendimiento de modelos equivalentes para cuantificar la diferencia.

## Limitaciones y advertencias

- Servidor de una sola peticion concurrente: max_num_seqs = 1; no apto para cargas multi-usuario sin encolar peticiones.
- Ventana de contexto efectiva de 4.224 tokens (max_model_len), inferior a la habitual en modelos comparables; los prompts largos fallaran o se truncaran.
- Solo se soporta cuantizacion bfp8 en este paquete; no hay versiones GGUF ni otras precisiones documentadas.
- Primera ejecucion lenta por compilacion de kernels TT-NN en .tt-cache; la latencia depende de la longitud del prompt.
- Dependencias fragiles: TT-KMD >= 2.11, ttnn 0.83.0, SFPI 7.96.0 y commits fijados de tensix-runner y tensix-kernels.
- Riesgo de alucinacion propio de modelos de 2B parametros; no hay evaluaciones de calidad publicadas en el paquete.
- Licencia de pesos lfm1.0: revisar LICENSE-MODEL antes de uso comercial; los scripts y el manifiesto son Apache-2.0.
- Proyecto comunitario de Xylolabs: no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- La fecha de creacion del repositorio (2026-12-20) y el bajo numero de descargas y likes indican que el paquete es reciente y poco probado en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/LFM3-Omni-2B-tt-model
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Repositorio de pesos: https://huggingface.co/Xylolabs/LFM3-Omni-2B-Tenstorrent-Tensix
- Licencia de pesos: https://huggingface.co/Xylolabs/LFM3-Omni-2B-tt-model/blob/main/LICENSE-MODEL
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
