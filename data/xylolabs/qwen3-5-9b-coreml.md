# Xylolabs/Qwen3.5-9B-CoreML

## Resumen

Qwen3.5-9B-CoreML es un paquete Core ML del modelo de texto Qwen3.5-9B, publicado por Xylolabs y optimizado para ejecutarse en el Apple Neural Engine. Se trata de una cuantizacion con pesos de 8 bits del modelo base Qwen/Qwen3.5-9B, con un tamano de repositorio de 9,1 GB y una longitud de contexto maxima de 4.096 tokens compartida entre prompt y respuesta.

El problema que resuelve es la ejecucion local eficiente de un modelo de 9.000 millones de parametros en hardware Apple silicon, aprovechando el Neural Engine en lugar de la GPU o la CPU. Segun la model card, un Mac mini con M4 lee un prompt a 349 tokens por segundo y genera respuestas a 7,6 tokens por segundo, con un consumo de 0,70 J por token generado.

Su relevancia actual radica en que demuestra que modelos conversacionales de ese tamano pueden desplegarse completamente en local sobre macOS 15 o posterior, con una divergencia KL de 0,00043 frente al original en FP32 sobre WikiText-2 y un 99,8 % de coincidencia en el token mas probable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | No disponible (el modelo base se denomina 9B) |
| Parametros activos | No disponible |
| Longitud de contexto | 4.096 tokens (prompt y respuesta combinados) |
| Tipos de cuantizacion | Pesos de 8 bits (Core ML) |
| Idiomas soportados | No disponible (la evaluacion de precision cubre ingles y coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (.mlpackage / paquete Core ML, libreria coreml) |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion a 8 bits del modelo de texto Qwen3.5-9B, convertida a Core ML y orientada al Apple Neural Engine. La model card no detalla la arquitectura interna del modelo base ni los datos de entrenamiento, el numero de tokens, la composicion del dataset o si se aplicaron tecnicas como RLHF o DPO. Tampoco se documentan innovaciones tecnicas del modelo original.

La contribucion tecnica del paquete es la propia conversion y cuantizacion para Core ML: el repositorio incluye un script (q35.py) con una clase Model que expone metodos read y logits para implementar bucles de muestreo propios. Se indica que el primer arranque tarda aproximadamente 88 segundos mientras macOS prepara una copia para el Neural Engine, y los arranques posteriores aproximadamente 1 segundo.

## Capacidades

- Generacion de texto conversacional y de respuesta a preguntas en lenguaje natural.
- Inferencia local sobre Apple silicon mediante el Apple Neural Engine.
- Exposicion programatica de la lectura de prompt y los logits, lo que permite implementar estrategias de muestreo personalizadas.
- Evaluacion de fidelidad numérica frente al modelo original en FP32 y BF16 (divergencia KL y coincidencia del token mas probable) en ingles y coreano.
- Soporte de tool calling, function calling, modo de razonamiento, vision o audio: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales locales en macOS: el paquete permite ejecutar un modelo de 9B en el Neural Engine de un Mac con Apple silicon, con una ventana de 4.096 tokens que cubre conversaciones multi-turno de longitud moderada sin salir del equipo.
- Aplicaciones de escritorio con requisitos de privacidad: al ejecutarse en local y sin depender de la nube, es adecuado para procesar texto sensible (notas, documentos internos) en entornos donde no se permite enviar datos a servicios externos.
- Prototipado y evaluacion de modelos en equipos de desarrollo con Mac: los metodos read y logits permiten integrar el modelo en bucles de muestreo propios para experimentar con decodificacion y comparar resultados frente al original en BF16/FP32 usando la tabla de divergencia KL incluida.
- Respuesta a preguntas sobre documentacion tecnica: con 4.096 tokens de contexto combinado, puede responder consultas sobre fragmentos de documentacion, manuales o articulos que quepan en esa ventana.
- Automatizacion de tareas de texto en macOS: generacion de resumenes, reescritura o clasificacion de textos dentro de flujos de trabajo locales, con un coste energetico medido de 0,70 J por token generado en un M4.
- Integracion en agentes de codigo como paso de instalacion: la model card proporciona un prompt pensado para que un agente de programacion descargue e instale el paquete siguiendo las instrucciones de inicio rapido, lo que facilita su incorporacion a entornos de desarrollo automatizados.

## Benchmarks y rendimiento

Rendimiento medido en un Mac mini con M4 segun la model card:

| Tarea | Velocidad | Energia |
|---|---:|---:|
| Generacion de respuesta | 7,6 tokens/s | 0,70 J por token |
| Lectura de prompt | 349 tokens/s | 0,021 J por token |

Precision frente al modelo original en FP32, medida en el Neural Engine (menor KL es mejor):

| Texto | Divergencia KL | Mismo token mas probable |
|---|---:|---:|
| WikiText-2 | 0,00043 | 99,8 % |
| Wikipedia en coreano | 0,00023 | 99,8 % |
| Texto plano, ingles y coreano | 0,00021 | 98,8 % |
| Chats, ingles y coreano | 0,00030 | 99,6 % |

La model card indica que la misma tabla para el original en BF16 esta en BENCHMARKS.md. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware: Apple silicon con macOS 15 o posterior.
- Espacio en disco: aproximadamente 20 GB libres, la mitad para la copia que macOS prepara para el Neural Engine.
- VRAM: no aplica en el sentido de GPU discreta; el modelo se ejecuta en el Neural Engine. El repositorio ocupa 9,1 GB.
- GPU recomendadas: no aplica; el destino es el Apple Neural Engine. El rendimiento publicado corresponde a un Mac mini con M4.
- Compatibilidad con GPU de consumo (NVIDIA/AMD): no disponible; el formato Core ML esta orientado al ecosistema Apple.
- Opciones de despliegue: Core ML en macOS mediante el script q35.py incluido; el modelo se descarga con huggingface_hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: primer arranque de aproximadamente 88 segundos mientras macOS prepara la copia para el Neural Engine; arranques posteriores de aproximadamente 1 segundo.
- Throughput: 349 tokens/s leyendo prompt y 7,6 tokens/s generando respuesta en un Mac mini con M4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-CoreML | No disponible (base 9B) | 4.096 tokens | Core ML, 8 bits, Neural Engine | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (modelo base) | No disponible (9B) | No disponible | Pesos originales (FP32/BF16) | Apache-2.0 | Hugging Face |
| Otras alternativas de 9B en Core ML | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos comparativos de rendimiento con modelos de la misma categoria.

## Limitaciones y advertencias

- La longitud de contexto efectiva esta limitada a 4.096 tokens compartidos entre prompt y respuesta, inferior a la del modelo base si este soporta ventanas mayores.
- La cuantizacion a 8 bits introduce una divergencia respecto al modelo original (KL de 0,00043 en WikiText-2), por lo que las salidas no son identicas a las del modelo en FP32 o BF16.
- Los datos de precision publicados se limitan a ingles y coreano; no hay evaluacion de otros idiomas en la informacion disponible.
- El modelo solo puede ejecutarse en Apple silicon con macOS 15 o posterior; no es portable a Linux, Windows o GPUs NVIDIA/AMD.
- El primer arranque tarda aproximadamente 88 segundos y requiere alrededor de 20 GB de espacio libre en disco.
- No se describen sesgos conocidos, riesgos de alucinacion ni restricciones adicionales de uso comercial en la informacion disponible; la licencia Apache-2.0 permite uso comercial con las obligaciones habituales de atribucion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria publicada.
- No se documentan capacidades de tool calling, agentes o modos de razonamiento, por lo que no deben asumirse en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-CoreML
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de assets y herramienta relacionada: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (tabla del original en BF16): https://huggingface.co/Xylolabs/Qwen3.5-9B-CoreML/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3.5-9B-CoreML/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Qwen3.5-9B-CoreML/blob/main/NOTICE
