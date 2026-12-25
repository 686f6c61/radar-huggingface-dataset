# webmp3/Sakura-NemoChonk-Gyro-Runtime-Windows

## Resumen

Sakura-NemoChonk-Gyro-Runtime-Windows es un paquete de ejecución (runtime) para Windows que permite correr el modelo NemoChonk Nano 95B-A7B Gyro en equipos con procesador AMD Strix Halo (arquitectura gfx1151, como los Ryzen AI MAX+ 392 y 395). No contiene pesos de modelo: es un empaquetado comunitario e independiente del motor NemoChonk y servidor de Strata (versión v0.2.40-gyro1, commit `2a67c490`), compilado sin cambios en el código fuente y con un script de arranque añadido. El programa original solo estaba disponible para Linux, y este repositorio cubre esa carencia para Windows.

El modelo subyacente, NemoChonk Nano 95B-A7B Preview Gyro, es un modelo de tipo MoE (95B parámetros totales, 7B activos según la nomenclatura del ID) distribuido en formato GGUF, con soporte de decodificación especulativa mediante MTP (Multi-Token Prediction). El runtime expone una interfaz de chat web local y una API compatible con OpenAI en `http://127.0.0.1:18599/v1`.

Su relevancia es acotada pero concreta: permite ejecutar un modelo de 95B parámetros en un portátil con GPU integrada AMD Strix Halo y 64 GB de memoria compartida, algo que hasta ahora requería el ecosistema Linux o GPUs dedicadas de gama alta. El repositorio ocupa 0.0 GB (solo contiene el zip del programa, de 37 MB) y tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según nomenclatura A7B del modelo base); detalles internos no disponibles |
| Parametros totales | 95B (según ID del modelo base) |
| Parametros activos | 7B (según nomenclatura A7B del modelo base) |
| Longitud de contexto | 65.536 tokens por defecto; configurable a 16.384 mediante `--ctx 16384` |
| Tipos de cuantizacion | GGUF, variante Gyro-M-Fast (27,4 GB); Gyro-S mencionado pero no probado |
| Idiomas soportados | Inglés (en) y alemán (de) |
| Licencia | MIT para el runtime; el modelo y el archivo MTP usan la Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | GGUF (modelo) y .strata (archivo MTP); el runtime se distribuye como zip x64 |

## Arquitectura y entrenamiento

Este repositorio no contiene el modelo, sino el runtime. El motor es el NemoChonk engine y servidor de Strata, en la versión de AgentionAI v0.2.40-gyro1 (commit `2a67c490`), bajo licencia MIT. Se ha compilado sin modificar el código fuente y se le ha añadido el script de arranque `start-gyro.cmd`. El zip incluye cinco bibliotecas open source de AMD ROCm sin modificar (licencias MIT y BSD), con los textos de licencia en la carpeta `licenses`.

El modelo base NemoChonk Nano 95B-A7B es de tipo MoE con 95B parámetros totales y 7B activos. El runtime aprovecha la decodificación especulativa mediante un archivo MTP (Multi-Token Prediction) opcional de 1,1 GB, que acelera la generación a temperatura 0. La inferencia se ejecuta sobre la GPU integrada de Strix Halo (gfx1151) usando la biblioteca HIP del driver de gráficos de AMD, sin necesidad de instalar ROCm. No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO).

## Capacidades

- Generación de texto en inglés y alemán.
- Generación de código: en las pruebas del autor se resolvieron 11 de 12 ejecuciones en cuatro tareas de programación difíciles (tres ejecuciones cada una), y una quinta tarea más difícil no se resolvió en dos intentos al agotar el límite de 32.768 tokens.
- Soporte de tool calling / function calling: verificado en la comprobación del paquete.
- API compatible con OpenAI en `http://127.0.0.1:18599/v1`, lo que facilita la integración con clientes estándar.
- Interfaz de chat web local en `http://127.0.0.1:18599`.
- Decodificación especulativa opcional mediante MTP (solo efectiva a temperatura 0).
- Modo de razonamiento: no disponible en la información proporcionada.
- Capacidades de visión: no probadas según el autor ("images: not tested").

## Casos de uso

- Asistencia de programación local en portátiles con Strix Halo: el modelo resuelve tareas de código de dificultad alta (11 de 12 en las pruebas del autor) y expone una API compatible con OpenAI, por lo que puede conectarse a extensiones de editor o scripts propios sin depender de la nube.
- Automatización de agentes con tool calling: la API local en el puerto 18599 permite integrar el modelo en flujos de agentes que invocan funciones, con la ventaja de que todo el cómputo permanece en el equipo.
- Procesamiento de documentos largos en alemán o inglés: el contexto por defecto de 65.536 tokens (ampliable o reducible con `--ctx`) permite analizar contratos, informes o bases de código extensas en una sola pasada.
- Desarrollo y pruebas de pipelines de IA en Windows: al ofrecer un endpoint compatible con OpenAI, se puede sustituir la API de un proveedor externo por este servidor local durante el desarrollo, reduciendo costes y latencia de red.
- Evaluación de modelos MoE de gran tamaño en hardware de consumo: con 28 GB de VRAM estimada y 64 GB de memoria compartida, es una plataforma asequible para experimentar con un modelo de 95B parámetros.
- Generación de código en tareas con decodificación determinista: a temperatura 0, el uso de MTP eleva el rendimiento a 61,1 tokens por segundo, adecuado para generación de código repetible y verificable.
- Chat multilingüe inglés-alemán en local: la comprobación del paquete verificó una pregunta en alemán, una petición de código y una llamada a herramienta en una instalación limpia con 64k de contexto y MTP.

