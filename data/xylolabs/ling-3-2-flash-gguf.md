# Xylolabs/Ling-3.2-flash-GGUF

## Resumen

Ling-3.2-flash-GGUF es la colección de cuantizaciones GGUF y sidecars MTP del modelo inclusionAI/Ling-3.2-flash, publicada por Xylolabs para su uso con llama.cpp (build b13072 o superior). El modelo base procede de inclusionAI y está pensado para generación de texto conversacional con soporte de entradas multimodales (texto, imagen y vídeo) en una ventana de contexto de 1 millón de tokens, según la model card del repositorio.

Con 563.946.483.520 parámetros en los pesos completos según los metadatos del Hub, se trata de un modelo MoE de gran escala: la documentación indica que las capas de expertos enrutados se ejecutan en RAM de host mientras las capas no-expertas van en GPU. El repositorio ocupa 2,59 TB en total y ofrece variantes desde IQ3_M (264 GB) hasta Q8_0 (600 GB), lo que convierte este repositorio en una opción práctica para desplegar el modelo en configuraciones con gran cantidad de memoria (256 GB de RAM o GPUs B200/B300).

Su relevancia actual radica en que es una de las pocas cuantizaciones GGUF publicadas de un modelo de este tamaño, con métricas de fidelidad KL frente al original e informes de aceptación de decodificación especulativa MTP, lo que permite evaluar el compromiso precisión/memoria antes de desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) del modelo base inclusionAI/Ling-3.2-flash; cuantizado para llama.cpp |
| Parametros totales | 563.946.483.520 (según metadatos del Hub, pesos completos) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (según la model card; los ejemplos usan `-c 4096`) |
| Tipos de cuantizacion | IQ3_M, Q3_K_M, Q4_K_M, IQ4_XS, Q5_K_M, Q8_0 y B200-RAM192 |
| Idiomas soportados | no disponible |
| Licencia | MIT (hereda la del modelo base) |
| Formato de pesos | GGUF (shards) más sidecars MTP opcionales |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE). El repositorio GGUF reorganiza los pesos para llama.cpp: las capas no-expertas residen en GPU y los expertos enrutados se colocan en memoria de host mediante la opción `-ot 'exps=CPU'`. No se dispone de datos sobre el número exacto de capas, la dimensión de las expertos o el número de expertos activos por token; la model card solo menciona sidecars MTP de la capa 72 para decodificación especulativa.

