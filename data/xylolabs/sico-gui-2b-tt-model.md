# Xylolabs/Sico-GUI-2B-tt-model

## Resumen

Sico-GUI-2B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo microsoft/Sico-GUI-2B sobre aceleradores Tenstorrent Blackhole (chip P150), mediante los componentes tensix-runner y tensix-kernels sobre ttnn 0.83.0 y con un servidor HTTP compatible con la API de OpenAI. No es un modelo nuevo: es un empaquetado optimizado del modelo base de 2B parámetros de Microsoft, con pesos cuantizados en bfp8 (4,45 GB) y scripts de instalación y servicio gestionados con tt-model.

Su relevancia radica en que traslada la inferencia de un modelo de 2B parámetros a hardware alternativo a las GPU convencionales, con metricas de rendimiento publicadas (TTFT de 78,9 ms y 102,7 tokens/s en un solo chip P150 con ISL 512 y OSL 128; hasta 205,5 tokens/s en 4 chips p300c) y consumo medido de 63 W a 200,6 W. El bundle expone el modelo exclusivamente como text-generation a traves de un endpoint HTTP compatible con OpenAI, con soporte de tool calling en la comprobación integrada.

El modelo base está orientado a tareas de interfaz gráfica y agente (GUI), pero en este bundle la ruta de imagen y audio no está conectada al endpoint HTTP, de modo que el uso práctico queda restringido a generación de texto y llamadas a herramientas. La licencia de los scripts es Apache-2.0 y la de los pesos es MIT, heredada del modelo de Microsoft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3 (según tags del repositorio; detalle completo no disponible) |
| Parametros totales | 2B (según nombre y base_model) |
| Parametros activos | no disponible (no es MoE según la informacion disponible) |
| Longitud de contexto | 4224 tokens maximos en el servidor de este bundle (`max_model_len = 4224`) |
| Tipos de cuantizacion | bfp8 (4,45 GB en pesos descargados) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos, `LICENSE-MODEL`); Apache-2.0 (scripts y manifiesto del bundle) |
| Formato de pesos | Pesos propios del bundle Tenstorrent/Tensix en `bfp8/` (repositorio separado Xylolabs/Sico-GUI-2B-Tenstorrent-Tensix), no GGUF ni safetensors estándar |
| Hardware objetivo | Tenstorrent Blackhole P150 (1 chip), p300 (2 chips), p300x2 (4 chips) |
| Entorno de ejecucion | Linux x86_64, TT-KMD >= 2.11, ttnn 0.83.0, tt-model-manager |
| Concurrencia | 1 peticion simultanea (`max_num_seqs = 1`) |
| Modalidades servidas | Solo texto (imagen y audio no enrutados por HTTP) |

## Arquitectura y entrenamiento

La model card de este repositorio no describe la arquitectura ni el proceso de entrenamiento del modelo base: solo indica que ejecuta microsoft/Sico-GUI-2B y que entre sus tags figura qwen3, lo que sugiere una base de la familia Qwen3 con 2B parámetros. No hay datos sobre número de tokens de entrenamiento, composición del dataset, ni si se aplicó RLHF o DPO. Tampoco se publica información sobre innovaciones técnicas del modelo base más allá de su orientación a tareas GUI y de agente.

En el plano del despliegue, la innovación relevante es el recorte de precisión a bfp8 (bloque de coma flotante de 8 bits propio de la arquitectura Tensix) con un kernel de cuantización tipo GPTQ indicado por la ruta del repositorio de Xylolabs (`tensix-bfp-gptq`). La inferencia se ejecuta sobre tensix-runner y tensix-kernels, y el servidor expone una API compatible con OpenAI. La compilación de kernels TT-NN se realiza por longitud de prompt en la primera ejecución y se cachea en `.tt-cache`. El changelog del 2026-12-27 añade devolución de resultados de herramientas en el formato nativo del modelo, errores explícitos ante peticiones inválidas y preservación de las etiquetas de herramientas en las respuestas.

