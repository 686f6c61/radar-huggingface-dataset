# root4k/DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.625bpw

## Resumen

DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.625bpw es una cuantización de muy baja precisión (1,625 bits por peso) del modelo DeepSeek-V4.1-Flash-1214, desarrollada por el usuario root4k y publicada en Hugging Face. El modelo base, de tipo mixture-of-experts (MoE) con capacidades de visión, se redistribuye en formato safetensors compatible con el runtime Sushi, un motor de inferencia basado en Zig y Metal orientado a Apple Silicon.

La ficha técnica no documenta datos explícitos del modelo base más allá de su arquitectura MoE y su naturaleza multimodal (image-text-to-text), pero el repositorio pesa 325,3 GB y su tamaño está pensado para ejecutarse en un Mac Studio de 128 GiB de memoria unificada. El objetivo principal es hacer viable un modelo MoE de escala muy grande en hardware de consumo de gama alta, sacrificando precisión de pesos para encajar en la memoria disponible.

Es relevante por varias razones: combina cuantización agresiva (1,625 bpw), un runtime especializado (Sushi) y un stack de despliegue de servidor (llama-swap) con una API compatible con OpenAI, todo bajo licencia MIT. La configuración recomendada por el autor incluye ventana de contexto de 1.048.576 tokens, salida máxima de 262.144 tokens y caché de prefijos en disco de 32 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) multimodal, tipo deepseek_v41 |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (configuración recomendada por el autor) |
| Tipos de cuantización | STQ a 1,625 bits por peso (bpw); fp8 en el modelo base |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (runtime Sushi, Apple Silicon / Metal) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 emplea una arquitectura Mixture-of-Experts (MoE) multimodal, según las etiquetas del repositorio (`deepseek_v41`, `mixture-of-experts`, `vision`, `image-text-to-text`). No se dispone de información pública en esta ficha sobre el número total de parámetros, parámetros activos, composición del dataset de entrenamiento, volumen de tokens o si se empleó RLHF o DPO.

La cuantización STQ (Sushi Token Quantization) reduce los pesos a 1,625 bits por parámetro, un nivel extremadamente bajo que requiere un runtime especializado para decodificação eficiente en Apple Silicon con Metal. El autor recomienda además el uso de `--mtp` (multi-token prediction, típicamente asociado a decodificación especulativa) y `--engram-cache-rows 256K` para cachear patrones de embeddings o n-gramas. La configuración de despliegue incluye interleaving adaptativo (`SUSHI_ADAPTIVE_INTERLEAVE=1`) y facturación concurrente limitada (`SUSHI_BILL_CONCURRENT=1`).

## Capacidades

- Generación de texto y razonamiento conversacional (pipeline `image-text-to-text`).
- Procesamiento de imágenes: soporte de visión y entrada multimodal (flags `vision` e `image-text-to-text`).
- Soporte de inferencia con `--vision` en el servidor Sushi.
- Multi-token prediction (flag `--mtp`), orientado a acelerar la generación.
- Despliegue como API compatible con OpenAI a través de llama-swap (`/v1`, autenticación por API key).
- Soporte de contexto muy largo: 1.048.576 tokens de ventana configurada.
- Capacidad de concurrencia limitada a 4 peticiones simultáneas (`concurrencyLimit: 4`).
- Gestión de caché de prefijos en memoria (256 MB) y en disco (32 GB).
- No se describe capacidades de tool calling, function calling, agentes o modo think en la documentación disponible; no disponible.

## Casos de uso

