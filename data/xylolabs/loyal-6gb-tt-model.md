# Xylolabs/loyal-6gb-tt-model

## Resumen

`loyal-6gb-tt-model` es un paquete de despliegue (bundle) publicado por Xylolabs que permite servir el modelo base `LoyalAI/loyal-6gb` sobre un único chip Tenstorrent Blackhole `P150`, exponiendo un servidor HTTP compatible con la API de OpenAI. No es un modelo nuevo: agrupa los pesos ternarios de `Xylolabs/loyal-6gb-Tenstorrent-Tensix` (formato `ternary-bfp2c`, 8,92 GB) junto con scripts y manifiesto para ejecutarlos con `tensix-runner` y `tensix-kernels` sobre `ttnn==0.83.0`.

El interés actual radica en que demuestra inferencia de un modelo del linaje Qwen 3.5 con pesos ternarios en aceleradores RISC-V/Tensix (Blackhole) en lugar de GPU convencionales, gestionado mediante la herramienta `tt-model-manager` de Tenstorrent. El bundle fija una ventana operativa de `max_model_len = 4224` tokens y un único request concurrente (`max_num_seqs = 1`), lo que lo orienta a evaluación, prototipado y entornos de una sola petición más que a producción con alta concurrencia.

La licencia del bundle y de los scripts es Apache-2.0, y los pesos heredan la licencia Apache-2.0 de `LoyalAI/loyal-6gb`. El proyecto se declara comunidad independiente y no afiliado a Tenstorrent Inc.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de `qwen3_5` (familia Qwen 3.5), con matmuls ternarios ejecutados sobre Tensix (Blackhole) |
| Parámetros totales | No disponible (el modelo base se denomina "6gb"; no se detalla el recuento de parámetros) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4224 tokens (`max_model_len = 4224`) |
| Tipos de cuantización | Ternaria en formato `bfp2` / `ternary-bfp2c` (BFP2 sobre Tensix); pesos publicados en 8,92 GB |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (bundle y scripts); pesos bajo Apache-2.0 de `LoyalAI/loyal-6gb` |
| Formato de pesos | Bundle de despliegue con pesos ternarios `ternary-bfp2c/` (8,92 GB) consumidos por `tensix-runner`; no se indica GGUF ni safetensors estándar en el bundle. La model card referencia `loyal-6gb.gguf` como referencia de paridad |

## Arquitectura y entrenamiento

El modelo subyacente es `LoyalAI/loyal-6gb`, identificado en las etiquetas como perteneciente a la familia `qwen3_5`. Los pesos se han convertido a representación ternaria en formato `bfp2c` (bloque flotante de 2 bits) para su ejecución en los núcleos Tensix del chip Blackhole `P150`. La ejecución la realizan `tensix-runner` y `tensix-kernels`, con commits fijados en `install.sh`, sobre la pila `ttnn==0.83.0`. La cadena de herramientas es `tensix-bfp-gptq` del repositorio de Xylolabs, orientada a cuantización GPTQ con precisión reducida para Tensor/Tensix.

No se proporcionan en la información disponible datos de entrenamiento del modelo base: número de tokens, composición del dataset, ni si hubo RLHF, DPO o etapas de post-entrenamiento. Tampoco se detallan innovaciones como decodificación especulativa o atención lineal. La innovación técnica destacable del bundle es la ejecución de matmuls ternarios en hardware Blackhole con dos niveles de fidelidad seleccionables: por defecto `HiFi2` y, mediante la variable de entorno `TENSIX_TERNARY_FIDELITY=hifi4`, `HiFi4`. La primera ejecución compila kernels TT-NN por longitud de prompt en el directorio `.tt-cache`.

## Capacidades

- Generación de texto autoregresiva mediante servidor HTTP compatible con OpenAI.
- Tool calling y comprobación de herramientas vía `tt-model check --tools`.
- Ejecución de prompts con hasta 4224 tokens de contexto.
- Inferencia sobre un único chip Blackhole `P150` con pesos ternarios de 8,92 GB.
- Soporte de dos modos de fidelidad de matmul ternario (`HiFi2` por defecto, `HiFi4` configurable).
- Gestión del ciclo de vida del modelo mediante `tt-model-manager` (`pull`, `serve`, `check`, `stop`).
- Idiomas soportados: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo de razonamiento extendido: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación de modelos ternarios en hardware Tenstorrent: el bundle permite medir paridad numérica frente a `loyal-6gb.gguf` y comparar fidelidades `HiFi2`/`HiFi4` sobre un Blackhole `P150` sin montar una pila de GPU.
- Prototipado de asistentes conversacionales de un solo usuario: el servidor OpenAI-compatible con `max_num_seqs = 1` encaja en estaciones de trabajo donde un desarrollador prueba prompts de hasta 4224 tokens.
- Integración en pipelines de agentes de código: la model card incluye un prompt listo para agentes de programación que ejecutan `tt-model pull`, `serve` y `check --tools`, útil para validar tool calling en el chip.
- Benchmark de rendimiento de prefill y decode en Blackhole: el bundle enlaza las métricas medidas en un `p300c`, lo que permite reproducir curvas de latencia y throughput en `p150`.
- Despliegue local en entornos con restricciones de suministro de GPU: al ejecutarse sobre un chip Blackhole, ofrece una alternativa para inferencia de texto con pesos de 8,92 GB fuera de CUDA.
- Investigación sobre cuantización ternaria: al estar los pesos en `ternary-bfp2c` y el pipeline basado en `tensix-bfp-gptq`, sirve para estudiar degradación de calidad frente al modelo base en Apache-2.0.
- Servidor de pruebas para clientes compatibles con OpenAI: cualquier SDK que apunte a `http://localhost:20000` puede consumir el endpoint para pruebas de integración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a `Xylolabs/loyal-6gb-Tenstorrent-Tensix` para las cifras de prefill y decode medidas en un Blackhole `p300c` y para la comprobación de paridad frente a `loyal-6gb.gguf`, pero esos valores no se incluyen en la información proporcionada.

