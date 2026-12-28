# Xylolabs/KORMo-Web-11B-tt-model

## Resumen

KORMo-Web-11B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo de visión-lenguaje KORMo-VL/KORMo-Web-11B sobre un único acelerador Tenstorrent Blackhole P150. No se trata de pesos nuevos: el bundle contiene manifiesto, scripts de instalación e integración con `tt-model-manager`, mientras que los pesos cuantizados en bfp8 (13,27 GB, directorio `bfp8-packed/`) se cargan desde el repositorio hermano Xylolabs/KORMo-Web-11B-Tenstorrent-Tensix.

El modelo base, KORMo-Web-11B, es un derivado de la familia LLaVA-OneVision con aproximadamente 11.000 millones de parámetros, orientado a tareas de navegación web y ejecución de acciones de navegador (generación de llamadas `click` y similares). Esta variante `-tt-model` sirve únicamente la parte textual del modelo: entrada de texto, salida de texto, a través de un servidor HTTP compatible con la API de OpenAI implementado sobre `ttnn==0.83.0`, `tensix-runner` y `tensix-kernels`.

Su relevancia es de nicho pero concreta: ofrece un camino reproducible para ejecutar un modelo de 11B en hardware de Tenstorrent (no NVIDIA) con cuantización de bloque bfp8, lo que interesa a quienes evalúan infraestructura de inferencia alternativa o despliegues en el dispositivo QuietBox 2. La versión actual soporta una sola petición simultánea (`max_num_seqs = 1`) y una longitud máxima de modelo de 4224 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; el modelo base pertenece a la familia LLaVA-OneVision (transformer multimodal, tag `llava_onevision`) |
| Parametros totales | ~11B (según nomenclatura 11B del modelo base; cifra exacta no disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4224 tokens (`max_model_len = 4224` en el servidor de servicio) |
| Tipos de cuantizacion | bfp8 (formato Tenstorrent, pesos en `bfp8-packed/`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos Tenstorrent en bfp8 empaquetado (13,27 GB); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base KORMo-VL/KORMo-Web-11B se etiqueta como `llava_onevision`, lo que implica una arquitectura transformer de visión-lenguaje con proyección de características visuales a tokens del LLM. Esta variante `tt-model` solo sirve el componente textual: no hay información sobre el estado del encoder visual ni sobre si se incluye en el despliegue. El paquete en sí no aporta datos de entrenamiento del modelo base; no se dispone de número de tokens, composición del dataset ni si hubo RLHF o DPO.

La innovación técnica relevante está en el runtime, no en los pesos: ejecución sobre un chip Blackhole P150 mediante kernels Tensix propios (`tensix-runner`, `tensix-kernels`) sobre `ttnn==0.83.0`, con pesos preconformados en bfp8 y un servidor HTTP compatible con OpenAI. La primera ejecución compila los kernels TT-NN; la segunda tardó 3 minutos en 4 núcleos de un Ryzen 9 9950X según la model card. El modo "thinking" está desactivado por defecto y se activa mediante `chat_template_kwargs.enable_thinking = true` (etiquetas think).

## Capacidades

- Generación de texto con soporte de modo razonamiento opcional (etiquetas think, desactivado por defecto).
- Ejecución de acciones de navegador: el modelo está entrenado en acciones de web y puede emitir llamadas de herramienta como `click` aunque se le ofrezcan otras.
- Tool calling / function calling en formato propio del modelo, con devolución de resultados de herramientas en ese mismo formato.
- Servir texto de entrada y texto de salida (la modalidad visual del base no está expuesta en esta variante).
- Compatibilidad con la API HTTP de OpenAI a través de `tt-model serve` en el puerto 20000.
- Capacidades multilingües: no disponible.

## Casos de uso

- Automatización de navegación web en entornos controlados: el modelo puede recibir el estado de una página y emitir acciones como `click`, integrándose en un bucle agente-cliente que ejecute las acciones y devuelva resultados en el formato esperado por el modelo.
- Despliegue en hardware Tenstorrent no NVIDIA: útil para laboratorios que evalúan o producen sobre Blackhole P150 y QuietBox 2 y necesitan un LLM de 11B con licencia permisiva.
- Banco de pruebas de cuantización bfp8: sirve para medir la pérdida de calidad de KORMo-Web-11B al pasar a bfp8 y estudiar el impacto en tareas de acción web.
- Agente de un solo usuario para asistentes de escritorio o CLI: con `max_num_seqs = 1`, encaja en escenarios interactivos unipersonales donde no se requiere concurrencia.
- Reproducción de resultados en investigación: el bundle fija commits de `tensix-runner` y `tensix-kernels` en `install.sh`, lo que facilita reproducir una configuración concreta para experimentos comparativos de inferencia.
- Servidor local compatible con OpenAI en prototipos: permite reutilizar clientes existentes que hablan con la API de OpenAI sin cambios de código de cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a Xylolabs/KORMo-Web-11B-Tenstorrent-Tensix para métricas de rendimiento y precisión, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM/memoria del dispositivo: pesos en bfp8 con tamaño de 13,27 GB; el modelo requiere un único chip Blackhole P150.
- GPU/acelerador recomendado: Tenstorrent Blackhole P150 (1 chip). No se indica compatibilidad con NVIDIA u otros aceleradores a través de este bundle.
- Requisitos de sistema: Linux x86_64, TT-KMD >= 2.11, `tt-model-manager` instalado; `install.sh` instala SFPI 7.96.0 en el venv del bundle si es necesario.
- Despliegue: `tt-model pull`, `tt-model serve --port 20000`, `tt-model check` y `tt-model stop`; servidor HTTP compatible con OpenAI sobre `ttnn==0.83.0`.
- Concurrencia y latencia: `max_num_seqs = 1` y `max_model_len = 4224`; la compilación inicial de kernels TT-NN es costosa y una segunda ejecución tardó 3 minutos en 4 núcleos de Ryzen 9 9950X. No se publican cifras de tokens por segundo.
- No cabe en GPU de consumo: el despliegue depende de un chip Blackhole P150.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|
| KORMo-Web-11B-tt-model (este) | ~11B (modelo base) | 4224 tokens | Apache-2.0 | 1 Blackhole P150 (bfp8) |
| KORMo-VL/KORMo-Web-11B (base) | ~11B | No disponible | Apache-2.0 | No disponible |
| Xylolabs/KORMo-Web-11B-Tenstorrent-Tensix | ~11B | No disponible | Apache-2.0 | Tenstorrent Tensix (pesos bfp8) |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de alternativas de la misma categoría con datos verificables en la información proporcionada. El modelo base conserva la modalidad visual completa; las variantes Tenstorrent están orientadas a ejecución cuantizada bfp8 en hardware específico.

## Limitaciones y advertencias

- Solo se sirve el componente textual: el modelo no atiende entradas de imagen en esta variante, aunque el base sea multimodal.
- Concurrencia limitada a una petición simultánea (`max_num_seqs = 1`), lo que lo descarta para cargas multi-cliente.
- Ventana de contexto recortada a 4224 tokens frente al contexto potencial del base (no disponible).
- Sesgos conocidos: no se documenta en la información disponible.
- Riesgo de alucinación: no se documenta; el modelo está orientado a acciones web y puede emitir llamadas `click` no intencionadas cuando se le ofrecen otras herramientas.
- Requiere hardware y software muy específicos: Linux x86_64, Blackhole P150, TT-KMD >= 2.11 y `tt-model-manager`; no es portable a otros aceleradores.
- La compilación inicial de kernels TT-NN añade latencia de arranque importante.
- Licencia Apache-2.0 para scripts y manifiesto (copyright de Jiyong Youn y Xylolabs Inc.); los pesos siguen la licencia del modelo base (apache-2.0). El proyecto es comunitario y no está afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; comunidad muy pequeña, poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/KORMo-Web-11B-tt-model
- Modelo base: https://huggingface.co/KORMo-VL/KORMo-Web-11B
- Pesos Tenstorrent (bfp8): https://huggingface.co/Xylolabs/KORMo-Web-11B-Tenstorrent-Tensix
- Guía de ejecución en el Model Zoo: https://modelzoo.xylolabs.com/m/kormo-web-11b-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
