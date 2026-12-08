# Xylolabs/MiniCPM5-15B-A2.5B-MLX-8bit

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso desarrollado por OpenBMB, disenado especificamente para agentes que se ejecutan en dispositivo (on-device agents) en telefonos y ordenadores personales. La version aqui descrita, Xylolabs/MiniCPM5-15B-A2.5B-MLX-8bit, es una cuantizacion a 8 bits realizada por Xylolabs sobre los pesos instruction-tuned originales, empaquetada en formato MLX para su ejecucion en hardware Apple Silicon a traves de MLX-VLM.

El modelo cuenta con 15.002.556.640 parametros totales (aproximadamente 15B) y activa 2.5B por token gracias a su arquitectura MoE, lo que permite una inferencia eficiente con un coste computacional muy inferior al de un modelo denso del mismo tamano. Segun la model card del autor original, alcanza velocidades de decodificacion de 52 tokens/s en un iPhone 18 Pro Max sin restricciones de memoria y 30 tokens/s con unos 3 GB de uso de memoria, lo que lo posiciona como una opcion realista para agentes locales con datos privados que no salen del dispositivo.

La relevancia actual del modelo radica en su densidad de capacidad: el autor afirma que supera a Qwen3.6-35B-A3B en capacidad global con menos de la mitad de parametros totales, y que obtiene una puntuacion de 11 en el benchmark AA-Index, liderando entre modelos por debajo de 20B. Ademas, se presenta como el primer modelo on-device en alcanzar nivel de medalla de oro en la Olimpiada Internacional de Matematicas (IMO 2026), con una puntuacion de 32 frente al corte de oro de 29.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (minicpm5_moe) |
| Parametros totales | 15.002.556.640 (aproximadamente 15B) |
| Parametros activos | 2.5B por token |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit (esta version); pesos BF16 nativos en el modelo base |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, cuantizado a 8-bit) |

## Arquitectura y entrenamiento

MiniCPM5-15B-A2.5B emplea una arquitectura de mezcla de expertos (MoE) dispersa dentro de la familia MiniCPM5, con 15B parametros totales y 2.5B activos por token. Esta configuracion busca maximizar la densidad de capacidad: mantener el conocimiento de un modelo grande mientras se reduce el coste de inferencia a nivel de un modelo mucho mas pequeno. La model card menciona que el modelo construye sobre "LES 1.0" e introduce un entrenamiento nativo de prefetch-routing, que mejora la precision de prediccion de prefetch de expertos en aproximadamente un 11% de media. Este mecanismo esta orientado a la inferencia en dispositivo, donde la prediccion anticipada de expertos permite solapar la carga de pesos con el computo.

Los pesos publicados en este repositorio son los instruction-tuned del modelo base openbmb/MiniCPM5-15B-A2.5B, cuantizados a 8 bits por Xylolabs. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion no esta disponible en los datos proporcionados. El modelo base referencia dos articulos en arXiv (2506.07900 y 2602.09003) y el MiniCPM Tech Report, que probablemente contienen los detalles de entrenamiento, pero su contenido no se incluye aqui.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo instruction-tuned.
- Razonamiento matematico de alto nivel: certificacion de medalla de oro en la CMO 2026 (123/126) y puntuacion de 32 en autoevaluacion de la IMO 2026, por encima del corte de oro de 29.
- Capacidades de agente de trabajo general y de agente de programacion (coding agent), segun la model card.
- Compatibilidad con arneses de agente como Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Inferencia local en dispositivo con preservacion de la privacidad de los datos del usuario.
- Soporte de contexto de 32K tokens en la configuracion MLX 8-bit.
- Capacidades multilingues: no disponible (la model card solo esta en ingles y chino, sin listado de idiomas).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de programacion en local: el modelo puede integrarse en arneses como Claude Code o Codex para asistir en tareas de codigo directamente en el portatil del desarrollador, manteniendo el codigo y los datos del proyecto fuera de la nube gracias a su inferencia on-device.
- Asistentes personales en telefono: con 30 tokens/s y unos 3 GB de memoria en un iPhone 18 Pro Max, el modelo puede gestionar conversaciones multi-turno y tareas de agente en el propio dispositivo, sin enviar datos privados a servidores externos.
- Razonamiento matematico y tutorizacion: su rendimiento de nivel IMO/CMO lo hace adecuado para resolver problemas matematicos complejos, verificar demostraciones o asistir en formacion STEM avanzada en entornos sin conexion.
- Automatizacion de tareas de oficina en Mac: con 32K de contexto y 15.48 GB de pesos, puede ejecutarse en un Mac Studio con 36 GB de memoria unificada para tareas de redaccion, resumen de documentos largos y agentes de flujo de trabajo.
- Procesamiento de documentos confidenciales: en sectores como sanidad, legal o finanzas, el modelo permite resumir y analizar documentos sensibles sin salir del dispositivo, cumpliendo requisitos de privacidad estrictos.
- Prototipado e investigacion en Apple Silicon: al estar empaquetado en MLX, sirve como base para experimentar con tecnicas de cuantizacion, prefetch de expertos y despliegue de MoE en hardware Apple, con una divergencia KL de 0.007730 frente a los pesos BF16 en WikiText-2.
- Despliegue de agentes de trabajo general en PC: la model card lo describe como foundation model para agentes de trabajo general, lo que permite construir asistentes que gestionan tareas multi-paso en el escritorio.

