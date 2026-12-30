# Xylolabs/GLM-4.6V-Flash-tt-model

## Resumen

GLM-4.6V-Flash-tt-model es un paquete de despliegue (bundle) que permite ejecutar el modelo zai-org/GLM-4.6V-Flash sobre aceleradores Tenstorrent Blackhole, concretamente el chip P150, mediante el stack tensix-runner y tensix-kernels a partir de un kernel TT-NN (ttnn 0.83.0). Lo publica Xylolabs, un proyecto independiente de comunidad no afiliado a Tenstorrent. No es un modelo nuevo ni un fine-tune de pesos: es una receta de ejecución con pesos cuantizados a bfp4 (formato bfp4-mix-packed de 9,45 GB) cargados desde el repositorio hermano Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix.

Su relevancia práctica radica en que demuestra inferencia de un LLM grande de la familia GLM-4 sobre hardware alternativo a GPU, con un servidor HTTP compatible con la API de OpenAI y soporte de tool calling. En este bundle se sirve únicamente la parte de texto del modelo base (entrada de texto, salida de texto), pese a que el modelo original GLM-4.6V-Flash es multimodal.

Los datos de arquitectura, número de parámetros, longitud de contexto nativa y composición del entrenamiento del modelo base no están incluidos en la información proporcionada; la ficha se centra en lo que el bundle documenta. Las cifras de rendimiento publicadas son modestas pero medibles: en la configuración de un chip, con 512 tokens de entrada y 128 de salida, obtiene 130,2 ms de TTFT, 3.933,7 tokens/s de prefill y 11,57 tokens/s de generación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base zai-org/GLM-4.6V-Flash (detalle no disponible en la información); ejecución vía TT-NN en Blackhole |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible para el modelo base; el servidor limita max_model_len = 4224 |
| Tipos de cuantización | bfp4 (formato bfp4-mix-packed, 9,45 GB) |
| Idiomas soportados | No disponible |
| Licencia | MIT (pesos y modelo); scripts y manifiesto del bundle Apache-2.0 |
| Formato de pesos | bfp4-mix-packed (pesos Tenstorrent); no es safetensors ni GGUF |
| Hardware objetivo | 1 chip Tenstorrent Blackhole P150 |
| Stack de ejecución | ttnn 0.83.0, tensix-runner, tensix-kernels, tt-model-manager |
| Tamaño de los pesos | 9,45 GB |
| Modo de pensamiento | Desactivado por defecto; se activa con chat_template_kwargs enable_thinking |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El bundle no define un modelo propio: envuelve el modelo base zai-org/GLM-4.6V-Flash, del que la información disponible solo indica su identificador, su naturaleza multimodal original y su licencia MIT. No se documentan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF, DPO o similares.

Lo que sí está documentado es la capa de ejecución: los pesos se cuantizan a bfp4 en formato bfp4-mix-packed y se ejecutan con kernels TT-NN (ttnn 0.83.0) sobre un chip Blackhole P150, usando tensix-runner y tensix-kernels con commits fijados en el archivo install.sh. El servidor expone una API compatible con OpenAI con max_num_seqs = 1 (una sola petición concurrente). En el primer arranque, los kernels TT-NN se compilan por longitud de prompt dentro de la caché .tt-cache, lo que implica un coste inicial de compilación que se amortiza en peticiones posteriores. El bundle incluye soporte de tool calling y de flujo en streaming, con correcciones recientes que preservan los tipos de argumentos en las llamadas a herramientas y mantienen listas en streaming ocultando las cadenas de parada.

## Capacidades

- Generación de texto conversacional con plantilla de chat propia del modelo base.
- Modo de razonamiento (thinking) opcional, activable por petición con chat_template_kwargs enable_thinking = true; desactivado por defecto.
- Tool calling / function calling, verificable con el comando tt-model check --tools.
- Servidor HTTP compatible con la API de OpenAI, con soporte de streaming por SSE.
- Gestión de stops strings en streaming (ocultas al cliente, según el changelog).
- Gestión de puerto ocupado reportado antes de la carga del modelo.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión: el modelo base es multimodal, pero este bundle sirve explícitamente solo el modelo de texto (texto de entrada, texto de salida).

## Casos de uso

