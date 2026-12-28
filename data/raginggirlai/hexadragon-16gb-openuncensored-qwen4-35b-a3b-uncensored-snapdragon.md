# RagingGirlAI/HexaDragon-16GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon

## Resumen

HexaDragon-16GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon es una cuantizacion GGUF de tipo IQ2_S del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por el usuario RagingGirlAI. El modelo base es una variante "abliterated" (sin salvaguardas) de una arquitectura Qwen4 MoE de 35B de parametros totales con 3B activos. La cuantizacion reduce el peso a unos 11,6 GB para que quepa en equipos con 16 GB de memoria, con foco en portatiles ARM64 con Qualcomm Snapdragon X bajo Linux.

La ficha se publica con fecha de diciembre de 2026, sin descargas ni "likes" registrados en el momento de la consulta. El repositorio ocupa 24,0 GB e incluye, ademas del modelo principal, una tabla de n-gramas de 11,5 GB que el autor indica que debe permanecer en SSD, un proyector de vision en Q8_0 (0,6 GB) y un modelo borrador de 0,2 GB para el motor propio del autor. El autor declara que la receta de cuantizacion proviene de un proceso de "recursive self-improvement" (RSI) aplicado a otro modelo (Qwen4-35B-A3B Chiseled), no sobre este.

El interes practico es limitado pero claro: demuestra que un MoE de 35B puede ejecutarse en un portatil Snapdragon X de 16 GB usando llama.cpp con modo perezoso y un motor propio que combina CPU y NPU. No obstante, la ausencia de benchmarks, de descargas y de verificacion independiente exige cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (Mixture of Experts), segun etiquetas del repositorio; detalles internos no disponibles |
| Parametros totales | 55.518.065.792 (metadatos del Hub); el nombre del modelo indica 35B y 3B activos |
| Parametros activos | 3B (segun el nombre del modelo; no confirmado en la model card) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de `llama-server -c 32768`); maximo nativo no disponible |
| Tipos de cuantizacion | IQ2_S para el modelo principal; Q8_0 para el proyector de vision; borrador de 2,0 bits en formato `.hd16` propietario |
| Idiomas soportados | Ingles (etiqueta `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp b13489 o superior); fichero adicional `.hd16` para el motor HexaDragon |

## Arquitectura y entrenamiento

El modelo base es una arquitectura de mezcla de expertos (MoE) de la familia Qwen4, con 35B de parametros totales y 3B activos segun la nomenclatura del nombre. La model card no aporta detalles sobre numero de capas, dimensiones ocultas, numero de expertos, atencion (estandar o lineal) ni innovaciones concretas de la arquitectura. Tampoco se documenta el proceso de entrenamiento del modelo base: no hay informacion sobre tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO. La etiqueta `abliterated` indica que el modelo original paso por una tecnica de "abliteration" para eliminar la negativa a responder a ciertas peticiones, pero no se detalla el metodo ni el coste en capacidad.

La cuantizacion es la contribucion del autor: los pesos se comprimen a IQ2_S mediante una receta obtenida por un agente de IA que itera construyendo, midiendo y ajustando versiones (RSI). Segun la model card, esa receta proviene del modelo Chiseled y se aplico aqui sin un proceso RSI propio, con verificacion "breve". El repositorio separa el modelo principal (11,6 GB) de una tabla de n-gramas (11,5 GB) que se carga de forma perezosa desde SSD con `--lazy-mode on`. El proyector de vision permite entrada de imagenes (pipeline `image-text-to-text`). El modelo borrador `.hd16` solo funciona con el motor propietario HexaDragon, que combina CPU y NPU en Snapdragon X bajo Linux.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `conversational`).
- Razonamiento y codigo: capacidades esperables de un Qwen4 MoE, pero no documentadas en la model card.
- Entrada de imagenes mediante el proyector de vision Q8_0 (`mmproj-Qwen4-35B-A3B-Q8_0.gguf`).
- Modo "uncensored": el modelo no aplica salvaguardas de contenido; responde a peticiones que modelos alineados rechazarian.
- Ejecucion en dispositivo (on-device) en equipos ARM64 con Snapdragon X y 16 GB de memoria.
- Compatibilidad con llama.cpp (b13489 o superior) y con el motor propio HexaDragon (CPU + NPU).
- Decodificacion acelerada mediante modelo borrador, solo con el motor HexaDragon.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Asistente local sin conexion en portatil Snapdragon X: el modelo cabe en 16 GB de RAM con 3,1 GB fijos y el resto en SSD, y permite conversaciones privadas sin enviar datos a la nube. Es adecuado porque el autor lo ha disenado y medido especificamente para ese hardware.
- Analisis de imagenes en local: el proyector Q8_0 permite describir o extraer informacion de capturas y fotos sin salir del equipo, util en entornos con requisitos de privacidad.
- Investigacion sobre cuantizacion extrema: el repositorio sirve como caso de estudio de IQ2_S y de recetas RSI aplicadas a MoE de 35B en 16 GB, con ficheros separados y modo perezoso.
- Evaluacion de modelos sin salvaguardas: util para estudiar sesgos, seguridad y comportamiento de modelos "abliterated" en un entorno controlado y aislado.
- Prototipado de agentes conversacionales en ingles: con 32K de contexto y un MoE de 3B activos, el coste por token es bajo y permite iterar en local antes de escalar a GPU.
- Desarrollo del motor HexaDragon: el repositorio incluye codigo fuente del motor (engine-omarchy-v2) y un borrador de 2 bits, lo que permite experimentar con decodificacion especulativa y uso de NPU en ARM64.
- Pruebas de despliegue en Linux ARM64: como referencia para validar llama.cpp en Snapdragon X con `--lazy-mode on` y medir latencia real frente a SSD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que se hicieron mediciones completas con el modelo Chiseled y solo una verificacion breve con este, pero no incluye cifras de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- Memoria: 16 GB de RAM como objetivo; 3,1 GB fijos medidos bajo Linux y el fichero principal (11,6 GB) se mantiene en RAM en la medida de lo posible.
- Almacenamiento: 24,0 GB para el repositorio completo; la tabla de n-gramas (11,5 GB) debe permanecer en SSD con `--lazy-mode on`.
- GPU recomendadas: no disponible. El diseno apunta a CPU + NPU de Snapdragon X, no a GPU dedicada.
- Cabe en GPU de consumo: no hay datos; por tamano (11,6 GB en IQ2_S) cabria en GPUs de 16 GB o mas, pero no esta verificado.
- Despliegue: llama.cpp (b13489 o superior) con `llama-server` y `--mmproj` para vision; motor propio HexaDragon `engine-omarchy-v2` (Linux, Snapdragon X, CPU + NPU). `engine-windows` esta vacio.
- Latencia y throughput: no disponibles. El autor menciona que el modelo borrador acelera la escritura, sin cifras.
- Alternativa para 32 GB de memoria: HexaDragon-32GB del mismo autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| HexaDragon-16GB (este) | 35B MoE / 3B activos (segun nombre) | 32.768 | Apache 2.0 | GGUF en HF | Cuantizacion IQ2_S para 16 GB, sin benchmarks |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B MoE / 3B activos | no disponible | no disponible | HF | Modelo base sin cuantizar; sin datos de rendimiento |
| HexaDragon-32GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon | 35B MoE / 3B activos | no disponible | Apache 2.0 | HF | Version del mismo autor para 32 GB |
| Qwen4-35B-A3B Chiseled | 35B MoE / 3B activos | no disponible | no disponible | HF | Origen de la receta RSI; con mediciones completas segun el autor |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Modelo "uncensored" y "abliterated": no tiene salvaguardas y puede producir respuestas incorrectas, ofensivas o daninas, segun advierte el propio autor.
- Riesgo de alucinacion elevado por la cuantizacion agresiva a IQ2_S (2 bits por peso), que degrada la calidad respecto al modelo base.
- Solo ingles declarado; no hay soporte multilingue documentado.
- Verificacion breve: la receta RSI no se ejecuto sobre este modelo y las mediciones completas se hicieron con otro (Chiseled), por lo que el rendimiento real no esta validado.
- Dependencia de SSD: la tabla de n-gramas (11,5 GB) se lee de almacenamiento, lo que introduce latencia variable segun el disco.
- Motor HexaDragon solo disponible para Linux ARM64 (Omarchy); `engine-windows` esta vacio y no hay version para GPU dedicada.
- Sin descargas ni "likes" registrados en el momento de la consulta: no hay evidencia de uso comunitario ni de replicacion independiente.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado por un modelo sin salvaguardas traslada la responsabilidad legal al desplegador.
- Parametros: los metadatos del Hub indican 55.518.065.792 parametros, en conflicto con el nombre "35B"; conviene verificar el config real antes de planificar recursos.

## Enlaces

- Hugging Face: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Sitio del autor del modelo base: https://openuncensored.com
- Version Chiseled (origen de la receta RSI): https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Version para 32 GB: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon
- Licencia: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon/blob/main/LICENSE
- NOTICE: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon/blob/main/NOTICE
- Motor engine-omarchy-v2: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon/tree/main/engine-omarchy-v2
- Motor engine-omarchy-v1: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon/tree/main/engine-omarchy-v1
- Motor engine-windows (vacio): https://huggingface.co/RagingGirlAI/HexaDragon-16GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon/tree/main/engine-windows
- Foro de la comunidad: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon/discussions
- Omarchy (Linux): https://omarchy.org
