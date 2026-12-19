# omko-ai/MiniCPM5-15B-A2.5B-PTL-GGUF

## Resumen

MiniCPM5-15B-A2.5B-PTL-GGUF es un repositorio de cuantización y aceleración de hardware publicado por omko-ai sobre el modelo base openbmb/MiniCPM5-15B-A2.5B, un modelo de lenguaje de arquitectura mixta de expertos (MoE) con 15.000 millones de parámetros totales y 2.500 millones activos por token. El repositorio no contiene pesos: distribuye un paquete de despliegue (`omko`) y un parche de código fuente para llama.cpp con kernels Vulkan optimizados para la ruta de decodificación de un solo token.

El objetivo declarado es acelerar la inferencia del fichero GGUF de 2 bits (IQ2_S, 5,3 GB) sobre la GPU Arc B390 integrada en los procesadores Intel Core Ultra serie 3 (Panther Lake). Según las mediciones del autor, el parche eleva la velocidad de generación de 38,0 a 77,1 tok/s en un único flujo, es decir, unas 2,0 veces respecto a llama.cpp sin modificar, manteniendo la misma fidelidad frente al modelo original en BF16.

Su relevancia es práctica: demuestra que un MoE de 15B puede ejecutarse a velocidad interactiva en hardware de portátil con GPU integrada Intel, sin GPU dedicada, mediante cuantización agresiva de 2 bits y kernels Vulkan específicos. Es un caso de estudio de optimización de runtime más que un modelo nuevo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), según la model card del repositorio |
| Parámetros totales | 15B |
| Parámetros activos | 2,5B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF IQ2_S (2 bits, fichero de 5,3 GB) |
| Idiomas soportados | No disponible |
| Licencia | OOML (licencia propia de Omko; el modelo base usa licencia distinta, no detallada) |
| Formato de pesos | GGUF (los pesos residen en el repositorio omko-ai/MiniCPM5-15B-A2.5B-llama_cpp-GGUF; este repo no incluye pesos) |

## Arquitectura y entrenamiento

El modelo subyacente, openbmb/MiniCPM5-15B-A2.5B, es un transformer de tipo mixture-of-experts con 15B parámetros totales y 2,5B activos por token. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la información proporcionada corresponde únicamente al repositorio de cuantización y no a la model card del modelo base.

La innovación técnica de este repositorio no está en el modelo sino en el runtime: incluye un parche de llama.cpp (compilado sobre la build b12969) con kernels Vulkan para la cuantización IQ2_S en la ruta de decodificación de un solo token, más un script de compilación que se ejecuta en la máquina del usuario la primera vez que se lanza el modelo (unos 4 minutos). El parche se distribuye como código fuente en `runtime/llama-server-source.tar.gz` bajo la licencia de llama.cpp.

## Capacidades

- Generación de texto en modo texto a texto (pipeline `text-generation`).
- Razonamiento, código, matemáticas y uso de herramientas: el conjunto de evaluación de fidelidad del autor incluye prompts de chat público, programación, tool-use, matemáticas y multilingüe, lo que indica que el modelo base cubre esas áreas.
- Capacidades multilingües: el conjunto de evaluación menciona prompts multilingües, aunque no se detallan los idiomas soportados.
- Ejecución en GPU integrada Intel Arc B390 mediante Vulkan y llama.cpp.
- No se documentan capacidades de visión, audio, modo thinking ni agentes multi-paso en la información disponible.

## Casos de uso

- Asistente de código en portátil: el modelo puede ejecutarse en un equipo con Intel Core Ultra serie 3 y GPU Arc B390 a 77,1 tok/s, lo que permite autocompletado y generación de funciones en un IDE local sin GPU dedicada ni conexión a la nube.
- Chat local con privacidad de datos: al correr íntegramente en el equipo del usuario con llama.cpp, es adecuado para conversaciones sobre documentos sensibles que no deben salir de la máquina.
- Evaluación de cuantizaciones de 2 bits: el repositorio publica métricas de fidelidad (90,3 % de mismo token top y KLD medio de 0,085 frente al modelo BF16 sobre 123.446 tokens), lo que lo convierte en referencia para estudiar el impacto de IQ2_S en un MoE de 15B.
- Desarrollo de kernels Vulkan para llama.cpp: el parche fuente incluido sirve como base para optimizar otras cuantizaciones o arquitecturas en GPU Intel integrada.
- Prototipado de aplicaciones de tool-use y matemáticas en entornos sin GPU NVIDIA: el modelo base se ha evaluado en prompts de tool-use y matemáticas, y el despliegue ligero facilita pruebas de integración en pipelines locales.
- Inferencia en entornos con restricciones de memoria: el fichero IQ2_S de 5,3 GB permite cargar un MoE de 15B en equipos con 8-16 GB de RAM compartida, algo inviable en BF16 (unos 30 GB).

