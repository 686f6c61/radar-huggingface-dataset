# Xylolabs/flint-tt-model

## Resumen

`Xylolabs/flint-tt-model` es un paquete de despliegue (bundle) publicado por Xylolabs que permite ejecutar el modelo de lenguaje `RecursiveSI/flint` sobre hardware Tenstorrent Blackhole `P150` (un único chip Blackhole). No se trata de un modelo entrenado desde cero, sino de un artefacto de inferencia: incluye manifiesto, scripts de instalación y referencia a pesos cuantizados en formato `bfp4` alojados en el repositorio `Xylolabs/flint-Tenstorrent-Tensix` (23,33 GB, revisión `c7843f24c212`).

El problema que resuelve es la puesta en marcha de un LLM en aceleradores Tenstorrent sin pasar por el stack de CUDA: expone un servidor HTTP compatible con la API de OpenAI mediante `tensix-runner` sobre `ttnn==0.83.0`, y se gestiona con la herramienta `tt-model` de Tenstorrent (`tt-model-manager`). Es relevante ahora porque demuestra un flujo completo de cuantización GPTQ a formato `bfp4` orientado a la arquitectura Tensix y porque amplía el ecosistema de inferencia más allá de NVIDIA y AMD.

La información pública disponible es escasa en cuanto a arquitectura y entrenamiento del modelo base: la model card no detalla parámetros, longitud de contexto nativa ni composición del dataset. Sí documenta restricciones operativas concretas: servidor de una sola petición simultánea (`max_num_seqs = 1`) y `max_model_len = 4224`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base `RecursiveSI/flint`; el paquete usa cuantización GPTQ a `bfp4` para Tensix) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 4224 tokens (`max_model_len` configurado en el servidor) |
| Tipos de cuantizacion | `bfp4` (block floating point de 4 bits, empaquetado en `bfp4-packed/`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (scripts y manifiesto); pesos sujetos a la licencia de `RecursiveSI/flint`, también Apache-2.0 |
| Formato de pesos | Pesos cuantizados `bfp4` empaquetados en `bfp4-packed/` (23,33 GB), cargados desde `Xylolabs/flint-Tenstorrent-Tensix` |

## Arquitectura y entrenamiento

El paquete no entrena ni ajusta el modelo: es un envoltorio de despliegue para `RecursiveSI/flint`. La capa técnica propia de Xylolabs es la ruta de cuantización GPTQ hacia `bfp4` (block floating point de 4 bits), un formato nativo de la arquitectura Tensix que reduce el peso en memoria respecto a FP16 y encaja con las unidades de cómputo del chip Blackhole. El repositorio asociado del pipeline es `XylolabsInc/tensix-bfp-gptq`.

La ejecución se realiza con `tensix-runner` sobre `ttnn==0.83.0`, con un servidor HTTP compatible con OpenAI. El entorno requiere Linux x86_64, un chip Blackhole `P150`, TT-KMD >= 2.11 y `tt-model-manager`; `install.sh` aprovisiona SFPI 7.96.0 en el entorno virtual del bundle si es necesario. No se han publicado datos sobre número de tokens de entrenamiento, composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto en modo chat mediante servidor HTTP compatible con la API de OpenAI.
- Soporte de tool calling: la model card incluye la comprobación `tt-model check --tools`, lo que indica que el bundle expone y valida el uso de herramientas.
- Gestión del ciclo de vida del modelo con `tt-model pull`, `tt-model serve`, `tt-model check` y `tt-model stop`.
- Ejecución sobre acelerador Tenstorrent Blackhole `P150` con pesos cuantizados a `bfp4`.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Servicio local de generación de texto en una estación de trabajo con Blackhole `P150`: se levanta con `tt-model serve --port 20000` y se consume desde cualquier cliente compatible con la API de OpenAI, sin depender de CUDA.
- Evaluación de hardware Tenstorrent en laboratorio: permite medir latencia y throughput reales de un LLM cuantizado a `bfp4` sobre un único chip Blackhole antes de decidir un despliegue mayor.
- Integración en pipelines de agentes con tool calling: el servidor valida el soporte de herramientas con `tt-model check --tools`, lo que facilita probar flujos de llamada a funciones contra un endpoint local.
- Prototipado de aplicaciones de chat con prompts de hasta 4224 tokens: adecuado para tareas de resumen, clasificación o respuesta a preguntas sobre documentos cortos en un entorno aislado.
- Verificación de la cadena de cuantización GPTQ a `bfp4`: útil para equipos que quieran reproducir el pipeline `tensix-bfp-gptq` con otros modelos base y comparar precisión frente al modelo original.
- Demostraciones y pruebas de concepto en ferias o entornos sin GPU: el bundle se instala con `tt-model pull --with-weights` y arranca un servidor completo en hardware no-NVIDIA.
- Benchmarking reproducible de kernels TT-NN: la primera ejecución compila los kernels (12 minutos en 4 núcleos de un Ryzen 9 9950X) y las siguientes arrancan en 150 segundos, lo que permite medir coste de compilación y de arranque en frío.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a `Xylolabs/flint-Tenstorrent-Tensix` para mediciones de rendimiento e informes de precisión, pero esos datos no están incluidos en la información proporcionada.

Datos operativos sí documentados:

| Metrica | Valor |
|---|---|
| Peticiones concurrentes | 1 (`max_num_seqs = 1`) |
| Longitud máxima de modelo | 4224 tokens |
| Primera compilación de kernels TT-NN | 12 minutos (4 núcleos de Ryzen 9 9950X) |
| Arranque posterior | 150 segundos |
| Tamano de pesos `bfp4-packed/` | 23,33 GB |

## Requisitos de hardware

- Acelerador obligatorio: un chip Tenstorrent Blackhole `P150`. No hay soporte documentado para GPU NVIDIA, AMD ni ejecución en CPU.
- Memoria: los pesos `bfp4-packed/` ocupan 23,33 GB, por lo que se necesita capacidad de memoria del dispositivo suficiente para alojarlos junto con las cachés de inferencia.
- Host: Linux x86_64, TT-KMD >= 2.11 y SFPI 7.96.0 (aprovisionado por `install.sh` en el entorno virtual del bundle).
- No cabe en GPU de consumo: el formato `bfp4` y el runtime `ttnn` son específicos de Tensix.
- Opciones de despliegue: `tt-model-manager` (`tt-model pull`, `tt-model serve`) con `tensix-runner` sobre `ttnn==0.83.0`; el servidor expone una API compatible con OpenAI en el puerto indicado (ejemplo: 20000). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, pese a que la etiqueta `vllm` aparece en los tags del repositorio.
- Latencia y throughput: no disponibles. La model card remite al repositorio de pesos para las mediciones.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de parámetros, contexto ni benchmarks del modelo base `RecursiveSI/flint`, ni de alternativas comparables, por lo que no es posible establecer una comparación cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Plataforma |
|---|---|---|---|---|
| `Xylolabs/flint-tt-model` (base `RecursiveSI/flint`) | No disponible | 4224 tokens (configurado) | Apache-2.0 | Tenstorrent Blackhole `P150` |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Servidor de una sola petición simultánea (`max_num_seqs = 1`): no es apto para cargas concurrentes ni para producción con múltiples usuarios.
- Ventana de contexto limitada a 4224 tokens, muy por debajo de los modelos actuales de propósito general.
- Primera ejecución muy lenta (12 minutos de compilación de kernels TT-NN); el arranque posterior baja a 150 segundos, pero sigue siendo un coste relevante en despliegues efímeros.
- Dependencia estricta de hardware: solo Blackhole `P150`; no hay ruta de ejecución en GPU ni en CPU.
- Sesgos conocidos: no disponible. Al no publicarse detalles del dataset de entrenamiento, no se pueden evaluar sesgos ni cobertura idiomática.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Restricciones de licencia: scripts y manifiesto son Apache-2.0; los pesos heredan la licencia de `RecursiveSI/flint` (Apache-2.0), que permite uso comercial, pero conviene verificar los términos del modelo base antes de desplegar.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario muy limitados.
- Idiomas soportados no documentados: no se puede asumir un buen rendimiento en castellano sin evaluarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/flint-tt-model
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Pesos cuantizados: https://huggingface.co/Xylolabs/flint-Tenstorrent-Tensix
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Pipeline de cuantización GPTQ a bfp4: https://github.com/XylolabsInc/tensix-bfp-gptq
- Gestor de modelos Tenstorrent: https://github.com/tenstorrent/tt-model-manager
