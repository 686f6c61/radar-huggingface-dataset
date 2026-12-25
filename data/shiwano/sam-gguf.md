# shiwano/sam-gguf

## Resumen

`shiwano/sam-gguf` es un repositorio de conversiones a GGUF de los modelos de segmentacion de imagenes Segment Anything (SAM) de Meta, empaquetadas para su uso con [imaging.cpp](https://github.com/shiwano/imaging.cpp). Incluye dos variantes en formato F16: `sam-vit-base` (192,6 MiB, derivada de `facebook/sam-vit-base`) y `sam2.1-hiera-tiny` (82,8 MiB, derivada de `facebook/sam2.1-hiera-tiny`). Ambos ficheros contienen pesos y configuracion en un unico contenedor GGUF compatible con la familia `sam` de imaging.cpp.

El problema que resuelve es el de la segmentacion promptable "zero-shot": dado un punto, una caja o combinaciones de prompts positivos y negativos, el modelo genera la mascara del objeto seleccionado sin necesidad de reentrenamiento. Es relevante porque permite ejecutar segmentacion de alta calidad en CPU o GPU consumer mediante el formato GGUF/GGML, sin depender de PyTorch ni de CUDA, y con binarios muy pequenos (menos de 200 MiB por modelo).

La conversion la firma `shiwano` y se publico en diciembre de 2026. El repositorio acumula 663 descargas y ningun like; el pipeline declarado por el Hub es `mask-generation` y la licencia es Apache 2.0. La informacion disponible no incluye resultados de benchmarks propios de la conversion GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo ViT (Vision Transformer) para `sam-vit-base`; Hiera para `sam2.1-hiera-tiny` |
| Parametros totales | 95.384.192 (metadatos del Hub, modelo principal `sam-vit-base`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; el autor indica expansion de positional embeddings para entradas de 1024 x 1024 en SAM 2.1) |
| Tipos de cuantizacion | F16 (pesos lineales y convolucionales redondeados a F16; sesgos, normalizacion y positional embeddings en F32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (variantes `sam-vit-base-f16.gguf` y `sam2.1-hiera-tiny-f16.gguf`) |

Ficheros incluidos en el repositorio:

| Fichero | Tamano | Arquitectura |
|---|---:|---|
| `sam-vit-base-f16.gguf` | 192,6 MiB | `sam-vit-base` |
| `sam2.1-hiera-tiny-f16.gguf` | 82,8 MiB | `sam2.1-hiera-tiny` |

SHA-256 de los artefactos:

- `sam2.1-hiera-tiny-f16.gguf`: `ea2f85bbe2a869a4af26cbdc09b2e689b688e685f3662487a51bfb9f5bd5bb61`
- `sam-vit-base-f16.gguf`: `1ed5b999751021f4b582e9fb6e7804659d9813a3993c983194453626b008dd89`

## Arquitectura y entrenamiento

Los modelos subyacentes son los publicados por Meta: SAM (ViT-B, paper arXiv:2304.02643) y SAM 2.1 (Hiera Tiny, paper arXiv:2408.00714). SAM ViT-B usa un backbone Vision Transformer con encoder de prompt y decodificador de mascara; SAM 2.1 Hiera Tiny usa un backbone jerarquico Hiera. Esta conversión no entrena nada nuevo: unicamente exporta los pesos y la configuracion al formato GGUF de imaging.cpp.

La conversión se realizo con los scripts `scripts/convert/sam.py` y `scripts/convert/sam2.py` del checkout de imaging.cpp. Las capas lineales y convolucionales se redondean a F16; los sesgos, parametros de normalizacion y positional embeddings se conservan en F32. En el caso de SAM 2.1 se incluye unicamente la ruta de imagen fija (still-image) con una salida de mascara y se expande el positional embedding para entradas de 1024 x 1024. Los checkpoints fuente estan fijados por commit y SHA-256: `facebook/sam-vit-base` en el commit `70c1a07` y `facebook/sam2.1-hiera-tiny` en el commit `de431c4`. No hay informacion sobre datos de entrenamiento propios ni sobre procesos de RLHF/DPO en esta conversión.

## Capacidades

- Segmentacion promptable de imagenes ("zero-shot"): el modelo devuelve la mascara del objeto indicado por el prompt.
- Soporte de prompts por punto (`--point x,y`), punto negativo (`--negative-point x,y`) y caja delimitadora (`--box x1,y1,x2,y2`), combinables.
- Generacion de mascaras multiples por imagen (tarea `mask-generation`).
- Inferencia en CPU o GPU sin necesidad de PyTorch, mediante el formato GGUF y el binario `imaging-cli` de imaging.cpp.
- Uso en pipeline de vision por computador: pre-segmentacion, anotacion automatica, seleccion interactiva de objetos.
- No soporta generacion de texto, codigo, tool calling ni capacidades de agentes: es un modelo de vision puro.
- No soporta video en estos ficheros: el autor remite a `shiwano/sam2-gguf` para segmentacion de imagen con SAM 2.1 y seguimiento de video.

## Casos de uso

- Anotacion asistida de datasets de segmentacion: con un punto o una caja por objeto, `imaging-cli` produce la mascara inicial que un anotador humano revisa y corrige, reduciendo de forma notable el tiempo de etiquetado frente a la anotacion manual.
- Herramientas de recorte interactivo en aplicaciones de escritorio o web: el usuario hace clic sobre un objeto y el modelo devuelve la mascara; el tamano reducido de los GGUF (menos de 200 MiB) permite empaquetar el modelo dentro del propio producto sin dependencias de Python.
- Preprocesado en pipelines de vision industrial: segmentar piezas o defectos con prompts por caja para pasar la region resultante a un clasificador o a un medidor posterior.
- Edicion fotografica automatica: aislar objetos a partir de un punto para aplicar retoques selectivos, desenfoques o cambios de fondo, tanto en local como en servidor.
- Generacion de datasets sinteticos: segmentar objetos concretos en imagenes de forma masiva para construir pares imagen-mascara que alimenten modelos de difusion o de clasificacion.
- Prototipado rapido en investigacion: ejecutar SAM y SAM 2.1 en CPU con un binario de imaging.cpp para validar hipotesis sin montar un entorno PyTorch/CUDA completo.
- Automatizacion de tareas de vision en entornos sin GPU: al ser GGUF F16 con menos de 200 MiB, se pueden desplegar en servidores modestos o incluso en dispositivos embebidos para segmentacion puntual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta metricas de segmentacion (mIoU, Dice, etc.) ni comparativas numericas frente a los checkpoints originales de Meta.

## Requisitos de hardware

- VRAM estimada: al tratarse de ficheros F16 de 192,6 MiB (`sam-vit-base`) y 82,8 MiB (`sam2.1-hiera-tiny`), la huella en memoria es muy reducida; la activacion depende de la resolucion de entrada (el autor menciona expansion a 1024 x 1024 para SAM 2.1).
- GPU recomendadas: no hay recomendaciones oficiales en la informacion disponible; por tamano, cualquier GPU consumer con mas de 2 GB de VRAM deberia poder ejecutar ambos modelos.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU moderna (RTX 3060, RTX 4090, etc.) y tambien en CPU.
- Opciones de despliegue: `imaging-cli` de imaging.cpp (unico runtime documentado para estos ficheros). No hay informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI: son runtimes orientados a lenguaje y no al pipeline `sam` de imaging.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

Ejemplo de ejecucion documentado en la model card:

```sh
imaging-cli -m sam2.1-hiera-tiny-f16.gguf -i input.png -o output --point 128,96
imaging-cli -m sam-vit-base-f16.gguf -i input.png -o output --point 128,96 --negative-point 0,0 --box 32,16,192,160
```

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Notas |
|---|---|---|---|---|
| `shiwano/sam-gguf` (este) | 95,4 M (SAM ViT-B), Hiera Tiny | GGUF F16 | Apache 2.0 | Ejecucion via imaging.cpp, sin PyTorch |
| `facebook/sam-vit-base` | 95,4 M | safetensors | Apache 2.0 | Checkpoint original de Meta, requiere PyTorch |
| `facebook/sam2.1-hiera-tiny` | no disponible en la informacion | PyTorch (`.pt`) | Apache 2.0 | Checkpoint original de Meta, incluye video |
| `shiwano/sam2-gguf` | no disponible en la informacion | GGUF | no disponible en la informacion | Misma serie del autor, enfocada a SAM 2.1 con video |

Los checkpoints originales de Meta exigen un entorno Python con PyTorch; esta conversion intercambia esa dependencia por el runtime `imaging.cpp` a cambio de renunciar, en el caso de SAM 2.1, a la ruta de video (solo imagen fija y una mascara). No hay metricas comparativas publicadas que permitan cuantificar perdida de calidad por el redondeo a F16.

## Limitaciones y advertencias

- Modelo de vision puro: no procesa texto, no soporta tool calling ni agentes; no debe tratarse como un LLM.
- La conversion SAM 2.1 descarta la ruta de video y limita la salida a una sola mascara por inferencia; para video el autor remite a `shiwano/sam2-gguf`.
- Solo se ofrecen pesos F16; no hay cuantizaciones Q4/Q8 ni variantes de menor precision en la informacion disponible.
- El redondeo a F16 de pesos lineales y convolucionales puede introducir pequenas diferencias numericas respecto a los checkpoints originales en F32; no hay datos publicados que cuantifiquen el impacto.
- Resolucion de entrada: en SAM 2.1 el positional embedding se ha expandido para 1024 x 1024; el comportamiento fuera de ese rango no esta documentado.
- Licencia Apache 2.0 declarada en el repositorio; la model card atribuye los pesos originales a Meta Platforms y los distribuye bajo Apache 2.0. Conviene verificar el aviso de licencia del checkpoint original antes de uso comercial en produccion.
- No hay informacion sobre sesgos: al ser un modelo de segmentacion, el riesgo de sesgo se manifiesta en el rendimiento por tipo de objeto, escena o dominio, pero no hay evaluaciones publicadas en la informacion disponible.
- Riesgo de mascaras incorrectas en objetos ambiguos, muy ocluidos o de bajo contraste; el uso en produccion debe contemplar revision humana o validacion por confianza cuando aplique.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/shiwano/sam-gguf
- Repositorio relacionado (`sam2-gguf`): https://huggingface.co/shiwano/sam2-gguf
- imaging.cpp: https://github.com/shiwano/imaging.cpp
- Segment Anything (repo oficial de Meta): https://github.com/facebookresearch/segment-anything
- SAM 2 (repo oficial de Meta): https://github.com/facebookresearch/sam2
- Paper SAM: https://arxiv.org/abs/2304.02643
- Paper SAM 2: https://arxiv.org/abs/2408.00714
- Checkpoint base `facebook/sam-vit-base` (commit `70c1a07`): https://huggingface.co/facebook/sam-vit-base/tree/70c1a07f894ebb5b307fd9eaaee97b9dfc16068f
- Checkpoint base `facebook/sam2.1-hiera-tiny` (commit `de431c4`): https://huggingface.co/facebook/sam2.1-hiera-tiny/tree/de431c4043854a71d8101e17995dfe596bf101a5
- Ficheros del repositorio:
  - https://huggingface.co/shiwano/sam-gguf/blob/main/sam-vit-base-f16.gguf
  - https://huggingface.co/shiwano/sam-gguf/blob/main/sam2.1-hiera-tiny-f16.gguf
