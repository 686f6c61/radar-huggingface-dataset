# saddam213/ACE-Step-1.5-SFT-NPU2

## Resumen

ACE-Step 1.5 SFT NPU2 es una conversión del modelo de generación de música a partir de texto ACE-Step 1.5 SFT (ACE-Music/acestep-v15-sft) para ejecutarse en las NPU integradas AMD XDNA2 de los procesadores Ryzen AI 300 y posteriores, mediante el paquete .NET `TensorStack.FastFlowLM`. El autor de la conversión es el usuario saddam213, y no se trata de un modelo nuevo ni reentrenado, sino de un repackaging de los pesos originales en los formatos de bloque que leen los kernels de la NPU, junto con los pesos del codificador y decodificador de texto que operan a su lado.

La relevancia de esta ficha es acotada: el modelo sirve para llevar la generación de música texto-a-audio a hardware de consumo con NPU AMD, pero está atado a un runtime concreto (.NET / FastFlowLM) y no funciona en otros motores de inferencia. El repositorio ocupa 4,4 GB (4,1 GB declarados en la model card) repartidos en 7 ficheros: `model.config`, pesos y tokenizador. La licencia es MIT, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base ACE-Step 1.5 SFT; conversión para kernels NPU XDNA2) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos repackados en formatos de bloque para NPU XDNA2 (no se detalla el esquema numerico) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Formatos de bloque propietarios de TensorStack.FastFlowLM (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base ACE-Step 1.5 SFT en la informacion proporcionada: no se detallan el tipo de red (transformer, difusion, hibrido u otro), el numero de parametros, la longitud de contexto ni el volumen o composicion de los datos de entrenamiento. Tampoco se indica si hubo etapas de RLHF, DPO u otro ajuste posterior.

Lo unico documentado es que esta publicacion es una conversion: los pesos del modelo original se repackean en los formatos de bloque que leen los kernels de la NPU AMD XDNA2, y se incluyen los pesos del codificador de texto y del decodificador que se ejecutan junto a ellos. No hay innovaciones tecnicas declaradas mas alla de la adaptacion al hardware; el modelo no corre en otros runtimes distintos de FastFlowLM.

## Capacidades

- Generacion de musica a partir de texto (text-to-music), segun declara la model card.
- Ejecucion en NPU AMD XDNA2 (Ryzen AI 300 series y posteriores) mediante el paquete .NET `TensorStack.FastFlowLM`.
- Incluye tokenizador y pesos de codificador y decodificador de texto en el mismo repositorio.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio de entrada ni modo de pensamiento.
- No se documenta soporte multilingue ni lista de idiomas.

## Casos de uso

- Generacion de musica en local sobre portatiles con Ryzen AI 300: el modelo permite crear pistas musicales a partir de una descripcion textual sin depender de GPU dedicada ni de servicios en la nube, aprovechando la NPU XDNA2 integrada.
- Prototipado de bandas sonoras para videojuegos indie: un desarrollador puede generar variaciones de temas musicales desde su equipo de desarrollo con NPU AMD, integrndolo en el pipeline de assets mediante una aplicacion .NET que use FastFlowLM.
- Creacion de fondos musicales para contenido de video: editores y creadores pueden producir pistas de ambiente a partir de prompts descriptivos en un portatil, sin coste por llamada a API.
- Aplicaciones de escritorio .NET con generacion musical integrada: al distribuirse como paquete `TensorStack.FastFlowLM`, encaja en herramientas .NET que quieran ofrecer generacion de musica offline como funcionalidad nativa.
- Investigacion sobre inferencia en NPU: sirve como caso practico para estudiar el rendimiento de kernels XDNA2 en modelos generativos de audio y comparar con ejecuciones en CPU o GPU.
- Demos educativas de texto-a-musica en entornos sin GPU: en aulas o talleres con equipos Ryzen AI se puede mostrar el flujo completo de generacion musical en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- NPU AMD XDNA2 obligatoria: Ryzen AI 300 series o posteriores, segun la model card.
- Tamano en disco: 4,4 GB de repositorio (4,1 GB de ficheros declarados), necesario para cargar el modelo completo.
- VRAM: no disponible; el modelo esta pensado para ejecutarse en la NPU, no en GPU.
- GPU recomendadas: no aplica; no se documenta ejecucion en A100, H100, RTX 4090 ni otras GPU.
- Compatibilidad con GPU de consumo: no disponible; el modelo no corre en otros runtimes segun la model card.
- Opciones de despliegue: exclusivamente `TensorStack.FastFlowLM` (.NET), configurando la carpeta del repositorio como `FastFlowLMOptions.ModelPath`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE-Step 1.5 SFT NPU2 (este) | No disponible | No disponible | NPU AMD XDNA2 (Ryzen AI 300+) | MIT | Hugging Face, runtime FastFlowLM |
| ACE-Music/acestep-v15-sft (original) | No disponible | No disponible | No disponible en la informacion | MIT | Hugging Face |
| Otras conversiones NPU de ACE-Step | No disponible | No disponible | NPU AMD XDNA2 | MIT (heredada) | No disponible |

La unica comparacion documentada es con el modelo original ACE-Music/acestep-v15-sft, del que esta publicacion es una conversion cuantizada/repackaged para NPU; no se dispone de datos de parametros, contexto ni rendimiento de ninguno de los dos.

## Limitaciones y advertencias

- Dependencia total del runtime: el modelo solo funciona con `TensorStack.FastFlowLM` (.NET) y no corre en otros motores de inferencia.
- Requiere hardware especifico: NPU AMD XDNA2 (Ryzen AI 300 series o posteriores); no es ejecutable en GPU ni en CPU segun la documentacion.
- Es una conversion, no un modelo nuevo: cualquier limitacion, sesgo o error del modelo original ACE-Step 1.5 SFT se hereda sin cambios.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma o contexto en la informacion disponible.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de soporte de la comunidad.
- Licencia MIT: permite uso comercial, pero los derechos del modelo original permanecen en sus autores; la licencia se incluye en el repositorio y en `model.config`.
- No se especifica el esquema de cuantizacion numerica ni el impacto en calidad respecto al modelo original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/saddam213/ACE-Step-1.5-SFT-NPU2
- Modelo base original: https://huggingface.co/ACE-Music/acestep-v15-sft
- Paquete de runtime mencionado: `TensorStack.FastFlowLM` (.NET), sin URL disponible en la informacion proporcionada.