- Inferencia local sobre appliances Tenstorrent: despliegue en una QuietBox 2 o en un sistema con una tarjeta Blackhole P150 para servir un asistente de texto sin GPU NVIDIA. El bundle lo orquesta con tt-model pull/serve y un servidor compatible con OpenAI.
- Automatización de agentes con herramientas: gracias al soporte de tool calling y al modo thinking activable, el modelo puede encadenar llamadas a funciones en flujos de un solo usuario a la vez, adecuado para prototipos de agentes sobre hardware de bajo consumo (50 W medidos en la configuración P150).
- Asistentes conversacionales de bajo volumen: con una sola petición concurrente (max_num_seqs = 1) y ventana de servicio de 4.224 tokens, encaja en escenarios de demos, prototipos y entornos de desarrollo individuales más que en producción de alta concurrencia.
- Evaluación comparativa de hardware alternativo: sirve para medir PP (prefill) y TG (generación) en Blackhole frente a GPU, mediante el perfil de rendimiento documentado (3.933,7 tokens/s de prefill y 11,57 tokens/s de generación para ISL 512 / OSL 128).
- Generación de código asistida en entornos de desarrollo offline: el modo thinking y el tool calling permiten integrarlo en IDE o scripts locales sin conexión a un servicio en la nube.
- Investigación en cuantización de baja precisión: el formato bfp4-mix-packed y la referencia a medidas de divergencia KL y precisión de comprobación de respuestas en el repositorio de pesos lo hacen útil para estudiar el impacto de la cuantización bfp4 en modelos GLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor publica métricas de rendimiento de inferencia (perfil P150):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 130,2 | 3.933,7 | 11,57 | 50,0 | 3,931 | 1 chip, bfp4-mix-packed (config d4096: 11,58, modo eager) |

Medido en una QuietBox 2 (4 x Blackhole p300c, TDP 180 W) con ttnn 0.83.0. Las métricas de calidad (divergencia KL, precisión de comprobación de respuestas) se remiten al repositorio Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix.

## Requisitos de hardware

- GPU/acelerador: una tarjeta Blackhole P150 (un solo chip Tenstorrent). No se soporta ejecución en GPU NVIDIA ni en CPU según la información disponible.
- Memoria: los pesos cuantizados ocupan 9,45 GB (bfp4-mix-packed); el requisito exacto de memoria del dispositivo no está detallado.
- Sistema operativo y drivers: Linux x86_64, TT-KMD >= 2.11. install.sh aprovisiona SFPI 7.96.0 en el venv del bundle si es necesario.
- No cabe en GPU de consumo: el despliegue es específico de Tenstorrent Blackhole; no hay opciones documentadas para RTX 4090, A100 u H100.
- Opciones de despliegue: tt-model-manager (tt-model pull / serve / check / stop), tensix-runner, tensix-kernels y ttnn 0.83.0. No se ofrece GGUF, llama.cpp, Ollama, vLLM ni TGI en la documentación del bundle (la etiqueta vllm aparece en tags, pero no hay instrucciones de uso con vLLM).
- Concurrencia: max_num_seqs = 1, max_model_len = 4224.
- Latencia y throughput: TTFT de 130,2 ms para ISL 512; pp de 3.933,7 tok/s; tg de 11,57 tok/s; 50 W medidos y 3,931 J/tok en el perfil P150.
- Coste de arranque: compilación de kernels TT-NN por longitud de prompt en la primera ejecución, almacenados en .tt-cache.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada; esta tabla recoge únicamente los datos documentados del bundle frente a su modelo base.

| Modelo / bundle | Hardware | Cuantización | Contexto en servicio | Licencia | Estado |
|---|---|---|---|---|---|
| Xylolabs/GLM-4.6V-Flash-tt-model | Blackhole P150 (1 chip) | bfp4-mix-packed | 4.224 tokens (max_model_len) | MIT (pesos), Apache-2.0 (scripts) | Disponible en HF, 0 descargas |
| zai-org/GLM-4.6V-Flash (base) | No disponible | No disponible | No disponible | MIT | Disponible en HF |
| Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix | Blackhole | bfp4-mix-packed (9,45 GB) | No disponible | MIT (modelo) | Repositorio de pesos referenciado |

## Limitaciones y advertencias

- Solo texto: pese a que el modelo base es multimodal, este bundle sirve la parte de texto; no hay soporte de visión.
- Concurrencia mínima: max_num_seqs = 1 impide atender más de una petición simultánea, lo que lo descarta para cargas de producción con múltiples usuarios.
- Contexto recortado: max_model_len = 4224, muy por debajo de las ventanas habituales de modelos actuales; no sirve para documentos largos.
- Throughput de generación bajo: 11,57 tokens/s en el perfil medido; insuficiente para experiencias interactivas fluidas en aplicaciones exigentes.
- Dependencia de hardware propietario: requiere Linux x86_64, Blackhole P150, TT-KMD >= 2.11 y compilación de kernels en el primer uso; no es portable a GPU.
- Madurez del proyecto: 0 descargas y 0 likes en Hugging Face, bundle publicado hace días y changelog activo con correcciones (tipos de argumentos en tool calls, stops strings en streaming); trátese como proyecto experimental.
- Licencias: los pesos y el modelo base son MIT, los scripts del bundle Apache-2.0; revise igualmente los términos del modelo base para usos comerciales concretos.
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones de calidad, sesgo o alucinación en la información disponible; no hay datos de idiomas soportados para este bundle.
- Uso de marcas: proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Nota sobre etiquetas: el modo thinking se controla con la clave enable_thinking dentro de chat_template_kwargs; no se han documentado etiquetas think concretas en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-tt-model
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/glm-4.6v-flash-tt-model/
- Gestor de modelos Tenstorrent: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
