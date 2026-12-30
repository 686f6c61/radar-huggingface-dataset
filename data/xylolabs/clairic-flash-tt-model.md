# Xylolabs/clairic-flash-tt-model

## Resumen

Xylolabs/clairic-flash-tt-model es un paquete de despliegue, no un modelo nuevo: empaqueta el modelo base Cloudflare/clairic-flash, afinado y cuantizado, para su ejecución en hardware Tenstorrent Blackhole mediante el stack tt-model-manager, tensix-runner y tensix-kernels sobre ttnn 0.83.0. Lo publica Xylolabs, un proyecto comunitario independiente sin afiliación con Tenstorrent Inc.

El problema que resuelve es la portabilidad de un modelo textual a aceleradores Blackhole sin reescribir el Serving: el repositorio incluye manifiesto, scripts de instalación y una configuración de servidor HTTP compatible con la API de OpenAI, con pesos cargados desde el repositorio Xylolabs/clairic-flash-Tenstorrent-Tensix en formato bfp8-packed (11,44 GB). El modelo base original está disponible en Cloudflare/clairic-flash con licencia Apache 2.0.

Su relevancia es práctica: permite servir el modelo en un chip Blackhole P150 o en configuraciones de 2 y 4 chips (QuietBox 2 con p300c), con métricas publicadas de TTFT, throughput y energía por token. La ventana de servicio configurada es de 4224 tokens y max_num_seqs = 1, es decir, una sola petición simultánea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (deriva de Cloudflare/clairic-flash; transformador de texto no detallado en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4224 tokens en configuracion de servicio (max_model_len = 4224) |
| Tipos de cuantizacion | bfp8-packed (formato Tensix); no disponible otros formatos |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (scripts y manifiesto del bundle Apache 2.0; pesos sujetos a la licencia de Cloudflare/clairic-flash, apache-2.0) |
| Formato de pesos | bfp8-packed (directorio bfp8-packed/, 11,44 GB); no se ofrecen safetensors ni GGUF en este repositorio |
| Modelo base | Cloudflare/clairic-flash |
| Modelo afinado | si (finetune del modelo base, segun etiquetas) |
| Hardware objetivo | Tenstorrent Blackhole P150 (1 chip), p300 (2 chips) y p300x2 (4 chips) |
| Runtime | ttnn 0.83.0, tensix-runner, tensix-kernels (commits fijados en install.sh) |
| Servidor | HTTP compatible con OpenAI, peticion unica (max_num_seqs = 1) |
| Sistema operativo | Linux x86_64; TT-KMD >= 2.11 |
| Modo de razonamiento | desactivado por defecto (etiquetas think); se activa con chat_template_kwargs enable_thinking = true |

## Arquitectura y entrenamiento

La arquitectura del modelo base Cloudflare/clairic-flash no está detallada en la información disponible: ni el número de parámetros, ni la composición del corpus, ni si hubo entrenamiento con RLHF o DPO. Lo que sí se documenta es el proceso posterior: el modelo se traspasa a Tensix/Blackhole como un "tt-model", con pesos empaquetados en bfp8 (punto flotante de precisión reducida propio del bloque de propósito general de Tensix), y se ejecuta con kernels compilados por tensix-runner sobre ttnn 0.83.0.

La innovación técnica destacable del paquete es la pipeline de Serving sobre hardware no CUDA: servidor HTTP con plantilla de chat y soporte de tool calling, compilación de kernels TT-NN por longitud de prompt en caché `.tt-cache` en el primer arranque, y un modo de razonamiento opcional mediante plantilla de chat. Las métricas publicadas incluyen divergencia KL y precisión de verificación de respuestas en el repositorio de pesos (Xylolabs/clairic-flash-Tenstorrent-Tensix), lo que indica un proceso de validación numérica del ajuste bfp8 frente al original.

## Capacidades

- Generación de texto en pipeline text-generation, con plantilla de chat.
- Modo de razonamiento opcional: desactivado por defecto; se activa mediante chat_template_kwargs con enable_thinking igual a true (etiquetas think).
- Tool calling y function calling: verificado con `tt-model check --tools`; los argumentos de las llamadas a herramientas conservan sus tipos.
- Streaming: las respuestas en streaming mantienen listas y ocultan las cadenas de parada.
- Integración con agentes: el repositorio está diseñado para ser lanzado por un agente de código mediante un prompt de arranque (tt-model pull/serve).
- Capacidad multilingüe: no disponible.
- Visión, audio y multimodalidad: no disponibles en la información proporcionada.
- Ejecución escalable en 1, 2 o 4 chips Blackhole con la misma configuración de servicio.

## Casos de uso

- Inferencia local en la placa QuietBox 2: sirve clairic-flash como endpoint compatible con OpenAI en una estación de trabajo con 4 chips p300c; adecuado para consultas interactivas de un usuario con TTFT de 98,9 ms en la configuración p300x2.
- Validación de despliegue en Blackhole P150: pensado para desarrolladores que quieren probar el circuito completo (instalación, compilación de kernels, servicio y chequeo con herramientas) sobre un solo chip antes de escalar a 2 o 4 chips.
- Benchmark de eficiencia energética en hardware Tensix: las métricas de W y J/tok (de 74,6 W y 1,637 J/tok en P150 a 247,9 W y 2,273 J/tok en p300x2) sirven como referencia para estudios de coste por token en aceleradores no GPU.
- Automatización agéntica de código: el flujo de quickstart para agentes permite que un agente de programación instale, arranque y verifique el servicio; útil en entornos de CI reproducibles con Linux x86_64 y TT-KMD >= 2.11.
- Evaluación de cuantización bfp8 frente a los pesos originales: el repositorio de pesos publica divergencia KL y precisión de verificación de respuestas, lo que permite comparar calidad del ajuste de precisión reducida antes de sustituir un despliegue GPU.
- Pruebas de integración del propio stack tensix: al fijar commits de tensix-runner y tensix-kernels en install.sh, sirve para reproducir versiones exactas del parche de Inferencia cuando se actualiza ttnn.

## Benchmarks y rendimiento

Métricas publicadas en la model card (QuietBox 2, 4x Blackhole p300c, 180 W TDP, ttnn 0.83.0; ISL 512, OSL 128, 1 usuario):

| Perfil | Chips | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|
| p150 | 1 | 183,8 | 2.786,3 | 45,31 | 74,6 | 1,637 |
| p300 | 2 | 128,5 | 3.985,2 | 68,81 | 138,8 | 1,907 |
| p300x2 | 4 | 98,9 | 5.178,3 | 101,97 | 247,9 | 2,273 |

En el comentario del perfil se indica además la medición con d4096: 44,41 tok/s en p150, 66,67 en p300 y 100,40 en p300x2. No se han publicado resultados de benchmarks de calidad como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- Hardware mínimo: 1 chip Tenstorrent Blackhole P150 en Linux x86_64 con TT-KMD >= 2.11.
- Escalado: 2 chips (p300) o 4 chips (p300x2, QuietBox 2 con p300c de 180 W TDP).
- Memoria de pesos: 11,44 GB en bfp8-packed, cargados desde el repositorio Xylolabs/clairic-flash-Tenstorrent-Tensix.
- No cabe en GPU de consumo: la ejecución es exclusiva sobre Blackhole mediante ttnn; no hay pesos en GGUF ni safetensors en este repositorio para llama.cpp, Ollama o vLLM sobre CUDA.
- Opciones de despliegue: tt-model-manager (`tt-model pull` con --with-weights, `tt-model serve --port 20000`, `tt-model check`, `tt-model check --tools`, `tt-model stop`), servidor HTTP compatible con OpenAI, runtime ttnn 0.83.0, tensix-runner y tensix-kernels.
- Dependencia adicional: SFPI 7.96.0, instalado por install.sh en el venv del bundle si es necesario.
- Concurrencia: limitada a max_num_seqs = 1 y max_model_len = 4224.
- Latencia y throughput: según la tabla anterior, de 45,31 tok/s (1 chip) a 101,97 tok/s (4 chips) en generación, con TTFT de 183,8 a 98,9 ms.
- Primer arranque: compila kernels TT-NN por longitud de prompt en `.tt-cache`, por lo que la primera petición de un tamaño nuevo tiene coste de compilación.

## Comparativa con modelos similares

No hay modelos comparables documentados en la información disponible (no se ofrecen cifras de parámetros, contexto ni benchmarks de calidad del modelo base que permitan situarlo frente a alternativas).

| Aspecto | clairic-flash-tt-model | Cloudflare/clairic-flash (base) | Alternativas de texto en Blackhole |
|---|---|---|---|
| Licencia | apache-2.0 | apache-2.0 | no disponible |
| Formato | bfp8-packed para Tensix | no disponible | no disponible |
| Hardware | Blackhole P150 / p300 / p300x2 | no disponible | no disponible |
| Contexto de servicio | 4224 tokens | no disponible | no disponible |
| Rendimiento | 45-102 tok/s segun chips | no disponible | no disponible |

## Limitaciones y advertencias

- Una sola petición simultánea: max_num_seqs = 1 limita el uso en servidores con carga concurrente.
- Contexto efectivo de 4224 tokens en el servicio; no se documenta la longitud máxima nativa del modelo base.
- La cuantización bfp8-packed introduce error numérico frente a los pesos originales; el repositorio de pesos publica divergencia KL y precisión de verificación, pero no se ofrecen cifras en este repositorio.
- Requiere hardware específico (Blackhole), Linux x86_64, TT-KMD >= 2.11 y ttnn 0.83.0; no hay ruta documentada para ejecutarlo en GPU CUDA ni en CPU.
- Los kernels se compilan por longitud de prompt en el primer arranque, lo que añade latencia inicial y uso de disco en `.tt-cache`.
- Idiomas soportados no disponibles: no hay confirmación de cobertura multilingüe más allá de lo que herede el modelo base.
- Sesgos, riesgo de alucinación y comportamiento del modo de razonamiento no documentados en la información disponible; el modo de razonamiento está desactivado por defecto, lo que puede reducir la calidad en tareas de varios pasos si no se activa.
- Licencia: los scripts y el manifiesto del bundle son Apache 2.0 con copyright de Jiyong Youn (hletrd) y Xylolabs Inc.; los pesos se rigen por la licencia Apache 2.0 de Cloudflare/clairic-flash, por lo que conviene verificar el NOTICE al redistribuir.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clairic-flash-tt-model
- Modelo base: https://huggingface.co/Cloudflare/clairic-flash
- Pesos en formato Tensix: https://huggingface.co/Xylolabs/clairic-flash-Tenstorrent-Tensix
- Guía de ejecución en el Model Zoo: https://modelzoo.xylolabs.com/m/clairic-flash-tt-model/
- tt-model-manager (Tenstorrent): https://github.com/tenstorrent/tt-model-manager
- tensix-runner (Xylolabs): https://github.com/XylolabsInc/tensix-runner
- tensix-kernels (Xylolabs): https://github.com/XylolabsInc/tensix-kernels
- Repositorio del proyecto de cuantización bfp: https://github.com/XylolabsInc/tensix-bfp-gptq
- Nota: el único resultado de búsqueda web devuelto es ajeno al modelo (guía sobre limpieza de estanques); se descarta por no ser relevante.