## Capacidades

- Generación de texto autoregresiva con un máximo de 4224 tokens de contexto en el servidor desplegado.
- Soporte de tool calling y function calling, verificable con `tt-model check --tools` y con resultados de herramientas devueltos en el formato propio del modelo.
- Uso en flujos de agente de un solo paso por petición (sin paralelismo de secuencias).
- Capacidades multilingües: no disponibles en la documentación del repositorio.
- Capacidades de visión y audio: el modelo base está orientado a GUI, pero el bundle indica explícitamente que las entradas de imagen y audio no se enrutan a través del endpoint HTTP.
- Endpoint HTTP compatible con OpenAI para integración con clientes y frameworks existentes.
- Modo de razonamiento con etiquetas think: no confirmado en la documentación disponible.

## Casos de uso

- Integración en pipelines de agentes con herramientas: el servidor admite function calling y devuelve los resultados de herramientas en el formato del modelo, lo que permite conectarlo a un orquestador compatible con la API de OpenAI para tareas de automatización.
- Prototipado de aplicaciones de escritorio o GUI asistidas por LLM en entornos con hardware Tenstorrent: el modelo base está especializado en tareas de interfaz gráfica, y el bundle permite servirlo localmente sin GPU NVIDIA ni AMD.
- Generación de texto en entornos de bajo consumo: con 63 W medidos en un chip P150 a 102,7 tokens/s, encaja en despliegues con restricciones de potencia o de refrigeración, como cajas compactas QuietBox 2.
- Pruebas de concepto de compatibilidad OpenAI en hardware alternativo: útil para evaluar la madurez de ttnn 0.83.0 y de la pila tt-model-manager antes de migrar cargas de trabajo de producción.
- Evaluación académica de cuantización bfp8: el repositorio hermano Xylolabs/Sico-GUI-2B-Tenstorrent-Tensix publica divergencia KL y exactitud de comprobación de respuestas, lo que permite estudiar el impacto de la cuantización en un modelo de 2B.
- Servicio de asistencia de una sola conversación para tareas cortas: con 4224 tokens de contexto y `max_num_seqs = 1` es adecuado para resúmenes, reescritura o clasificación de documentos breves en un servicio interno de baja concurrencia.
- Benchmarking de escalado multi-chip: las métricas publicadas para p150, p300 y p300x2 permiten medir el rendimiento por vatio y por chip en configuraciones de 1, 2 y 4 chips.

## Benchmarks y rendimiento

Rendimiento medido en QuietBox 2 (4 x Blackhole p300c, 180 W TDP, ttnn 0.83.0), ISL 512 y OSL 128, con un usuario:

| Perfil | Chips | TTFT (ms) | Prefill (tok/s) | Generacion (tok/s) | Potencia (W) | J/tok |
|---|---:|---:|---:|---:|---:|---:|
| p150 | 1 | 78.9 | 6493.2 | 102.71 | 63.0 | 0.571 |
| p300 | 2 | 78.1 | 6554.4 | 136.80 | 111.3 | 0.716 |
| p300x2 | 4 | 62.0 | 8253.0 | 205.54 | 200.6 | 0.922 |

Notas de la model card: en longitud d4096 la generación medida fue de 101,59 tok/s (p150), 133,25 tok/s (p300) y 197,03 tok/s (p300x2). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible; el repositorio de pesos Tenstorrent/Tensix remite a divergencia KL y exactitud de comprobación de respuestas para el análisis de calidad de la cuantización.

## Requisitos de hardware

