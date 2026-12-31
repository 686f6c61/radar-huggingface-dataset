# saddam213/ACE-Step-1.5-Turbo-NPU2

## Resumen

ACE-Step-1.5-Turbo-NPU2 es una conversión del modelo de generación de música ACE-Step 1.5 Turbo, originalmente desarrollado por ACE-Music, para ejecutarse en las unidades de procesamiento neuronal (NPU) AMD XDNA2 integradas en los procesadores Ryzen AI 300 y posteriores. La conversión la firma el usuario saddam213 y está pensada para el runtime .NET TensorStack.FastFlowLM, que lee los pesos reempaquetados en los formatos de bloque que consumen los kernels de la NPU.

No se trata de un modelo nuevo ni reentrenado: los pesos son los del modelo original, reempaquetados junto con el codificador de texto y el decodificador que operan a su lado. El repositorio ocupa 5,0 GB (4,7 GB en 9 ficheros), incluye el `model.config`, los pesos y el tokenizador, y se distribuye bajo licencia MIT. El interés actual reside en que permite ejecutar generación de música texto-a-audio localmente en portátiles y equipos con Ryzen AI sin depender de GPU dedicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (conversión de ACE-Step 1.5 Turbo; pesos reempaquetados para kernels NPU XDNA2) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Pesos en formatos de bloque para NPU AMD XDNA2 (cuantización específica no detallada) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | Ficheros de pesos propios de TensorStack.FastFlowLM (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo original: solo indica que ACE-Step 1.5 Turbo es un modelo de texto a música y que esta versión es una conversión de sus pesos a los formatos de bloque que leen los kernels de la NPU AMD XDNA2, acompañados del codificador de texto y del decodificador. No hay información sobre número de parámetros, tipo de transformer, datos de entrenamiento, número de tokens, composición del dataset ni si se aplicó RLHF o DPO.

La innovación técnica relevante de esta ficha no está en el entrenamiento, sino en el despliegue: el modelo se ejecuta mediante el paquete .NET `TensorStack.FastFlowLM`, que carga el directorio del repositorio como `FastFlowLMOptions.ModelPath`. El autor advierte explícitamente de que estos pesos no funcionan en otros runtimes.

## Capacidades

- Generación de música a partir de texto (text to music).
- Conversión optimizada para ejecución en NPU AMD XDNA2 (Ryzen AI 300 series y posteriores).
- Integración con el runtime .NET TensorStack.FastFlowLM.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de razonamiento.
- No se documenta soporte multilingüe.

## Casos de uso

- Generación de bandas sonoras para proyectos audiovisuales en local: el modelo permite crear música a partir de una descripción textual sin salir del equipo, lo que resulta adecuado para prototipado rápido de vídeo, podcast o juegos en un portátil con Ryzen AI.
- Composición de fragmentos musicales para maquetas: un músico o productor puede generar ideas base por texto y editarlas después en su DAW, aprovechando que la inferencia ocurre en la NPU y libera la GPU para otras tareas.
- Creación de música de fondo para aplicaciones y demos: al ejecutarse en el propio dispositivo, se evitan costes de API y problemas de latencia de red en entornos de desarrollo.
- Experimentación con modelos de audio en .NET: el paquete FastFlowLMOptions permite a desarrolladores .NET cargar el repositorio como ModelPath e integrar generación musical en aplicaciones de escritorio.
- Investigación sobre inferencia en NPU: sirve como caso práctico para medir rendimiento y consumo de modelos de audio ejecutados en XDNA2 frente a GPU.
- Generación de música en entornos con restricciones de privacidad: al no requerir conexión a servicios en la nube, encaja en escenarios donde las descripciones o los audios no deben salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- NPU AMD XDNA2 integrada en procesadores Ryzen AI 300 series o posteriores (requisito explícito del autor).
- El repositorio ocupa 5,0 GB en disco (4,7 GB en 9 ficheros), por lo que se necesita al menos ese espacio libre.
- No se especifica VRAM ni memoria del sistema requerida; al ejecutarse en NPU, la memoria relevante es la compartida del sistema.
- No cabe en GPU consumer ni en GPU de datacenter: los pesos están reempaquetados para kernels de NPU y el autor indica que no funcionan en otros runtimes.
- Despliegue: exclusivamente mediante el paquete .NET `TensorStack.FastFlowLM`, configurando la carpeta del repositorio como `FastFlowLMOptions.ModelPath`.
- No se dispone de datos de latencia ni throughput.
- No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE-Step-1.5-Turbo-NPU2 | No disponible | No disponible | NPU AMD XDNA2 (Ryzen AI 300+) | MIT | Hugging Face (repo de saddam213) |
| ACE-Music/Ace-Step1.5 | No disponible | No disponible | No disponible | MIT | Hugging Face (modelo original) |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Restricción geográfica explícita del autor: el modelo no debe descargarse, accederse ni usarse desde el estado de California (Estados Unidos) ni desde el Reino Unido, según la model card, por normativas de gobernanza de IA (California Assembly Bill 853 y Senate Bill 1000).
- Dependencia total del runtime: los pesos solo funcionan con `TensorStack.FastFlowLM` en NPU AMD XDNA2; no son portables a GPU, CPU u otros frameworks.
- Es una conversión de terceros, no un modelo oficial de ACE-Music; los derechos pertenecen a los autores originales.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni calidad de las generaciones musicales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.
- La licencia MIT permite uso comercial, pero la restricción geográfica del autor debe respetarse.
- No se documentan requisitos de memoria ni rendimiento, por lo que la planificación en producción requiere pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/saddam213/ACE-Step-1.5-Turbo-NPU2
- Modelo original: https://huggingface.co/ACE-Music/Ace-Step1.5