## Requisitos de hardware

- Acelerador obligatorio: un chip Tenstorrent Blackhole `P150` (la model card cita `p300c` para las mediciones de rendimiento).
- Sistema operativo: Linux x86_64.
- Controlador: TT-KMD >= 2.11.
- Herramientas: `tt-model-manager` (`tt-model`), `ttnn==0.83.0`, SFPI `7.96.0` (instalado por `install.sh` en el venv del bundle si falta).
- Memoria del chip: los pesos ternarios ocupan 8,92 GB, por lo que el despliegue está dimensionado para la memoria del Blackhole `P150`.
- VRAM en GPU: no aplica; el bundle no está pensado para CUDA. No se indica opción de ejecución en GPU consumer.
- Despliegue: `tt-model pull Xylolabs/loyal-6gb-tt-model --with-weights`, `tt-model serve ... --port 20000`, con servidor HTTP compatible con OpenAI; no se mencionan vLLM, llama.cpp, Ollama ni TGI como backends de este bundle (la etiqueta `vllm` aparece en los tags, sin detalles de uso).
- Latencia y throughput: no disponibles en la información proporcionada; se remite a la model card del repositorio de pesos.
- Nota operativa: la primera ejecución compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que añade latencia inicial.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/loyal-6gb-tt-model` (bundle) | No disponible (base "6gb") | 4224 tokens | Blackhole `P150` | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| `LoyalAI/loyal-6gb` (modelo base) | No disponible | No disponible | GPU/servidor estándar | Apache-2.0 | Hugging Face |
| `Xylolabs/loyal-6gb-Tenstorrent-Tensix` (pesos ternarios) | No disponible | No disponible | Blackhole (Tensix) | No disponible en la información | Hugging Face |
| `loyal-6gb.gguf` (referencia de paridad) | No disponible | No disponible | CPU/GPU con llama.cpp | No disponible en la información | Citado en la model card |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Servidor de una sola petición concurrente (`max_num_seqs = 1`): no apto para cargas con múltiples usuarios simultáneos sin capa de encolado externa.
- Ventana de contexto limitada a 4224 tokens (`max_model_len = 4224`), inferior a la de muchos modelos de la familia Qwen 3.5.
- Los matmuls ternarios se ejecutan por defecto en `HiFi2`; para mayor fidelidad numérica hay que definir `TENSIX_TERNARY_FIDELITY=hifi4`, con impacto previsible en rendimiento (no cuantificado en la información disponible).
- La primera ejecución compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que incrementa la latencia de arranque y el uso de disco.
- Requiere hardware específico (Blackhole `P150`), Linux x86_64, TT-KMD >= 2.11 y SFPI `7.96.0`; no hay ruta documentada para GPU convencional.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingüe ni evaluar sesgos por idioma.
- No se han publicado benchmarks ni evaluación de alucinación en la información disponible; la cuantización ternaria puede degradar la calidad respecto al modelo base y no se aportan métricas de paridad en esta ficha.
- Sesgos conocidos: no disponibles.
- Licencia Apache-2.0 en bundle, scripts y pesos, permisiva para uso comercial; deben conservarse `LICENSE` y `NOTICE` (Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc.).
- Proyecto comunitario independiente: no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la madurez y el soporte de la comunidad son limitados.

## Enlaces

- Bundle en Hugging Face: https://huggingface.co/Xylolabs/loyal-6gb-tt-model
- Modelo base: https://huggingface.co/LoyalAI/loyal-6gb
- Pesos ternarios para Tenstorrent Tensix: https://huggingface.co/Xylolabs/loyal-6gb-Tenstorrent-Tensix
- Runner Tensix: https://github.com/XylolabsInc/tensix-runner
- Kernels Tensix: https://github.com/XylolabsInc/tensix-kernels
- Pipeline de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Gestor de modelos Tenstorrent: https://github.com/tenstorrent/tt-model-manager
- Recursos gráficos del proyecto: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
