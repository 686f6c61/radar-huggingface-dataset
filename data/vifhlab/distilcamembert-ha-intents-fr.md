# vifhlab/distilcamembert-ha-intents-fr

## Resumen
DistilCamembert HA Intents FR es un clasificador de intenciones en francés especializado en comandos de domótica para Home Assistant. Lo desarrolla vifhlab y se obtiene mediante ajuste fino de `cmarkea/distilcamembert-base`. A partir de una frase corta, devuelve una de las 53 intenciones definidas y una puntuación de confianza, sin depender de la nube ni de modelos de lenguaje generativos.

El modelo está pensado para arquitecturas locales o de bajo consumo: puede ejecutarse únicamente en CPU y ofrece tiempos de 2 a 6 ms por frase en servidores x86, según la versión. Incorpora 68,1 millones de parámetros en 6 capas, vocabulario y tokenización propios de CamemBERT y una ventana limitada a frases cortas. Su relevancia actual radica en que permite clasificar comandos domésticos con ONNX Runtime en entornos pequeños, como Raspberry Pi o servidores domésticos.

La versión publicada **v1.1**, fechada el 26 de diciembre de 2026, amplía casos como ajustes porcentuales, alarmas con nombre, modos y escenas, tiempo restante de temporizador y temperatura exterior. El repositorio tiene 1,4 GB e incluye pesos PyTorch en `safetensors` y exportaciones ONNX en fp32 y fp16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer CamemBERT destilado, 6 capas |
| Parametros totales | 68.135.477 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible; la model card usa una longitud de 64 tokens en el ejemplo de inferencia |
| Tipos de cuantizacion | ONNX fp32 y fp16; versión int8 para ONNX Runtime en un repositorio aparte |
| Idiomas soportados | Francés (`fr`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`safetensors`) y ONNX (`onnx/model.onnx`, `onnx/model_fp16.onnx`) |

## Arquitectura y entrenamiento
El modelo parte de `cmarkea/distilcamembert-base`, un CamemBERT destilado con 68 millones de parámetros y 6 capas, y lo ajusta para clasificación de frases cortas. La salida es una clasificación multiclase entre 53 intenciones, con una probabilidad por clase.

El conjunto de datos declarado es `vifhlab/ha-intents-fr`. La model card indica cinco entrenamientos para llegar a v1.1, pero no detalla el número de ejemplos totales, la composición del corpus ni si se emplearon técnicas como RLHF o DPO. El model-index declara los resultados sobre ocho conjuntos de prueba con 5.163 frases. La inferencia está optimizada para CPU mediante ONNX Runtime y no requiere modelos generativos.

## Capacidades
- Clasificación de comandos domésticos escritos en francés dentro de 53 intenciones.
- Asignación de una puntuación de confianza entre 0 y 1 a cada clasificación.
- Ejecución local en CPU sin servicios en la nube.
- Uso con Transformers o únicamente con ONNX Runtime, tokenizers, NumPy y huggingface_hub.
- Portable a entornos ligeros mediante ONNX fp32, ONNX fp16 y una versión int8 separada.
- Capacidad declarada para frases directas sobre luz, persianas, temperatura, alarmas, modos, escenas, temporizadores y pequeños dispositivos.
- No identifica automáticamente el dispositivo, la habitación ni el valor de la acción; esa extracción debe hacerla el programa cliente.
- No realiza descomposición de peticiones múltiples: asigna una sola intención por frase.
- No dispone de tool calling, razonamiento generativo, visión, audio ni modo de pensamiento.

## Casos de uso
- **Control doméstico local en Home Assistant**: la integración Zélie puede recibir frases como «allume la lampe du salon» y clasificarlas como `turn_on` antes de resolver el dispositivo en un sistema local.
- **Automatización doméstica en Raspberry Pi**: el formato ONNX permite ejecutar la clasificación sin PyTorch ni conexión a la nube, con latencia estimada de decenas de milisegundos por frase.
- **Interfaces de voz o texto para comandos directos**: un sistema de reconocimiento de voz puede transcribir una orden francesa y enviarla al clasificador para obtener la intención antes de ejecutar la acción.
- **Enrutado de peticiones en asistentes domésticos**: la salida de 53 clases puede utilizarse como primer paso de un pipeline que derive después a reglas de dispositivo, escenas o consultas de estado.
- **Consultas de estado en tiempo real**: frases como «est-ce que le portail est fermé ?» o «quelle température fait-il dans le bureau ?» pueden clasificarse como intenciones de consulta y resolverse mediante el estado de Home Assistant.
- **Sistemas empotrados con recursos limitados**: su tamaño de 68 millones de parámetros y la versión int8 permiten desplegar clasificación de intenciones en servidores pequeños o dispositivos locales sin GPU.
- **Procesamiento por lotes de comandos domésticos**: el programa cliente puede clasificar múltiples frases secuencialmente o en lote, siempre que use una máscara de atención correcta para el relleno.
- **Evaluación y depuración de flujos de automatización**: la puntuación de confianza puede registrarse para detectar comandos ambiguos o fuera del dominio antes de activar acciones sensibles.

