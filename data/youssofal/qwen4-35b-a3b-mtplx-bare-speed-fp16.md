# Youssofal/Qwen4-35B-A3B-MTPLX-Bare-Speed-FP16

## Resumen

Qwen4-35B-A3B-MTPLX-Bare-Speed-FP16 es un empaquetado cuantizado del modelo Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parámetros con 3.000 millones activos por token. Lo publica el usuario Youssofal dentro del proyecto MTPLX, orientado a ejecutar modelos localmente en Macs con Apple Silicon (M1 y M2). Mantiene la torre de visión en FP16 y aplica cuantización 4 bits a los expertos, con 8 bits en tres capas sensibles, atención, routers, expertos compartidos y salida.

El paquete ocupa 35,72 GB en disco y está pensado para equipos con 64 GB de memoria unificada o más, donde consume aproximadamente 24 GiB. Incluye la tabla n-gram de 20.000 millones de parámetros y la cabeza de borrador del modelo base, lo que permite decodificación especulativa mediante predicción multi-token (MTP) y reduce la latencia de generación. Su relevancia radica en ofrecer una ventana de contexto de 1 millón de tokens, capacidades de visión, llamada a herramientas y código en un entorno local macOS sin GPU dedicada.

La ficha corresponde a un artefacto derivado, no al modelo original: la calidad se reporta como divergencia KL frente al BF16 original, con un valor medio de 0,0379 y un 93,4 % de coincidencia en el primer token más probable sobre textos de más de 12.000 tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (basado en Qwen4-35B-A3B), con cabeza de borrador MTP |
| Parámetros totales | 35.000 millones (reportado por el autor; recuento sin verificar) |
| Parámetros activos | 3.000 millones |
| Longitud de contexto | 1.000.000 de tokens |
| Tipos de cuantización | Expertos 4-bit (Hadamard + GPTQ + destilación aware de cuantización); capas 8, 11 y 28 a 8-bit; atención, routers, expertos compartidos y salida a 8-bit; tabla de palabras 6-bit; torre de visión FP16; tabla n-gram 4-bit |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería mtplx, entorno MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos por token, complementado con una tabla n-gram de 20.000 millones de parámetros y una cabeza de borrador propia para predicción multi-token. Esta combinación habilita decodificación especulativa y reduce el número de pasos de decodificación por token emitido. El contexto alcanza 1 millón de tokens.

Este paquete concreto no se entrena desde cero: se cuantiza a partir de Qwen/Qwen4-35B-A3B. Los expertos se rotan con una transformada de Hadamard en bloques de 32 para repartir valores atípicos antes de redondear a una tabla de 4 bits ajustada con GPTQ y destilación aware de cuantización. Tres capas especialmente sensibles (8, 11 y 28) y los expertos compartidos, atención, routers y salida permanecen en 8 bits; la tabla de palabras queda en 6 bits y la torre de visión (333 tensores) se conserva en FP16 a partir del original. La tabla n-gram, en 4 bits, ocupa 12,80 GB del total y permanece en SSD hasta 128 GB de memoria, pasando a memoria a partir de 192 GB. No se dispone de datos sobre el número de tokens de entrenamiento del modelo base, composición del dataset ni métodos de alineación como RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento conversacional.
- Generación de código y asistencia de programación, con soporte para agentes de codificación (Claude Code, Codex, OpenCode, Pi y Hermes).
- Capacidad de visión: entrada de imagen y texto (pipeline image-text-to-text) con torre visual en FP16.
- Llamada a herramientas y funciones (tool calling).
- Flujos de agente con razonamiento multi-paso.
- Ventana de contexto de hasta 1 millón de tokens, adecuada para repositorios, documentos extensos y sesiones largas de más de 32.000 tokens.
- Decodificación especulativa mediante predicción multi-token (MTP) con cabeza de borrador.
- Capacidades multilingües: no disponible.

## Casos de uso

