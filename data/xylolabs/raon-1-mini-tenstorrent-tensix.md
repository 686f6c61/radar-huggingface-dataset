# Xylolabs/Raon-1-mini-Tenstorrent-Tensix

## Resumen

Raon-1-mini-Tenstorrent-Tensix es una version cuantizada del modelo base KRAFTON/Raon-1-mini, publicada por Xylolabs y optimizada para el hardware de IA de Tenstorrent (arquitectura Tensix). El paquete redistribuye los pesos en formatos de punto flotante por bloques (`bfloat4_b` y `bfloat8_b`) que coinciden de forma exacta con la rejilla numerica de `ttnn`, la libreria de bajo nivel de TT-Metal, de modo que las matrices lineales cuantizadas se cargan sin conversion adicional en aceleradores Blackhole y Wormhole.

El modelo resuelve un problema concreto de despliegue: ejecutar un LLM de gran tamano sobre silicio no-GPU con precision reducida y perdida de calidad controlada. El repositorio ocupa 32,7 GB y la carpeta principal empaquetada (BFP4m) pesa 27,392 GB, con una divergencia media de KL frente a BF16 de 0,063145 y un Top-1 del 89,52 %. La licencia es Apache 2.0 y el pipeline declarado es `text-generation`.

Su relevancia actual radica en que permite evaluar modelos abiertos sobre hardware alternativo a NVIDIA, con pesos ya adaptados al formato nativo del acelerador y sin necesidad de recompilar el grafo de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, detalles no publicados en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b`, `bfloat8_b` (block-floating-point), `bf16` para normas y embeddings |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16 con matrices lineales en rejilla `ttnn.bfloat4_b` / `ttnn.bfloat8_b`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base KRAFTON/Raon-1-mini en la documentacion proporcionada. La model card de esta variante solo describe el proceso de cuantizacion: se aplica GPTQ con correccion OBS (Optimal Brain Surgeon) para proyectar los pesos lineales sobre la rejilla de punto flotante por bloques de Tenstorrent.

La estrategia de precision es mixta y selectiva. Las capas gate/up de MLP y los expertos de capas intermedias usan `bfloat4_b`; las proyecciones `down_proj`, los expertos compartidos, las primeras y ultimas cuatro capas y la atencion usan `bfloat8_b`; las normas y los embeddings permanecen en `bf16`. La mencion a "expertos" y "expertos compartidos" sugiere una arquitectura de mezcla de expertos (MoE), aunque el numero de expertos y parametros activos no se detalla.

La cuantizacion se publica con metricas de fidelidad: KL medio frente a BF16 de 0,063145 y Top-1 del 89,52 %. El repositorio incluye la carpeta `bfp4m/` como unica variante empaquetada en esta release inicial (2026-12-04).

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`).
- Ejecucion nativa en aceleradores Tenstorrent Tensix mediante TT-NN y TT-Metal.
- Carga directa con `transformers` o con el stack TT-NN, segun indica la model card.
- Capacidades de razonamiento, codigo, matematicas o vision: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas no esta declarado).
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: cargar la carpeta `bfp4m/` con `tensix-runner` y servir generacion de texto sobre tarjetas Blackhole o Wormhole, aprovechando que los pesos ya estan en la rejilla `ttnn.bfloat4_b`/`ttnn.bfloat8_b` sin conversion en tiempo de carga.
- Evaluacion de calidad de cuantizacion: usar las metricas KL y Top-1 publicadas (0,063145 y 89,52 %) como referencia para comparar variantes BFP4/BFP8 frente al modelo base en BF16 en tareas de generacion.
- Despliegue con restricciones de memoria: la variante empaquetada ocupa 27,392 GB frente a los 32,7 GB del repositorio completo, lo que reduce la huella de almacenamiento y de memoria en entornos con presupuesto ajustado.
- Prototipado de pipelines de texto en entornos de investigacion con hardware no-GPU: integrar el modelo via `transformers` para validar prompts y flujos antes de portar la inferencia a TT-NN.
- Benchmarking de silicio alternativo: medir throughput y latencia de un LLM cuantizado en Tensix para comparar con despliegues en GPU, usando el mismo modelo base como referencia.
- Fine-tuning o adaptacion posterior: al estar bajo Apache 2.0 y en safetensors, el modelo puede servir como punto de partida para ajustes o para generar nuevas variantes de cuantizacion con el tooling `tensix-bfp-gptq`.

## Benchmarks y rendimiento

La unica metrica publicada en la informacion disponible es la fidelidad de la cuantizacion frente a BF16:

| Metrica | Valor |
|---|---|
| KL medio frente a BF16 | 0,063145 |
| Top-1 | 89,52 % |
| Tamano empaquetado (BFP4m) | 27,392 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma explicita; el paquete empaquetado ocupa 27,392 GB, por lo que se requiere al menos esa cantidad de memoria del acelerador o del sistema para cargar los pesos completos.
- GPU recomendadas: no aplica de forma nativa; el modelo esta orientado a aceleradores Tenstorrent Tensix (Blackhole, Wormhole). Puede cargarse con `transformers` en GPU, pero sin las ventajas del formato nativo.
- Compatibilidad con GPU de consumo: no disponible; el tamano de 27,392 GB empaquetado supera la memoria de la mayoria de GPU consumer.
- Opciones de despliegue: TT-NN / TT-Metal mediante `tensix-runner`, y `transformers` para carga generica. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Raon-1-mini-Tenstorrent-Tensix | no disponible | no disponible | safetensors BFP4/BFP8 para Tensix | apache-2.0 | Hugging Face |
| KRAFTON/Raon-1-mini (base) | no disponible | no disponible | safetensors (BF16) | no disponible en la informacion | Hugging Face |
| Otras variantes cuantizadas de Raon-1-mini | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria (mismo tamano o misma tarea) en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad medible: KL medio de 0,063145 y Top-1 del 89,52 % frente a BF16.
- El modelo esta disenado para la rejilla numerica de TT-NN; usarlo fuera de Tenstorrent puede requerir conversion de pesos y perder las ventajas de rendimiento.
- No se declaran idiomas soportados, por lo que el comportamiento multilingue no esta garantizado.
- No hay informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad en la documentacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente y no esta afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.
- La fecha de creacion indicada (2026-12-03) y la actualizacion (2026-12-16) deben verificarse antes de adoptar el modelo en un entorno productivo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