- Asistente multimodal en estación de trabajo local: con una ventana de 1.048.576 tokens y soporte de visión, el modelo permite mantener conversaciones exploratorias con documentos e imágenes extensos sin fragmentar el contexto.
- Análisis de documentos largos (informes, código, expedientes) en local: la caché de prefijos en disco de 32 GB permite reutilizar prefijos entre consultas, reduciendo el coste de prefill en escenarios de preguntas y respuestas repetidas sobre el mismo corpus.
- Prototipado de aplicaciones con API OpenAI: el stack llama-swap expone un endpoint `/v1` compatible, de modo que aplicaciones escritas para OpenAI pueden apuntar a `http://127.0.0.1:1234/v1` con autenticación por clave.
- Investigación en cuantización extrema: la combinación STQ a 1,625 bpw más runtime Metal sobre Apple Silicon sirve como banco de pruebas para estudiar la degradación de calidad a baja precisión.
- Evaluación de modelos MoE en hardware de consumo de gama alta: el paquete permite ejecutar un modelo base de gran escala en un Mac Studio de 128 GiB sin GPU discreta, útil para comparativas de latencia y consumo energético.
- Servicio multi-usuario en LAN confiable: con `concurrencyLimit: 4` y un proxy llama-swap, un pequeño equipo puede compartir el modelo en una red local (el autor recomienda usar `0.0.0.0` únicamente en LAN de confianza).
- Pipeline de inferencia local para desarrolladores de Apple Silicon: permite validar prompts, salidas y flujos multi-turno antes de migrar a un proveedor en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Memoria unificada: el autor especifica que el despliegue está pensado para un Mac Studio de 128 GiB; el límite de memoria cableada de Metal se fija en `iogpu.wired_limit_mb=125000` (122,07 GiB) con `vm.global_user_wire_limit` y `vm.user_wire_limit` a 131 072 000 000 bytes.
- VRAM estimada: no disponible de forma cuantitativa; el repositorio ocupa 325,3 GB en disco y la configuración sugiere `--memory-budget-gb 121.3`.
- GPU recomendadas: Apple Silicon con Metal (Mac Studio 128 GiB). No se documenta soporte para NVIDIA/A100/H100 ni para RTX 4090 en la información disponible.
- ¿Cabe en GPU de consumo? No hay datos que permitan afirmarlo. El único hardware de referencia documentado es un Mac Studio de 128 GiB; en GPUs de consumo típicas (24 GB) no sería viable con la configuración descrita.
- Opciones de despliegue: Sushi (compilado con Zig 0.17.1 y Metal) expuesto mediante llama-swap como proxy compatible con OpenAI. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la model card.
- Latencia y throughput: no disponible.
- Almacenamiento: se requieren 400 GB libres en un SSD rápido; el repositorio ocupa 325,3 GB.
- Otros requisitos: Xcode con Metal, Zig 0.17.1, `hf` CLI, `llama-swap` instalado vía `brew`.
- Nota operativa: los parámetros `sysctl` se reinician tras cada reinicio del sistema; hay que reaplicarlos antes de arrancar la inferencia y detener la inferencia primero.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| root4k/DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.625bpw | no disponible | 1.048.576 tokens (config. recomendada) | MIT | Hugging Face, 40 descargas | Cuantización STQ 1,625 bpw, runtime Sushi/Metal, 325,3 GB |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible en esta ficha | Hugging Face (modelo base) | Modelo base no cuantizado; referencia para la cuantización |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible | No se han identificado variantes alternativas en la información consultada |
| Otras alternativas de la categoría | no disponible | no disponible | no disponible | no disponible | No hay información suficiente para una comparativa con modelos similares |

## Limitaciones y advertencias

- La cuantización a 1,625 bits por peso es extremadamente agresiva; se espera degradación de calidad frente al modelo base, aunque no se han publicado métricas que la cuantifiquen.
- No hay resultados de benchmarks publicados en la información disponible; es necesario evaluar el modelo en el dominio objetivo antes de usarlo en producción.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no cuantificado en la información disponible; probablemente elevado en contextos de razonamiento largo por la baja precisión de los pesos.
- Idiomas soportados: no disponible.
- La licencia MIT permite uso comercial, pero conviene verificar que el modelo base (`deepseek-ai/DeepSeek-V4.1-Flash-1214`) tenga una licencia compatible; no se documenta su licencia en esta ficha.
- El despliegue requiere hardware muy específico: Mac Studio de 128 GiB, Xcode con Metal y Zig 0.17.1; no hay soporte documentado para CUDA ni para GPUs de consumo estándar.
- El límite de memoria cableada de Metal (125 000 MiB) deja poco margen para macOS; el sistema puede sufrir presión de memoria si se arrancan otros procesos con intensidad.
- El ajuste `iogpu.wired_limit_mb` y los límites de `vm.*` se reinician tras cada reinicio del sistema y deben reaplicarse manualmente.
- Exponer el endpoint en `0.0.0.0` solo es seguro en una LAN de confianza; para acceso local se recomienda `127.0.0.1`.
- La autenticación de llama-swap se gestiona con una API key generada aleatoriamente (32 bytes hex); sin ella el endpoint queda abierto en el puerto configurado.
- El modelo se sirve con `concurrencyLimit: 4` y `SUSHI_BILL_CONCURRENT=1`; el rendimiento bajo concurrencia real no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/root4k/DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.625bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio del runtime Sushi: https://codeberg.org/enetx/sushi
- llama-swap: https://github.com/mostlygeek/llama-swap
