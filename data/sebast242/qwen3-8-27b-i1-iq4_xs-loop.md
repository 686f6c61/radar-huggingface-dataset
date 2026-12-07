# sebast242/Qwen3.8-27B-i1-IQ4_XS-LOOP

## Resumen

Qwen3.8-27B-i1-IQ4_XS-LOOP es una distribucion cuantizada del modelo Qwen3.8-27B de Alibaba Qwen, empaquetada en formato NInfer por el desarrollador independiente sebast242 (proyecto ShaetherLm). No se trata de un modelo entrenado desde cero, sino de una conversion de la cuantizacion IQ4_XS publicada por jrell (a su vez derivada del GGUF BF16 de Unsloth) al formato propietario `.ninfer`, pensada para inferencia local en Windows sobre GPU de consumo. El repositorio ocupa 13,6 GB y se distribuye con licencia Apache 2.0 heredada del modelo base.

La particularidad del paquete es que combina el modelo cuantizado con el adaptador Looped Qwen v3.1.2 (publicado originalmente por Jason Titus bajo licencia MIT y convertido a NInfer por WaveCut), que introduce profundidad recurrente: el modelo reutiliza capas en varias pasadas de bucle para aumentar la capacidad efectiva de razonamiento sin incrementar el numero de parametros. El perfil probado por el autor usa 3 pasadas de bucle y un modo de razonamiento etiquetado como XHigh.

