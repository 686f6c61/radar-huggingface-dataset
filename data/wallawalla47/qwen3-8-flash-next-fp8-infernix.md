# wallawalla47/Qwen3.8-Flash-Next-FP8-Infernix

## Resumen

Qwen3.8-Flash-Next-FP8-Infernix es un artefacto de conversion y empaquetado, publicado por el usuario wallawalla47, del checkpoint oficial Qwen/Qwen3.8-Flash-Next-FP8 de Qwen para el motor de inferencia Infernix, un runtime escrito en C++/CUDA. No es un modelo entrenado desde cero: es una redistribucion bit-exacta del modelo FP8 original, con los pesos reorganizados en cinco ficheros propietarios `.infernix` de 32 GB cada uno (mas una quinta parte de 4,69 GB) y con la tabla PLE de n-gramas separada en volumenes externos.

El modelo subyacente es un transformer MoE multimodal (image-text-to-text) de 48 capas con 512 expertos enrutados por capa y top-10 de activacion, un drafter MTP integrado y una torre de vision. El objetivo declarado es ejecutar el modelo en una unica RTX 5090 de 32 GB mediante el tiering de expertos por SSD de Infernix: los 24.576 expertos FP8 enrutados (112,6 GiB) no caben en 96 GB de RAM, de modo que el motor mantiene en RAM fijada los que caben, lee el resto del artefacto y cachea en VRAM los mas usados, con calculo parcial en CPU de los fallos de cada capa.

