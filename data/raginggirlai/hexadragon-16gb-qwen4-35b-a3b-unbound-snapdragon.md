# RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Unbound-Snapdragon

## Resumen
HexaDragon-16GB-Qwen4-35B-A3B-Unbound-Snapdragon es una cuantizacion GGUF de Qwen4-35B-A3B-Unbound (nokeep.ai), un modelo MoE multimodal de tipo instructivo sin censura distribuido bajo licencia Apache 2.0. El paquete lo publica RagingGirlAI y esta pensado para ejecutar un modelo de un modelo MoE de 35B parametros activos 3B (55.518.065.792 parametros totales segun metadatos del Hub) en equipos Snapdragon X con 16 GB de RAM, usando tanto CPU como NPU bajo Linux ARM64.

El repositorio separa los pesos en dos ficheros GGUF de unos 11,6 y 11,5 GB, de modo que la tabla n-gram (la mitad del total) permanece en SSD mediante `--lazy-mode on` y solo la parte principal ocupa RAM; ademas incluye un proyector de vision (0,6 GB) y un modelo borrador para decodificacion especulativa. La cuantizacion emplea una receta denominada RSI (recursive self-improvement) derivada del build RSI16-486 de la variante Chiseled, generada automaticamente mediante un agente que mide y itera.

Su relevancia actual es doble: por un lado demuestra la viabilidad de llevar modelos MoE de decenas de miles de millones de parametros a portatiles con NPU Snapdragon; por otro, al estar basado en un modelo "uncensored", plantea consideraciones concretas de seguridad para cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (derivada de Qwen4-35B-A3B) |
| Parametros totales | 55.518.065.792 (metadatos del Hub; el nombre del modelo indica 35B) |
| Parametros activos | 3B (segun la denominacion A3B del modelo base) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de `llama-server -c 32768`) |
| Tipos de cuantizacion | IQ2_S (pesos principales) + proyector de vision Q8_0 |
| Idiomas soportados | en, zh, multilingue (segun tags del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp b13489 o superior); fichero adicional de borrador `.hd16` para el motor HexaDragon |

Componentes del repositorio:

| Fichero | Descripcion | Tamano (GB) |
|---|---|---:|
| `HexaDragon-Qwen4-35B-A3B-Unbound-RSI16-486-IQ2_S-00001-of-00002.gguf` | Pesos principales | 11,6 |
| `HexaDragon-Qwen4-35B-A3B-Unbound-RSI16-486-IQ2_S-00002-of-00002.gguf` | Tabla n-gram (permanece en SSD) | 11,5 |
| `mmproj-Qwen4-35B-A3B-Q8_0.gguf` | Proyector de vision | 0,6 |
| `mtp-HexaDragon-Qwen4-35B-A3B-Chiseled-2.0-bits.hd16` | Modelo borrador para decodificacion especulativa | 0,2 |

Tamano total del repositorio: 24,0 GB.

## Arquitectura y entrenamiento
El modelo base es Qwen4-35B-A3B-Unbound (release v2.0) de nokeep.ai, una variante "uncensored" de la familia Qwen4-35B-A3B, que es un transformer con mezcla de expertos (MoE), 55.518.065.792 parametros totales y 3 mil millones activos por token. La model card no detalla datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) ni innovaciones de atencion del modelo base; esta ficha es una cuantizacion, no un reentrenamiento.

La innovacion destacable de esta publicacion es el proceso de cuantizacion: la receta `RSI16-486` proviene de un flujo de mejora recursiva (recursive self-improvement) en el que un agente de IA construye una version, la mide y genera la siguiente, aplicado originalmente a Qwen4-35B-A3B Chiseled. Para Unbound se reutiliza la receta sin un ciclo RSI propio, al considerarse tecnicamente el mismo modelo. La separacion en dos ficheros GGUF con `--lazy-mode on` permite que la tabla n-gram (11,5 de 24,0 GB) resida en SSD en lugar de RAM. El motor propietario HexaDragon-16GB (Rust, bajo Omarchy/Linux) reparte ejecucion entre CPU y NPU de Snapdragon X y usa un modelo borrador de 0,2 GB para decodificacion especulativa.

## Capacidades
- Generacion de texto conversacional multi-turno en ingles, chino y multilingue.
- Entrada multimodal imagen-texto: el pipeline es `image-text-to-text` y se distribuye un proyector de vision `mmproj` de 0,6 GB.
- Razonamiento, codigo y matematicas: el modelo base proviene de la familia Qwen4, orientada a tareas de razonamiento; no hay benchmarks que lo confirmen en esta publicacion.
- Contexto de hasta 32.768 tokens segun el ejemplo de arranque con `llama-server`.
- Respuestas sin restricciones de seguridad ("uncensored"): el autor advierte expresamente de que no existen salvaguardas.
- Integracion con agentes de programacion (OpenCode, Claude Code, Codex) mediante el prompt de instalacion de la model card.
- Compatibilidad con llama.cpp b13489+ y con el motor HexaDragon para decodificacion especulativa.

