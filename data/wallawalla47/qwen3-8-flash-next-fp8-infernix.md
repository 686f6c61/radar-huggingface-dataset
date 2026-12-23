# wallawalla47/Qwen3.8-Flash-Next-FP8-Infernix

## Resumen

Qwen3.8-Flash-Next-FP8-Infernix es un artefacto de cuantizacion y empaquetado del modelo Qwen3.8-Flash-Next-FP8 de Qwen, preparado por el usuario wallawalla47 para el motor de inferencia Infernix, un runtime en C++/CUDA. El modelo base es un transformer MoE multimodal (image-text-to-text) con 48 capas, 512 expertos enrutados por capa con top-10, un drafter MTP y torre de vision. El artefacto reorganiza los pesos para que el modelo pueda ejecutarse en una unica GPU RTX 5090 de 32 GB mediante una arquitectura de tiers que combina VRAM, RAM fijada en host, CPU y SSD.

La relevancia de este repositorio radica en que demuestra una via practica para ejecutar un MoE de gran tamano (24.576 expertos FP8 enrutados, 112,6 GiB) en hardware de consumo, manteniendo los pesos del modelo principal y de la torre de vision bit-exactos respecto al checkpoint original de Qwen. El autor advierte explicitamente que es trabajo de aficionado, generado en gran parte con asistencia de IA, y que puede estar incompleto o contener imprecisiones. El repositorio ocupa 324,1 GB e incluye el modelo dividido en cinco partes, volumenes de tablas n-gram PLE y un adaptador de bucle opcional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con MTP drafter y torre de vision |
| Parametros totales | no disponible |
| Parametros activos | no disponible (top-10 de 512 expertos enrutados por capa; 48 capas) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3FN con escalas BF16 128x128); MTP drafter cuantizado adicionalmente |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (license_name: qwen-community-1.0) |
| Formato de pesos | `.infernix` (5 partes), `.ngram` (volumenes PLE), `config.json` solo como metadatos |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de 48 capas con 512 expertos enrutados por capa y seleccion top-10, acompanado de un drafter MTP (multi-token prediction) y una torre de vision, lo que le permite procesar entradas image-text-to-text. El artefacto Infernix conserva bit-exactos los codigos E4M3FN de cada experto y las escalas BF16 128x128, asi como los tensores BF16 y FP32, respecto al checkpoint original de Qwen. Infernix ejecuta los expertos con activaciones BF16 en aritmetica entera exacta y un unico redondeo, de modo que el resultado produce los mismos bits independientemente de donde se ejecute el experto (VRAM, PCIe, CPU o SSD). Solo el drafter MTP, que propone tokens para que el modelo completo los verifique, se cuantiza adicionalmente.

