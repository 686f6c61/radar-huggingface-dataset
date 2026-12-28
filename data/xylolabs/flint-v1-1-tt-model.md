# Xylolabs/flint-v1.1-tt-model

## Resumen

flint-v1.1-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo de lenguaje RecursiveSI/flint-v1.1 sobre aceleradores Tenstorrent Blackhole P150 (un solo chip) mediante el runtime tensix-runner sobre ttnn 0.83.0, exponiendo un servidor HTTP compatible con la API de OpenAI. No es un modelo entrenado desde cero, sino una adaptación de inferencia (bundle con manifiesto, scripts y pesos precompilados) de un modelo base de terceros, publicado bajo licencia Apache-2.0.

Su relevancia radica en que traslada la inferencia de un LLM a hardware alternativo al ecosistema NVIDIA/AMD, con pesos empaquetados en formato bfp4 (23,33 GB en el repositorio de pesos Xylolabs/flint-v1.1-Tenstorrent-Tensix) y soporte de *tool calling* en el servidor. El paquete está pensado para Linux x86_64 con TT-KMD >= 2.11 y el gestor tt-model de Tenstorrent, con una ventana de contexto configurada en el servidor de 4224 tokens (`max_model_len = 4224`) y procesamiento de una sola secuencia simultánea (`max_num_seqs = 1`).

El modelo acaba de publicarse (creado el 22 de diciembre de 2026, actualizado el 28 de diciembre de 2026) y no tiene descargas ni *likes* registrados en Hugging Face, por lo que se trata de una pieza de despliegue temprana orientada a desarrolladores que quieran probar el modelo base en Blackhole.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base RecursiveSI/flint-v1.1; el bundle ejecuta pesos empaquetados en bfp4 sobre TT-NN) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 4224 tokens en el servidor (`max_model_len = 4224`) |
| Tipos de cuantizacion | bfp4 (bloques empaquetados `bfp4-packed/`), más la cuantización del pipeline Tensix bfp-GPTQ indicada en los tags |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (scripts y manifiesto del bundle; pesos bajo la licencia del modelo base RecursiveSI/flint-v1.1, apache-2.0) |
| Formato de pesos | bfp4 empaquetado (`bfp4-packed/`), distribuido como bundle tt-model |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna ni sobre los datos de entrenamiento de RecursiveSI/flint-v1.1 en la documentación del bundle. Lo que sí se documenta es el stack de ejecución: el paquete ejecuta el modelo base sobre un único chip Tenstorrent Blackhole P150 usando `tensix-runner` (servidor HTTP compatible con OpenAI) sobre `ttnn==0.83.0`, con pesos cargados desde el repositorio Xylolabs/flint-v1.1-Tenstorrent-Tensix (revisión `026ef7f01e34`, directorio `bfp4-packed/`, 23,33 GB).

El repositorio XylolabsInc/tensix-bfp-gptq sugiere un pipeline de cuantización GPTQ hacia bfp4 adaptado a los bloques Tensix del chip, pero los detalles de calibración, dataset de cuantización y precisión no se especifican en la model card. Tampoco consta información sobre RLHF, DPO u otras fases de alineación. En el servidor, la decodificación está limitada a una petición simultánea (`max_num_seqs = 1`); no se documenta ninguna técnica de decodificación especulativa.

## Capacidades

- Generación de texto con servidor HTTP compatible con la API de OpenAI en el puerto 20000 mediante `tt-model serve`.
- *Tool calling*: el paquete incluye verificación de herramientas (`tt-model check --tools`) y, en la actualización del 27 de diciembre de 2026, devuelve resultados de herramientas en el formato propio del modelo y conserva las etiquetas de herramientas en las respuestas.
- Soporte de agentes: la model card ofrece *quickstart* pensado para agentes de programación (prompt listo para ejecutar el bundle en tt-model).
- Compatibilidad con el ecosistema tt-model-manager y tt-model-cache: descarga de bundle y pesos con `--with-weights` y ejecución gestionada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio, modo pensamiento): no disponibles.

## Casos de uso

