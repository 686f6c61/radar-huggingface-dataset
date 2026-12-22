# wallawalla47/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-Infernix

## Resumen

Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-Infernix es una cuantización en formato propietario Infernix del modelo Qwen3.8-Flash-Next, un transformer MoE multimodal (image-text-to-text) de 48 capas y 512 expertos enrutados por capa con top-10 activos. El artefacto lo publica el usuario wallawalla47 a partir del GGUF IQ3_S de ISTA-DASLab, aplicando una asignación de bits por tensor con GSQ y RCO, y lo empaqueta para el motor de inferencia Infernix, escrito en C++/CUDA.

El objetivo del paquete es ejecutar un modelo MoE de gran tamaño en una única GPU consumer RTX 5090 de 32 GB: los 24.576 expertos enrutados (46,9 GiB) residen en RAM del host fijada (pinned), una caché en VRAM mantiene los expertos calientes, la CPU calcula parte de los fallos de caché de cada capa y la tabla PLE de n-gramas se lee desde un volumen NVMe.

Es relevante porque demuestra una vía de despliegue de MoE multimodal de gran escala con cuantización agresiva (IQ3_S) y decodificación especulativa (MTP propio y drafter DFlash2), todo con aritmética entera exacta sobre las activaciones BF16. El propio autor advierte que es trabajo de aficionado, generado en gran parte con asistencia de IA, y que puede estar incompleto o ser inexacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), 48 capas, 512 expertos enrutados por capa, top-10 activos |
| Parametros totales | No disponible |
| Parametros activos | No disponible (top-10 de 512 expertos por capa) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ3_S (pesos del modelo, GSQ con asignación de bits por tensor RCO); volumen n-gram PLE en IQ4_NL (4,5 bits por valor) |
| Idiomas soportados | No disponible |
| Licencia | Qwen Community License 1.0 (el GGUF base de ISTA-DASLab es Apache 2.0) |
| Formato de pesos | Infernix (dos partes: 32.000.000.000 y 24.755.219.968 bytes) + volumen `.ngram` de 29.127.258.112 bytes |

Datos adicionales del repositorio: tamaño total 86,2 GB, 342 descargas, 1 like, creado el 2026-10-18 y actualizado el 2026-12-21. Incluye un `config.json` solo a efectos de metadatos del Hub (Infernix no lo lee), un informe de conversión `.conversion.json` de 923.312 bytes y un `loop-adapter/` (adaptador de bucle Looped Qwen3.8-Flash-Next, de Jason Titus, licencia MIT).

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos (MoE) de 48 capas y 512 expertos enrutados por capa, con 10 expertos activos por token. El modelo es multimodal (pipeline `image-text-to-text`) e incluye una tabla PLE de n-gramas de 320.001.536 filas que no forma parte de los ficheros del modelo, sino que se distribuye como volumen independiente leído en bloques aleatorios de 4 KiB. También incorpora un drafter MTP (multi-token prediction) propio para decodificación especulativa.

La cuantización procede del GGUF IQ3_S de ISTA-DASLab, que aplica GSQ con la asignación de bits por tensor de RCO. El empaquetado para Infernix conserva cada tensor GGUF bit a bit y el motor los calcula con activaciones BF16 en aritmética entera exacta: cada salida es la suma exacta de los pesos GGUF por las activaciones, redondeada una sola vez, de modo que el resultado tiene los mismos bits con independencia de si el experto se ejecuta en VRAM, por PCIe o en CPU, y sea cual sea el tamaño de lote. El autor señala que llama.cpp redondea las activaciones a 8 bits, por lo que sus logits difieren ligeramente.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El autor indica que el artefacto, la receta de conversión, el motor y buena parte de la model card se hicieron con IA (principalmente Claude Opus 5.5) y que es trabajo de aficionado.

## Capacidades

- Generación de texto conversacional multi-turno (tag `conversational`).
- Comprensión de imagen y texto combinados (pipeline `image-text-to-text`, soporte de visión en el motor).
- Razonamiento y generación de código: el autor reporta un 26 % de mejora con el drafter DFlash2 en código muestreado.
- Decodificación especulativa con el drafter MTP propio y con el drafter externo DFlash2 (776 MB), con `--draft-tokens auto`.
- Ejecución con expertos repartidos entre VRAM, PCIe y CPU, con resultados numéricamente idénticos independientemente de dónde se compute cada experto.
- Soporte de lotes de cualquier tamaño con aritmética entera exacta sobre activaciones BF16.
- Capacidades de tool calling, agentes, modo de razonamiento o multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local de un MoE multimodal en una sola RTX 5090: el paquete está diseñado para ejecutarse en 32 GB de VRAM con los expertos en RAM del host y la tabla PLE en NVMe, lo que permite disponer de un modelo de 48 capas y 512 expertos por capa en un equipo de sobremesa.
- Asistentes conversacionales con entrada de imagen: al ser un modelo image-text-to-text, puede atender consultas que combinen una imagen y texto en un diálogo multi-turno.
- Generación de código asistida con baja latencia: el drafter DFlash2 acelera la decodificación un 8-11 % frente al MTP propio y un 26 % en código muestreado, lo que resulta útil en bucles de autocompletado o revisión de código.
- Experimentación con cuantización extrema de MoE: el repositorio incluye el informe de conversión con fuentes, métodos y formatos por objeto, lo que lo convierte en material de referencia para estudiar asignación de bits por tensor (GSQ-RCO) y su impacto en la calidad.
- Investigación en decodificación especulativa: permite comparar el drafter MTP integrado con el drafter DFlash2 en el mismo motor y con los mismos pesos.
- Despliegue con reproducibilidad numérica: la aritmética entera exacta garantiza los mismos bits de salida con independencia del reparto VRAM/PCIe/CPU y del tamaño de lote, algo útil para validación y pruebas de regresión.
- Servicio local mediante `infernix-serve`, con el volumen n-gram pasado por `--ngram-volume` y el drafter por `--spec dflash2 --draft-model`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado es la aceleración de decodificación del drafter DFlash2: 8-11 % más rápido que el drafter MTP propio con `--draft-tokens auto`, y 26 % en código muestreado.

