# SilenceKatharos/Mistral-5-Nano-Preview-SilkMTP-GGUF

## Resumen

SilkMTP es un modelo borrador (draft model) para decodificacion especulativa (MTP, multi-token prediction) disenado para acelerar la inferencia de Mistral 5 Nano Preview (NemoChonk-Nano-95B-A7B-Preview), un modelo MoE de 95.000 millones de parametros totales y 7.000 millones activos. Lo publica SilenceKatharos como un unico archivo GGUF de 3,57 GB que reutiliza sin reentrenar los pesos del asistente MTP original de Mistral y les anade SilkHead, una red ligera que reduce el vocabulario de 262.144 tokens a unos 2.000 candidatos antes de la seleccion final, junto con una tabla de parada que indica cuando dejar de proponer tokens.

El problema que resuelve es el coste de la decodificacion autoregresiva en modelos grandes: el asistente propone varios tokens futuros, el modelo principal los verifica en una sola pasada y se aceptan los correctos. Segun el autor, SilkMTP alcanza 52,5 tokens/s frente a 33,6 sin MTP (+58,5 %) y 42,8 con el mejor ajuste del MTP oficial (+22,9 %), medido en una sola maquina AMD Strix Halo con Vulkan sobre 64 prompts no vistos y respuestas de hasta 160 tokens.

Es relevante porque demuestra que es posible mejorar la decodificacion especulativa sin reentrenar el asistente y sin cambiar el modelo principal, aunque el repositorio no contiene el modelo grande (53,4 GB en MXFP4, alojado en ggml-org) y requiere una rama no oficial de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Asistente MTP (multi-token prediction) sobre el modelo base MoE NemoChonk-Nano-95B-A7B-Preview; capa SilkHead adicional |
| Parametros totales | 4.945.778.176 (metadatos del Hub para el archivo GGUF del asistente) |
| Parametros activos | No disponible para el asistente; el modelo base declara 7B activos sobre 95B totales |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF; pesos derivados de MXFP4 originales de Mistral |
| Idiomas soportados | Ingles (en), frances (fr) |
| Licencia | mistral-5-ecosystem-open-weight-license (MIT modificada) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El archivo contiene los 29 tensores originales del asistente MTP de Mistral, identicos byte a byte a los del archivo `mtp-NemoChonk-Nano-95B-A7B-Preview-MXFP4.gguf` publicado por ggml-org, mas tensores adicionales `output_coarse*` que implementan SilkHead. SilkHead es una red ligera que filtra el vocabulario de 262.144 tokens hasta aproximadamente 2.000 candidatos antes de la seleccion final, y se complementa con una tabla de parada que decide cuando el asistente debe dejar de predecir. No hay reentrenamiento de los pesos del asistente; el modelo grande verifica todas las propuestas en una sola pasada y mantiene la verificacion exacta.

El modelo base es un MoE de 95B totales y 7B activos en formato MXFP4. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable es el filtrado de vocabulario mediante SilkHead, implementado en una rama propia de llama.cpp (`silk`, commit `5abeffe13` sobre la base oficial `de66854b3`) activada con la opcion `--silk`. El archivo no funciona con llama.cpp oficial, que lo rechaza por numero de tensores incorrecto.

## Capacidades

- Generacion de texto como asistente de decodificacion especulativa: propone tokens futuros que el modelo principal verifica en bloque.
- Aceleracion de inferencia: +58,5 % de tokens/s frente a la ejecucion sin MTP y +22,9 % frente al mejor ajuste del MTP oficial en la maquina de prueba.
- Control de parada: tabla que determina cuando el asistente deja de proponer tokens.
- Compatibilidad con endpoints y pipeline de text-generation.
- Multilingue limitado a ingles y frances, heredado del modelo base.
- No es un modelo autonomo: no genera respuestas por si mismo, solo asiste al modelo grande.
- No dispone de tool calling, agentes, vision ni modo de razonamiento propios.

## Casos de uso

- Servicio de chat de baja latencia en ingles o frances: desplegando el modelo grande MXFP4 junto con este asistente y `--silk`, se incrementa el throughput por peticion en un 58,5 % respecto a la inferencia sin MTP, lo que reduce el tiempo hasta el primer token completo en respuestas de hasta 160 tokens.
- Inferencia en hardware de consumo o iGPU: el asistente ocupa 3,57 GB y funciona con Vulkan en una maquina AMD Strix Halo, lo que permite acelerar modelos MoE grandes en equipos sin GPU dedicada de gama alta.
- Procesamiento por lotes con concurrencia moderada: con cuatro peticiones simultaneas el autor mide 67,1-69,5 tokens/s frente a 63,1-63,6 sin MTP, util para servidores pequenos con varias sesiones activas.
- Investigacion sobre decodificacion especulativa: sirve como referencia reproducible para comparar estrategias de filtrado de vocabulario en asistentes MTP sin reentrenar pesos.
- Evaluacion de despliegues llama.cpp personalizados: permite validar la rama `silk` en pipelines de pruebas antes de adoptar la aceleracion en produccion.
- Prototipado de asistentes conversacionales bilingues (en/fr) sobre el modelo base NemoChonk-Nano-95B-A7B-Preview, aprovechando la verificacion exacta del modelo grande para no degradar la calidad del texto.