Es relevante porque demuestra una via practica de inferencia de un MoE de gran tamano en hardware de consumo con precision FP8 y resultados identicos bit a bit al checkpoint original en el modelo principal y en la torre de vision. El propio autor advierte que es trabajo hobby, generado en gran parte con asistencia de IA, y que es el artefacto mas preciso pero tambien el mas lento de la familia Infernix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con drafter MTP y torre de vision; 48 capas, 512 expertos enrutados por capa (top-10) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (top-10 de 512 expertos enrutados por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 E4M3FN con escalas de tile BF16 128x128 en los expertos; BF16/FP32 sin cambios en el resto; MTP drafter cuantizado adicionalmente; tabla PLE en FP8, BF16, BF16 P12 o NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (`license_name: qwen-community-1.0`, campo Hub `license: other`) |
| Formato de pesos | `.infernix` (5 partes, formato propietario del motor Infernix); tabla PLE en `.ngram` |

## Arquitectura y entrenamiento

La arquitectura corresponde al checkpoint Qwen3.8-Flash-Next en FP8: 48 capas, 512 expertos enrutados por capa con top-10, un drafter MTP (multi-token prediction) para decodificacion especulativa y una torre de vision que lo habilita para tareas image-text-to-text. El repositorio no entrena el modelo, sino que preserva exactamente sus tensores: los 24.576 expertos enrutados (112,6 GiB en FP8) conservan sus codigos E4M3FN y sus escalas de tile BF16 128x128, y el resto de tensores BF16 y FP32 mantienen sus valores.

La innovacion tecnica esta en el runtime y en el empaquetado. Infernix calcula los expertos con activaciones BF16 en aritmetica entera exacta y redondea una sola vez, de forma que la salida tiene los mismos bits independientemente de donde se ejecute el experto (VRAM, PCIe, CPU o SSD). Solo el drafter MTP, que propone tokens para que el modelo completo los verifique, se cuantiza de forma adicional. La tabla PLE de n-gramas (320.001.536 filas) es un volumen aparte que se lee en bloques aleatorios de 4 KiB desde un NVMe o se mantiene en RAM si cabe.

## Capacidades

- Generacion de texto conversacional en un solo turno y multiturno (tag `conversational`).
- Procesamiento multimodal de entrada imagen y texto (`pipeline_tag: image-text-to-text`).
- Razonamiento y generacion de codigo, segun la categoria del modelo base.
- Decodificacion especulativa con el drafter MTP propio y soporte opcional del drafter externo DFlash2 de Inco AI, con `--draft-tokens auto`.
- Ejecucion en hardware Blackwell de consumo (RTX 5090) mediante tiering SSD, cache VRAM y calculo parcial en CPU.
- Salida bit-exacta respecto al checkpoint Qwen en modelo principal y torre de vision.
- Soporte de idiomas: no disponible.
- No se menciona soporte de tool calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Inferencia multimodal local en hardware de consumo: el reparto entre VRAM, RAM fijada, SSD y CPU permite ejecutar un MoE de 48 capas con vision en una unica RTX 5090 de 32 GB, algo inviable con el checkpoint completo en memoria.
- Investigacion sobre precision numerica en motores de inferencia: el paquete sirve para validar que un runtime C++/CUDA reproduce bit a bit la salida del modelo FP8 oficial, incluidos los codigos E4M3FN y las escalas de tile.
- Desarrollo y benchmark de tecnicas de decodificacion especulativa: el repositorio permite comparar el drafter MTP nativo con el drafter DFlash2 de 776 MB pasando `--spec dflash2 --draft-model`, con ganancias declaradas del 8-11 % y del 26 % en codigo muestreado.
- Prototipado de asistentes visuales en local: con la torre de vision bit-exacta se pueden construir flujos de descripcion de imagenes, extraccion de texto y pregunta-respuesta sobre imagenes sin enviar datos a la nube.
- Evaluacion de estrategias de cacheo de expertos: los ficheros separados de 32 GB y el tiering por SSD permiten estudiar tasas de acierto de cache VRAM y coste de lectura NVMe en MoE de 512 expertos por capa.
- Experimentacion con tablas PLE de n-gramas: el autor publica cinco volumenes con distintos formatos de fila (FP8 recomendado, BF16, BF16 P12, NVFP4) para medir el compromiso entre espacio, ancho de banda de NVMe y calidad de salida.
- Integracion de Looping: el repositorio incluye `loop-adapter/`, el adaptador de bucle Looped Qwen3.8-Flash-Next de Jason Titus (licencia MIT), lo que permite probar tecnicas de looped transformers sobre el mismo checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento aportados son de decodificacion: el drafter DFlash2 decodifica entre un 8 y un 11 % mas rapido que el drafter MTP propio con `--draft-tokens auto`, y un 26 % en codigo muestreado. El autor indica que este artefacto FP8 es el mas preciso de la serie para Infernix y el mas lento, y que las conversiones a 4 bits decodifican varias veces mas rapido.

## Requisitos de hardware

- VRAM: el objetivo de diseno es una unica RTX 5090 de 32 GB; no se publica un minimo de VRAM concreto.
- Memoria host: los 24.576 expertos FP8 enrutados ocupan 112,6 GiB, cantidad que el autor señala como superior a lo que una maquina de 96 GB puede fijar en RAM; el excedente se lee del artefacto en SSD.
- Almacenamiento: minimo 132,69 GB para las cinco partes `.infernix` (4 x 32.000.000.000 bytes mas 4.689.672.704 bytes) y, aparte, un volumen `.ngram` en NVMe; el recomendado FP8 pesa 52.429.058.048 bytes.
- GPU: RTX 5090 (Blackwell) como plataforma de referencia; no se documentan otras GPU.
- Cabe en GPU de consumo: si, en RTX 5090, segun el diseño del motor; no hay datos para otras tarjetas de consumo.
- Despliegue: exclusivamente con el motor Infernix (`infernix-serve`), con `--ngram-volume` para la tabla PLE y opcionalmente `--spec dflash2 --draft-model`. No usa vLLM, llama.cpp, Ollama ni TGI; la model card marca `inference: false` en el Hub y el `config.json` del repositorio es solo metadato.
- Latencia y throughput: no disponibles; solo los porcentajes relativos del drafter DFlash2.

## Comparativa con modelos similares

| Modelo | Naturaleza | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wallawalla47/Qwen3.8-Flash-Next-FP8-Infernix | Pack bit-exacto FP8 para Infernix | no disponible (48 capas, 512 expertos top-10) | no disponible | Qwen Community License 1.0 | Hub, 165 descargas |
| Qwen/Qwen3.8-Flash-Next-FP8 | Checkpoint oficial FP8 de Qwen | no disponible | no disponible | Qwen Community License 1.0 | Hub |
| Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix | Pack NVFP4 para Infernix | no disponible | no disponible | Qwen Community License 1.0 | Hub; comparte volumen `.ngram` FP8 |
| Wallawalla47/Qwen3.8-Flash-Next-DFlash2-Infernix | Drafter DFlash2 (776 MB) | no disponible | no disponible | no disponible en la informacion | Hub |

No hay datos de benchmarks ni de parametros totales o activos en la informacion proporcionada que permitan comparar rendimiento numerico entre estas variantes.

## Limitaciones y advertencias

- El autor declara explicitamente que el artefacto, la receta de conversion, el motor y buena parte de la model card se hicieron con IA (principalmente Claude Opus 5.5) y que es trabajo hobby, probablemente incompleto y no del todo exacto.
- Licencia Qwen Community License 1.0 (campo Hub `license: other`): conviene revisar sus condiciones antes de cualquier uso comercial.
- Dependencia total del motor Infernix: los pesos `.infernix` y los volumenes `.ngram` no son compatibles con otras herramientas; `inference: false` en el Hub y el `config.json` no lo lee Infernix.
- Uso de disco y ancho de banda intensivos: la tabla PLE se lee en bloques aleatorios de 4 KiB desde NVMe y los expertos que no caben en RAM fijada se leen del SSD, lo que penaliza la latencia.
- La tabla PLE no esta incluida en los ficheros del modelo; sin `--ngram-volume` el modelo no dispone de ella.
- El drafter MTP no es bit-exacto (se cuantiza adicionalmente); las salidas son exactas respecto a Qwen siempre que la verificacion del modelo completo confirme los tokens propuestos.
- Sesgos conocidos y riesgo de alucinacion: no se documentan en la informacion disponible.
- Idiomas soportados: no disponibles.
- Longitud de contexto: no disponible, lo que impide valorar escenarios de contexto largo.
- Es el artefacto mas lento de la serie; el autor recomienda las conversiones de 4 bits para mayor velocidad si la fidelidad bit-exacta no es requisito.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wallawalla47/Qwen3.8-Flash-Next-FP8-Infernix
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Drafter DFlash2 empaquetado para Infernix: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-DFlash2-Infernix
- Drafter DFlash2 original (Inco AI): https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Variante NVFP4 con el volumen `.ngram` FP8 recomendado: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix
- Variante NVFP4 Dense8 con copia identica del volumen FP8: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Dense8-Infernix
- Variante NVIDIA FP4-Local con volumen NVFP4: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-FP4-Local-Infernix
