# Xylolabs/Llama-3.2-1B-Instruct-tt-model

## Resumen
Xylolabs/Llama-3.2-1B-Instruct-tt-model es un paquete de despliegue para ejecutar el modelo meta-llama/Llama-3.2-1B-Instruct sobre un acelerador Tenstorrent Blackhole P150, usando el stack tensix-runner y tensix-kernels de Xylolabs sobre ttnn 0.83.0. Incluye un servidor HTTP compatible con la API de OpenAI y utilidades de gestión basadas en tt-model.

El modelo base es un transformer decoder-only de 1,24 mil millones de parámetros desarrollado por Meta, orientado a generación de texto e instrucciones en un rango de contexto de 128 K en su versión original. Este bundle no reentrena los pesos: los recompila y empaqueta en formato bfp8-packed (2,09 GB) para su ejecución eficiente en silicio Tensix, con soporte de tool calling y un límite práctico de longitud de modelo de 4224 tokens en el servidor incluido.

Es relevante ahora porque muestra una alternativa de hardware no CUDA para modelos pequeños de producción, con cifras medidas de throughput (hasta 353,8 tok/s de generación en configuración p300 de dos chips) y consumo (67,5 W en p150). Su utilidad principal es la evaluación y el despliegue en instalaciones con QuietBox 2 o Blackhole, no el desarrollo de nuevas capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, modelo base de Meta) |
| Parametros totales | 1,24 mil millones (heredados de Llama-3.2-1B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4224 tokens en el servidor incluido (max_model_len); el modelo base soporta 128 K |
| Tipos de cuantizacion | bfp8-packed (bfp8 empaquetado) |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | Llama 3.2 Community License (pesos); scripts y servidor Apache-2.0 |
| Formato de pesos | bfp8-packed (2,09 GB), cargados desde el repositorio Tenstorrent-Tensix |

## Arquitectura y entrenamiento
Este paquete no define una arquitectura nueva: empaqueta y compila el transformer decoder-only de Llama-3.2-1B-Instruct (1,24 B de parámetros, attention con GQA y contexto nativo de 128 K en el modelo original de Meta) para ejecutarse en el acelerador Tenstorrent Blackhole. Los pesos se almacenan en bfp8-packed, un formato de coma flotante de bloque (block float 8) propio del ecosistema Tensix, de ahí el tamaño de 2,09 GB. La ejecución se realiza mediante tensix-runner y tensix-kernels sobre ttnn 0.83.0, con compilación de kernels TT-NN por longitud de prompt en la primera ejecución hacia la caché `.tt-cache`.

No hay información sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) en la documentación proporcionada; esos datos corresponden a la publicación original de Meta de Llama-3.2-1B-Instruct. Tampoco se documenta una innovación de inferencia como decodificación especulativa; la optimización principal es la cuantización bfp8 y el particionado del modelo sobre uno, dos o cuatro chips Blackhole (perfiles p150, p300 y p300x2).

## Capacidades
- Generación de texto e instrucciones conversacionales heredadas de Llama-3.2-1B-Instruct.
- Soporte de tool calling / function calling, verificable con `tt-model check --tools`.
- Razonamiento multi-paso limitado propio de un modelo de 1,24 B de parámetros.
- Despliegue mediante API HTTP compatible con OpenAI para integración en aplicaciones.
- Ejecución en hardware Tenstorrent Blackhole (P150, p300, p300x2) con escalado de 1 a 4 chips.
- Perfiles de rendimiento medidos para prefill y decodificación con distintas longitudes de entrada y salida.
- Idiomas específicos no documentados en la información disponible.

## Casos de uso
- Demostración y validación de hardware Tenstorrent: permite verificar un servidor de inferencia con API OpenAI en un Blackhole P150 mediante `tt-model pull` y `tt-model serve`, útil para tests de integración antes de desplegar modelos mayores.
- Atención al cliente ligera en entornos con restricciones de GPU CUDA: conversaciones cortas dentro del límite de 4224 tokens, con throughput medido de 243,77 tok/s en p150 y 353,80 tok/s en p300.
- Generación de código asistida en entornos de desarrollo: el modelo soporta tool calling y puede integrarse en un flujo local con el servidor HTTP para autocompletado o explicación de fragmentos.
- Clasificación y extracción de información en pipelines por lotes: con peticiones secuenciales (max_num_seqs = 1) resulta adecuado para procesos offline donde el orden importa y no se requiere concurrencia alta.
- Experimentación con cuantización de bloque en coma flotante (bfp8): estudio de degradación de calidad (KL divergence y answer-check accuracy documentados en el repositorio Tenstorrent-Tensix) frente al modelo bf16 original.
- Prototipado de agentes pequeños con herramientas: el soporte de function calling permite validar bucles de razonamiento con herramientas en un entorno de bajo consumo (67,5 W en p150).
- Evaluación comparativa de eficiencia energética: perfiles medidos de J/token (0,255 en p150, 0,327 en p300, 0,499 en p300x2) para analizar el coste energético por token generado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se proporcionan cifras de rendimiento de inferencia:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | Prefill (tok/s) | Generación (tok/s) | Consumo (W) | J/token |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p150 (1 chip) | 512 | 128 | 1 | 38,5 | 13.300,6 | 243,77 | 67,5 | 0,255 |
| p300 (2 chips) | 512 | 128 | 1 | 26,0 | 19.729,8 | 353,80 | 125,1 | 0,327 |
| p300x2 (4 chips) | 512 | 128 | 1 | 27,4 | 18.677,6 | 350,56 | 190,6 | 0,499 |