- Acelerador Tenstorrent Blackhole obligatorio: P150 para el perfil p150 (1 chip), configuración p300 con 2 chips y p300x2 con 4 chips.
- Memoria: los pesos bfp8 ocupan 4,45 GB, por lo que el requisito principal es la memoria del chip Blackhole y no la VRAM de GPU; no se detalla el consumo exacto de memoria de activaciones ni del caché KV.
- No es compatible con GPU consumer (NVIDIA, AMD) ni, presumiblemente, con inferencia en CPU: el bundle es específico de ttnn y del compilador SFPI 7.96.0.
- Sistema operativo: Linux x86_64, con TT-KMD >= 2.11.
- Despliegue: tt-model-manager (`tt-model pull`, `tt-model serve`, `tt-model check`, `tt-model stop`); el servidor escucha en el puerto indicado (ejemplo: 20000) con API compatible con OpenAI.
- Latencia y throughput: TTFT de 62 a 78,9 ms, hasta 205,54 tokens/s en p300x2 (ver tabla de rendimiento) con ISL 512 y OSL 128.
- Coste energético: entre 63,0 W (p150) y 200,6 W (p300x2) en las mediciones publicadas.
- La primera ejecución compila kernels TT-NN por longitud de prompt (latencia extra inicial cacheada en `.tt-cache`).
- No hay soporte declarado de vLLM, llama.cpp, Ollama ni TGI en esta información, aunque uno de los tags del repositorio es vllm.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware | Rendimiento publicado |
|---|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-2B-tt-model | 2B | 4224 (servidor) | bfp8 | MIT (pesos) / Apache-2.0 (scripts) | Blackhole P150/P300 | 102,7 tok/s (1 chip), 205,5 tok/s (4 chips) |
| microsoft/Sico-GUI-2B | 2B | no disponible en esta informacion | no disponible | MIT | GPU/convencional (según el repositorio original) | no disponible |
| Xylolabs/Sico-GUI-2B-Tenstorrent-Tensix | 2B | no disponible | bfp8 | no disponible | Blackhole | Publica divergencia KL y exactitud de comprobación |
| Otros modelos Qwen3-2B (por tag) | ~2B | no disponible | no disponible | no disponible | GPU convencional | no disponible |

Los tres primeros comparten pesos lógicos del mismo modelo base; las diferencias son de empaquetado, cuantización y hardware objetivo. Cualquier comparación con modelos de 2B orientados a GUI requiere datos que no están en la información disponible.

## Limitaciones y advertencias

- Una sola secuencia concurrente (`max_num_seqs = 1`): el servidor serializa peticiones, por lo que no es adecuado para cargas con varios usuarios simultáneos.
- Contexto limitado a 4224 tokens en este bundle; el modelo base puede tener un contexto mayor, pero no está indicado aquí.
- Solo se sirve texto: las entradas de imagen y audio no se enrutaban por el endpoint HTTP, lo que limita gravemente la función original del modelo (comprensión de GUI con capturas de pantalla).
- El paquete de kernels se compila en el primer uso por longitud de prompt, lo que introduce latencia inicial y ocupa disco en `.tt-cache`.
- Riesgo de alucinación propio de un modelo de 2B parámetros; no se publican evaluaciones de calidad en esta ficha.
- Sesgos conocidos: no cuantificados ni evaluados en la documentación disponible.
- Idiomas soportados no especificados: no hay garantía de rendimiento fuera del inglés.
- Restricciones de uso: pesos MIT, scripts y manifiesto Apache-2.0, ambos permiten uso comercial; las marcas Tenstorrent, Tensix, Blackhole y Wormhole son propiedad de Tenstorrent Inc., y el proyecto no está afiliado ni respaldado por Tenstorrent.
- Valores de la model card "Slowstart for humans": requiere TT-KMD >= 2.11 y SFPI 7.96.0; un desajuste de versiones puede impedir el arranque.
- La cuantización bfp8 introduce error numérico frente al modelo en precisión original; el repositorio de pesos publica divergencia KL, pero esta ficha no incluye esos valores.
- Descargas y likes son 0 en el momento de la consulta (2026-12-27): proyecto de reciente publicación (2026-12-20) con poca validación comunitaria.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/Sico-GUI-2B-tt-model
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Pesos Tenstorrent/Tensix: https://huggingface.co/Xylolabs/Sico-GUI-2B-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq (cuantización bfp8/GPTQ y assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
