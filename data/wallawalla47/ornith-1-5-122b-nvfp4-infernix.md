# wallawalla47/Ornith-1.5-122B-NVFP4-Infernix

## Resumen

Ornith-1.5-122B-NVFP4-Infernix es un artefacto de inferencia empaquetado por wallawalla47 para Infernix, un motor de inferencia en C++/CUDA. No es un modelo nuevo: es una conversion del checkpoint ornith-ai/Ornith-1.5-122B-NVFP4 (geometria Qwen3.5-122B-A10B) a un formato propietario del motor que permite ejecutarlo en una unica GPU RTX 5090 de 32 GB mediante offloading de expertos a RAM del host.

El modelo subyacente es un transformer MoE multimodal (image-text-to-text) con 48 capas, hidden size 3072, 256 expertos enrutados por capa y top-8 enrutamiento, lo que da 12.288 expertos enrutados en total. El artefacto incluye ademas el drafter MTP del modelo, el drafter DFlash2 de incoai, la torre de vision y una cabeza de propuesta Q4 para decodificacion especulativa.

Su relevancia es practica: demuestra que un MoE de 122B puede servirse en hardware de consumo (una RTX 5090) manteniendo los pesos en NVFP4 y FP8, con expertos frios en RAM paginada y calculo parcial en CPU. El artefacto esta marcado con `inference: false` en la model card, y el propio autor advierte que es trabajo de hobby generado en gran parte con IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3_5MoeForCausalLM), 48 capas, hidden size 3072, 256 expertos enrutados por capa, top-8 |
| Parametros totales | 122B (geometria Qwen3.5-122B-A10B) |
| Parametros activos | 10B (A10B) |
| Longitud de contexto | Hasta 262.144 tokens en servidor; 8.192 en el ejemplo de CLI; KV inicial limitado a 32.768 tokens |
| Tipos de cuantizacion | NVFP4 (expertos), FP8 E4M3 row-scaled (attention, GDN, proyecciones de salida), Q4 y Q8 (drafters), Q4 (cabeza de propuesta) |
| Idiomas soportados | no disponible |
| Licencia | MIT (modelo); Apache 2.0 para el drafter DFlash2 |
| Formato de pesos | `.infernix` propietario, dividido en 3 partes (~75,3 GB), con `conversion.json` |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con 48 capas y 256 expertos enrutados por capa (top-8), lo que resulta en 12.288 expertos enrutados que ocupan 60,75 GiB en el artefacto. Incorpora proyecciones GDN (probablemente variante de atencion lineal) y una torre de vision para entrada image-text-to-text. El checkpoint original fue entrenado por ornith-ai; esta ficha no dispone de datos sobre volumen de tokens, composicion del dataset ni si hubo RLHF/DPO.

La innovacion del artefacto es el esquema de offloading: los 12.288 expertos residen en RAM del host paginada, una cache de VRAM mantiene los expertos calientes (aproximadamente 4.450-4.850 de ellos, con una tasa de acierto del 74-80 %) y la CPU calcula parte de los fallos de cada capa mientras la GPU lee el resto por PCIe. La conversion usa la receta `qwen3_5_moe_nvfp4_modelopt`; la verificacion `verify_qwen3_5` comparo 12.336 registros de expertos, 1.178 tensores y 240 escalas de entrada FP8 sin discrepancias, por lo que los expertos y proyecciones son bit-exactos al checkpoint. Solo los drafters (777 tensores MTP y 55 DFlash2) y la cabeza de propuesta se recuantizaron.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Entrada multimodal image-text-to-text mediante la torre de vision incluida.
- Modo thinking con ajustes de muestreo recomendados (temperatura 1.0, top-p 0.95, top-k 20, min-p 0, presence penalty 1.5).
- Decodificacion especulativa con drafter MTP (dos borradores por ronda) y alternativa DFlash2.
- Ejecucion bit-exacta (`--reproducible`) o con redondeo correcto (`--lossless`, ~5 tok/s).
- Servicio concurrente con `infernix-serve`, KV en INT8 y cache de prefijo en RAM del host.
- Soporte de contexto largo hasta 262.144 tokens con gestion dinamica de KV.

## Casos de uso