## Benchmarks y rendimiento

La model card de Xylolabs proporciona datos de fidelidad de la cuantizacion frente a los pesos BF16 nativos de MLX, no benchmarks de capacidad. Se presentan a continuacion:

| Metrica | Valor |
|---|---|
| Tamano del archivo | 15.480 GB |
| WikiText-2 KL | 0.007730 |
| WikiText-2 top-1 | 95.882% |
| Chat KL | 0.005690 |
| Chat top-1 | 96.679% |
| Held-out KL | 0.008377 |
| Held-out top-1 | 95.196% |
| Answer check | 6/6 |

Datos de capacidad declarados por el autor del modelo base (sin tabla numerica completa en la informacion disponible):

| Benchmark | Resultado |
|---|---|
| AA-Index | 11 (primero entre modelos por debajo de 20B) |
| CMO 2026 | 123/126, medalla de oro oficial |
| IMO 2026 (autoevaluacion) | 32 (corte de oro: 29) |
| Comparacion con Qwen3.6-35B-A3B | Supera en capacidad global con menos de la mitad de parametros totales |

No se han publicado resultados numericos de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 15.48 GB para los pesos en 8-bit; la model card indica que el modelo requiere 36 GB de memoria unificada como minimo en la tabla de hardware recomendado.
- GPU recomendadas: Apple Silicon exclusivamente para este formato MLX. La tabla de la model card lista Mac Studio M5 Max (32 y 40 nucleos de GPU), Mac Studio M5 Ultra (80 nucleos de GPU) y configuraciones de 36 GB a 512 GB de memoria unificada.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con al menos 36 GB de memoria unificada. No aplica a GPU NVIDIA/AMD convencionales por el formato MLX.
- Opciones de despliegue: MLX-VLM, requiriendo una build especifica con soporte para MiniCPM5 MoE (`pip install "git+https://github.com/Neywa-Labs/mlx-vlm.git@7150870c0ebfd8e3b07f8bb41d0c7f939998b4f6"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta version.
- Latencia y throughput: 52 tokens/s en iPhone 18 Pro Max sin restricciones de memoria; 30 tokens/s con unos 3 GB de uso de memoria en el mismo dispositivo. No se proporcionan cifras para Mac Studio.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (esta ficha) | 15B | 2.5B | 32K | Apache 2.0 | Hugging Face (MLX 8-bit) |
| Qwen3.6-35B-A3B | 35B | 3B | no disponible | no disponible | no disponible |
| Modelos densos de aproximadamente 15B | 15B | 15B | no disponible | no disponible | no disponible |

La model card afirma que MiniCPM5-15B-A2.5B supera a Qwen3.6-35B-A3B en capacidad global con menos de la mitad de parametros totales, y que lidera el AA-Index entre modelos por debajo de 20B con una puntuacion de 11. No se dispone de datos numericos detallados de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 8 bits introduce una divergencia respecto a los pesos BF16 (KL de 0.005690 a 0.008377 segun el conjunto de evaluacion); aunque baja, no es nula y puede afectar a tareas sensibles.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a GPU NVIDIA, AMD ni a servidores x86 convencionales sin conversion previa.
- Requiere una build especifica de MLX-VLM con soporte para MiniCPM5 MoE, lo que anade complejidad de instalacion y riesgo de incompatibilidades futuras.
- Riesgo de alucinacion: no se documenta en la informacion disponible, pero es inherente a los modelos de lenguaje; debe validarse en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; la model card solo esta en ingles y chino, por lo que el soporte real de otros idiomas no esta confirmado.
- Aunque la licencia es Apache 2.0, conviene revisar el archivo NOTICE del repositorio por si incluye atribuciones o restricciones adicionales.
- Las cifras de rendimiento en iPhone y de benchmarks proceden del autor del modelo base y no han sido verificadas de forma independiente en la informacion disponible.
- El contexto de 32K es limitado para tareas de documentos muy extensos o agentes con historial largo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-MLX-8bit
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Model card del modelo base (version fijada): https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B/blob/7fb38b9e63b56bf2bf9558a961bccca65fc2d2b6/README.md
- MiniCPM Tech Report: https://arxiv.org/pdf/2506.07900
- Articulo arXiv 2602.09003: https://arxiv.org/abs/2602.09003
- Repositorio GitHub de MiniCPM: https://github.com/OpenBMB/MiniCPM
- Wiki de MiniCPM (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- UltraData: https://openbmb.cn/ultradata/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
- Build de MLX-VLM requerida: https://github.com/Neywa-Labs/mlx-vlm.git
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