Medidas realizadas en QuietBox 2 (4x Blackhole p300c, 180 W TDP) con ttnn 0.83.0. Con longitud de entrada/decode de 4096 tokens, la generación baja a 212,08 tok/s en p150 y a 300,50 tok/s en p300.

## Requisitos de hardware
- VRAM/hardware dedicado: un chip Tenstorrent Blackhole P150 (perfil mínimo), hasta 4 chips p300c en QuietBox 2; no aplica VRAM de GPU convencional.
- Requisitos del sistema: Linux x86_64, TT-KMD >= 2.11, tt-model-manager y SFPI 7.96.0 (se aprovisiona automáticamente en el venv del bundle).
- No cabe en GPU consumer (RTX, etc.) por diseño: el bundle es específico para Tenstorrent.
- Opciones de despliegue: `tt-model pull/serve` con servidor HTTP compatible con OpenAI en el puerto configurado (ejemplo: 20000); sin soporte documentado para vLLM, llama.cpp, Ollama o TGI en esta ficha.
- Latencia y throughput: TTFT de 26 a 38,5 ms con ISL 512, generación entre 243,77 y 353,80 tok/s según número de chips; el primer arranque incluye compilación de kernels TT-NN por longitud de prompt.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hardware | Licencia | Rendimiento |
|---|---:|---|---|---|---|
| Xylolabs Llama-3.2-1B-Instruct-tt-model | 1,24 B | 4224 tokens (servidor) | Blackhole p150/p300/p300x2 | Llama 3.2 + Apache-2.0 (scripts) | 243,77–353,80 tok/s medidos |
| meta-llama/Llama-3.2-1B-Instruct | 1,24 B | 128 K | GPU NVIDIA/AMD convencional | Llama 3.2 | no disponible (referencia de calidad original) |
| Xylolabs Llama-3.2-1B-Instruct-Tenstorrent-Tensix | 1,24 B | no disponible | Tenstorrent | Llama 3.2 | métricas de KL divergence y answer-check en su repo |

## Limitaciones y advertencias
- Servidor de petición única: `max_num_seqs = 1` impide servir cargas concurrentes; solo adecuado para tráfico secuencial o por lotes.
- Límite de contexto práctico de 4224 tokens frente a los 128 K del modelo base, lo que recorta drásticamente los casos de uso con documentos largos.
- Primer arranque con compilación de kernels TT-NN por longitud de prompt en `.tt-cache`, lo que introduce latencias iniciales y consumo de disco.
- Dependencia de versiones concretas: ttnn 0.83.0, TT-KMD >= 2.11, SFPI 7.96.0 y commits fijados de tensix-runner y tensix-kernels; actualizaciones pueden romper la compatibilidad.
- Modelo base de 1,24 B: riesgo de alucinación y errores en razonamiento complejo, matemáticas avanzadas y tareas de precisión.
- Licencia Llama 3.2 Community License con su Acceptable Use Policy; revisar condiciones antes de uso comercial y redistribución.
- No está afiliado a Tenstorrent Inc.; las marcas Blackhole, Tensix y Wormhole pertenecen a Tenstorrent.
- Idiomas y sesgos del modelo base no documentados en la información proporcionada; hereda los del Llama-3.2-1B-Instruct de Meta.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-1B-Instruct-tt-model
- Repositorio de pesos: https://huggingface.co/Xylolabs/Llama-3.2-1B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Licencia Llama 3.2: https://huggingface.co/Xylolabs/Llama-3.2-1B-Instruct-tt-model/blob/main/LLAMA_LICENSE.txt
- Política de uso aceptable: https://huggingface.co/Xylolabs/Llama-3.2-1B-Instruct-tt-model/blob/main/USE_POLICY.md