## Benchmarks y rendimiento

Las métricas publicadas son de velocidad y fidelidad de la cuantización, no de tareas estándar como MMLU o HumanEval.

| Métrica | llama.cpp sin parche | llama.cpp con parche |
|---|---|---|
| Velocidad de generación (tok/s, un flujo) | 38,0 | 77,1 |
| Mismo token top frente a BF16 | 90,3 % | 90,3 % |
| KLD medio frente a BF16 | 0,085 | 0,085 |

Condiciones de medida: portátil Intel Core Ultra serie 3 (Panther Lake) con GPU Arc B390, Ubuntu 24.04 con Mesa 26, modo de energía equilibrado, dos prompts de 128 tokens greedy, un flujo, peticiones en caliente. La fidelidad se midió sobre 123.446 tokens generados por el modelo original a partir de 60 prompts de chat, código, tool-use, matemáticas y multilingüe, comparando frente a los 1.024 tokens más probables del original.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: unos 5,3 GB para el fichero IQ2_S, más overhead de contexto y del runtime; el modelo se ejecuta sobre memoria compartida de la GPU integrada.
- GPU recomendada: Intel Arc B390 integrada en Intel Core Ultra serie 3 (Panther Lake). Es el único hardware validado en la documentación.
- No cabe en GPU consumer NVIDIA/AMD según la información disponible; no se documenta soporte para A100, H100 ni RTX 4090.
- Sistema operativo: Linux con Mesa 26.3 o superior (el arranque instala Mesa 26.3.1 en el espacio del usuario si la del sistema es más antigua).
- Dependencias: `cmake`, `g++`, `git`, cabeceras de Vulkan, `curl` y acceso a red para descargar el código de llama.cpp y el compilador de shaders la primera vez.
- Despliegue: `omko serve omko-ai/MiniCPM5-15B-A2.5B-PTL-GGUF`, que compila llama.cpp b12969 con el parche y descarga el GGUF del repositorio omko-ai/MiniCPM5-15B-A2.5B-llama_cpp-GGUF.
- Throughput estimado: 77,1 tok/s en un flujo con el parche; 38,0 tok/s sin él. No se publica latencia de primer token ni throughput con batching.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (base) | 15B | 2,5B | No disponible | No disponible | Hugging Face (openbmb) |
| MiniCPM5-15B-A2.5B IQ2_S (omko-ai) | 15B | 2,5B | No disponible | OOML (runtime); modelo base con licencia propia | Hugging Face (omko-ai) |
| Alternativas de MoE de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada no incluye modelos comparables de otros autores ni datos de rendimiento en tareas que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- La cuantización IQ2_S introduce una deriva medible: el 9,7 % de los tokens siguientes no coinciden con el token top del modelo BF16 y el KLD medio es de 0,085; para tareas sensibles a la precisión (matemáticas complejas, código crítico) conviene validar frente al modelo original.
- El parche y el paquete `omko` están atados a hardware Intel Panther Lake con Arc B390 y a Linux con Mesa 26.3+; no hay soporte documentado para otras GPU ni para Windows o macOS.
- La licencia OOML es propia de Omko y no se detalla su texto en la información disponible; el modelo base tiene una licencia distinta que tampoco se especifica. Antes de uso comercial hay que revisar ambas.
- El repositorio no contiene pesos: depende de otro repositorio de Hugging Face y de acceso a red en el primer arranque para compilar llama.cpp y descargar shaders.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto; son datos ausentes que impiden evaluar el comportamiento multilingüe y el uso con contextos largos.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de benchmarks de tareas para este modelo en la información disponible.
- El repositorio tiene 72 descargas y 1 like, por lo que la validación comunitaria es muy limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/MiniCPM5-15B-A2.5B-PTL-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Repositorio GGUF con los pesos: https://huggingface.co/omko-ai/MiniCPM5-15B-A2.5B-llama_cpp-GGUF
- Receta Omko Fit v1: https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
- llama.cpp: https://github.com/ggml-org/llama.cpp
