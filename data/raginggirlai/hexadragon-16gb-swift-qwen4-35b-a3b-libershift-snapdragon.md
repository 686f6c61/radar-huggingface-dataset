# RagingGirlAI/HexaDragon-16GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon

## Resumen

HexaDragon-16GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon es una cuantizacion GGUF de un modelo MoE de la familia Qwen4, publicada por RagingGirlAI a partir de akumaburn/Swift-Qwen4-35B-A3B-LiberShift, que a su vez deriva de UkisAI/Swift-Qwen4-35B-A3B. El objetivo declarado es ejecutar modelos de gran tamano en equipos con poca memoria, en particular portatiles con Qualcomm Snapdragon X y 16 GB de RAM bajo Linux ARM64, aunque los ficheros son GGUF estandar de llama.cpp (b13489 o superior) y funcionan en otras plataformas.

La distribucion se reparte en dos ficheros GGUF de aproximadamente 11.6 GB y 11.5 GB (este ultimo es una tabla de n-gramas que el autor recomienda mantener en SSD con `--lazy-mode on`), mas un proyector de vision de 0.6 GB y un modelo borrador de 0.2 GB para el motor propio HexaDragon. El modelo base tiene 55.518.065.792 parametros en los metadatos del Hub (55.5B) con arquitectura MoE y una variante "abliterated" sin censura. La cuantizacion es IQ2_S, extremadamente agresiva, lo que explica que quepa en 16 GB a costa de perdida de calidad.

Es relevante ahora porque muestra una tendencia concreta: llevar modelos MoE de decenas de miles de millones de parametros a ejecucion local en hardware ARM de consumo mediante cuantizacion agresiva, decodificacion especulativa con modelo borrador y un motor hibrido CPU+NPU. La licencia Apache 2.0 facilita su uso, aunque el autor la restringe a proposito de investigacion y advierte de que el modelo no tiene salvaguardas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4 MoE; detalles de capas y expertos no disponibles) |
| Parametros totales | 55.518.065.792 (55.5B, segun metadatos del Hub) |
| Parametros activos | 3B (indicado por la nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | 32.768 tokens (ejemplo de lanzamiento con `-c 32768`; maximo nativo no disponible) |
| Tipos de cuantizacion | IQ2_S (fichero principal) y Q8_0 (proyector de vision); borrador a 2.0 bits en formato `.hd16` |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp b13489+), mas `.hd16` para el borrador del motor HexaDragon |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia Qwen4, en su variante A3B, lo que sugiere 35B de parametros totales con unos 3B activos por token, aunque los metadatos del Hub declaran 55.5B de parametros en los pesos completos. La model card no detalla el numero de capas, expertos, dimensiones de atencion ni la composicion del dataset de entrenamiento. Tampoco se documenta si hubo RLHF, DPO u otra fase de alineacion; el hecho de que el modelo se etiquete como "abliterated" y "uncensored" indica que se ha eliminado o reducido el rechazo aprendido en las capas de alineacion.

La innovacion tecnica de esta publicacion no esta en el entrenamiento sino en la compresion y el despliegue. La cuantizacion IQ2_S se genero con una receta denominada RSI (recursive self-improvement), en la que un agente de IA construye una version, la mide y usa los resultados para construir la siguiente; la receta aplicada aqui es la del build `RSI16-486` del modelo Chiseled, sin RSI propio. El despliegue combina tres piezas: la tabla de n-gramas separada en un segundo GGUF que permanece en SSD, un modelo borrador de 2.0 bits para decodificacion especulativa en el motor HexaDragon, y un motor propio que usa CPU y NPU de Snapdragon X de forma conjunta. El proyector de vision `mmproj-Qwen4-35B-A3B-Q8_0.gguf` habilita entrada de imagenes.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Entrada de imagenes (pipeline `image-text-to-text`) mediante el proyector de vision Q8_0.
- Razonamiento y generacion de codigo, presumiblemente heredados del modelo Qwen4 base; no hay evaluaciones publicadas en la model card.
- Modo sin censura: el modelo no aplica salvaguardas de contenido, lo que permite respuestas sobre temas que otros modelos rechazan.
- Ejecucion local en dispositivos con 16 GB de memoria, incluidos portatiles Snapdragon X bajo Linux ARM64.
- Decodificacion especulativa con modelo borrador en el motor HexaDragon para acelerar la generacion.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en portatil Snapdragon X con 16 GB: el modelo se ejecuta con llama-server y `--lazy-mode on`, manteniendo la tabla de n-gramas en SSD y dejando 3.1 GB de RAM fijos mas el fichero principal en memoria; es adecuado para quien quiere un modelo de 55B sin GPU dedicada.
- Analisis de imagenes en local: cargando el proyector `mmproj-Qwen4-35B-A3B-Q8_0.gguf` junto al modelo principal, se pueden describir capturas, diagramas o documentos escaneados sin enviar datos a la nube.
- Generacion de codigo en entornos aislados: el formato GGUF estandar permite integrarlo en llama.cpp o en el motor HexaDragon y usarlo como asistente de programacion en equipos sin conexion, con la ventaja de que el modelo no filtra contenido.
- Investigacion sobre cuantizacion extrema: el repositorio sirve como caso de estudio reproducible de IQ2_S sobre un MoE de 55B, con la receta RSI documentada y ficheros separados para medir el impacto de cada componente.
- Despliegue en ARM64 Linux con NPU: el motor `engine-omarchy-v2` combina CPU y NPU de Snapdragon X, util para prototipos de inferencia hibrida en hardware de consumo.
- Evaluacion de decodificacion especulativa: el borrador `mtp-HexaDragon-Qwen4-35B-A3B-Chiseled-2.0-bits.hd16` permite medir ganancias de velocidad frente a generacion autoregresiva pura en el mismo hardware.
- Chat multilingue ingles-chino en local: para usuarios que necesitan conversar en ambos idiomas sin depender de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que las mediciones completas se hicieron con el modelo Chiseled y que este build solo se comprobo brevemente, pero no incluye cifras de MMLU, HumanEval, GSM8K ni de velocidad de generacion.