## Benchmarks y rendimiento

Datos de velocidad medidos por el autor en un portátil con Ryzen AI MAX+ 392 (Radeon 8060S, 64 GB de memoria compartida), diciembre de 2026, con Gyro-M-Fast, 8 prompts fijos, 400 tokens, temperatura 0:

| Configuracion | Tokens por segundo |
|---|---:|
| Sin MTP (dos ejecuciones) | 45,6 y 47,1 |
| Con MTP | 61,1 |
| Temperatura 1,0 (sin MTP, respuestas largas) | ~35 |

Resultados de tareas de programación: cuatro tareas difíciles, tres ejecuciones cada una, 11 de 12 resueltas. Una quinta tarea más difícil no se resolvió en dos intentos (límite de 32.768 tokens alcanzado).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GPU: exclusivamente AMD Strix Halo (gfx1151, por ejemplo Ryzen AI MAX+ 392 o 395). Otras tarjetas gráficas no funcionan con esta compilación.
- VRAM estimada: unos 28 GB de memoria gráfica para Gyro-M-Fast, más memoria principal libre. Probado con 64 GB en total.
- Memoria del modelo: 27,4 GB para el GGUF Gyro-M-Fast y 1,1 GB opcionales para el archivo MTP.
- Controlador: AMD Adrenalin actual (probado con 32.0.32031.5009). No requiere ROCm.
- Sistema: Windows 11 x64. La carpeta del programa debe estar en la unidad de Windows (normalmente C:); el autor reportó un cierre inesperado al iniciarlo desde otra unidad. Los archivos del modelo pueden residir en otra unidad configurando la variable `MODELS`.
- Software adicional: Python 3.11 o superior (probado con 3.14) y Microsoft Visual C++ Redistributable.
- Despliegue: el paquete incluye su propio servidor (chat web y API OpenAI-compatible); no se mencionan opciones como vLLM, llama.cpp, Ollama o TGI para este runtime concreto.
- Rendimiento: 45,6-47,1 tokens por segundo sin MTP y 61,1 tokens por segundo con MTP a temperatura 0; ~35 tokens por segundo a temperatura 1,0 en respuestas largas.
- No probado: imágenes, Gyro-S, otros modelos Strix Halo y otros drivers.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables en la misma categoría (runtime para Windows sobre Strix Halo o modelos MoE de 95B/7B activos).

## Limitaciones y advertencias

- El repositorio no contiene el modelo: es solo el programa. Hay que descargar por separado el GGUF (27,4 GB), el archivo MTP opcional (1,1 GB), el tokenizer y el zip del runtime.
- Compatibilidad restringida: solo funciona en AMD Strix Halo (gfx1151). Otras GPU no son compatibles con esta compilación.
- La carpeta del programa debe estar en la unidad de Windows; de lo contrario el autor reportó cierres inesperados.
- El MTP solo aporta velocidad a temperatura 0; a temperatura 1,0 el programa no lo usa y el rendimiento baja a unos 35 tokens por segundo.
- Capacidades de visión no probadas; Gyro-S, otros modelos Strix Halo y otros drivers tampoco se han probado.
- Idiomas limitados a inglés y alemán según los metadatos; no se declara soporte de español.
- Licencia del modelo: Mistral 5 Ecosystem Open-Weight License, distinta de la MIT del runtime; es necesario revisar sus términos para uso comercial.
- Build comunitario e independiente: no es una compilación oficial de AgentionAI, Strata ni AMD.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (25 de diciembre de 2026), lo que indica una publicación muy reciente y sin validación de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/webmp3/Sakura-NemoChonk-Gyro-Runtime-Windows
- Descarga del programa (zip, 37 MB): https://huggingface.co/webmp3/Sakura-NemoChonk-Gyro-Runtime-Windows/blob/main/nemochonk-gyro-runtime-win-x64-gfx1151.zip
- Modelo base (GGUF): https://huggingface.co/agentionai/NemoChonk-NemoChonk-Nano-95B-A7B-Preview-Gyro-GGUF (referenciado como agentionai/NemoChonk-Nano-95B-A7B-Preview-Gyro-GGUF)
- Licencia del modelo: https://huggingface.co/agentionai/NemoChonk-Nano-95B-A7B-Preview-Gyro-GGUF/blob/main/LICENSE.md
- Motor Strata: https://github.com/agentionai/Strata
- Python: https://www.python.org/downloads/
- Microsoft Visual C++ Redistributable: https://aka.ms/vs/17/release/vc_redist.x64.exe
