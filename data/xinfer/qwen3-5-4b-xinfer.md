# Xinfer/Qwen3.5-4B-Xinfer

## Resumen

Qwen3.5-4B-Xinfer es un artefacto pre-cuantizado y empaquetado en formato nativo `.xinfer` v1 del modelo Qwen/Qwen3.5-4B, publicado por Xinfer. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión optimizada del modelo base de Qwen (4B parámetros, multimodal) para ejecutarse en GPUs NVIDIA Blackwell de 8 GB de VRAM mediante una receta mixta Q4/Q5/Q8. El paquete incluye los pesos de texto, visión y decodificación especulativa MTP (multi-token prediction) en un único fichero de 3,53 GiB.

El problema que resuelve es la ejecución de un modelo multimodal de 4B en hardware de consumo con 8 GB de VRAM (RTX 5060, 5060 Ti, 5070 Laptop, 5080), un escenario donde el modelo original en precisión completa no cabría. Para ello emplea cuantización mixta por capas, caché KV en NVFP4, atención con CUDA Graphs y decodificación especulativa MTP con 3 tokens de borrador, alcanzando entre 408 y 455 tok/s de decode con una tasa de aceptación MTP del 73,9 % en una RTX 5080 bajo un presupuesto de memoria de 7168 MiB.