## Benchmarks y rendimiento

Mediciones del autor: 64 prompts no vistos, una peticion cada vez, una sesion, maquina AMD Strix Halo, Vulkan, respuestas de hasta 160 tokens. Referencia: llama.cpp oficial (`de66854b3`) con el asistente de Mistral prediciendo 2 palabras.

| Configuracion | tokens/s | Frente a sin MTP | Frente al mejor MTP oficial |
|---|---|---|---|
| llama.cpp oficial, sin MTP | 33,6 | referencia | no aplica |
| llama.cpp oficial, MTP oficial, 2 palabras | 42,8 | +29,0 % [+25,5; +32,6] | referencia |
| SilkMTP (rama `silk`, `--silk`) | 52,5 | +58,5 % [+53,2; +63,8] | +22,9 % [+20,4; +25,3] |

Los corchetes indican rangos de confianza del 95 %. El valor 52,5 es la media de dos mediciones (52,9 y 52,2). Con cuatro peticiones simultaneas (dos ejecuciones, sin margen de error): 69,5 y 67,1 tokens/s con SilkMTP, frente a 63,6 y 63,1 sin MTP y 59,6 y 56,3 con el MTP oficial. Con los ajustes desactivados, 7 de 8 textos fueron identicos a los oficiales; en el octavo, el propio llama.cpp oficial produce dos textos distintos segun la pasada.

## Requisitos de hardware

- VRAM del asistente: 3,57 GB para el archivo GGUF SilkMTP; el modelo grande MXFP4 ocupa 53,4 GB adicionales en un unico archivo.
- GPU recomendadas: el autor solo ha probado AMD Strix Halo con Vulkan; no hay mediciones en NVIDIA ni Apple.
- Cabe en GPU de consumo: el asistente si, pero el modelo grande de 53,4 GB exige memoria unificada o VRAM de gama alta.
- Despliegue: llama.cpp con la rama `silk` (commit `5abeffe13`), compilada con `-DGGML_VULKAN=ON`, usando `llama-server` con `-m` (modelo grande), `-md` (asistente), `--silk`, `-ngl 999` y `-ngld 999`. No compatible con llama.cpp oficial.
- Latencia y throughput: 52,5 tokens/s en un solo hilo de peticiones y 67,1-69,5 tokens/s con cuatro peticiones concurrentes en la maquina de prueba; el coste de una prediccion adicional se estima en 5,39 ms en ese equipo.
- SilkHead esta escrita para Vulkan; con CUDA o Metal se desactiva automaticamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SilkMTP (este archivo) | 4,95B (asistente) | no disponible | 52,5 tokens/s en Strix Halo | Mistral 5 Ecosystem Open-Weight (MIT modificada) | Hugging Face, requiere rama `silk` de llama.cpp |
| MTP oficial de Mistral (ggml-org `mtp-NemoChonk-Nano-95B-A7B-Preview-MXFP4.gguf`) | no disponible | no disponible | 42,8 tokens/s en la misma prueba | Mistral 5 Ecosystem Open-Weight | Hugging Face, llama.cpp oficial |
| NemoChonk-Nano-95B-A7B-Preview sin MTP | 95B totales / 7B activos | no disponible | 33,6 tokens/s en la misma prueba | Mistral 5 Ecosystem Open-Weight | Hugging Face (mistralai y ggml-org) |

## Limitaciones y advertencias

- Las mediciones se realizaron en una sola maquina (AMD Strix Halo, Vulkan) y con respuestas de hasta 160 tokens; no hay datos en NVIDIA ni Apple.
- SilkHead esta implementada para Vulkan y se desactiva en CUDA o Metal, por lo que la ganancia en esas plataformas no esta verificada.
- El autor midio velocidad y coherencia del texto con los ajustes desactivados (7 de 8 textos identicos), no la calidad de las respuestas.
- El asistente no esta reentrenado: hereda los pesos MTP originales de Mistral.
- El archivo no funciona con llama.cpp oficial por el numero de tensores; requiere la rama `silk`.
- El repositorio no contiene el modelo grande; hay que descargarlo por separado (53,4 GB, MXFP4).
- Licencia: es un archivo derivado y modificado, sujeto a la Mistral 5 Ecosystem Open-Weight License; se exige atribucion "2026 - Mistral" y una licencia comercial separada para empresas que operen como servicio gestionado (Model-as-a-Service) o con mas de 1.000 millones de dolares de ingresos anuales.
- No es una publicacion oficial de Mistral ni cuenta con su respaldo.
- El coste de 5,39 ms por prediccion adicional proviene de la maquina del autor y puede variar en otros equipos.
- El modelo base solo declara soporte para ingles y frances.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SilenceKatharos/Mistral-5-Nano-Preview-SilkMTP-GGUF
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Modelo grande MXFP4 (ggml-org): https://huggingface.co/ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF/blob/main/NemoChonk-Nano-95B-A7B-Preview-MXFP4.gguf
- Repositorio de codigo, metodo y numeros: https://github.com/SilenceKatharos/SilkMTP
- Rama de llama.cpp: https://github.com/SilenceKatharos/llama.cpp/tree/silk
- Guia de instalacion: https://github.com/SilenceKatharos/SilkMTP/blob/main/docs/install.md
