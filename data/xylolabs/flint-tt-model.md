# Xylolabs/flint-tt-model

## Resumen

flint-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo base RecursiveSI/flint sobre aceleradores Tenstorrent Blackhole P150 (un único chip Blackhole) mediante tensix-runner sobre ttnn 0.83.0, exponiendo un servidor HTTP compatible con la API de OpenAI. No es un modelo nuevo: es un artefacto de integración (manifiesto, scripts y catálogo) que apunta a pesos ya convertidos al formato bfp4 del repositorio Xylolabs/flint-Tenstorrent-Tensix.

La relevancia del artefacto es de infraestructura más que algorítmica: demuestra un flujo reproducible de `pull`, `serve`, `check` y `stop` con tt-model-manager, con provisión automática de SFPI 7.96.0 en el entorno virtual del bundle. El caso de uso es la inferencia local de texto en hardware Tenstorrent fuera del ecosistema GPU convencional, con un servidor de una sola petición simultánea y una ventana máxima configurada de 4224 tokens.

La información pública disponible es muy escasa: la model card no documenta arquitectura, número de parámetros, datos de entrenamiento ni benchmarks propios, y remite a otros repositorios para métricas y pesos. Esta ficha refleja únicamente lo que consta en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la de RecursiveSI/flint, no documentada en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4224 tokens como máximo configurado en el servidor (`max_model_len = 4224`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | bfp4 (bloques empaquetados `bfp4-packed/`, 23.33 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y manifiesto del bundle); pesos según RecursiveSI/flint, Apache-2.0 |
| Formato de pesos | bfp4-packed, cargados desde Xylolabs/flint-Tenstorrent-Tensix (revisión `c7843f24c212`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo: únicamente se identifica como un fine-tune de RecursiveSI/flint orientado a generación de texto (`text-generation`). No constan datos sobre número de capas, dimensiones, mecanismo de atención, número de tokens de entrenamiento, composición del dataset, ni si se aplicaron etapas de RLHF o DPO.

La innovación técnica documentada corresponde al stack de ejecución, no al modelo: pesos cuantizados en bfp4 empaquetado para el formato de bloque soportado por Tensix, ejecución sobre un único chip Blackhole P150 mediante tensix-runner y ttnn 0.83.0, y exposición a través de un servidor HTTP compatible con OpenAI. El arranque compila kernels TT-NN de forma perezosa: la primera ejecución tardó 12 minutos tras la descarga en 4 núcleos de un Ryzen 9 9950X, y las siguientes 150 segundos.

## Capacidades

- Generación de texto en modo completado/chat mediante API compatible con OpenAI.
- Soporte de tool calling: la model card incluye la comprobación `tt-model check --tools`, lo que indica que el servidor expone function calling.
- Ejecución de un único flujo concurrente (`max_num_seqs = 1`), con ventana máxima de 4224 tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Razonamiento extendido, visión, audio o modo thinking: no disponibles.
- Integración con agentes de programación a través de un prompt de arranque documentado.

## Casos de uso

- Inferencia local en hardware Tenstorrent: desplegar un modelo de texto en un chip Blackhole P150 sin GPU NVIDIA, usando `tt-model serve` y consumiendo el endpoint con `/v1/chat/completions`. Adecuado por la compatibilidad con el cliente OpenAI estándar.
- Prototipado de aplicaciones con la API de OpenAI: apuntar un cliente existente al puerto 20000 para validar prompts y flujos antes de migrar a un proveedor hospedado, avoiding cambios de código.
- Automatización de agentes de código: usar el modelo como backend de un agente que ejecuta instrucciones de instalación y verificación (`tt-model pull`, `tt-model check`) en entornos de investigación.
- Evaluación de tool calling en entornos restringidos: `tt-model check --tools` permite una prueba rápida de function calling antes de construir un pipeline más complejo.
- Laboratorios de docencia e investigación: un servidor de una sola petición y ventana de 4224 tokens encaja en ejercicios guiados de prompting y en pruebas de reproducibilidad sin concurrencia.
- Benchmarking de cuantización bfp4: comparar la calidad de las respuestas con los pesos bfp4 empaquetados frente a otras ejecuciones del mismo modelo base, siempre con la limitación de una sola secuencia.
- Punto de partida para portar variantes del modelo base: reutilizar el manifiesto y los scripts Apache-2.0 del bundle para empaquetar otros checkpoints sobre tensix-runner.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a Xylolabs/flint-Tenstorrent-Tensix para mediciones e informes de precisión, pero no incluye cifras. Los únicos datos de rendimiento concretos son los tiempos de arranque: 12 minutos en la primera ejecución tras la descarga (compilación de kernels TT-NN) y 150 segundos en arranques posteriores, medidos en 4 núcleos de un Ryzen 9 9950X.

## Requisitos de hardware

- Acelerador: un chip Tenstorrent Blackhole P150 (requisito obligatorio; no hay soporte documentado para otros dispositivos).
- Software de sistema: Linux x86_64, TT-KMD >= 2.11, tt-model-manager, ttnn 0.83.0 y SFPI 7.96.0 (provisionado por `install.sh` en el entorno virtual del bundle).
- Almacenamiento: los pesos bfp4-packed ocupan 23.33 GB, además de los artefactos del bundle y los kernels compilados.
- VRAM en GPU: no disponible; el bundle está pensado para ejecutarse en hardware Tenstorrent, no en GPU NVIDIA o AMD.
- Cabe en GPU de consumo: no, por ausencia de backend documentado para GPU convencional.
- Opciones de despliegue: tt-model-manager (`tt-model pull`, `tt-model serve`) con servidor HTTP compatible con OpenAI en el puerto 20000; vLLM aparece únicamente como etiqueta, sin instrucciones específicas; llama.cpp, Ollama y TGI no están documentados.
- Concurrencia y latencia: una sola secuencia simultánea (`max_num_seqs = 1`) y máximo de 4224 tokens; no se publican cifras de tokens por segundo ni de latencia por token.

## Comparativa con modelos similares

No disponible. La información proporcionada no identifica otros paquetes de despliegue para Tenstorrent Blackhole comparables, y el modelo base RecursiveSI/flint no incluye especificaciones que permitan tabular una comparación de parámetros, contexto o rendimiento.

| Aspecto | flint-tt-model | Alternativas comparables |
|---|---|---|
| Tipo de artefacto | Bundle de despliegue sobre Blackhole P150 | no disponible |
| Modelo base | RecursiveSI/flint (Apache-2.0) | no disponible |
| Contexto máximo declarado | 4224 tokens | no disponible |
| Licencia | Apache-2.0 (scripts y manifiesto) y pesos Apache-2.0 | no disponible |
| Disponibilidad | Hugging Face, 0 descargas, 0 likes en la fecha de la ficha | no disponible |

## Limitaciones y advertencias

- El servidor admite una sola petición simultánea (`max_num_seqs = 1`) y una longitud máxima de 4224 tokens, lo que impide cargas concurrentes y conversaciones largas.
- La primera ejecución requiere compilar kernels TT-NN: 12 minutos medidos en 4 núcleos de un Ryzen 9 9950X, además de la descarga de 23.33 GB de pesos.
- Dependencia estricta de un entorno concreto: Linux x86_64, Blackhole P150, TT-KMD >= 2.11, ttnn 0.83.0 y SFPI 7.96.0; no hay informe de compatibilidad con otras versiones.
- No hay resultados públicos de benchmarks ni evaluación de calidad bfp4 en la información disponible, por lo que el riesgo de degradación por cuantización no está cuantificado.
- Riesgo de alucinación y sesgos: no documentados por el autor. Al tratarse de un fine-tune de un modelo del que no constan datos de entrenamiento, la evaluación de sesgos queda pendiente.
- Idiomas soportados no declarados: no se puede asumir cobertura multilingüe ni comportamiento correcto fuera del idioma de entrenamiento del modelo base.
- Licencia: los scripts y el manifiesto son Apache-2.0 con copyright de Jiyong Youn (hletrd) y Xylolabs Inc.; los pesos siguen la licencia de RecursiveSI/flint (Apache-2.0). Las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.; el proyecto es una iniciativa comunitaria independiente no afiliada ni patrocinada por Tenstorrent.
- El artefacto registra 0 descargas y 0 likes, sin historial de uso que permita inferir estabilidad en producción.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/flint-tt-model
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Pesos bfp4 empaquetados: https://huggingface.co/Xylolabs/flint-Tenstorrent-Tensix
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (recursos gráficos y código): https://github.com/XylolabsInc/tensix-bfp-gptq
