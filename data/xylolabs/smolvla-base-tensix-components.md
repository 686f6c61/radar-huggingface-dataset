# Xylolabs/smolvla-base-Tensix-Components

## Resumen

SmolVLA for Tenstorrent Tensix es un paquete de componentes de inferencia extraidos de SmolVLA, el modelo de vision-lenguaje-accion (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot. Lo publica Xylolabs con el objetivo de facilitar su despliegue sobre hardware Tenstorrent Tensix, una familia de aceleradores de IA de arquitectura abierta. No se trata de un modelo nuevo ni de un fine-tune funcional completo, sino de un subconjunto seleccionado de pesos preparado para integrarse en un pipeline de inferencia propio.

El paquete incluye la torre de vision junto con el conector, el prefijo de texto de 16 capas, el experto de accion de 16 capas con sus proyecciones de accion y tiempo, y los tensores de estado y ensamblaje. Se omite deliberadamente la cabeza del modelo de lenguaje, que no se utiliza en este flujo. Los pesos se distribuyen en FP32 y BF16, con un total de 0,81 GB, lo que refleja que se trata de un recorte de componentes y no del modelo completo.

Su relevancia es acotada pero concreta: sirve a quienes quieren ejecutar o portar SmolVLA sobre Tenstorrent sin partir del checkpoint original completo, y a quienes necesitan aislar las partes del modelo relevantes para el control robotic. Requiere, sin embargo, la implementacion original de LeRobot, el tokenizer, el preprocesado y un adaptador de nombres para reconstruir la politica completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en SmolVLM2 (vision-lenguaje) con experto de accion; componentes seleccionados para Tensix |
| Parametros totales | no disponible (repo de 0,8 GB; subconjunto del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 y BF16 (pesos en `components-bf16/`) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El paquete deriva de SmolVLA, un modelo de vision-lenguaje-accion construido sobre el backbone SmolVLM2. La porcion distribuida aqui comprende la torre de vision y su conector, un prefijo de texto de 16 capas, un experto de accion de 16 capas con proyecciones de accion y tiempo, y tensores auxiliares de estado y ensamblaje. La cabeza del modelo de lenguaje queda excluida, de modo que estos pesos no constituyen por si solos una politica completa: hay que ensamblarlos con la implementacion de LeRobot y un adaptador de nombres de componentes.

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El modelo base SmolVLA se describe en el paper arXiv:2506.01844, que es la referencia para detalles de entrenamiento. La innovacion de esta publicacion es de despliegue, no de modelado: adapta los componentes a un formato consumible por Tensix y separa los tensores estaticos y de ensamblaje.

## Capacidades

- Control robotic basado en vision y lenguaje: el modelo base SmolVLA genera acciones a partir de observaciones visuales e instrucciones en lenguaje natural.
- Percepcion visual: incluye la torre de vision y el conector del backbone SmolVLM2.
- Procesamiento de instrucciones en ingles: el prefijo de texto de 16 capas codifica la parte linguistica.
- Generacion de acciones: el experto de accion de 16 capas, con proyecciones de accion y tiempo, produce las trayectorias de control.
- Integracion con LeRobot: pensado para ensamblarse con la implementacion de referencia de Hugging Face.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (thinking mode, vision, audio): vision si; thinking mode y audio no disponibles.

## Casos de uso

- Despliegue de SmolVLA en hardware Tenstorrent: usar los componentes de `components-bf16/` como entrada para un runtime sobre Tensix, evitando cargar el checkpoint completo y la cabeza de lenguaje innecesaria.
- Portado y validacion de pipelines VLA: servir como base para comparar la inferencia en Tensix frente a la implementacion original en GPU, aislando vision, prefijo de texto y experto de accion.
- Investigacion en robotica de manipulacion: reconstruir la politica con LeRobot y el adaptador de nombres para experimentar con control visual-lenguaje en entornos simulados.
- Desarrollo de adaptadores de pesos: el paquete incluye tensores de estado y ensamblaje que facilitan escribir capas de compatibilidad entre el formato original y el destino.
- Evaluacion de precision FP32 frente a BF16: al distribuirse en ambos formatos, permite medir el impacto de la cuantizacion en la calidad de las acciones generadas.
- Integracion en cadenas de preprocesado propias: al requerir tokenizer y preprocesado externos, encaja en pipelines que ya dispongan de esa infraestructura y solo necesiten los pesos del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el subconjunto de componentes ocupa 0,81 GB en disco, pero la politica completa requiere ademas la cabeza de lenguaje y el resto del pipeline.
- GPU recomendadas: no especificadas; el destino declarado es hardware Tenstorrent Tensix, no GPU convencionales.
- Compatibilidad con GPU de consumo: no confirmada; al tratarse de un recorte de componentes, no puede ejecutarse de forma autonoma sin LeRobot y el resto del modelo.
- Opciones de despliegue: carga via PyTorch y safetensors con el script `load_components.py` incluido; el ensamblaje de la politica requiere la implementacion de LeRobot.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/smolvla-base-Tensix-Components | no disponible (subconjunto de SmolVLA) | no disponible | Apache 2.0 | Componentes de SmolVLA para Tensix | Hugging Face |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | Apache 2.0 | VLA completo de referencia | Hugging Face |
| SmolVLM2 (backbone) | no disponible en la informacion | no disponible | Apache 2.0 | Vision-lenguaje | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo autonomo: omite la cabeza del modelo de lenguaje y requiere la implementacion de LeRobot, tokenizer, preprocesado y un adaptador de nombres para construir la politica.
- Uso limitado al ingles segun la model card.
- No hay informacion sobre sesgos, tasas de alucinacion ni robustez en entornos reales para este paquete concreto.
- Al ser un recorte de componentes, los benchmarks del modelo base no son directamente extrapolables.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero `NOTICE` para conocer el alcance exacto y las fuentes declaradas.
- El nombre del repositorio en el comando de descarga de la model card (`smolvla-base-Tenstorrent-Tensix`) no coincide con el ID actual del modelo, lo que puede provocar errores si se copia literalmente.
- Dirigido a hardware Tenstorrent Tensix; el soporte en GPU convencionales no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/smolvla-base-Tensix-Components
- Modelo base SmolVLA: https://huggingface.co/lerobot/smolvla_base
- Paper de SmolVLA: https://arxiv.org/abs/2506.01844
- Implementacion LeRobot: https://github.com/huggingface/lerobot
- Repositorio de Xylolabs (loader y utilidades): https://github.com/XylolabsInc/tensix-bfp-gptq