Los datos de entrenamiento, la composición del dataset y cualquier etapa de RLHF/DPO no están disponibles en la información proporcionada. La innovación técnica visible en este repositorio es el conjunto de cuantizaciones propias con evaluación de fidelidad KL (WikiText-2, chat y held-out) y la inclusión de sidecars MTP de 6,20 GB (Q4_K_M) y 10,07 GB (Q8_0) para decoding especulativo con `--spec-type draft-mtp`, reportando entre 58 % y 60,8 % de aceptación.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`)
- Soporte de entradas de imagen y vídeo, según la model card del repositorio
- Ventana de contexto de 1M tokens declarada por el modelo base
- Cuantizaciones GGUF para ejecución en llama.cpp desde build b13072
- Decodificación especulativa mediante sidecars MTP de capa 72
- Soporte de agente mediante el flujo descrito en la model card (quickstart con agentes)
- No se documentan en la información disponible capacidades específicas de tool calling, código, matemáticas o modo de pensamiento.

## Casos de uso

- Despliegue local de inferencia de gran tamaño en hosts con 256 GB o más de RAM: los quants IQ3_M (264 GB) o Q4_K_M (345 GB) permiten cargar el modelo con `-ngl 99 -ot 'exps=CPU'` en llama.cpp, usando RAM de host para los expertos enrutados.
- Análisis de documentos extensos: con la ventana de 1M tokens declarada, el modelo permite procesar contratos, informes o bases de código completas en una sola pasada de contexto.
- Asistente conversacional multi-turno: el tag `conversational` y la cuantización Q4_K_M (KL medio 0,112) ofrecen un equilibrio razonable entre calidad y memoria para chats largos.
- Procesamiento de imagen y vídeo: la model card declara soporte de texto, imagen y vídeo, útil para resumir o anotar material audiovisual en pipelines con gran contexto.
- Evaluación de fidelidad de cuantizaciones: los ficheros REPCHECK y accuracy-by-size.csv permiten decidir qué quant usar según el presupuesto de memoria y el impacto KL medido.
- Aceleración de inferencia con MTP: en servidores H200/B200, el sidecar MTP Q4_K_M ofrece 58,8 % de aceptación y 1,05× de aceleración en B200-RAM192 sobre H200 (14,35 → 15,07 tokens/s).
- Inferencia en una sola GPU B300 (288 GB): IQ3_M (264 GB) se ajusta en 1 GPU, simplificando el despliegue sin offload a CPU.

## Benchmarks y rendimiento

La model card no publica benchmarks clásicos (MMLU, HumanEval, GSM8K). Proporciona métricas de fidelidad de cuantización (KL divergence frente al modelo original) y de aceptación de MTP:

| Cuantización | Tamaño | WikiText-2 KL | Chat KL | Held-out KL | Mean KL |
|---|---:|---:|---:|---:|---:|
| Q4_K_M | 345,84 GB | 0,052324 | 0,249029 | 0,034438 | 0,11193 |
| IQ4_XS | 317,92 GB | 0,059013 | 0,256225 | 0,039121 | 0,11812 |
| Q5_K_M | 415,23 GB | 0,036748 | 0,218555 | 0,027223 | 0,09418 |
| IQ3_M | 264,06 GB | 0,126236 | 0,391846 | 0,074430 | 0,19750 |
| Q3_K_M | 286,54 GB | 0,097887 | 0,331764 | 0,058487 | 0,16271 |
| Q8_0 | 599,64 GB | 0,030200 | 0,208566 | 0,022288 | 0,08702 |
| B200-RAM192 | 344,88 GB | 0,069172 | 0,303341 | 0,043053 | 0,13852 |

Rendimiento de decodificación especulativa MTP (sidecars de capa 72):

| Sidecar | Tamaño | IQ3_M CPU (b13361) | B200-RAM192 en NVIDIA H200 (b13072) |
|---|---:|---|---|
| Q4_K_M | 6,20 GB | 58,0 % accept, 1,25× (4,03 → 5,03) | 58,8 % accept, 1,05× (14,35 → 15,07) |
| Q8_0 | 10,07 GB | 58,6 % accept, 1,24× (4,03 → 4,99) | 60,8 % accept, 1,01× (14,35 → 14,48) |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el quant más pequeño (IQ3_M) ocupa 264,06 GB; Q4_K_M, 345,84 GB; Q8_0, 599,64 GB. Hay que reservar espacio adicional para la caché KV y el sidecar MTP (6,20–10,07 GB).
- 24 GB de GPU: solo es viable con IQ3_M y offload parcial, requiriendo 256 GB o más de RAM.
- H100 (80 GB): IQ3_M con 192 GB de RAM y offload parcial.
- NVIDIA H200 (141 GB): IQ3_M con 192 GB de RAM y offload parcial.
- B200 (180 GB): B200-RAM192 (344,88 GB) con 192 GB de RAM; se documenta el perfil de 32K de contexto.
- B300 (288 GB): IQ3_M en una sola GPU sin offload.
- 256 GB de RAM: IQ3_M con 245,9 GiB, configuración ajustada en CPU.
- Despliegue: llama.cpp (b13072+), con `llama-cli` para inferencia y `llama-server` para servicio; decodificación especulativa MTP con `--spec-type draft-mtp`.
- Rendimiento documentado: en CPU con IQ3_M se reporta ~4,03 tokens/s sin MTP y ~5,03 tokens/s con MTP Q4_K_M; en B200-RAM192 sobre H200, ~14,35 tokens/s sin MTP y hasta ~15,07 tokens/s con MTP.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base inclusionAI/Ling-3.2-flash no aparece comparado frente a alternativas en la model card del repositorio GGUF.

## Limitaciones y advertencias

- Los parámetros activos de la arquitectura MoE no están documentados; el despliegue requiere conocer la topología del modelo base.
- La salida greedy puede diferir entre decodificación plana y MTP, porque los logits del modelo objetivo cambian con el tamaño de batch (advertencia explícita de la model card).
- Las cuantizaciones IQ3_M y Q3_K_M tienen menos de 4,5 bits por peso y presentan un aumento sustancial de KL (mean 0,198 y 0,163 frente a 0,087 de Q8_0), por lo que se recomiendan solo en hosts con memoria limitada.
- Es obligatorio mantener todos los shards juntos; el repositorio pesa 2,59 TB, lo que exige planificación de almacenamiento.
- No se dispone de información sobre idiomas soportados, sesgos, riesgo de alucinación o calidad en tareas concretas (código, matemáticas).
- Licencia MIT, pero se debe leer el LICENSE y el NOTICE del repositorio para dar cumplimiento a las atribuciones editores/editores del modelo base.
- La ventana de 1M tokens está declarada en la model card; los ejemplos de despliegue usan 4096 tokens, y el perfil B200-RAM192 documentado es de 32K, por lo que el uso real del contexto completo no está verificado en estas cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Guía de ejecución de Model Zoo: https://modelzoo.xylolabs.com/m/ling-3.2-flash-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