## Benchmarks y rendimiento
Los resultados siguientes provienen del model-index declarado por el autor. No constan como verificados de forma independiente.

| Benchmark | Métrica | Valor |
|---|---|---:|
| `vifhlab/ha-intents-fr`, split de prueba, 8 conjuntos y 5.163 frases | Accuracy | 98,49 % |
| `vifhlab/ha-intents-fr`, split de prueba, 53 intenciones | F1 macro | 98,69 % |

No se han publicado resultados de benchmarks en la información disponible para tareas distintas de la clasificación de intenciones, ni comparativas oficiales con otros modelos.

## Requisitos de hardware
- **VRAM estimada**: no aplica para inferencia en CPU. En GPU, el modelo puede ejecutarse con recursos muy reducidos, aunque no se proporcionan cifras oficiales de VRAM.
- **GPU recomendadas**: no se especifican modelos concretos. Por tamaño, cabe en prácticamente cualquier GPU consumer, incluida una RTX 4090, y también puede ejecutarse sin GPU.
- **Consumer GPU**: sí, en cualquier GPU compatible con PyTorch o ONNX Runtime; el uso previsto principal es CPU.
- **Opciones de despliegue**: Transformers con PyTorch, ONNX Runtime con `onnxruntime`, `tokenizers`, `numpy` y `huggingface_hub`; la model card no anuncia despliegue nativo con vLLM, llama.cpp, Ollama o TGI.
- **Latencia**: de 2 a 6 ms por frase en servidor x86, según la versión; decenas de milisegundos estimados en Raspberry Pi.
- **Throughput**: no disponible. Los datos publicados se refieren a inferencia frase a frase sin relleno.
- **Memoria y almacenamiento**: repositorio de 1,4 GB; versión int8 disponible en un repositorio aparte.

## Comparativa con modelos similares
No se dispone de datos comparativos oficiales en la información proporcionada. La tabla siguiente recoge únicamente características conocidas de la base del modelo y de este ajuste; no implica comparación de rendimiento.

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| `vifhlab/distilcamembert-ha-intents-fr` | 68,1 M | No disponible; ejemplo con 64 tokens | Clasificación de 53 intenciones en francés | MIT | Hugging Face |
| `cmarkea/distilcamembert-base` | No disponible | No disponible | Base destilada CamemBERT | MIT | Hugging Face |
| Otros clasificadores domésticos en francés | No disponible | No disponible | Clasificación de intenciones | No disponible | No disponible |

## Limitaciones y advertencias
- El modelo clasifica frases; no decide de forma autónoma ni ejecuta acciones directamente.
- Puede equivocarse con una confianza elevada, incluso en acciones sensibles como armar una alarma. El programa cliente debe añadir salvaguardas.
- No extrae dispositivo, habitación ni valor de la acción; esa información debe resolverse fuera del modelo.
- Solo asigna una intención por frase y no descompone peticiones múltiples.
- Está entrenado y documentado únicamente para francés; no hay datos de rendimiento en otros idiomas.
- El dominio se limita a comandos domésticos y a las 53 intenciones definidas; las peticiones fuera de ese campo pueden clasificarse como `unknown` o recibir una intención incorrecta.
- La licencia MIT permite uso comercial, pero no exime de validar la precisión y los riesgos en producción.
- Los resultados de precisión declarados no están verificados de forma independiente.
- El ejemplo de código indica que, para clasificar varias frases a la vez, se necesita una máscara de atención a 0 sobre el relleno; de lo contrario, las respuestas pueden cambiar.
- No se dispone de información sobre sesgos del conjunto de entrenamiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/vifhlab/distilcamembert-ha-intents-fr
- Modelo base: https://huggingface.co/cmarkea/distilcamembert-base
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/vifhlab/ha-intents-fr-demo
- Repositorio de la integración Zélie: https://github.com/vifhlab/zelie
- Home Assistant: https://www.home-assistant.io/
- Ko-fi del autor: https://ko-fi.com/vifhlab
