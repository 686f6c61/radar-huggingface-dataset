# Rin1101/Qwen4-35B-A3B-ReBF

## Resumen

Qwen4-35B-A3B-ReBF es un paquete de pesos del modelo Qwen/Qwen4-35B-A3B (una arquitectura Mixture-of-Experts de 35.000 millones de parametros totales y 3.000 millones activos) re-codificado en un formato propietario llamado ReBF, desarrollado por Rin1101. El objetivo del proyecto no es mejorar el modelo ni cuantizarlo, sino reducir su huella de memoria sin perder un solo bit de precision: los pesos BF16 originales (113,65 GB) se almacenan comprimidos sin perdida y el motor de ejecucion lee los expertos desde disco a medida que cada token los necesita.

La relevancia del proyecto reside en la demostracion de que un MoE de 113,65 GB en BF16 puede ejecutarse en un Mac mini de 16 GB de RAM sin cuantizacion, sin destilacion y sin eliminar expertos, con una relacion de 7,1x entre tamano del modelo y memoria fisica. El paquete es solo de pesos: el motor para Apple Silicon, el convertidor y el soporte en Ollama, LM Studio o llama.cpp no estan disponibles todavia, por lo que hoy no es directamente ejecutable por el usuario final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (qwen4_moe) sobre transformer; formato de empaquetado ReBF |
| Parametros totales | 35.000 millones (segun nombre del modelo base) |
| Parametros activos | 3.000 millones (segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ninguna: pesos BF16 sin perdida (re-codificacion ReBF, no cuantizacion) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors empaquetados en formato ReBF (no GGUF, no compatible con mlx-lm ni transformers estandar) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen4-35B-A3B, un Mixture-of-Experts de Qwen con 35.000 millones de parametros totales y 3.000 millones activos por token. Rin1101 no ha entrenado ni ajustado el modelo: el paquete contiene los pesos BF16 originales re-codificados sin perdida en el formato ReBF. La comprobacion de conformidad verifico las 30.720 matrices de expertos contra los bytes originales, bit a bit.

La innovacion tecnica del paquete ReBF es doble: por un lado, un esquema de compresion sin perdida de los pesos BF16; por otro, un motor de ejecucion que explota la dispersidad natural de un MoE (cada token activa solo una fraccion de los expertos) para mantener en memoria solo los expertos necesarios y leer el resto desde disco. En modo exacto, los logits son identicos a los de mlx-lm estandar en 360 de 360 pasos. El paquete incluye tambien `aux.safetensors` con la parte de vision del modelo original, aunque el motor no la carga.

## Capacidades

- Generacion de texto en modo chat y completado, con razonamiento previo a la respuesta (etiquetas think) expuesto por separado en la API (`thinking` o `reasoning_content`).
- Capacidad multimodal en el modelo original (acepta imagenes), aunque el motor ReBF no carga esa parte.
- API compatible con Ollama y con la API de chat de OpenAI a traves del servidor incluido en el repositorio ReBF.
- Ejecucion con presupuesto de memoria configurable (`--memory-gb`) y dos modos: exacto (identico a mlx-lm) y rapido (puede divergir en tokens casi empatados).
- No soporta tool calling, function calling ni capacidades de agente documentadas en la informacion disponible.
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre compresion sin perdida de pesos: el paquete permite reproducir la verificacion bit a bit de 30.720 matrices de expertos y comparar logits contra mlx-lm estandar, sirviendo como banco de pruebas para tecnicas de empaquetado de MoE.
- Ejecucion de modelos de gran tamano en hardware de memoria limitada: con un presupuesto de 9,5 GB en un Mac mini de 16 GB se obtienen 3,38 tokens/s en modo exacto sin swap, lo que permite experimentar con un MoE de 113,65 GB en equipos de consumo.
- Servidor local compatible con OpenAI: el script `serve.py` expone la API de chat de OpenAI y la de Ollama en el puerto 11434, de modo que aplicaciones existentes escritas para Ollama pueden apuntarse a esa direccion sin cambios de codigo.
- Evaluacion de latencia y throughput en Apple Silicon: los datos medidos (3,38 a 22 tokens/s segun maquina y modo) permiten planificar despliegues locales y comparar el coste de leer 109 expertos por token desde disco.
- Estudio de arquitecturas MoE en produccion: al no modificar el router ni eliminar expertos, el paquete sirve para analizar el comportamiento real de un MoE completo (activacion de expertos, presion de memoria, trafico de disco) sin sesgo de cuantizacion.
- Base para desarrollos de motores de inferencia: el repositorio ReBF incluye `conformance.py`, `run_resident.py`, `serve.py` y `bench.py`, utiles como referencia para implementar motores que computen sobre pesos empaquetados y lean expertos bajo demanda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son mediciones de velocidad de generacion del paquete ReBF:

| Maquina | Presupuesto de memoria | Modo exacto | Modo rapido | Expertos leidos de disco por token |
|---|---|---|---|---|
| Apple M6, 16 GB (Mac mini) | 9,5 GB | 3,38 tok/s | 3,80 tok/s | 109 |
| Apple M5 Pro, 64 GB | 10 GB | 6,99 tok/s | 8,02 tok/s | no disponible |

Medicion con ocho prompts de 160 tokens cada uno, siempre el token mas probable, el 2026-12-11. En el Mac mini de 16 GB, 990 muestras a una por segundo mostraron presion de memoria siempre en "normal", sin paginas enviadas a swap y con el proceso del modelo por debajo de 9,3 GB. En un portatil de 64 GB se alcanzan de 7 a 22 tokens/s segun memoria y modo. En modo exacto, los logits coinciden con mlx-lm estandar en 360 de 360 pasos.

## Requisitos de hardware

- VRAM/RAM estimada: el paquete completo ocupa 94,4 GB en disco (113,65 GB de pesos BF16 originales); en ejecucion el presupuesto de memoria es configurable, con 9,5 GB probados en un Mac mini de 16 GB y 10 GB en un portatil de 64 GB.
- GPU recomendadas: Apple Silicon (M6, M5 Pro en las mediciones). La vista previa ReBF-CUDA para NVIDIA existe pero solo ejecuta Qwen3-Next-80B-A3B-Instruct-ReBF, no este modelo.
- Cabe en GPU de consumo: si, en Apple Silicon de 16 GB o mas con el motor ReBF; no hay soporte para RTX 4090 ni otras GPU de consumo en la informacion disponible.
- Opciones de despliegue: motor ReBF para Apple Silicon (no disponible aun), servidor compatible con Ollama y OpenAI incluido en el repositorio ReBF. No es compatible con vLLM, llama.cpp, Ollama (`ollama create`), LM Studio, mlx-lm estandar ni transformers.
- Latencia y throughput: 3,38 tok/s (exacto) y 3,80 tok/s (rapido) en Mac mini M6 de 16 GB; 6,99 y 8,02 tok/s en M5 Pro de 64 GB con presupuesto de 10 GB; hasta 22 tok/s en portatil de 64 GB segun memoria y modo.
- Disco: 95 GB necesarios para descargar el paquete y el repositorio ReBF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ReBF | 35B totales / 3B activos | no disponible | ReBF (BF16 sin perdida) | Apache-2.0 | Motor Apple Silicon no disponible aun |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | safetensors BF16 | Apache-2.0 | Disponible; requiere ~113,65 GB de memoria o cuantizacion |
| Qwen3-Next-80B-A3B-Instruct-ReBF | 80B totales / 3B activos | no disponible | ReBF | no disponible | Vista previa ReBF-CUDA para NVIDIA |

La diferencia clave frente al original es el requisito de memoria: el paquete ReBF ejecuta los mismos pesos BF16 en 9,5 GB de RAM frente a los 113,65 GB del modelo sin empaquetar, a costa de velocidades de 3 a 22 tokens/s y de depender de un motor propietario no publicado.

## Limitaciones y advertencias

- El motor ReBF para Apple Silicon, el convertidor y el soporte CUDA para este modelo no estan disponibles: el repositorio es solo un paquete de pesos y no puede ejecutarse hoy.
- No es compatible con Ollama (`ollama create`), LM Studio, llama.cpp, mlx-lm estandar ni transformers; requiere el motor ReBF.
- El modo rapido puede divergir del texto de mlx-lm estandar cuando dos tokens estan casi empatados; solo el modo exacto garantiza identidad bit a bit.
- El modelo escribe su razonamiento antes de la respuesta: con limites de tokens cortos la salida puede ser solo razonamiento; se recomienda `-n 600` o similar.
- La parte de vision del modelo original esta en el paquete pero el motor no la carga: el uso efectivo es solo texto.
- Sesgos conocidos y riesgo de alucinacion: no disponible en la informacion proporcionada; al no haberse entrenado ni ajustado, hereda los del modelo Qwen original.
- Idiomas soportados: no disponible.
- Licencia Apache-2.0, igual que el original, sin restricciones adicionales conocidas para uso comercial.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM; los datos de tamano provienen de la model card (113,65 GB de pesos BF16).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Rin1101/Qwen4-35B-A3B-ReBF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Vista previa ReBF-CUDA: https://huggingface.co/Rin1101/ReBF-CUDA
- Otro paquete ReBF: https://huggingface.co/Rin1101/Qwen3-Next-80B-A3B-Instruct-ReBF
- Repositorio ReBF (motor y scripts): https://huggingface.co/Rin1101/ReBF
