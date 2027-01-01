# sanlux/Muse-Glimmer-1.5-30B-Uncensored-MXFP8-Basalt

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-MXFP8-Basalt es un paquete de pesos cuantizados en un unico archivo `.basalt` para el runtime Basalt, derivado de OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, una edicion abliterada del modelo denso multimodal Muse-Glimmer-1.5-30B de Meta. Mantiene el pipeline image-text-to-text (torre de vision incluida) y anade un borrador DFlash 2 para decodificacion especulativa, ambos tomados byte a byte de la release NVFP4 oficial de Meta.

El modelo tiene 30B parametros en arquitectura densa, con pesos de texto en MXFP8 (codigos E4M3 con escala en potencia de dos cada 32 valores), normas, embeddings y cabeza en BF16. El archivo ocupa 32,4 GB (30,14 GiB de pesos); al ser denso, Basalt no puede descargar nada a RAM del sistema, por lo que exige mas de 16 GB de VRAM en una sola GPU o repartir entre dos tarjetas de 16 GB con `--gpu-mode split`.

Su relevancia es acotada pero clara: sirve como version quantizada lista para servir en Basalt v0.12.0 sobre NVIDIA Blackwell (sm_120), y como ejemplo de integracion de torre de vision y drafter especulativo en un unico contenedor. La abliteracion reduce los rechazos de forma deliberada, lo que lo hace apropiado solo para entornos donde se asume ese riesgo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + vision), con borrador DFlash 2 para decodificacion especulativa |
| Parametros totales | 30B |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (E4M3, escala en potencia de dos cada 32 valores) para pesos de texto; BF16 para normas, embeddings y cabeza; NVFP4 para la torre de vision (release original de Meta) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack unico, 32.362.396.471 bytes / 30,14 GiB), biblioteca `basalt` |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es un transformer denso multimodal de 30B parametros, con torre de vision y un drafter asociado (DFlash 2) para decodificacion especulativa. Este pack no reentrena nada: el texto se convierte a MXFP8 con `tools/convert/convert.py` de Basalt (commit `0bd1339`, ejecutado solo en CPU en unos nueve minutos), mientras que la torre de vision y el drafter se copian sin modificar desde `meta-models/Muse-Glimmer-1.5-30B-NVFP4` y `meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant` respectivamente.

La verificacion del conversor (`convert.py --verify`) reconstruye cada tensor desde el pack y lo compara byte a byte con la fuente: 1.203 tensores repetidos y 1.939 tensores de la release identicos. No hay informacion en la model card sobre tokens de entrenamiento, composicion del dataset, ni si el modelo base recibio RLHF o DPO. La edicion abliterada (eliminacion de direcciones de rechazo) es trabajo de OpenUncensored y no se detalla su procedimiento aqui.

## Capacidades

- Generacion de texto y razonamiento en un modelo denso de 30B parametros.
- Procesamiento de imagenes: pipeline `image-text-to-text` con torre de vision NVFP4 de Meta.
- Decodificacion especulativa mediante el drafter DFlash 2 integrado en el pack.
- Respuestas con rechazos reducidos de forma deliberada (abliteracion), utiles para casos sin politicas de contenido restrictivas.
- Soporte de `tool calling` / `function calling`: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentacion.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Modo `thinking`, audio u otras capacidades especiales: no disponible.

## Casos de uso

- **Inferencia local con Basalt sobre Blackwell**: servir el modelo con `basalt serve` en una RTX 5090 o RTX PRO 6000 de 32 GB, usando el pack MXFP8 sin conversion adicional.
- **Despliegue repartido en dos GPU consumer**: con `--gpu 0,1 --gpu-mode split`, dividir los 26,8 GiB de pesos entre dos tarjetas de 16 GB, evitando la necesidad de una GPU profesional.
- **Analisis de imagenes con modelo abliterado**: para pipelines de vision-lenguaje donde las politicas de contenido del modelo base sean demasiado restrictivas, siempre que se acepte el riesgo de contenido dañino.
- **Evaluacion comparativa de cuantizacion MXFP8**: usar el pack como referencia medible frente a BF16, dado que la documentacion de Basalt reporta para esta familia una ruta de 8 bits con KLD medio 0,0084 y top-1 del 97,19 % frente a BF16.
- **Prototipado de decodificacion especulativa**: el drafter DFlash 2 va embebido, por lo que sirve para experimentar con aceleracion de generacion sin montar componentes adicionales.
- **Base para descentralizar variantes**: al ser Apache 2.0 y estar empaquetado en un unico archivo, permite derivar cuantizaciones mas agresivas (por ejemplo STQ 3.00 bpw, 13,86 GiB, para una sola GPU de 16 GB) sin tocar el modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

