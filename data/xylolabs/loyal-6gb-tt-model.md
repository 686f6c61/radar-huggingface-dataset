# Xylolabs/loyal-6gb-tt-model

## Resumen

`Xylolabs/loyal-6gb-tt-model` es un paquete de despliegue (bundle) para servir el modelo de lenguaje `LoyalAI/loyal-6gb` sobre un único acelerador Tenstorrent Blackhole `P150`, exponiendo un servidor HTTP compatible con la API de OpenAI. No es un modelo nuevo: es una integración de inferencia que carga pesos ternarios previamente cuantizados (`ternary-bfp2c/`, 8,92 GB) desde el repositorio `Xylolabs/loyal-6gb-Tenstorrent-Tensix` y los ejecuta con los runtimes `tensix-runner` y `tensix-kernels` sobre `ttnn==0.83.0`.

El interés del proyecto es que demuestra inferencia de un modelo de ~6 GB de pesos en formato ternario (cuantización BFP2, con matmuls ternarios ejecutados en precisión HiFi2 o HiFi4) sobre hardware no-GPU, con un flujo de gestión reproducible mediante `tt-model-manager` (`tt-model pull`, `serve`, `check`, `stop`). Está orientado a desarrolladores que quieren levantar un endpoint de generación de texto y tool calling en un entorno Tenstorrent, no a quienes buscan entrenar o ajustar el modelo.

La ficha se centra en lo que el bundle documenta: requisitos de plataforma, formato de servicio, límites de contexto y opciones de fidelidad numérica. Los datos de arquitectura interna, dataset de entrenamiento y benchmarks del modelo base no están publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `LoyalAI/loyal-6gb`; el bundle lo describe con la etiqueta `qwen3_5`, sin detalle de capas) |
| Parametros totales | no disponible (tamaño de pesos ternarios: 8,92 GB en `ternary-bfp2c/`) |
| Parametros activos | no aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4224 tokens (`max_model_len = 4224` en el servidor) |
| Tipos de cuantizacion | ternaria BFP2 (`bfp2`, carpeta `ternary-bfp2c/`); fidelidad de matmul configurable HiFi2 (por defecto) o HiFi4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y manifiesto del bundle; pesos siguen la licencia de `LoyalAI/loyal-6gb`, Apache-2.0) |
| Formato de pesos | pesos ternarios BFP2 servidos desde `Xylolabs/loyal-6gb-Tenstorrent-Tensix`; el bundle referencia también una comparación con `loyal-6gb.gguf` |

## Arquitectura y entrenamiento

El bundle no documenta la arquitectura interna del modelo base. Lo que sí especifica es la ruta de ejecución: los pesos ternarios se cargan en un chip Blackhole `P150` y las matmuls ternarias se ejecutan con kernels Tensix propios (`tensix-kernels`) y el runner `tensix-runner`, con commits fijados en `install.sh` y dependencia de `ttnn==0.83.0`. La fidelidad numérica de esas matmuls es un parámetro de entorno: HiFi2 por defecto y HiFi4 si se define `TENSIX_TERNARY_FIDELITY=hifi4`.

En el plano de servicio, el bundle arranca un servidor HTTP compatible con OpenAI con `max_num_seqs = 1` (una sola petición concurrente) y `max_model_len = 4224`. El primer arranque compila kernels TT-NN por longitud de prompt en el directorio `.tt-cache`, lo que implica un coste de compilación inicial y una caché dependiente de las longitudes de prompt usadas. No hay información sobre tokens de entrenamiento, composición del dataset ni si el modelo base recibió RLHF o DPO.

## Capacidades