## Casos de uso
- Asistente de codigo local en portatil Snapdragon X: con 16 GB de RAM se puede ejecutar un MoE de 35B (3B activos) en local y conectarlo a un agente de programacion, eliminando el envio de codigo a la nube.
- Analisis de imagenes y texto combinados: el proyector `mmproj-Qwen4-35B-A3B-Q8_0.gguf` permite consultas sobre capturas, diagramas o documentacion escaneada en un equipo sin GPU dedicada.
- Procesamiento multilingue en/zh: el modelo soporta chino e ingles, util en soporte y traduccion tecnica en entornos con ambos idiomas.
- Laboratorio de investigacion sobre cuantizacion extrema: el paquete sirve como referencia reproducible de cuantizacion IQ2_S con tabla n-gram en SSD y decodificacion especulativa en NPU.
- Despliegue en campo o entornos desconectados: modelos de 35B ejecutandose en un portatil ARM64 sin red, con la tabla n-gram en SSD para reducir huella de memoria.
- Evaluacion de modelos sin censura para estudios de alineacion y seguridad: el autor documenta el comportamiento sin salvaguardas, lo que permite comparar filtros de sistemas de moderacion.
- Redaccion larga con contexto de 32k tokens: la combinacion de decodificacion especulativa (modelo borrador de 0,2 GB) y `--lazy-mode on` reduce el coste de generacion en equipos con memoria limitada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las mediciones completas se realizaron sobre la variante Chiseled (build RSI16-486) y que Unbound solo se comprobo brevemente, sin publicar cifras en este repositorio.

## Requisitos de hardware
- RAM: objetivo de 16 GB; el autor mide 3,1 GB de RAM fija bajo Linux. El fichero principal (11,6 GB) se carga en RAM en la medida en que haya espacio y el resto se lee desde SSD.
- GPU/NPU: disenado para Snapdragon X con 16 GB, usando CPU y NPU conjuntamente mediante el motor HexaDragon-16GB.
- Para 32 GB de memoria, el autor dirige a la variante HexaDragon-32GB.
- Consumer GPU: no hay datos de ejecucion en GPU dedicada; al ser GGUF de llama.cpp, es teoricamente ejecutable con llama.cpp en cualquier equipo donde los 11,6 GB del fichero principal quepan en VRAM o RAM mapeada, pero no se han publicado mediciones.
- Opciones de despliegue: llama.cpp (b13489 o superior) con `mmproj` y `--lazy-mode on`; motor HexaDragon-16GB (`engine-omarchy-v2` lee los GGUF; `engine-omarchy-v1` usa formato propio); el autor recomienda el motor ToRc (https://github.com/Rendeverance/ToRc) para uso amigable y desaconseja HexaDragon para produccion.
- Latencia y throughput: no disponibles. El borrador `.hd16` de 0,2 GB acelera la generacion en el motor HexaDragon mediante decodificacion especulativa, sin cifras publicadas.
- Estado de Windows: `engine-windows` esta vacio; el autor solicita colaboradores para el port.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| HexaDragon-16GB Qwen4-35B-A3B-Unbound | 55,5B totales / 3B activos | 32.768 | GGUF IQ2_S + mproj | Apache 2.0 | Disponible (989 descargas, 1 like) |
| nokeepai/Qwen4-35B-A3B-Unbound | 55,5B totales / 3B activos | no disponible | pesos completos | no disponible | Base de este paquete |
| HexaDragon-16GB Qwen4-35B-A3B Chiseled | mismo modelo base, receta propia | no disponible | GGUF | no disponible | Origen de la receta de cuantizacion |
| HexaDragon-32GB Qwen4-35B-A3B-Unbound | mismo modelo base | no disponible | GGUF | no disponible | Orientado a 32 GB de RAM |

No hay datos de rendimiento comparado (benchmarks) en la informacion proporcionada para construir una tabla de metricas.

## Limitaciones y advertencias
- Modelo sin censura ni salvaguardas, segun el propio autor: las respuestas pueden ser erroneas, ofensivas o daninas. No es adecuado para atencion al publico sin filtros externos.
- La cuantizacion IQ2_S implica una perdida de precision significativa respecto al modelo base; no se han publicado mediciones de degradacion.
- La tabla n-gram supone 11,5 de 24,0 GB; con `--lazy-mode` desactivado o en memorias inferiores a 16 GB el rendimiento cae por el acceso a SSD.
- Motor HexaDragon: el autor lo desaconseja expresamente para produccion; la version para Windows no existe.
- Licencia Apache 2.0, coherente con uso comercial, pero debe revisarse `NOTICE` para creditos y la licencia del modelo base (`nokeepai/Qwen4-35B-A3B-Unbound`) puede imponer condiciones adicionales no reflejadas aqui.
- El modelo solo se comprobo brevemente; las mediciones completas son de la variante Chiseled.
- Idiomas documentados: ingles y chino; el soporte multilingue del modelo base no esta cuantificado.
- "Unbound" y la ausencia de filtros incrementan el riesgo de alucinacion y de contenido no seguro, especialmente sin moderacion en el pipeline.

## Enlaces
- Hugging Face: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Unbound-Snapdragon
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Variante Chiseled (origen de la receta RSI): https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Variante de 32 GB: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Unbound-Snapdragon
- Motor ToRc: https://github.com/Rendeverance/ToRc
- Motor HexaDragon v2: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Unbound-Snapdragon/tree/main/engine-omarchy-v2
- Motor HexaDragon v1: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Unbound-Snapdragon/tree/main/engine-omarchy-v1
- Directorio de motores para Windows: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Unbound-Snapdragon/tree/main/engine-windows
- Licencia: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Unbound-Snapdragon/blob/main/LICENSE
- Avisos y creditos: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Unbound-Snapdragon/blob/main/NOTICE
- Foro de discusiones: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Unbound-Snapdragon/discussions
- Distribucion Omarchy Linux: https://omarchy.org
