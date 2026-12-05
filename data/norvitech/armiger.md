# NorviTech/armiger

## Resumen

Armiger es un clasificador de metadatos de BitTorrent y DHT distribuido como modelo ONNX cuantizado a INT8, desarrollado por NorviTech. Su funcion principal es tomar cadenas de metadatos tipicas de ficheros torrent (nombre del release, tamano, y metadatos asociados) y clasificarlas en categorias de contenido multimedia. No es un modelo generativo: es un clasificador de texto especializado en un dominio muy concreto, el de los nombres de release del ecosistema BitTorrent.

Tecnicamente se presenta como un tri-encoder destilado de XLM-R, con un vocabulario SentencePiece Unigram de 32K subpalabras, complementado por un codificador de bytes de tipo ConvNeXt, un mecanismo de agregacion File-Set PMA y un encoder de audio aislado denotado como P(x). El modelo se distribuye como un unico fichero `armiger.int8.onnx` de 8.232.221 bytes (7,85 MiB), disenado para inferencia en CPU sin necesidad de GPU, lo que lo hace adecuado para despliegues ligeros y de bajo coste.

El modelo es relevante para quienes construyen herramientas de indexacion, catalogacion o filtrado de contenido en redes P2P, ya que elimina la dependencia de reglas heuristicas sobre titulos de torrent y ofrece una alternativa puramente basada en aprendizaje automatico. La licencia es Apache-2.0 y el repo ocupa 0,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tri-encoder destilado de XLM-R (SentencePiece Unigram 32K + Byte ConvNeXt + File-Set PMA + encoder de audio P(x) aislado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinamico (ONNX) |
| Idiomas soportados | en, ja, fr, de, es, it, ru, ko, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`armiger.int8.onnx`) |

## Arquitectura y entrenamiento

Armiger se describe como un tri-encoder destilado de XLM-R. La rama principal procesa texto mediante un vocabulario SentencePiece Unigram de 32K subpalabras; una segunda rama aplica un codificador de bytes de tipo ConvNeXt, presumiblemente para capturar patrones a nivel de byte que los subwords no representan bien (por ejemplo, codificaciones, extensiones o tokens raros frecuentes en nombres de release). Una tercera rama, denominada File-Set PMA (Pooling by Multihead Attention), agrega informacion de conjuntos de ficheros, y existe ademas un encoder de audio aislado denotado como P(x). El modelo se distribuye como ONNX con cuantizacion INT8 dinamica, lo que reduce el peso a menos de 8 MiB y permite inferencia en CPU.

La model card indica que la version 3.18.0 es "100% pure ML, zero .pkl, zero PyTorch, zero torrent-title rules", es decir, que no incorpora reglas heuristicas sobre titulos de torrent ni artefactos de serializacion de Python. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla el proceso de destilacion ni los datos de calibracion de la cuantizacion, aunque el quickstart referencia un fichero `calibration.json` junto al modelo y el vocabulario.

## Capacidades

- Clasificacion de metadatos de BitTorrent y DHT: toma un nombre de release y metadatos asociados (por ejemplo, tamano) y devuelve una clasificacion de contenido multimedia.
- Clasificacion de texto multilingue en nueve idiomas: en, ja, fr, de, es, it, ru, ko y zh.
- Procesamiento a nivel de byte mediante la rama ConvNeXt, que permite manejar cadenas con codificaciones, extensiones y tokens poco frecuentes.
- Agregacion de conjuntos de ficheros mediante File-Set PMA, orientada a clasificar contenido a partir de la lista de ficheros de un torrent.
- Encoder de audio aislado P(x) para senales acusticas asociadas al contenido.
- Inferencia en CPU sin GPU, gracias al formato ONNX INT8.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling ni agentes.

## Casos de uso