- Generación de texto en un endpoint HTTP compatible con OpenAI (`/v1` estilo chat completions).
- Tool calling: el bundle incluye una comprobación específica (`tt-model check --tools`) y, desde el cambio del 2026-12-27, devuelve los resultados de herramientas en el formato propio del modelo y conserva las etiquetas de herramienta en las respuestas.
- Modo de razonamiento opcional: el thinking está desactivado por defecto y se activa por petición con `"chat_template_kwargs": {"enable_thinking": true}` (etiquetas think).
- Ejecución en un único chip Blackhole `P150` con `tt-model-manager` como gestor de ciclo de vida (pull, serve, check, stop).
- Concurrencia limitada a una petición simultánea (`max_num_seqs = 1`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión, audio u otras modalidades: no disponibles; el pipeline declarado es `text-generation`.

## Casos de uso

- Asistente de chat local sobre Tenstorrent: levantar `tt-model serve` en un host con Blackhole `P150` y consumir el endpoint desde una interfaz propia; adecuado cuando se quiere inferencia fuera de GPU con un contrato de API estándar.
- Agente con tool calling en un flujo controlado: el soporte de herramientas y la comprobación `tt-model check --tools` permiten validar el ciclo de llamada a función antes de integrarlo en un agente; la ventana de 4224 tokens acota los prompts con muchas herramientas.
- Automatización de tareas de texto de longitud media (resúmenes, clasificación, extracción): el límite de 4224 tokens encaja en documentos cortos y conversaciones de pocos turnos.
- Entornos de evaluación y benchmarking de hardware Tenstorrent: el bundle sirve como referencia reproducible para medir prefill y decode en Blackhole, con la comparación frente a `loyal-6gb.gguf` publicada en el repositorio de pesos.
- Despliegue en infraestructura con requisitos de eficiencia numérica: los pesos ternarios BFP2 (8,92 GB) y la opción HiFi2/HiFi4 permiten ajustar el compromiso entre fidelidad y coste de cómputo.
- Integración en pipelines de CI para validación de modelos: `tt-model pull --with-weights`, `serve` y `check` se pueden encadenar en scripts para verificar que un bundle arranca y responde correctamente tras un cambio de versión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las velocidades de prefill y decode, medidas en un chip Blackhole `p300c`, y la comprobación de paridad frente a `loyal-6gb.gguf` están en el repositorio `Xylolabs/loyal-6gb-Tenstorrent-Tensix`, pero esos valores no aparecen en la información proporcionada.

## Requisitos de hardware

- Acelerador: un chip Tenstorrent Blackhole `P150` (las mediciones de rendimiento citadas se hicieron en un `p300c`).
- Sistema operativo y software: Linux x86_64, TT-KMD >= 2.11, `tt-model-manager` (`tt-model`), `ttnn==0.83.0`; `install.sh` provisiona SFPI `7.96.0` en el venv del bundle si es necesario.
- Memoria: los pesos ternarios ocupan 8,92 GB en `ternary-bfp2c/`; no se publica una estimación de VRAM porque el destino no es GPU.
- GPU consumer: no aplica; el bundle está atado a hardware Tenstorrent, no a CUDA.
- Despliegue: servidor HTTP compatible con OpenAI gestionado por `tt-model` (`pull`, `serve`, `check`, `stop`); la etiqueta `vllm` aparece en los tags del repositorio, pero la ruta documentada es el servidor del bundle.
- Almacenamiento y arranque: el primer lanzamiento compila kernels TT-NN por longitud de prompt en `.tt-cache`, por lo que la latencia de la primera petición de cada longitud es mayor.
- Throughput y latencia: no disponibles en la información proporcionada; con `max_num_seqs = 1` el servicio procesa una petición cada vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `Xylolabs/loyal-6gb-tt-model` (bundle) | no disponible (pesos ternarios de 8,92 GB) | 4224 tokens | Apache-2.0 | Hugging Face + `tt-model-manager` | Servidor OpenAI sobre Blackhole `P150`, una petición concurrente |
| `LoyalAI/loyal-6gb` (modelo base) | no disponible | no disponible | Apache-2.0 | Hugging Face | Modelo original que el bundle sirve |
| `Xylolabs/loyal-6gb-Tenstorrent-Tensix` | no disponible | no disponible | no disponible | Hugging Face | Pesos ternarios BFP2 y datos de rendimiento/paridad |
| `loyal-6gb.gguf` | no disponible | no disponible | no disponible | referenciado en la model card | Referencia de paridad frente a la ejecución en Tenstorrent |

No se dispone de datos de benchmarks ni de especificaciones de parámetros para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Dependencia de hardware: requiere Linux x86_64, un chip Blackhole `P150` y TT-KMD >= 2.11; no es desplegable en GPU convencionales.
- Concurrencia mínima: `max_num_seqs = 1` limita el servicio a una petición simultánea, lo que descarta cargas de producción con tráfico concurrente.
- Contexto corto: `max_model_len = 4224` tokens restringe documentos largos y conversaciones multi-turno extensas.
- Coste de arranque: la compilación de kernels TT-NN por longitud de prompt en `.tt-cache` añade latencia en el primer uso de cada longitud.
- Fidelidad numérica: las matmuls ternarias se ejecutan en HiFi2 por defecto; no se documenta el impacto en calidad frente a HiFi4 ni frente a los pesos originales.
- Idiomas soportados: no disponibles, por lo que no se puede garantizar cobertura multilingüe.
- Sesgos y alucinación: no hay información publicada sobre sesgos ni tasas de alucinación del modelo base.
- Licencia: scripts y manifiesto del bundle son Apache-2.0; los pesos siguen la licencia de `LoyalAI/loyal-6gb` (Apache-2.0), que conviene verificar antes de uso comercial.
- Marcas: proyecto comunitario independiente, sin afiliación ni respaldo de Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación externa.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/loyal-6gb-tt-model
- Modelo base: https://huggingface.co/LoyalAI/loyal-6gb
- Pesos ternarios Tenstorrent Tensix: https://huggingface.co/Xylolabs/loyal-6gb-Tenstorrent-Tensix
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/loyal-6gb-tt-model/
- Gestor de modelos Tenstorrent: https://github.com/tenstorrent/tt-model-manager
- Runner Tensix: https://github.com/XylolabsInc/tensix-runner
- Kernels Tensix: https://github.com/XylolabsInc/tensix-kernels
- Repositorio de cuantización BFP/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