- Asistente conversacional multimodal en estacion de trabajo: con una RTX 5090 y 96 GB de DDR5 se puede servir un MoE de 122B con vision para prototipos internos, sin depender de la nube.
- Procesamiento de documentos largos con imagenes: la ventana de hasta 262.144 tokens permite analizar informes escaneados o contratos con figuras en una sola pasada.
- Evaluacion de modelos frontier en hardware de consumo: util para investigadores que quieran medir comportamiento de un MoE grande sin cluster.
- Generacion de codigo asistida en local: el modo thinking y la decodificacion especulativa MTP ofrecen 77-103 tok/s en greedy, suficiente para autocompletado interactivo.
- Servicio de inferencia de baja concurrencia: `infernix-serve` con `--max-concurrency 2` y KV INT8 encaja en equipos de desarrollo o demos internas.
- Reproduccion bit-exacta para auditoria: el modo `--reproducible` permite comparar salidas contra el checkpoint original en pruebas de regresion.
- Experimentacion con decodificacion especulativa: el artefacto incluye dos drafters para comparar politicas de especulacion en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos son de velocidad en RTX 5090 con i9-13900K, 96 GB DDR5 y PCIe 5.0 x8, una peticion:

| Medida | Resultado |
|---|---:|
| Decode INT8 KV, prompts de 1.280 tokens, greedy: plano / `--spec mtp --draft-tokens auto` | 69-81 / 77-103 tok/s |
| Igual, muestreado a temperatura 1.0 | 64-74 / 66-91 tok/s |
| Decode plano greedy con KV BF16 (tg256 tras prompt de 512) | 90-97 tok/s |
| Prefill KV BF16, prompt 4K / 32K | 1.750 / 6.500 tok/s |
| Modo `--lossless` | ~5 tok/s |

La velocidad de decode depende del texto via la tasa de acierto de expertos en VRAM (74-80 %). La especulacion MTP es un 14 % mas rapida que el decode plano con una peticion, pero un 6 % mas lenta con dos peticiones concurrentes. DFlash2 no aporta ventaja en esta configuracion.

## Requisitos de hardware

- GPU: RTX 5090 (sm_120a) de 32 GB, o cualquier GPU sm_120a con 32 GB. No cabe en GPUs consumer de 24 GB.
- RAM del host: ~70 GiB libres para el modo todo-en-RAM; con menos, el ledger de RAM mantiene los expertos que quepan y lee el resto desde el artefacto (nivel SSD). `--expert-ram-mib` ajusta el reparto. En Windows la memoria paginada esta limitada al 80 % de la RAM.
- Disco: ~75 GB para las tres partes del artefacto.
- Software: build de Infernix desde `main` en el commit `f5b2d84b` o posterior.
- Despliegue: solo mediante el motor Infernix (`infernix` CLI y `infernix-serve`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI con este formato.
- Throughput: ver tabla de benchmarks; la concurrencia recomendada es 2.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Ornith-1.5-122B-NVFP4-Infernix | 122B | 10B | 262.144 | MIT | `.infernix`, solo motor Infernix |
| ornith-ai/Ornith-1.5-122B-NVFP4 (base) | 122B | 10B | no disponible | MIT | NVFP4, ecosistema estandar |
| Qwen3.5-122B-A10B (geometria de referencia) | 122B | 10B | no disponible | no disponible | safetensors y cuantizaciones habituales |

No se dispone de datos de rendimiento comparado con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto marcado `inference: false`; el autor lo describe como trabajo de hobby generado en gran parte con IA y potencialmente incompleto o inexacto.
- Solo funciona con el motor Infernix; no es portable a vLLM, llama.cpp ni otros runners.
- Requiere hardware muy especifico (sm_120a, 32 GB) y ~70 GiB de RAM para rendimiento optimo; con menos RAM el decode cae al nivel SSD.
- La calidad no se ha medido mas alla de la comparacion bit-exacta; no hay benchmarks de tarea.
- Riesgo de alucinacion y sesgos del modelo base: no documentados en la informacion disponible.
- Idiomas soportados no declarados; no se puede garantizar cobertura multilingue.
- La licencia MIT aplica al modelo, pero el drafter DFlash2 esta bajo Apache 2.0 con obligaciones de atribucion (ver `NOTICE`).
- El contexto inicial de KV se limita a 32.768 tokens; contextos mayores consumen cache de expertos y pueden degradar el throughput.
- La especulacion MTP pierde rendimiento con concurrencia 2; DFlash2 no aporta ganancia en esta configuracion.

## Enlaces

- Hugging Face: https://huggingface.co/wallawalla47/Ornith-1.5-122B-NVFP4-Infernix
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B-NVFP4
- Licencia del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B/blob/main/LICENSE
- Drafter DFlash2: https://huggingface.co/incoai/Ornith-1.5-122B-DFlash2
- Repositorio del motor: https://github.com/Wallawalla47/Infernix
- Documento de diseno del offloading: https://github.com/Wallawalla47/Infernix/blob/main/docs/maintainer/qwen3_5-122b-offload-design.md
- Guia de uso: https://github.com/Wallawalla47/Infernix/blob/main/docs/qwen3_5-122b.md
