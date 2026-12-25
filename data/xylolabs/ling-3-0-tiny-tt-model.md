# Xylolabs/Ling-3.0-tiny-tt-model

## Resumen

Ling-3.0-tiny-tt-model es un paquete de despliegue publicado por Xylolabs que sirve el modelo inclusionAI/Ling-3.0-tiny sobre un único acelerador Tenstorrent Blackhole P150. No se trata de un modelo entrenado desde cero, sino de un bundle que combina los pesos cuantizados del modelo base en formato BFP4 (15,80 GB) con un servidor HTTP compatible con la API de OpenAI implementado sobre `tensix-runner` y `ttnn==0.83.0`.

El modelo base, Ling-3.0-tiny, pertenece a la familia Ling de inclusionAI y se etiqueta con la arquitectura `bailing_hybrid`, lo que indica un diseño híbrido de atención y capas recurrentes/lineales. El paquete está orientado a desarrolladores que quieren ejecutar inferencia de texto de forma local sobre hardware Tenstorrent sin pasar por GPUs convencionales, apoyándose en las herramientas `tt-model-manager` y `tt-model-catalog`.

Su relevancia radica en que demuestra un flujo de despliegue reproducible y reproducible mediante agentes de programación en un stack emergent: cuantización BFP4 para Tenstorrent, compilación previa de kernels TT-NN y un servidor compatible con OpenAI con soporte de tool calling. El bundle se publicó en diciembre de 2026 y su licencia MIT (heredada del modelo base) permite uso comercial sin restricciones relevantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida (`bailing_hybrid`, familia Ling de inclusionAI); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (límite del servidor, `max_model_len = 4096`) |
| Tipos de cuantizacion | BFP4 (punto flotante de 4 bits bloqueado, formato nativo de Tenstorrent) |
| Idiomas soportados | no disponible |
| Licencia | MIT para los pesos; Apache-2.0 para los scripts y el manifiesto del bundle |
| Formato de pesos | Formato propio de Tenstorrent/TT-NN (directorio `bfp4/`, 15,80 GB); no safetensors estándar ni GGUF |

## Arquitectura y entrenamiento

El modelo base inclusionAI/Ling-3.0-tiny se etiqueta con `bailing_hybrid`, un identificador que apunta a una arquitectura híbrida entre atención y mecanismos recurrentes o de estado, típica de las familias Ling/Bailing. La información disponible no detalla el número de capas, la dimensión de los estados ocultos ni la proporción entre atención y capas lineales.

El componente específico de Xylolabs es la ruta de cuantización y ejecución: los pesos se almacenan en BFP4 (un formato de punto flotante de 4 bits con bloqueo, equivalente funcional a una cuantización de ultra baja precisión para Tensix). El repo referenciado `tensix-bfp-gptq` sugiere que la cuantización se generó con una técnica de tipo GPTQ adaptada a BFP4. La ejecución se hace mediante `tensix-runner` sobre `ttnn==0.83.0`, que compila los kernels TT-NN la primera vez (aproximadamente 18 minutos en un Ryzen 9 9950X con 4 núcleos) y los cachea en `.tt-cache`. La información sobre datos de entrenamiento, tokens vistos y técnicas de alineamiento (RLHF/DPO) no está disponible en la ficha.

## Capacidades

- Generación de texto autoregresiva en un servidor HTTP compatible con OpenAI.
- Soporte de tool calling verificado por el propio bundle (`tt-model check --tools`).
- Integración con agentes de programación mediante un prompt estándar que lanza el despliegue en `tt-model`.
- Ejecución local sobre un único chip Tenstorrent Blackhole P150, sin GPU convencional.
- Servidor multimodal no disponible (solo `text-generation`).
- El modelo base hereda presumiblemente las capacidades de razonamiento y código de la familia Ling-3.0-tiny, aunque la ficha no documenta benchmarks propios.
- Ventana de contexto efectiva limitada a 4096 tokens por la configuración del servidor.

## Casos de uso

- Despliegue local en un único Blackhole P150 para inferencia de texto en entornos de desarrollo donde no se quiere (o no se puede) usar GPU NVIDIA: el flujo `tt-model pull` → `tt-model serve` levanta un endpoint compatible con OpenAI listo para clientes estándar.
- Integración con agentes de código: el prompt de "quickstart with agents" permite que un agente (por ejemplo, un asistente de programación) descargue, sirva y verifique el modelo de forma autónoma, lo que facilita la evaluación en pipelines de CI.
- Generación de texto con tool calling en prototipos de asistentes internos: el servidor expone la interfaz `tools`, por lo que clientes tipo `openai` Python pueden invocar funciones declaradas sin cambios.
- Evaluación de precisión de la cuantización BFP4 frente al modelo en BF16 original: como los pesos del paquete provienen del repo `Ling-3.0-tiny-Tenstorrent-Tensix`, se pueden comparar salidas y métricas de calidad para estudiar el impacto de 4 bits.
- Investigación sobre hardware alternativo a GPU en inferencia LLM: el paquete documenta tiempos de compilación (19 minutos la primera vez, 15 segundos en arranques posteriores) y sirve como caso de estudio reproducible para medir overhead de TT-NN.
- Servicios de generación con casos de baja concurrencia (un solo usuario o una sola petición simultánea): con `max_num_seqs = 1` el diseño encaja en escenarios de demo, prototipado o automatización batch secuencial, no en servidores de alta concurrencia.
- Pruebas de integración de aplicaciones existentes con un backend distinto al de GPUs: cualquier cliente que hable OpenAI-format puede apuntar a `--port 20000` y validar contratos de API (streaming, tools, roles) sin reescribir código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La ficha remite a [Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix](https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix) para las mediciones de benchmark y los informes de precisión, pero esos datos no se detallan en este paquete.