- Programación asistida en local: el modelo se integra mediante `mtplx start claude-code --model ...` o exponiendo una API compatible con OpenAI y Anthropic en `127.0.0.1:8000`, lo que permite conectarlo a IDE, terminales o agentes de código sin depender de la nube.
- Sesiones largas de agentes de codificación: con contexto de 1 millón de tokens y 32.000 tokens de sesión reales medidos en los datos de calidad, puede mantener estado de un repositorio completo o de una conversación extensa sin truncar el historial.
- Análisis de documentos extensos en local: el contexto de 1 millón de tokens permite resumir, buscar y responder preguntas sobre contratos, informes o libros completos en Macs con 64 GB de memoria unificada o más.
- Asistencia con entrada visual: al conservar la torre de visión en FP16, puede describir capturas de pantalla, diagramas o documentos escaneados en local dentro de flujos de automatización de escritorio.
- Privacidad y cumplimiento: al ejecutarse en Apple Silicon sin salida a red externa, encaja en escenarios con datos sensibles (código propietario, documentos médicos o legales) donde no se permite enviar contenido a APIs de terceros.
- Prototipado de agentes con tool calling: la API local compatible con OpenAI simplifica cambiar el backend de pruebas a producción y validar flujos multi-paso con llamadas a funciones.
- Automatización de desarrollo en CI local o escritorio: la combinación de cuantización 4-bit, MTP y el tamaño de 35,72 GB permite servir el modelo en un MacBook Pro o Mac Studio para revisiones de código, generación de pruebas o documentación técnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

Se publican, en cambio, métricas de fidelidad frente al original BF16 y de velocidad de inferencia:

| Métrica | Bare Speed FP16 (este paquete) | Optimized Speed FP16 | Optimized Quality FP16 |
|---|---:|---:|---:|
| Descarga | 35,72 GB | 38,32 GB | 52,22 GB |
| Cuantización de expertos | 4-bit | 4-bit, 19 capas a 8-bit | 8-bit |
| Divergencia KL media | 0,0379 | 0,0328 | 0,0211 |
| Coincidencia top-1 | 93,4 % | 93,8 % | 95,2 % |
| KL media en chats de código | 0,0182 | 0,0158 | 0,0094 |

Velocidad reportada por el autor (Optimized Speed FP16 en M5 Max usando la ruta de código de un M1 Max, MTPLX 3.1.0 frente a 3.2.0):

| Prueba | MTPLX 3.1.0 | MTPLX 3.2.0 |
|---|---:|---:|
| Escritura en chat (tokens/s) | 62 | 90 |
| Código corto (tokens/s) | 92 | 144 |
| Lectura de prompt de 30.000 tokens (tokens/s) | 746 | 1.035 |
| Primer token tras ese prompt (s) | 40,9 | 29,5 |

Con MTPLX 3.0.0 en chips M5, el paquete alcanzó 202,8 tokens/s (M5 Max) y 273,9 tokens/s (M5 Ultra). No hay mediciones reales publicadas para M1 o M2.

## Requisitos de hardware