Es relevante ahora porque demuestra la viabilidad de servir modelos multimodales de 4B con contexto de 32K tokens y visión activada en tarjetas de 8 GB, algo que hasta hace poco requería GPUs de 16-24 GB. El runtime Xinfer (construido sobre Neroued/ninfer) es específico de este formato y plataforma, lo que limita su portabilidad frente a GGUF o safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la del Qwen/Qwen3.5-4B base; texto + visión + MTP) |
| Parametros totales | 4B (modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32768 tokens (preset recomendado `--max-context 32768`) |
| Tipos de cuantizacion | Mixta Q4/Q5/Q8 por capas (receta `qwen3_5_4b_8gb`); caché KV en NVFP4; estado lineal en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.xinfer` v1 (fichero único empaquetado, 3.790.479.360 bytes) |

## Arquitectura y entrenamiento

El artefacto no aporta entrenamiento propio: es una conversión del modelo base Qwen/Qwen3.5-4B, que conserva su arquitectura transformer multimodal con torre de visión y cabezas de predicción multi-token (MTP) para decodificación especulativa. La receta de conversión `qwen3_5_4b_8gb` aplica cuantización mixta Q4/Q5/Q8 distribuida por capas, con el objetivo de mantener la calidad en las capas sensibles mientras se comprime el resto para caber en 8 GB de VRAM.

La innovación técnica está en el runtime: CUDA Graphs para reducir overhead de lanzamiento, caché KV en NVFP4 que permite entre aproximadamente 182K y 276K tokens de caché en el presupuesto de 8 GB, decodificación especulativa MTP con 3 tokens de borrador y una tasa de aceptación del 73,9 %, y soporte de reutilización de prefijo (`--prefix-reuse`). No se dispone de información sobre el dataset de entrenamiento del modelo base, número de tokens, ni si hubo RLHF o DPO, ya que la model card no lo detalla.

## Capacidades

- Generación de texto y razonamiento (heredadas del modelo base Qwen3.5-4B).
- Procesamiento de imagen y texto (`image-text-to-text`): la torre de visión está incluida en el paquete y se activa con `--vision`.
- Decodificación especulativa MTP con 3 tokens de borrador, que acelera la generación entre 408 y 455 tok/s en RTX 5080.
- Servidor compatible con la API de OpenAI mediante `xinfer-serve.exe`, lo que facilita la integración con clientes existentes.
- Reutilización de prefijo (`--prefix-reuse`) para conversaciones multi-turno y prompts repetidos.
- Soporte de contexto largo de hasta 32768 tokens con caché KV en NVFP4.
- Capacidades de tool calling, agentes o multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal local en estaciones de trabajo con GPU de 8 GB: el paquete permite procesar imágenes y texto en una RTX 5060 o 5080 sin salir a la nube, gracias a la torre de visión incluida y al presupuesto de memoria ajustado.
- Servidor de inferencia compatible con OpenAI para prototipos: `xinfer-serve.exe` expone un endpoint HTTP que puede conectarse a clientes que hablan la API de OpenAI, útil para desarrollar aplicaciones sin reescribir integraciones.
- Chat multi-turno con contexto largo: los 32768 tokens de contexto y la reutilización de prefijo permiten mantener conversaciones extensas o procesar documentos largos sin recomputar el prefijo en cada turno.
- Procesamiento de documentos escaneados con OCR asistido: combinando visión y texto, el modelo puede describir o extraer información de imágenes y capturas en un flujo local.
- Generación de texto acelerada en hardware de consumo: la decodificación MTP con 73,9 % de aceptación ofrece entre 408 y 455 tok/s, adecuada para aplicaciones interactivas donde la latencia percibida importa.
- Despliegue en portátiles con GPU Blackwell (RTX 5070 Laptop): el requisito de 8 GB de VRAM y 8 GB de RAM de sistema hace viable ejecutar el modelo en equipos portátiles de gama alta sin GPU dedicada de escritorio.
- Evaluación comparativa de cuantización mixta: investigadores pueden medir la degradación de calidad de la receta Q4/Q5/Q8 frente al modelo base en tareas de visión y texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son de inferencia en RTX 5080 bajo presupuesto de 7168 MiB:

| Metrica | Valor |
|---|---|
| Throughput de decode | 408–455 tok/s |
| Tasa de aceptación MTP | 73,9 % |
| Tokens de caché KV (NVFP4) | ~182K–276K |
| Pesos en GPU (texto + MTP) | 3,15 GiB |
| Pesos en GPU (con visión) | 3,35 GiB |
| Tamano de descarga (fichero único) | 3,53 GiB |

## Requisitos de hardware

- VRAM estimada: 8 GB mínimo (verificado bajo presupuesto de 7168 MiB en RTX 5080); los pesos ocupan 3,15 GiB sin visión y 3,35 GiB con visión, dejando el resto para caché KV NVFP4 y overhead.
- GPU recomendadas: NVIDIA Blackwell `sm_120` exclusivamente; RTX 5060, 5060 Ti, 5070 Laptop y 5080. No es compatible con arquitecturas anteriores (Ada, Ampere) según la model card.
- Cabe en GPU de consumo: sí, en las Blackwell de 8 GB o más indicadas.
- RAM de sistema: 8 GB o más.
- Almacenamiento: aproximadamente 3,8 GB libres.
- Sistema operativo: Windows 11 x64; runtime Xinfer (`xinfer.exe`, `xinfer-serve.exe`, `xinfer-swap.exe`).
- Opciones de despliegue: únicamente el runtime Xinfer; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato `.xinfer` no es compatible con ellos.
- Latencia y throughput: 408–455 tok/s de decode con MTP=3 en RTX 5080; no se proporcionan datos para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware | Notas |
|---|---|---|---|---|---|---|
| Qwen3.5-4B-Xinfer | 4B | 32768 | `.xinfer` v1 | Apache-2.0 | Blackwell 8 GB | Cuantización mixta Q4/Q5/Q8, MTP, visión |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | safetensors | Apache-2.0 | GPU de mayor VRAM | Modelo original sin cuantizar |
| Alternativas GGUF de 4B | 4B | variable | GGUF | según modelo | CPU/GPU variadas | Mayor portabilidad, sin MTP ni visión empaquetada necesariamente |

No se dispone de datos de benchmarks que permitan comparar calidad frente a otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Compatibilidad restringida a GPUs NVIDIA Blackwell `sm_120`; no funciona en arquitecturas anteriores ni en hardware AMD o Apple.
- El formato `.xinfer` es propietario del runtime Xinfer y no es portable a vLLM, llama.cpp, Ollama o TGI, lo que limita la integración en infraestructuras existentes.
- El runtime solo se distribuye para Windows 11 x64 según la model card.
- La cuantización mixta Q4/Q5/Q8 puede degradar la calidad frente al modelo base en tareas sensibles; no se publican benchmarks que cuantifiquen esa pérdida.
- No se dispone de información sobre sesgos, riesgo de alucinación ni idiomas soportados más allá de lo que herede el modelo base.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base Qwen/Qwen3.5-4B para uso comercial.
- El contexto máximo recomendado es de 32768 tokens; superarlo puede agotar el presupuesto de memoria de 8 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xinfer/Qwen3.5-4B-Xinfer
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Runtime Xinfer: https://github.com/Judge-M/Xinfer
- Runtime base ninfer: https://github.com/Neroued/ninfer