## Requisitos de hardware

- VRAM: el paquete está pensado para una RTX 5090 de 32 GB; la VRAM aloja una caché de expertos calientes y el resto de los 24.576 expertos (46,9 GiB) reside en RAM del host fijada.
- GPU recomendadas: RTX 5090 (32 GB, arquitectura Blackwell) es el objetivo declarado; no se indican otras GPU compatibles.
- RAM del host: debe poder alojar los 46,9 GiB de expertos enrutados en memoria fijada; el volumen n-gram IQ4_NL de 29 GB cabe en RAM en una máquina de 96 GB, según el autor.
- Almacenamiento: el volumen `.ngram` (29.127.258.112 bytes en este repositorio) se recomienda en una unidad NVMe, ya que se lee en bloques aleatorios de 4 KiB; alternativamente puede mantenerse en RAM si cabe.
- Opciones de despliegue: exclusivamente el motor Infernix (C++/CUDA) mediante `infernix-serve`; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI. El autor indica que llama.cpp produce logits ligeramente distintos por el redondeo de activaciones a 8 bits.
- Drafter opcional: Qwen3.8-Flash-Next-DFlash2-Infernix (776 MB), que requiere una build de Infernix cuyo `--help` liste `--draft-model`; las builds desde 2026-10-31 lo localizan solas en la carpeta del modelo si no se pasa `--spec`.
- Latencia y throughput: no disponibles, salvo las aceleraciones relativas del drafter citadas arriba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-Infernix (este) | No disponible (48 capas, 512 expertos, top-10) | No disponible | No disponible; +8-11 % (26 % en código) con DFlash2 | Qwen Community License 1.0 | Hugging Face, formato Infernix |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face, GGUF IQ3_S |
| Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix | No disponible | No disponible | No disponible | No disponible | Hugging Face, Infernix NVFP4 |
| Qwen3.8-Flash-Next-FP8-Infernix | No disponible | No disponible | No disponible | No disponible | Hugging Face, Infernix FP8 |

Todas las alternativas listadas son variantes de cuantización del mismo modelo base Qwen3.8-Flash-Next; no se dispone de datos de parámetros, contexto ni benchmarks para comparar rendimiento entre ellas. No se han identificado en la información proporcionada modelos comparables de otros desarrolladores.

## Limitaciones y advertencias

- El autor declara explícitamente que el artefacto, la receta de conversión, el motor y la model card se generaron en gran medida con IA y que es trabajo de aficionado, potencialmente incompleto o inexacto.
- La licencia es Qwen Community License 1.0, no una licencia permisiva estándar; deben revisarse sus restricciones antes de cualquier uso comercial. El GGUF base de ISTA-DASLab es Apache 2.0, pero la licencia del artefacto derivado es la comunitaria de Qwen.
- El formato de pesos es propietario (Infernix) y solo lo ejecuta el motor Infernix; no hay soporte declarado en llama.cpp, vLLM, Ollama ni TGI.
- La cuantización IQ3_S es agresiva (3 bits por peso en los tensores cuantizados), lo que puede degradar la calidad respecto a FP8, BF16 o NVFP4; no se han publicado evaluaciones de calidad.
- La tabla PLE de n-gramas no está incluida en los ficheros del modelo y debe descargarse por separado; el volumen IQ4_NL de este repositorio es de 29 GB y el autor recomienda el volumen FP8 (52,4 GB) como opción preferida.
- El rendimiento depende críticamente del almacenamiento NVMe para el volumen n-gram y de la RAM del host para los expertos; un equipo con menos RAM o sin NVMe verá degradado el rendimiento.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto, por lo que no pueden evaluarse esos aspectos.
- El repositorio incluye un `config.json` que Infernix no lee; es solo metadato del Hub y no debe usarse para configurar el motor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wallawalla47/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-Infernix
- Modelo base (GGUF): https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Drafter DFlash2 para Infernix: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-DFlash2-Infernix
- Drafter DFlash2 original (Inco AI): https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Variante NVFP4 con volumen n-gram FP8: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix
- Variante NVFP4 Dense8: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Dense8-Infernix
- Variante FP8 (volúmenes BF16 y BF16 P12): https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-FP8-Infernix
- Variante NVIDIA FP4-Local: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-FP4-Local-Infernix
