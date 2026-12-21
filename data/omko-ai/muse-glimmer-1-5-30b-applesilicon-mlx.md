# omko-ai/Muse-Glimmer-1.5-30B-AppleSilicon-MLX

## Resumen

Muse-Glimmer-1.5-30B-AppleSilicon-MLX es una cuantización en formato MLX del modelo denso Muse-Glimmer-1.5-30B, desarrollado originalmente por Meta Superintelligence Labs y adaptado por omko-ai para su ejecución local en Macs con Apple silicon mediante el runtime oMLX. Está pensado para cargas de trabajo agénticas y de programación, con entrada multimodal de texto e imagen, y requiere un Mac con al menos 48 GB de memoria unificada.

El repositorio ocupa 27,5 GB en disco, incluye la torre de visión cuantizada a 8 bits (aproximadamente 2 GB) y se distribuye bajo licencia OOML. En pruebas del autor sobre un Mac mini con Apple M5 Pro (48 GB) genera unos 11 tokens por segundo en oMLX, con una fidelidad respecto al modelo BF16 original de 0,0014 de KLD medio y un 98,7 % de coincidencia en el token superior.

Su relevancia radica en que ofrece una alternativa de despliegue local en hardware de Apple para un modelo de 30B orientado a agentes, con una API compatible con OpenAI servida en localhost, lo que facilita integrarlo en aplicaciones y flujos existentes sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo denso de 30B parámetros (detalles internos no disponibles) |
| Parametros totales | 30B (según el nombre del modelo; recuento de parámetros sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit (pesos MLX); torre de visión a 8 bits |
| Idiomas soportados | No disponible |
| Licencia | OOML (license_name: ooml) |
| Formato de pesos | MLX (safetensors); repo de 27,5 GB |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Entrada | Texto e imagen |
| Runtime | oMLX 0.8.7 o superior, macOS 15 o superior |
| Libreria | mlx |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

Se trata de un modelo denso de 30B parámetros según la model card, orientado a trabajo agéntico y programación. La ficha no proporciona detalles sobre la arquitectura interna (tipo de transformer, mecanismos de atención, etc.), el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá del pipeline multimodal texto-imagen.

La contribución de este repositorio es la cuantización: omko-ai aplica su receta "Omko Fit v1" para producir una build MLX de 27,48 GB que incluye la torre de visión a 8 bits. El autor reporta métricas de fidelidad frente al BF16 original medidas sobre 373.948 tokens generados a partir de 200 prompts de chat, código, uso de herramientas, matemáticas y multilingüe: KLD medio de 0,0014 y 98,7 % de coincidencia en el token superior, valores que sitúan esta build entre las más fieles de las seis comparadas.

## Capacidades

- Generación de texto conversacional en formato chat.
- Entrada multimodal texto-imagen (pipeline image-text-to-text); la API acepta contenido `image_url`.
- Orientado a tareas agénticas y de programación, según la descripción del modelo base.
- Servidor local con API compatible con OpenAI en `http://localhost:8000/v1`, lo que permite integrarlo con clientes y frameworks existentes.
- Ejecución local en Apple silicon mediante oMLX, sin necesidad de GPU dedicada.
- Parámetros de muestreo recomendados: temperature 1.0, top-p 0.95, top-k 64.
- Soporte de tool calling, agentes multi-paso y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente de programación local en Mac: el modelo puede atender consultas de código y razonamiento en un flujo conversacional servido por la API compatible con OpenAI de oMLX, lo que permite conectarlo a editores o agentes de terminal sin enviar datos a la nube.
- Automatización agéntica en estación de trabajo: al estar diseñado para trabajo agéntico, puede ejecutarse como backend de un agente que planifica y ejecuta pasos múltiples en local, con la ventaja de que los datos permanecen en el equipo.
- Análisis de imágenes con texto: la entrada multimodal permite describir, resumir o extraer información de capturas, diagramas o documentos escaneados desde una aplicación local.
- Prototipado de aplicaciones con API OpenAI: al exponer un endpoint compatible, se puede desarrollar y probar aplicaciones usando el SDK de OpenAI apuntando a localhost, y migrar después a un servicio en la nube sin cambiar el código.
- Procesamiento de documentos con contexto conversacional: útil para resumir o responder preguntas sobre material textual y visual en un entorno con requisitos de privacidad.
- Evaluación comparativa de cuantizaciones: investigadores pueden reproducir las métricas de KLD y coincidencia de token superior del autor para estudiar el impacto de la cuantización 8-bit en MLX frente a otras builds (GGUF, oQ6e, oQ8e, etc.).
- Despliegue en flotas de Mac: en organizaciones con Macs Apple silicon de 48 GB o más, el modelo puede distribuirse como servicio local estandarizado mediante oMLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de la cuantización frente al modelo BF16 original:

| Build | Tamano (GB) | Mean KLD | Same top token |
|---|---|---|---|
| OsaurusAI JANG_6M | 25,98 | 0,0021 | 98,4 % |
| joaoalvarenga 6bit | 26,48 | 0,0063 | 97,2 % |
| merge-pt oQ6e | 27,17 | 0,0029 | 98,2 % |
| Omko MLX (esta build) | 27,48 | 0,0014 | 98,7 % |
| merge-pt oQ8e | 33,44 | 0,0005 | 99,2 % |
| netprojects 8bit | 33,44 | 0,0009 | 98,9 % |

Las métricas se midieron sobre 373.948 tokens generados a partir de 200 prompts (chat, código, tool-use, matemáticas y multilingüe) no usados para construir las builds. KLD mide la divergencia de probabilidades sobre los 1.024 tokens más probables del original; cuanto menor, mejor.

## Requisitos de hardware

- Memoria: el autor indica que requiere un Mac con Apple silicon y 48 GB de memoria unificada; el repo pesa 27,5 GB en disco.
- GPU recomendadas: Apple M5 Pro con 48 GB (configuración probada, Mac mini). No se documentan otros chips.
- Cabe en consumer GPU: no aplica a GPU dedicadas; está orientado a Apple silicon. Existe una build GGUF separada para llama.cpp en NVIDIA y otras GPU desde 12 GB (entrada solo de texto).
- Opciones de despliegue: oMLX 0.8.7 o superior (macOS 15 o superior), con servidor de API compatible con OpenAI; también `omlx-cli serve --port 8000` sin la app.
- Rendimiento: 11 tokens por segundo en un Mac mini con Apple M5 Pro (48 GB) en oMLX, con muestreo temperature 1.0, top-p 0.95, top-k 64.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | KLD / fidelidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-AppleSilicon-MLX (esta build) | 27,48 GB (30B denso) | No disponible | KLD 0,0014; 98,7 % top token | OOML | Hugging Face, MLX |
| OsaurusAI JANG_6M | 25,98 GB | No disponible | KLD 0,0021; 98,4 % | No disponible | Hugging Face |
| joaoalvarenga 6bit | 26,48 GB | No disponible | KLD 0,0063; 97,2 % | No disponible | Hugging Face |
| merge-pt oQ6e | 27,17 GB | No disponible | KLD 0,0029; 98,2 % | No disponible | Hugging Face |
| merge-pt oQ8e | 33,44 GB | No disponible | KLD 0,0005; 99,2 % | No disponible | Hugging Face |
| netprojects 8bit | 33,44 GB | No disponible | KLD 0,0009; 98,9 % | No disponible | Hugging Face |
| omko-ai GGUF (llama.cpp) | No disponible | No disponible | No disponible | OOML | Hugging Face, GGUF |

La build de Omko ofrece la mejor fidelidad entre las builds de ~26-27 GB, con un tamaño intermedio entre las opciones de 6 bits y las de 8 bits de 33,44 GB. No se dispone de comparativas con modelos de otros autores de la misma categoría.

## Limitaciones y advertencias

- Requiere hardware específico: Mac con Apple silicon y 48 GB de memoria unificada; no es desplegable en GPU dedicadas ni en equipos con menos RAM.
- Dependencia de oMLX 0.8.7 o superior y macOS 15 o superior; el autor recomienda evitar release candidates.
- La licencia OOML ("other") no es una licencia estándar conocida como Apache 2.0 o MIT; es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- El recuento de parámetros de 30B proviene del nombre del modelo y está marcado como no verificado en Hugging Face; no debe inferirse VRAM a partir de él.
- No hay datos sobre idiomas soportados, longitud de contexto ni sesgos conocidos.
- Riesgo de alucinación: no documentado en la model card; como en cualquier modelo generativo, debe validarse la salida en producción.
- Las métricas de fidelidad (KLD) se midieron en GPU desde copias BF16 exactas, no en el propio Mac; el rendimiento real en Apple silicon se limita al dato de 11 tokens por segundo reportado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es inexistente.
- La build GGUF del mismo autor solo admite entrada de texto, a diferencia de esta build MLX que soporta imagen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Muse-Glimmer-1.5-30B-AppleSilicon-MLX
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Build GGUF para llama.cpp: https://huggingface.co/omko-ai/Muse-Glimmer-1.5-30B-llama_cpp-GGUF
- Runtime oMLX: https://github.com/jundot/omlx
- Descarga oMLX 0.8.7 (macOS 26/27): https://github.com/jundot/omlx/releases/download/v0.8.7/oMLX-0.8.7-macos26-27.dmg
- Descarga oMLX 0.8.7 (macOS 15): https://github.com/jundot/omlx/releases/download/v0.8.7/oMLX-0.8.7-macos15-sequoia.dmg
- Receta Omko Fit v1: https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
- Herramienta uv: https://docs.astral.sh/uv/