| Metrica | Valor |
|---|---|
| MMLU | no disponible |
| HumanEval | no disponible |
| GSM8K | no disponible |
| KLD medio (ruta 8 bits de Basalt frente a BF16) | 0,0084 |
| Top-1 frente a BF16 (ruta 8 bits) | 97,19 % |
| KLD del pack contra referencia BF16 almacenada | no medido |

## Requisitos de hardware

- **VRAM minima**: 26,8 GiB para los pesos; el pack no cabe en una GPU de 16 GB.
- **GPU recomendadas**: RTX 5090 o RTX PRO 6000 (32 GB) en una sola tarjeta; dos GPU de 16 GB con `--gpu-mode split`.
- **Compatibilidad**: Basalt solo funciona en NVIDIA Blackwell (sm_120).
- **Alternativa para 16 GB**: el pack STQ 3.00bpw de Muse de Basalt, de 13,86 GiB.
- **Opciones de despliegue**: Basalt (`basalt serve`), descarga con `hf download`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| sanlux/Muse-Glimmer-1.5-30B-Uncensored-MXFP8-Basalt | 30B denso | no disponible | KLD 0,0084 / top-1 97,19 % (ruta 8 bits) | Apache 2.0 | `.basalt` / Basalt (sm_120) |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B denso | no disponible | no disponible | Apache 2.0 | safetensors (inferido, no confirmado) |
| meta-models/Muse-Glimmer-1.5-30B | 30B denso | no disponible | no disponible | Apache 2.0 | safetensors |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B denso | no disponible | no disponible | Apache 2.0 | NVFP4 |

## Limitaciones y advertencias

- **Contenido dañino**: el modelo ha sido abliterado; puede producir contenido ofensivo, falso o perjudicial. La responsabilidad de uso recae en el operador.
- **Restriccion de hardware**: requiere NVIDIA Blackwell (sm_120) y mas de 16 GB de VRAM; no es portable a hardware anterior ni a consumer de gama media sin cuantizacion adicional.
- **Densidad**: al no ser MoE, no es posible descargar pesos a RAM del sistema, lo que limita configuraciones con poca VRAM.
- **Calidad de cuantizacion sin medir**: el KLD del pack frente a una referencia BF16 almacenada no se ha medido; la cifra de 0,0084 corresponde a la ruta de 8 bits de la familia, no a este archivo concreto.
- **Idiomas y contexto no documentados**: no se especifican idiomas soportados ni longitud de contexto.
- **Riesgo de alucinacion**: no disponible en la documentacion.
- **Sesgos conocidos**: no disponibles.
- **Madurez del artefacto**: creado el 1 de enero de 2027, con 0 descargas y 0 likes; el repositorio `jesdga95/basalt` y el ecosistema son recientes, lo que implica riesgo de cambios de compatibilidad (verificado solo contra Basalt v0.12.0).
- **Licencia**: Apache 2.0 en el pack, el checkpoint abliterado, el drafter y la torre de vision; usar bajo los terminos del archivo `LICENSE`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanlux/Muse-Glimmer-1.5-30B-Uncensored-MXFP8-Basalt
- Checkpoint abliterado base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Release NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Drafter NVFP4-assistant: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Runtime Basalt: https://github.com/jesdga95/basalt
- Licencia: https://huggingface.co/sanlux/Muse-Glimmer-1.5-30B-Uncensored-MXFP8-Basalt/blob/main/LICENSE
