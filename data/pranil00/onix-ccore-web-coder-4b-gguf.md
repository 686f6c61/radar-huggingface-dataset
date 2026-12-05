# pranil00/ONIX-CCORE-Web-Coder-4B-GGUF

## Resumen

ONIX-CCORE-Web-Coder-4B-GGUF es una cuantizacion en formato GGUF (concretamente Q5_K_M) del modelo base ccore/CCORE-Web-Coder-4B, un modelo de lenguaje de 4.205.751.296 parametros orientado a generacion de codigo y tareas web. La publicacion corre a cargo del usuario pranil00 bajo la etiqueta "ONIX Community", que declara haber realizado la conversion de tensores en hardware Apple Silicon (Metal) mediante llama.cpp y verificado la autenticidad de los pesos. El repositorio tiene un tamano de 3,1 GB y los pesos cuantizados ocupan 2,88 GB.

El modelo resuelve el problema de desplegar un modelo de codigo de ~4B parametros en entornos con recursos limitados: al estar en GGUF Q5_K_M puede ejecutarse en CPU, en GPUs de consumo y en herramientas como Ollama o llama.cpp sin necesidad de infraestructura de datacenter. Es relevante ahora porque permite inferencia local de un modelo especializado en generacion de codigo con una huella de memoria moderada, manteniendo la licencia Apache 2.0 del modelo base.

No se dispone de informacion publicada sobre la arquitectura interna, el dataset de entrenamiento ni los idiomas soportados del modelo base; la model card del repositorio cuantizado se limita a describir el proceso de cuantizacion y las instrucciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, no confirmado en la informacion) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M (GGUF); el repositorio solo publica esta variante |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tamano de pesos 2,88 GB; repo 3,1 GB) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base ccore/CCORE-Web-Coder-4B en la documentacion disponible. Por el nombre y el pipeline (text-generation) se trata de un modelo de lenguaje autoregresivo de ~4B parametros especializado en codigo y desarrollo web, pero no se confirma si emplea atencion estandar, atencion lineal u otra variante. Tampoco se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La unica informacion tecnica verificable corresponde al proceso de cuantizacion: el autor declara haber realizado la conversion de tensores a GGUF Q5_K_M con llama.cpp sobre Apple Silicon (Metal) y haber verificado la autenticidad de la conversion. No se documentan innovaciones de arquitectura ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto y codigo: el modelo base esta orientado a tareas de programacion y desarrollo web, segun su nombre (Web-Coder).
- Conversacion multi-turno: la etiqueta "conversational" del repositorio indica soporte de dialogos, aunque no se detalla el formato de plantilla.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere que puede servirse mediante APIs compatibles con el formato de Hugging Face.
- Ejecucion local: al estar en GGUF Q5_K_M, es compatible con llama.cpp y Ollama.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Vision, audio o modo thinking: no disponible; no se documenta ninguna capacidad multimodal ni etiquetas think.

## Casos de uso

- Asistente de codigo en local para desarrolladores: el modelo puede ejecutarse en un portatil con llama.cpp u Ollama para autocompletar y explicar fragmentos de codigo sin enviar datos a la nube, gracias a su tamano de 2,88 GB en Q5_K_M.
- Generacion de componentes web: dado su enfoque "Web-Coder", es adecuado para producir HTML, CSS y JavaScript en tareas de prototipado rapido dentro de un editor o script de linea de comandos.
- Integracion en pipelines de CI/CD: puede invocarse desde scripts para generar documentacion de codigo, mensajes de commit o revisiones automatizadas de fragmentos, con una huella de memoria baja.
- Chatbot de soporte tecnico para programadores: la etiqueta conversacional permite mantener dialogos multi-turno sobre dudas de codigo, aunque el contexto maximo no esta documentado y debe validarse antes de produccion.
- Despliegue en hardware de consumo: al caber en GPUs de gama media y en CPU, sirve para entornos de desarrollo sin GPU dedicada o con una unica GPU de 8 GB.
- Educacion y experimentacion: util para investigadores que quieran estudiar el comportamiento de un modelo de codigo de 4B sin infraestructura de datacenter, con la ventaja de la licencia Apache 2.0 para modificarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB con la cuantizacion Q5_K_M (pesos de 2,88 GB mas overhead de contexto y cache KV).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; RTX 3060, RTX 4060, RTX 4090 o superiores funcionan sin problema. Tambien puede ejecutarse en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 6 GB o mas de VRAM.
- Opciones de despliegue: Ollama (`ollama run pranil00/ONIX-CCORE-Web-Coder-4B-GGUF`), llama.cpp (`llama-cli -m CCORE-Web-Coder-4B-Q5_K_M.gguf -p "Hello" -n 128`), y servidores compatibles con GGUF como llama-cpp-python o text-generation-webui.
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ONIX-CCORE-Web-Coder-4B-GGUF | 4,2B | no disponible | Apache 2.0 | GGUF Q5_K_M | Cuantizacion de CCORE-Web-Coder-4B; sin benchmarks publicados |
| Qwen2.5-Coder-3B | 3B | 32K (segun model card oficial) | Apache 2.0 | safetensors, GGUF | Modelo de codigo ampliamente evaluado; benchmarks publicos |
| DeepSeek-Coder-1.3B | 1,3B | 16K (segun model card oficial) | DeepSeek License | safetensors, GGUF | Menor tamano, benchmarks publicos |

La comparativa se limita a modelos de codigo de tamano similar; no se dispone de datos de rendimiento del modelo ONIX para confrontar resultados. Los datos de contexto y benchmarks de las alternativas provienen de sus model cards oficiales y deben verificarse en la fuente.

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que el rendimiento real en tareas de codigo es desconocido y debe evaluarse antes de usar en produccion.
- No se documenta la longitud de contexto del modelo base; asumir ventanas largas sin verificar puede provocar degradacion o errores.
- No se especifican los idiomas soportados; el soporte de castellano no esta confirmado.
- Riesgo de alucinacion inherente a modelos de ~4B parametros, especialmente en APIs y librerias poco comunes.
- La cuantizacion Q5_K_M introduce perdida de precision respecto a los pesos originales; para tareas sensibles puede ser preferible el modelo base en safetensors.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad; la verificacion de autenticidad la declara el propio autor.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base ccore/CCORE-Web-Coder-4B por si impone condiciones adicionales.
- No hay informacion sobre sesgos conocidos ni sobre el proceso de alineacion del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-CCORE-Web-Coder-4B-GGUF
- Modelo base: https://huggingface.co/ccore/CCORE-Web-Coder-4B
- llama.cpp (herramienta de cuantizacion e inferencia): https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