Es relevante ahora porque demuestra un flujo completo de inferencia local de un modelo de 27B en una unica GPU de 16 GB (RTX 5070 Ti), con ventana de contexto de 80K tokens y velocidades observadas de unos 30-32 tok/s en decodificacion. El interes practico esta en la combinacion de cuantizacion agresiva (IQ4_XS), bucle recurrente y un motor de inferencia optimizado para CUDA en Windows, un ecosistema tradicionalmente menos cubierto que Linux.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.8-27B) con adaptador Looped Qwen de profundidad recurrente |
| Parametros totales | 27B (modelo base Qwen3.8-27B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 81.920 tokens (80K) en el perfil probado; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | IQ4_XS (4 bits, cuantizacion de tipo i-quant); artefacto distribuido en formato NInfer |
| Idiomas soportados | no disponible (la model card no los enumera; heredados del modelo base Qwen3.8-27B) |
| Licencia | Apache 2.0 (modelo); adaptador Looped Qwen bajo MIT; NInfer bajo Apache 2.0 |
| Formato de pesos | `.ninfer` (formato propietario del motor NInfer); origen GGUF IQ4_XS |
| Tamano del artefacto | 13,4 GB (fichero `.ninfer`); 13,6 GB el repositorio completo |
| Motor de inferencia | NInfer (Windows x64, CUDA 13.4) |
| Pasadas de bucle | 3 (perfil probado) |
| Modo de razonamiento | XHigh |
| Presupuesto maximo de respuesta | 14.336 tokens (incluye razonamiento) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-27B, un transformer denso de 27.000 millones de parametros publicado por Alibaba Qwen. Sobre el se aplica el adaptador Looped Qwen v3.1.2, que implementa profundidad recurrente: en lugar de apilar mas capas, el modelo reejecuta un bloque de capas varias veces (3 pasadas en la configuracion probada), de modo que el computo efectivo por token aumenta sin crecer el numero de pesos. Este enfoque se inspira en tecnicas de Universal Transformers y modelos recurrentes en profundidad, y permite ganar capacidad de razonamiento a costa de latencia adicional por token.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo etapas de RLHF o DPO, ya que la model card de esta distribucion solo documenta el proceso de conversion y empaquetado, no el entrenamiento. La cadena de procedencia es: Qwen3.8-27B (Alibaba) -> GGUF BF16 de Unsloth -> cuantizacion hibrida IQ4_XS de jrell -> conversion a `.ninfer` por sebast242. La innovacion destacable de este paquete no esta en el entrenamiento sino en la integracion: cuantizacion IQ4_XS, bucle recurrente y un servidor de inferencia compatible con API OpenAI (`/v1`) en Windows.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con un modo de razonamiento reforzado (XHigh) que consume parte del presupuesto de respuesta.
- Razonamiento recurrente en profundidad mediante 3 pasadas de bucle, orientado a tareas que requieren mas computo por token.
- Conversaciones multi-turno con contexto largo: hasta 80K tokens de ventana en el perfil probado.
- Servidor con API compatible OpenAI (`http://127.0.0.1:8092/v1`), lo que permite integrarlo con clientes y frameworks habituales.
- Generacion de codigo y matematicas: capacidades heredadas del modelo base Qwen3.8-27B (no verificadas de forma independiente en esta distribucion).
- Soporte multilingue: no documentado en esta model card; depende del modelo base.
- Tool calling / function calling: no documentado en esta distribucion.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente de codigo local en Windows: el modelo puede ejecutarse en una RTX 5070 Ti y servir peticiones a traves de la API compatible OpenAI, integrandose en editores o scripts sin depender de la nube.
- Analisis de documentos largos: con 80K tokens de contexto se pueden procesar informes, contratos o bases de codigo extensas en una sola pasada, util para resumen y extraccion de entidades.
- Razonamiento reforzado en local: el modo XHigh y las 3 pasadas de bucle permiten abordar problemas de logica o matematicas que un modelo de 27B estandar resolveria con menos fiabilidad, a cambio de mayor latencia.
- Prototipado de agentes: la API compatible OpenAI facilita conectar el modelo a frameworks de agentes para pruebas de concepto sin coste de API.
- Inferencia privada y offline: al ejecutarse integramente en local, es adecuado para entornos con requisitos de confidencialidad o sin conectividad.
- Laboratorio de investigacion en tecnicas recurrentes: sirve para experimentar con profundidad recurrente y distintas pasadas de bucle sobre un modelo de 27B cuantizado.
- Educacion y demos: el kit de instalacion (`INSTALL.cmd`, `START.cmd`) simplifica el despliegue en aulas o talleres con hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento documentados son mediciones de inferencia del autor:

| Metrica | Valor observado |
|---|---|
| GPU de prueba | NVIDIA RTX 5070 Ti, 16 GB VRAM |
| Contexto configurado | 81.920 tokens |
| Tokens de prompt procesados | 37.461 |
| Tokens generados | 2.755 |
| Velocidad de decodificacion | 31,7 tok/s (media declarada 30+ tok/s) |
| Time to first token | 1 min 3,6 s |
| Tiempo total de la peticion | 2 min 30,8 s |
| Pasadas de bucle | 3 |

## Requisitos de hardware

- VRAM estimada: unos 14-16 GB para el modelo cuantizado IQ4_XS mas el adaptador y el contexto; el perfil de 80K deja poco margen libre en una GPU de 16 GB.
- GPU recomendadas: NVIDIA RTX 5070 Ti (16 GB) es el perfil validado; tarjetas con 16 GB o mas de VRAM (RTX 4080/4090, RTX 5080/5090, A100, H100) deberian funcionar, aunque solo la 5070 Ti esta documentada.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o superiores con CUDA 13.4 y arquitecturas sm75/80/86/89/120a segun el binario publicado.
- Almacenamiento: unos 18 GB libres en SSD para el kit completo (modelo, adaptador y motor).
- Despliegue: motor NInfer para Windows x64 con CUDA 13.4; servidor local en `http://127.0.0.1:8092/v1` con API compatible OpenAI. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este paquete.
- Latencia y throughput: ~31,7 tok/s de decodificacion y TTFT de ~64 s con un prompt de 37K tokens en RTX 5070 Ti.
- Advertencia del autor: con el perfil de 80K conviene detener otros motores de inferencia locales antes de arrancar en una tarjeta de 16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-i1-IQ4_XS-LOOP (este) | 27B denso + bucle recurrente | 80K (perfil probado) | `.ninfer` / NInfer (Windows) | Apache 2.0 (modelo) + MIT (adaptador) | Optimizado para RTX 5070 Ti; ~32 tok/s |
| Qwen3.8-27B (base) | 27B denso | no disponible | safetensors / GGUF | Apache 2.0 | Modelo original de Alibaba Qwen, sin bucle recurrente |
| Qwen3.8-27B-GGUF (Unsloth) | 27B denso | no disponible | GGUF | Apache 2.0 | Cuantizaciones estandar para llama.cpp y motores compatibles |
| Qwen3.8-27B-i1-IQ4_XS-GGUF-Smaller (jrell) | 27B denso | no disponible | GGUF IQ4_XS | Apache 2.0 (campo de licencia vacio en la model card) | Origen directo de esta conversion; requiere motor GGUF |

## Limitaciones y advertencias

- Es una distribucion no oficial: el autor (sebast242) no es el desarrollador del modelo base ni del adaptador; la calidad depende de la cadena de conversiones.
- Formato propietario `.ninfer`: solo funciona con el motor NInfer en Windows x64 con CUDA 13.4; no es portable a llama.cpp, vLLM u Ollama.
- La cuantizacion IQ4_XS introduce perdida de precision respecto al BF16 original, lo que puede degradar tareas sensibles a matices.
- El bucle recurrente con 3 pasadas multiplica el computo por token y aumenta la latencia; el TTFT observado con prompts largos supera el minuto.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad para esta distribucion.
- Idiomas soportados no documentados; el comportamiento multilingue depende del modelo base y puede variar tras la cuantizacion.
- La model card del GGUF de origen (jrell) deja el campo de licencia vacio, aunque el artefacto embebe `general.license = apache-2.0`; conviene verificar la licencia antes de uso comercial.
- El adaptador Looped Qwen se distribuye por separado y bajo licencia MIT; su uso esta sujeto a esa licencia, no a la Apache 2.0 del modelo.
- El perfil de 80K consume casi toda la VRAM de una tarjeta de 16 GB; en produccion conviene reservar margen o reducir contexto.
- No hay benchmarks publicados que permitan comparar su calidad frente al modelo base sin bucle.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sebast242/Qwen3.8-27B-i1-IQ4_XS-LOOP
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- GGUF BF16 de Unsloth: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- GGUF IQ4_XS de jrell (origen): https://huggingface.co/jrell/Qwen3.8-27B-i1-IQ4_XS-GGUF-Smaller/blob/bcb1edfb517aa9ae2443bf22961862a3b7a4a5a6/Qwen3.8-27B-i1-IQ4_XS-GGUF-Smaller.gguf
- Adaptador Looped Qwen original (Jason Titus): https://huggingface.co/sliderforthewin/Looped-Qwen3.8-27B
- Documentacion del adaptador en NInfer: https://github.com/iamwavecut/ninfer-all/blob/a7de00e2e42ee7bb1fb044f612679182cbb625d2/docs/looped-qwen.md
- Repositorio ShaetherLm: https://github.com/sebast242-creator/ShaetherLm
- Kit Windows v1.1: https://github.com/sebast242-creator/ShaetherLm/releases/download/v1.4/ShaetherLm_Qwen_Loop_Kit_v1.1.zip
- Checksum SHA-256 del kit: https://github.com/sebast242-creator/ShaetherLm/releases/download/v1.4/ShaetherLm_Qwen_Loop_Kit_v1.1.zip.sha256
- NInfer para Windows (CUDA 13.4): https://github.com/iamwavecut/ninfer-all/releases/download/2026-12-04.5/ninfer-windows-x64-cuda13.4-sm75-80-86-89-120a-224c1f9dea36.7z.001
- Licencia de NInfer: https://github.com/iamwavecut/ninfer-all/blob/a7de00e2e42ee7bb1fb044f612679182cbb625d2/LICENSE
