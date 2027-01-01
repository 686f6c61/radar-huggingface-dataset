# SLM-Records/TriPrism__ShortStack-5M-Base

## Resumen

ShortStack-5M-Base es un modelo de lenguaje causal de tipo base, desarrollado por TriPrism como punto de partida de la familia experimental ShortStack. Con 4.639.104 parametros, esta disenado para explorar el modelado del lenguaje a una escala muy reducida: entrenamiento, evaluacion y desarrollo de LLM compactos. No es un modelo conversacional ajustado por instrucciones, sino una base preentrenada que aprende patrones estadisticos del texto y genera continuaciones a partir del contexto.

Su relevancia radica en su caracter abierto y experimental: sirve como banco de pruebas para investigar tecnicas de entrenamiento, tokenizacion y evaluacion en modelos de muy pocos parametros, y como base para checkpoints posteriores de la misma familia (ShortStack-5M-1-Medium y ShortStack-5M-2.0-Ultra). El modelo se distribuye en formato safetensors y ONNX, con soporte para text-generation-inference y endpoints compatibles.

Dado su tamano (menos de 5 millones de parametros) y su estado experimental, no debe confundirse con un modelo de proposito general: su utilidad practica se limita a investigacion, prototipado y experimentacion con arquitecturas decoder-only.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, causal (familia GPT-2) |
| Parametros totales | 4.639.104 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (se remite a la configuracion del checkpoint) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), aleman (de) |
| Licencia | No disponible |
| Formato de pesos | Safetensors, ONNX |

## Arquitectura y entrenamiento

ShortStack-5M-Base es un transformer decoder-only de tipo causal con generacion autoregresiva, implementado sobre la libreria Transformers de Hugging Face y asociado a la familia de arquitecturas GPT-2. La model card no detalla dimensiones exactas (capas, cabezas de atencion, dimension oculta, tamano de vocabulario) ni la longitud de contexto; remite explicitamente al `config.json` y a los archivos de pesos del checkpoint para obtener esos datos.

El proyecto declara haber explorado un conjunto de datasets publicos durante su flujo de entrenamiento: FineWeb (texto web a gran escala), Wikipedia (texto enciclopedico), TinyStories (relatos sinteticos para modelos pequenos) y openai/gsm8k (razonamiento matematico). No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron fases de RLHF o DPO; al tratarse de un checkpoint base, no se ha realizado ajuste por instrucciones. Tampoco se describen innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva: continuacion de contextos y completado de secuencias en ingles y aleman.
- Modelado del lenguaje base: captura de patrones estadisticos del texto, sin alineamiento conversacional.
- Capacidad multilingue limitada a ingles y aleman.
- No dispone de modo de razonamiento explicito ni etiquetas think.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta soporte de vision, audio ni otras modalidades.
- Compatible con text-generation-inference y endpoints compatibles de Hugging Face.

## Casos de uso

- Investigacion academica sobre modelado del lenguaje a pequena escala: el modelo permite estudiar convergencia, leyes de escalado y comportamiento de transformers muy compactos con coste computacional minimo.
- Prototipado rapido de pipelines de generacion de texto: al pesar menos de 5 millones de parametros, puede cargarse en CPU y usarse para validar flujos de inferencia con Transformers o text-generation-inference antes de migrar a modelos mayores.
- Educacion y docencia en LLM: sirve para ilustrar de forma tangible como funciona un transformer decoder-only, inspeccionando pesos, configuracion y tokenizador sin requerir GPU.
- Pruebas de herramientas y frameworks de despliegue (ONNX, TGI, endpoints): su reducido tamano lo hace adecuado como modelo de humo para verificar integraciones de infraestructura.
- Experimentos de tokenizacion y preprocesado: al estar entrenado sobre FineWeb, Wikipedia, TinyStories y GSM8K, permite comparar el efecto del tokenizador en dominios diversos.
- Generacion de continuaciones de texto en ingles y aleman para tareas de evaluacion linguistica cualitativa (perplejidad, coherencia local).
- Base para fine-tuning exploratorio en entornos con recursos muy limitados, como punto de partida hacia checkpoints derivados de la familia ShortStack.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 18-20 MB para los pesos (4,64 M de parametros), mas el overhead del runtime (del orden de cientos de MB en Transformers con PyTorch).
- VRAM estimada en FP16/BF16: aproximadamente 10 MB para los pesos; en cuantizacion de 8 bits, alrededor de 5 MB.
- GPU recomendadas: no se requieren GPU dedicadas; el modelo cabe en cualquier GPU moderna (RTX 4090, A100, H100) y funciona en CPU sin problemas.
- Compatible con GPU de consumo (incluso integradas) y con ejecucion en CPU como opcion principal.
- Opciones de despliegue: Transformers (libreria declarada), ONNX Runtime, text-generation-inference y endpoints compatibles de Hugging Face. No se confirma soporte de llama.cpp, Ollama u otros motores.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo, la latencia sera del orden de milisegundos en CPU y sub-milisegundos en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| ShortStack-5M-Base | 4,64 M | No disponible | en, de | No disponible | Checkpoint base experimental |
| TinyStories-1M / 3M / 8M (Microsoft Research) | 1-8 M | No disponible | en | MIT (segun repositorio publico) | Modelos para relatos infantiles sinteticos |
| picoGPT / nanoGPT (Karpathy) | ~10 M | 256-1024 | en | MIT | Implementaciones didacticas de GPT-2 pequeño |
| GPT-2 small | 124 M | 1024 | en | MIT | Referencia clasica de la familia GPT-2 |

No hay datos de benchmarks comparativos publicados para ShortStack-5M-Base, por lo que la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Estado experimental: el propio autor lo describe como parte de una serie experimental, no como un modelo de nivel produccion ni de inteligencia general.
- Sesgos conocidos: no se documentan analisis de sesgo; al entrenarse con FineWeb y Wikipedia, es previsible que herede sesgos presentes en datos web.
- Riesgo de alucinacion: alto en tareas de conocimiento factual, dado el tamano reducido y la ausencia de ajuste por instrucciones.
- Limitaciones de contexto e idioma: solo ingles y aleman; la longitud de contexto no esta documentada en la model card.
- Restricciones de licencia: la licencia no esta disponible, lo que impide confirmar condiciones de uso comercial; se recomienda contactar con el autor antes de cualquier uso en produccion.
- No es un modelo conversacional: no tiene ajuste por instrucciones, RLHF ni DPO, por lo que no responde a instrucciones de forma fiable.
- Cero descargas y cero likes en el momento de la ficha, lo que refleja un proyecto de reciente publicacion y sin validacion externa.
- El repositorio se distribuye con un ID de la organizacion SLM-Records pero la model card referencia TriPrism; conviene verificar la procedencia y el checkpoint exacto.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/TriPrism__ShortStack-5M-Base
- Organizacion TriPrism: https://huggingface.co/TriPrism
- Checkpoint base referenciado en la model card: https://huggingface.co/TriPrism/ShortStack-5M-Base
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