- Memoria: equipos Apple Silicon con 64 GB de memoria unificada o más; en ejecución consume aproximadamente 24 GiB. En Macs de 32 GB el paquete arranca pero solo deja espacio para unos 4.000 tokens de contexto.
- Descarga: 35,72 GB en disco; la tabla n-gram de 12,80 GB permanece en SSD hasta 128 GB de memoria y pasa a memoria a partir de 192 GB.
- GPU recomendadas: chips M1 y M2 (M1 Max, M1 Ultra, M2 Max, M2 Ultra) con macOS 14 o posterior. El autor advierte de que no existe un Mac M1/M2 con el rango de 36 a 47 GB de memoria para el paquete no-FP16, y que en M3/M4/M5 corresponde la variante sin FP16.
- Cabe en GPU de consumo: sí, en Apple Silicon con 64 GB o más de memoria unificada; no está orientado a GPUs NVIDIA.
- Despliegue: aplicación MTPLX (mtplx.com), `mtplx start` o `mtplx serve` (API compatible con OpenAI y Anthropic en 127.0.0.1:8000), instalación con Homebrew (`brew install youssofal/mtplx/mtplx`) o `pip install mtplx`. Requiere MTPLX 3.0 o posterior.
- Latencia y throughput: no hay mediciones en M1/M2. Referencias del autor en M5: 62-90 tokens/s en chat, 92-144 tokens/s en código corto, 746-1.035 tokens/s leyendo un prompt de 30.000 tokens y 29,5-40,9 segundos hasta el primer token tras ese prompt.
- Muestreo por defecto: temperatura 1,0, top-p 0,95, top-k 20.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Plataforma | Fidelidad / notas |
|---|---|---|---:|---|---|
| Qwen4-35B-A3B-MTPLX-Bare-Speed-FP16 (este) | 35B totales, 3B activos | 1M tokens | apache-2.0 | MLX / Apple Silicon (M1, M2) | KL media 0,0379; top-1 93,4 %; 35,72 GB |
| MTPLX-Optimized-Speed-FP16 | 35B totales, 3B activos | 1M tokens | apache-2.0 | MLX / Apple Silicon (M1, M2) | KL media 0,0328; top-1 93,8 %; 38,32 GB |
| MTPLX-Optimized-Quality-FP16 | 35B totales, 3B activos | 1M tokens | apache-2.0 | MLX / Apple Silicon (M1, M2) | KL media 0,0211; top-1 95,2 %; 52,22 GB |
| Inkling 2 Mini MTPLX Bare Speed FP16 | no disponible | no disponible | no disponible | MLX / Apple Silicon | Modelo menor recomendado para Macs de 32 GB |

No se dispone de datos de modelos comparables fuera de la familia MTPLX en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros figura como no verificado en la información de Hugging Face; no conviene inferir tamaño de pesos ni VRAM a partir de él.
- Riesgo de alucinación inherente a un modelo de lenguaje de 35B, agravado por la cuantización 4-bit de los expertos (KL media 0,0379 frente al original BF16).
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingüe fuera de los idiomas del modelo base.
- En Macs de 32 GB el modelo arranca pero solo deja unos 4.000 tokens de contexto; no es apto para uso real en ese rango.
- No hay mediciones de velocidad en M1 ni en M2: las cifras publicadas provienen de M5 y de la ruta de código de un M1 Max.
- Las mediciones de calidad en chats de código de este paquete se hicieron antes de que tres capas más pasaran de 4 a 8 bits, y se realizaron sobre gemelos en BF16 con los mismos pesos comprimidos.
- El autor señala que algunos motores redondean la caché KV a 8 o 4 bits por defecto y las activaciones a 8 bits en Macs recientes; MTPLX no lo hace por defecto, pero conviene verificarlo en otros motores.
- La ejecución está atada al ecosistema MTPLX/MLX y a macOS 14 o posterior; no hay pesos GGUF ni soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- En Macs con menos de 128 GB de memoria, la tabla n-gram de 12,80 GB reside en SSD, lo que puede penalizar la latencia en discos lentos.
- Licencia apache-2.0 heredada del modelo base: permite uso comercial, pero deben respetarse las condiciones del proyecto Qwen4 original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Bare-Speed-FP16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Optimized Speed FP16: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16
- Variante Optimized Quality FP16: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Quality-FP16
- Variante Optimized Quality: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Quality
- Variante Optimized Speed: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Speed
- Variante Bare Speed: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Bare-Speed
- Inkling 2 Mini MTPLX Bare Speed: https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Bare-Speed
- Inkling 2 Mini MTPLX Bare Speed FP16: https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Bare-Speed-FP16
- Sitio de MTPLX: https://mtplx.com