- Catalogacion automatica de contenido P2P: integrar el clasificador en un indexador de torrents para asignar categorias multimedia (video, audio, software, etc.) a cada entrada a partir de su nombre de release, sustituyendo reglas heuristicas fragiles por un modelo entrenado.
- Filtrado y moderacion de contenido: usar la clasificacion para descartar o marcar entradas segun su categoria antes de indexarlas o mostrarlas, en pipelines de curacion de contenido.
- Enriquecimiento de metadatos en motores de busqueda de torrents: clasificar resultados en tiempo de indexacion para habilitar facetas y filtros por categoria en la interfaz de busqueda.
- Procesamiento de metadatos DHT: clasificar registros obtenidos de la red DHT en servicios de monitorizacion o investigacion de trafico P2P.
- Despliegue en entornos con recursos limitados: al ser un ONNX INT8 de menos de 8 MiB, puede ejecutarse en CPU en contenedores ligeros, funciones serverless o dispositivos de borde sin GPU.
- Clasificacion multilingue de releases: aprovechar el soporte de nueve idiomas para catalogar releases con titulos en japones, coreano, chino, ruso, etc., en un unico modelo.
- Investigacion sobre clasificacion de metadatos P2P: servir como linea base reproducible y ligera para experimentos academicos sobre clasificacion de nombres de release y metadatos de redes de intercambio.

## Benchmarks y rendimiento

La model card incluye graficos de progresion de precision ("Armiger Ultra v3.18.0 vs Historical Releases Accuracy Progression" y "Armiger Ultra v3.18.0 Live Production Runtime Progression"), pero no se proporcionan en la informacion disponible los valores numericos concretos de dichos graficos ni resultados de benchmarks estandar como MMLU, HumanEval o GSM8K. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta disenado para CPU y no requiere GPU.
- GPU recomendadas: no aplica; no se requiere GPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer, aunque el modelo no esta pensado para GPU.
- Opciones de despliegue: ONNX Runtime (requerido por la libreria `armiger`), con el paquete Python `armiger` y el comando `python -m armiger download --variant cpu`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El tamano del fichero (7,85 MiB) y la cuantizacion INT8 sugieren una huella de memoria reducida y adecuada para CPU, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables de la misma categoria (clasificadores ONNX de metadatos BitTorrent/DHT). La model card menciona una variante superior, Armiger Ultra, que anade coincidencia con autoridades externas, meta-stackers GBDT/MLP en ONNX puro, cribado Policy-2 y estimaciones de swarm, pero no se aportan sus especificaciones numericas ni resultados comparativos. No disponible.

## Limitaciones y advertencias

- El modelo es un clasificador de dominio especifico (metadatos de BitTorrent/DHT); no es un modelo generativo ni un asistente general y no debe usarse fuera de ese ambito.
- No se documentan los sesgos del modelo ni la composicion del dataset de entrenamiento, lo que dificulta evaluar posibles sesgos en la clasificacion de contenido.
- Riesgo de alucinacion: al ser un clasificador, el riesgo se traduce en clasificaciones erroneas o etiquetas mal asignadas, especialmente ante nombres de release fuera de distribucion o formatos no vistos durante el entrenamiento.
- La longitud de contexto no esta documentada, por lo que se desconoce el limite de tokens de entrada que el modelo maneja de forma fiable.
- Aunque la licencia es Apache-2.0 y permite uso comercial, conviene verificar las dependencias del paquete `armiger` y de ONNX Runtime antes de integrarlo en produccion.
- El modelo se distribuye como ONNX INT8; la cuantizacion puede introducir una perdida de precision respecto a una version en punto flotante, aunque no se aportan datos de dicha perdida.
- La model card enlaza a Armiger Ultra como variante mas completa; la version CPU puede no cubrir casos que requieran coincidencia con autoridades externas o estimaciones de swarm.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NorviTech/armiger
- Variante Armiger Ultra: https://huggingface.co/NorviTech/armiger-ultra
- Repositorio de software y setup: https://github.com/spencernorton/armiger
- Vision general de modelos de NorviTech: https://norvitech.com/ai-models/#armiger