## Requisitos de hardware

- Acelerador obligatorio: un chip Tenstorrent Blackhole P150 (una única unidad). No hay ruta documentada para GPU convencional.
- Sistema operativo: Linux x86_64.
- Requisitos de software: TT-KMD ≥ 2.11, `ttnn==0.83.0`, `tt-model-manager` y el repositorio `tensix-runner` fijado a un commit concreto.
- Espacio en disco: los pesos BFP4 ocupan 15,80 GB; además hay que sumar la caché de kernels TT-NN que se genera en la primera ejecución (`.tt-cache`).
- Compilación inicial: aproximadamente 19 minutos en un Ryzen 9 9950X con 4 núcleos (18 de ellos compilando kernels TT-NN). Los arranques posteriores tardan unos 15 segundos por el reaprovechamiento de la caché.
- Servidor: puerto configurable (por defecto 20000 en el ejemplo), `max_num_seqs = 1`, `max_model_len = 4096`.
- Throughput y latencia: no disponibles; no se publican tasas de tokens/s ni latencias p50/p99 en la información disponible.
- Opciones de despliegue: `tt-model serve` (servidor HTTP OpenAI-compatible) sobre `tensix-runner` y `tt-model-manager`. La integración con vLLM aparece en los tags del repo (`vllm`), pero la ficha no detalla cómo se usa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Estado en la ficha |
|---|---|---|---|---|---|
| Xylolabs/Ling-3.0-tiny-tt-model | no disponible (BFP4 15,80 GB) | 4096 | MIT (pesos) / Apache-2.0 (scripts) | 1 × Blackhole P150 | Este paquete |
| inclusionAI/Ling-3.0-tiny | no disponible | no disponible | MIT | GPUs convencionales | Modelo base |
| Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix | no disponible (bfp4/, 15,80 GB) | no disponible | MIT (hereda) | Tenstorrent | Repo de pesos, referenciado en la ficha |
| Otros modelos híbridos de ~tamaño similar (p. ej. familias recurrentes/lineales tipo Mamba-híbridos) | no disponible | no disponible | no disponible | GPU | no disponible |

La comparación cuantitativa de rendimiento no es posible con la información disponible: no se han publicado niveles de acierto en benchmarks ni parámetros del modelo base en esta ficha. A nivel estructural, la diferencia clave con el modelo base es el formato de pesos (BFP4 para Tensix) y el servidor de ejecución específico de Tenstorrent, no el modelo en sí.

## Limitaciones y advertencias

- Restricción de concurrencia: el servidor está limitado a una sola secuencia simultánea (`max_num_seqs = 1`), lo que descarta usos con concurrencia real en producción.
- Contexto corto: `max_model_len = 4096`; no sirve para tareas que requieran ventanas mayores salvo que se modifique el servidor (no documentado).
- Hardware exótico: requiere Linux x86_64, TT-KMD ≥ 2.11 y un Blackhole P150; no hay soporte para macOS, Windows, ARM ni GPUs NVIDIA/AMD en esta ruta.
- Tiempo de arranque en frío: 19 minutos la primera vez (compilación de kernels TT-NN). Los reinicios sin caché (por ejemplo, borrado de `.tt-cache` o un contenedor nuevo) repiten el coste.
- Cuantización de muy baja precisión (BFP4): es esperable una degradación de calidad frente al modelo base en tareas sensibles (matemáticas, código largo, seguimiento de instrucciones complejas). La ficha no publica las métricas de impacto.
- Idiomas soportados no documentados: no se confirma español ni multilingüismo, por lo que debe validarse empíricamente.
- Riesgo de alucinación y sesgos: no se publica evaluación de sesgo ni estudios de seguridad para el modelo base.
- Licencia: los pesos heredan MIT (uso comercial permitido con atribución de la licencia); los scripts del bundle son Apache-2.0. No hay afiliación ni respaldo por parte de Tenstorrent Inc., cuyas marcas registradas se mencionan en el aviso.
- Uso de vLLM: aparece en los tags, pero la ficha no documenta una ruta de despliegue con vLLM; no se debe asumir compatibilidad directa.
- Idiomas y sesgos regionales: no disponibles; al no haber datos hay que tratarlos como desconocidos hasta hacer pruebas propias.

## Enlaces

- Repositorio Hugging Face del paquete: https://huggingface.co/Xylolabs/Ling-3.0-tiny-tt-model
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Pesos del modelo para Tenstorrent/Tensix: https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix
- Proyecto `tensix-bfp-gptq` (cuantización BFP4): https://github.com/XylolabsInc/tensix-bfp-gptq
- `tensix-runner` (servidor OpenAI-compatible sobre ttnn): https://github.com/XylolabsInc/tensix-runner/tree/9321318d563400d3d7c6b881439fbe96f6af324d
- `tt-model-manager` (gestor de despliegue): https://github.com/tenstorrent/tt-model-manager