## Requisitos de hardware

- VRAM/RAM estimada: 3.1 GB fijos medidos bajo Linux, mas hasta 11.6 GB del fichero principal en RAM segun espacio disponible; el resto (incluida la tabla de n-gramas de 11.5 GB) se lee desde SSD con `--lazy-mode on`. En total, el repo ocupa 24.0 GB.
- GPU recomendadas: no se especifican; el diseno apunta a Snapdragon X con 16 GB y Linux ARM64 usando CPU y NPU.
- Cabe en GPU de consumo: no hay datos; el modelo esta pensado para memoria unificada de portatiles ARM, no para VRAM de GPU dedicada.
- Opciones de despliegue: llama.cpp (b13489 o superior) con `llama-server` y `--mmproj`; motor propio HexaDragon `engine-omarchy-v2` (lee el GGUF) y `engine-omarchy-v1` (formato propio); `engine-windows` esta vacio y el autor busca colaboradores para portarlo.
- Latencia y throughput: no disponibles. El autor afirma que el modelo borrador acelera la escritura, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HexaDragon-16GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon | 55.5B (MoE, ~3B activos segun nomenclatura) | 32.768 en ejemplo de lanzamiento | Apache 2.0 | GGUF en Hugging Face, 1297 descargas |
| akumaburn/Swift-Qwen4-35B-A3B-LiberShift (base) | 35B (MoE A3B) | no disponible | no disponible | Hugging Face |
| UkisAI/Swift-Qwen4-35B-A3B (origen) | 35B (MoE A3B) | no disponible | no disponible | Hugging Face |
| RagingGirlAI/HexaDragon-32GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon | 35B (MoE A3B) | no disponible | Apache 2.0 | Hugging Face, version para 32 GB |
| RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon | 35B (MoE A3B) | no disponible | no disponible | Hugging Face, misma receta RSI16-486 |

La comparativa se limita a la propia familia porque la model card no referencia alternativas externas ni publica metricas que permitan contrastar con otros MoE de tamano similar.

## Limitaciones y advertencias

- Cuantizacion IQ2_S extremadamente agresiva: la perdida de calidad frente al modelo base es esperable y el autor no publica mediciones de degradacion.
- Modelo "abliterated" y "uncensored": no tiene salvaguardas y puede producir respuestas erroneas, ofensivas o daninas; el autor lo declara solo para investigacion.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- La tabla de n-gramas ocupa 11.5 GB y debe permanecer en SSD con `--lazy-mode on`; si se carga en RAM, el requisito de memoria se dispara.
- El motor `engine-windows` esta vacio; en Windows solo cabe usar llama.cpp u otra via generica.
- El motor HexaDragon usado para los benchmarks no se recomienda para produccion segun el propio autor.
- La model card indica `inference: false` en los metadatos, aunque el ejemplo de llama-server sugiere que la inferencia es posible.
- No hay benchmarks publicados para este build; las mediciones citadas corresponden al modelo Chiseled.
- La licencia Apache 2.0 permite uso comercial, pero el autor restringe explicitamente el modelo a investigacion, lo que genera una ambiguedad que conviene resolver antes de desplegarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon
- Modelo base: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift
- Modelo origen: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Version para 32 GB: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon
- Modelo Chiseled con la receta RSI16-486: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Motor ToRc: https://github.com/Rendeverance/ToRc
- Omarchy (Linux usado en las pruebas): https://omarchy.org
- Licencia: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon/blob/main/LICENSE
- Creditos: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon/blob/main/NOTICE
- Guia del motor v2: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon/blob/main/engine-omarchy-v2/README.md
- Guia del motor v1: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon/blob/main/engine-omarchy-v1/README.md
- Foro de la comunidad: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon/discussions