- Pruebas de inferencia de LLM en aceleradores Tenstorrent Blackhole P150: un equipo puede usar el bundle para validar flujos de generación de texto en un chip Blackhole sin depender de GPUs NVIDIA, ejecutando el servidor con `tt-model serve` y consultándolo vía endpoint compatible con OpenAI.
- Integración con agentes de programación: el *quickstart* para agentes permite que un agente de código descargue el bundle y lo arranque automáticamente, útil para entornos de desarrollo sobre hardware Tenstorrent.
- Prototipos de *tool calling* en aplicaciones de automatización: dado que el servidor soporta herramientas y `tt-model check --tools` verifica el formato, se puede validar el ciclo de petición-respuesta con llamadas a funciones en un entorno local.
- Entornos de investigación con requisitos de soberanía de hardware: al no usar GPUs habituales, sirve para explorar el rendimiento de modelos open source en equipos con Blackhole y evaluar el coste/latencia frente a soluciones convencionales.
- Servir un único usuario simultáneo en aplicaciones internas de baja concurrencia (`max_num_seqs = 1`, contexto 4224): adecuado para tareas de asistencia local o demonstraciones donde no se requiere escalabilidad productiva.
- Evaluación de cuantización bfp4 frente a otros formatos: el paquete permite comparar latencia y calidad del modelo base en bfp4 sobre TT-NN frente a las publicaciones de rendimiento del repositorio Tenstorrent-Tensix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a Xylolabs/flint-v1.1-Tenstorrent-Tensix para mediciones de rendimiento y precisión, pero no se incluyen números en los datos disponibles.

## Requisitos de hardware

- Acelerador: 1 chip Tenstorrent Blackhole P150 obligatorio; no hay soporte GPU/CPU documentado para este bundle.
- Software: Linux x86_64, TT-KMD >= 2.11, `tt-model` (tt-model-manager) y SFPI 7.96.0, que `install.sh` provisiona en el venv del bundle si es necesario; `ttnn==0.83.0` como runtime.
- Pesos: 23,33 GB en bfp4 empaquetado (revisión `026ef7f01e34` de Xylolabs/flint-v1.1-Tenstorrent-Tensix); el espacio en disco debe contemplar bundle más pesos.
- Primera ejecución: compila los kernels TT-NN; la model card indica que el siguiente lanzamiento tardó 3 minutos en 4 núcleos de un Ryzen 9 9950X.
- Concurrencia y contexto: `max_num_seqs = 1`, `max_model_len = 4224` en el servidor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: en la información proporcionada no se describen modelos comparables ni datos de rendimiento de alternativas para confrontar parámetros, contexto o latencia en el mismo hardware.

## Limitaciones y advertencias

- El bundle está restringido a Blackhole P150 y a la pila de software Tenstorrent (TT-KMD, tt-model, SFPI, ttnn 0.83.0); no es portable a GPUs convencionales.
- Ventana de contexto limitada a 4224 tokens y una única secuencia simultánea (`max_num_seqs = 1`), lo que descarta usos con concurrencia real.
- No hay información sobre idiomas soportados, parámetros del modelo base, dataset de entrenamiento ni sesgos conocidos.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La licencia Apache-2.0 cubre scripts y manifiesto del bundle; los pesos dependen de la licencia de RecursiveSI/flint-v1.1 (apache-2.0). Debe verificarse el aviso y la atribución en despliegues derivados.
- El formato bfp4 implica una cuantización agresiva; la model card no publica métricas de precisión en los datos disponibles, por lo que debe validarse la calidad antes de usos productivos.
- Riesgo de alucinación inherente a un modelo de generación de texto sin datos de evaluación publicados en este bundle; no se especifican garantías de seguridad.
- Repositorio recién publicado (descargas 0, likes 0); posibles cambios en el formato de manifiesto o en la API del servidor, como muestra el *changelog* del 27 de diciembre de 2026.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/flint-v1.1-tt-model
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Pesos para Blackhole (bfp4): https://huggingface.co/Xylolabs/flint-v1.1-Tenstorrent-Tensix
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/flint-v1.1-tt-model/
- Repositorio tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Activos de marca (README): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
