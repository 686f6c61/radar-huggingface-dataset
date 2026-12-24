# Xylolabs/DaisyRose-27B-tt-model

## Resumen
DaisyRose-27B-tt-model es un paquete de despliegue creado por Xylolabs que permite ejecutar el modelo de lenguaje RadixArk/DaisyRose-27B (27 000 millones de parámetros) sobre hardware Tenstorrent Blackhole, concretamente sobre un chip P150. Incluye scripts de instalación, manifiesto y servidor HTTP compatible con la API de OpenAI, con pesos precuantizados en bfp4-packed (22,45 GB) cargados desde el repositorio Xylolabs/DaisyRose-27B-Tenstorrent-Tensix.

El problema que resuelve es la portabilidad y el arranque reproducible de un LLM de 27B en aceleradores Tensix mediante tt-model-manager, ttnn==0.83.0 y los repositorios tensix-runner y tensix-kernels. Es relevante porque demuestra inferencia funcional de un modelo denso de 27B en un único chip Blackhole P150 con quantización bfp4 específica para tensores Tensix, y documenta métricas de rendimiento reales (TTFT, prefill, throughput) sobre QuietBox 2.

La arquitectura, los datos de entrenamiento y las capacidades del modelo base no están documentados en la información proporcionada; esta ficha se centra en el paquete de despliegue y en las especificaciones disponibles del modelo y del runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer denso (deducido del tamaño 27B del modelo base y pipeline text-generation; no se documenta la arquitectura interna) |
| Parametros totales | 27 000 millones (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 4 224 tokens (max_model_len configurado en el servidor) |
| Tipos de cuantizacion | bfp4-packed (Block Floating Point 4 bits empaquetado, 22,45 GB de pesos) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (código del bundle y pesos del modelo base) |
| Formato de pesos | bfp4-packed cargados por ttnn (runtime Tenstorrent); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

No se ha publicado en la información disponible la arquitectura interna del modelo base RadixArk/DaisyRose-27B, ni el número de tokens de entrenamiento, composición del dataset, ni si se aplicaron técnicas como RLHF o DPO. Se trata de un modelo denso de 27 000 millones de parámetros orientado a generación de texto (pipeline_tag text-generation), servido mediante un runtime propio de Tenstorrent.

El paquete tt-model-model de Xylolabs implementa la inferencia sobre el stack Tensix: ttnn==0.83.0, tensix-runner y tensix-kernels, con pesos en formato bfp4-packed. La cuantización bfp4 es una representación block floating point de 4 bits optimizada para los motores Tensix de Blackhole; reduce el espacio de pesos a 22,45 GB y permite ejecutar el modelo en un único chip P150. El servidor HTTP expone la API de OpenAI y necesita compilar los kernels TT-NN por longitud de prompt en la primera ejecución (caché `.tt-cache`).

## Capacidades

- Generación de texto autoregresiva en inglés y otros idiomas: no disponible la lista de idiomas.
- Servidor HTTP compatible con la API de OpenAI, lo que permite integrarlo en clientes y frameworks existentes.
- Soporte de tool calling verificado mediante el comando `tt-model check --tools`.
- Ejecución de una sola petición concurrente (`max_num_seqs = 1`) con ventana de 4 224 tokens.
- Capacidad multilingüe, visión, audio, modo de razonamiento avanzado o matemáticas: no se documentan en la información disponible.

## Casos de uso

- Prototipado en hardware Tenstorrent: desarrolladores que necesiten validar flujos de LLM sobre un chip Blackhole P150 pueden usar `tt-model pull` y `tt-model serve` para levantar un endpoint compatible con OpenAI en minutos.
- Evaluación de cuantización bfp4: investigadores pueden medir KL divergence y precisión de respuestas comparando con el modelo base en fp16/bf16 usando los recursos publicados por Xylolabs.
- Aplicaciones de texto con contexto corto (< 4 224 tokens): resúmenes, clasificación, respuestas a preguntas o generación de correos donde una ventana de 4K es suficiente.
- Asistentes con tool calling en entornos locales: el soporte `--tools` permite integrar el modelo en agentes sencillos que invocan APIs externas en entornos de borde o de bajo consumo (83,7 W en P150).
- Demostración y benchmarking de inferencia: el bundle incluye comandos de check y métricas de TTFT, pp y tg, útil para presentaciones técnicas y estudios de rendimiento.
- Integración en pipelines con un único usuario: escenarios de automatización donde no se requiere concurrencia masiva, como generación offline de contenido o tareas batch secuenciales.
- Entorno de desarrollo con QuietBox 2: con 4 chips p300c se alcanzan 45,6 tok/s de throughput por petición, suficiente para prototyping interactivo en un escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica métricas de rendimiento de inferencia:

| Profile | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p150 (1 chip) | 512 | 128 | 1 | 526,0 | 973,3 | 18,08 | 83,7 | 4,431 |
| p300 (2 chips) | 512 | 128 | 1 | 358,8 | 1 427,2 | 28,51 | 141,9 | 4,761 |
| p300x2 (4 chips) | 512 | 128 | 1 | 244,4 | 2 094,7 | 45,60 | 271,0 | 5,596 |

Medidas sobre QuietBox 2 con 4 chips Blackhole p300c (180 W TDP) y ttnn==0.83.0. Entre paréntesis, resultados con d4096 (17,47 tok/s, 28,07 tok/s y 44,95 tok/s respectivamente). Para KL divergence y precisión de respuesta se remite al repositorio Xylolabs/DaisyRose-27B-Tenstorrent-Tensix, sin datos concretos en este bundle.

## Requisitos de hardware

- Hardware obligatorio: chip Tenstorrent Blackhole P150 (1 chip) o configuraciones p300 (2 chips) y p300x2 (4 chips).
- Sistema operativo: Linux x86_64 con TT-KMD >= 2.11.
- Espacio en disco para pesos: 22,45 GB en formato bfp4-packed.
- Consumo energético medido: 83,7 W en P150; 141,9 W en p300; 271,0 W en p300x2.
- Compilación previa: SFPI 7.96.0 provisionado automáticamente por `install.sh` en el venv del bundle.
- Cache de kernels: los kernels TT-NN se compilan por longitud de prompt en la primera ejecución (`.tt-cache`).
- No es compatible con GPU NVIDIA/AMD; no se puede ejecutar en GPUs de consumo como RTX 4090.
- No se documenta soporte para vLLM estándar, llama.cpp ni Ollama; el runtime es ttnn + tensix-runner con servidor HTTP propio.
- Latencia y throughput: TTFT de 526 ms (p150), 358,8 ms (p300) y 244,4 ms (p300x2) para ISL 512/OSL 128 con un usuario.

## Comparativa con modelos similares

No disponible. No se dispone de datos de otros paquetes de despliegue Tenstorrent comparables ni de benchmarks del modelo base RadixArk/DaisyRose-27B frente a alternativas de 27B.

## Limitaciones y advertencias

- El servidor HTTP solo admite una petición concurrente (`max_num_seqs = 1`) y una ventana de contexto de 4 224 tokens, lo que restringe su uso en producción con múltiples usuarios.
- La longitud de contexto real es inferior a la típica de modelos de 27B actuales (32K-128K), lo que limita casos de uso con documentos largos.
- La primera ejecución compila kernels por longitud de prompt, lo que añade latencia de arranque y tamaño de caché no determinista.
- No se documentan los idiomas soportados; no se garantiza calidad en español.
- Sesgos y riesgo de alucinación del modelo base: no se documentan en la información disponible.
- Restricción de hardware: solo funciona sobre Blackhole P150 o configuraciones p300/p300x2 con TT-KMD >= 2.11; no hay alternativa con GPU.
- Licencia Apache-2.0 para scripts y pesos, pero verificar la NOTICE y la licencia del modelo base RadixArk/DaisyRose-27B antes de uso comercial.
- Proyecto de comunidad independiente no afiliado a Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole son de sus titulares.
- La cuantización bfp4 introduce degradación numérica frente a los pesos originales; el autor remite a métricas externas de KL divergence no incluidas en este bundle.
- El modelo base está entrenado o afinado por un tercero y el paquete de despliegue no documenta su origen, datos ni proceso de entrenamiento.

## Enlaces

- Paquete tt-model en Hugging Face: https://huggingface.co/Xylolabs/DaisyRose-27B-tt-model
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Pesos en formato Tenstorrent Tensix: https://huggingface.co/Xylolabs/DaisyRose-27B-Tenstorrent-Tensix
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq (imágenes y assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager (Tenstorrent): https://github.com/tenstorrent/tt-model-manager