El modelo base Qwen3.8-Flash-Next-FP8 es el checkpoint oficial de Qwen del que deriva este artefacto. Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. Como innovacion tecnica destacable, el artefacto incorpora el mecanismo de decodificacion especulativa mediante DFlash2 (drafter de 776 MB de Inco AI, empaquetado para Infernix), que acelera la decodificacion entre un 8 y un 11 % respecto al drafter MTP propio, y hasta un 26 % en codigo con muestreo. Tambien se incluye un adaptador de bucle (Loop Adapter, de Jason Titus, licencia MIT) con cuatro archivos.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline tag: image-text-to-text, tag conversational).
- Procesamiento de imagenes mediante torre de vision, con soporte de entradas image-text-to-text.
- Razonamiento y generacion de codigo (el autor reporta ganancias de decodificacion especulativa en tareas de codigo con muestreo).
- Decodificacion especulativa con MTP drafter y con DFlash2 drafter externo.
- Ejecucion en hardware Blackwell (RTX 5090) mediante el motor Infernix en C++/CUDA.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en una RTX 5090 de 32 GB: el artefacto esta disenado para ejecutar un MoE de gran tamano en una sola GPU de consumo mediante el tier de expertos en SSD, la cache de VRAM y el computo parcial en CPU. Es adecuado para desarrolladores que quieren ejecutar un modelo multimodal de Qwen sin acceso a GPUs de 96 GB o superiores.
- Investigacion sobre decodificacion especulativa: el repositorio permite comparar el drafter MTP propio con el drafter DFlash2 externo (776 MB) usando `--spec dflash2 --draft-model`, con ganancias reportadas del 8-11 % y hasta el 26 % en codigo con muestreo.
- Evaluacion de cuantizacion bit-exacta: al conservar los codigos E4M3FN y las escalas BF16 128x128, el artefacto sirve para validar si la aritmetica entera exacta de Infernix reproduce los bits del checkpoint de Qwen en distintos backends (VRAM, PCIe, CPU, SSD).
- Aplicaciones de vision-lenguaje en local: al incluir torre de vision y pipeline image-text-to-text, puede emplearse para tareas de descripcion de imagenes, VQA o extraccion de informacion de documentos, siempre que el hardware cumpla los requisitos del tier de expertos.
- Prototipado de asistentes conversacionales con contexto largo: el tag conversational y el diseno MoE con 512 expertos por capa lo hacen adecuado para prototipos de chat, aunque la longitud de contexto no esta documentada.
- Despliegue mediante servidor Infernix: el comando `infernix-serve` permite servir el modelo como servicio, util para entornos de investigacion que necesitan una API local sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor reporta unicamente datos de rendimiento de decodificacion especulativa: el drafter DFlash2 decodifica entre un 8 y un 11 % mas rapido que el drafter MTP propio con `--draft-tokens auto`, y hasta un 26 % en codigo con muestreo. No se proporcionan cifras de throughput absoluto, latencia ni resultados de MMLU, HumanEval, GSM8K u otros.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo esta disenado para una RTX 5090 de 32 GB; los 24.576 expertos FP8 enrutados (112,6 GiB) exceden lo que una maquina de 96 GB puede fijar en memoria, por lo que Infernix usa un tier de expertos en SSD con cache en VRAM y computo parcial en CPU.
- GPU recomendadas: RTX 5090 (32 GB, arquitectura Blackwell) es el objetivo declarado. No se documentan otras GPU.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB, con el esquema de tiers descrito.
- Opciones de despliegue: motor Infernix (C++/CUDA) mediante `infernix-serve`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: se recomienda NVMe para el volumen n-gram (`--ngram-volume`); el repo ocupa 324,1 GB.
- Latencia y throughput estimados: no disponibles; solo se reportan mejoras relativas del 8-11 % y hasta 26 % con DFlash2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-FP8-Infernix (este) | no disponible (MoE, 512 expertos/capa, top-10) | no disponible | solo mejoras relativas de decodificacion especulativa | Qwen Community License 1.0 | Hugging Face, formato `.infernix` |
| Qwen/Qwen3.8-Flash-Next-FP8 (base) | no disponible | no disponible | no disponible | Qwen Community License 1.0 | Hugging Face, checkpoint oficial |
| Qwen3.8-Flash-Next-DFlash2-Infernix (drafter) | 776 MB | no disponible | drafter de decodificacion especulativa | no disponible | Hugging Face |
| Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix | no disponible | no disponible | no disponible | no disponible | Hugging Face (variante NVFP4) |

Los modelos comparables disponibles en la informacion son variantes del mismo modelo base empaquetadas por el mismo autor para Infernix (NVFP4, Dense8, FP4-Local) y el drafter DFlash2. No se dispone de datos de benchmarks para establecer una comparativa de rendimiento con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- El autor declara explicitamente que es trabajo de aficionado, generado en gran parte con IA (Claude Opus 5.5), y que es probable que este incompleto o no sea del todo preciso.
- Este es el artefacto mas preciso para Infernix pero tambien el mas lento: las conversiones a 4 bits decodifican varias veces mas rapido.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K u otros), por lo que no hay evidencia cuantitativa de rendimiento en tareas.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma o contexto.
- La licencia Qwen Community License 1.0 puede imponer restricciones para uso comercial; debe revisarse el archivo LICENSE y NOTICE antes de produccion.
- El formato `.infernix` es especifico del motor Infernix y no es compatible con vLLM, llama.cpp, Ollama ni TGI; requiere compilar Infernix y disponer de una GPU Blackwell (RTX 5090).
- El repositorio ocupa 324,1 GB y requiere NVMe para el volumen n-gram; el despliegue exige gestionar cinco partes del modelo en un mismo directorio.
- El drafter MTP se cuantiza adicionalmente, por lo que no es bit-exacto respecto al checkpoint original.
- La inferencia depende de la version de Infernix: las funciones `--draft-model` y `--ngram-volume` requieren builds concretos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wallawalla47/Qwen3.8-Flash-Next-FP8-Infernix
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Drafter DFlash2 para Infernix: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-DFlash2-Infernix
- Drafter DFlash2 original (Inco AI): https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Variante NVFP4 (volumen n-gram FP8 recomendado): https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix
- Variante NVFP4 Dense8: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Dense8-Infernix
- Variante FP4-Local: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-FP4-Local-Infernix
