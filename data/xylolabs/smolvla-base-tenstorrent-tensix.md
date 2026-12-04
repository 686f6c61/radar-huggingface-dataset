# Xylolabs/smolvla-base-Tenstorrent-Tensix

## Resumen

SmolVLA for Tenstorrent Tensix es un paquete de componentes de inferencia derivado de SmolVLA, el modelo de vision-lenguaje-accion (VLA) desarrollado por Hugging Face en colaboracion con LeRobot para control robotico. Lo publica Xylolabs y su proposito no es ofrecer un modelo autonomo ejecutable de extremo a extremo, sino una seleccion de pesos ya preparados para su despliegue sobre aceleradores Tenstorrent Tensix. El repositorio ocupa 0,81 GB e incluye unicamente el codificador visual mas el conector, el prefijo de texto de 16 capas, el experto de accion de 16 capas con sus proyecciones de accion y tiempo, y los tensores de estado y ensamblaje.

La relevancia de esta publicacion es de infraestructura: facilita portar SmolVLA a hardware Tenstorrent sin tener que extraer manualmente los submodulos del checkpoint original. Se omite deliberadamente la cabeza del modelo de lenguaje, que no se utiliza en el pipeline de inferencia robotica, lo que reduce el tamano del artefacto. Los pesos se distribuyen en FP32 y BF16 en formato safetensors y se cargan con PyTorch mediante un script incluido.

Es importante subrayar que este repositorio no constituye un modelo listo para usar: para construir la politica completa es necesario el tokenizer, el preprocesamiento y la implementacion original de LeRobot, ademas de un adaptador que traduzca los nombres de los componentes. La licencia es Apache 2.0, heredada del modelo base SmolVLA y de su backbone SmolVLM2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) derivada de SmolVLA; componentes: vision + conector, prefijo de texto de 16 capas, experto de accion de 16 capas |
| Parametros totales | no disponible (el repo contiene solo componentes parciales, 0,81 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 y BF16 (no se incluyen GGUF ni cuantizaciones de menor precision) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `components-bf16/`) |

## Arquitectura y entrenamiento

El modelo base, SmolVLA, es un VLA construido sobre el backbone SmolVLM2 y disenado para mapear observaciones visuales y comandos en lenguaje natural a acciones motoras. La arquitectura combina un codificador visual con un transformador de lenguaje y un experto de accion especializado; en esta distribucion, el prefijo de texto y el experto de accion constan de 16 capas cada uno. El paquete de Xylolabs preserva esas dos torres junto con las proyecciones de accion y tiempo y los tensores de estado, y descarta la cabeza del modelo de lenguaje por no ser necesaria para la inferencia de la politica.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en esta publicacion, ya que la model card se limita a describir el empaquetado de componentes. La innovacion tecnica del artefacto es el propio empaquetado para Tensix: los pesos se ofrecen en BF16 y FP32 con un cargador propio (`load_components.py`) que abstrae la lectura de los safetensors, y el repositorio de codigo asociado (`tensix-bfp-gptq`) sugiere trabajo de cuantizacion orientado a ese hardware. La fecha de actualizacion (2026-11-27) documenta un renombrado del repositorio y la reorganizacion de los ficheros en `components-bf16/`.

## Capacidades

- Percepcion visual: procesa observaciones de camara mediante el codificador visual y el conector incluidos.
- Comprension de instrucciones en lenguaje natural: el prefijo de texto de 16 capas procesa el comando del usuario en ingles.
- Generacion de acciones motoras: el experto de accion de 16 capas, con proyecciones de accion y tiempo, produce las acciones de control robotico.
- Control de robot de proposito general: hereda la capacidad de SmolVLA para tareas de manipulacion, aunque limitada a los componentes empaquetados.
- Integracion en pipelines LeRobot: requiere la implementacion original de Hugging Face para construir la politica completa.
- No incluye tool calling, function calling, razonamiento multi-paso ni modo thinking: no es un modelo conversacional.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Despliegue de politicas roboticas en aceleradores Tenstorrent: el paquete permite cargar los componentes de SmolVLA en hardware Tensix sin extraer manualmente los submodulos del checkpoint original.
- Investigacion en hardware alternativo: util para equipos que evaluan el rendimiento de modelos VLA fuera de GPUs NVIDIA, comparando latencia y throughput en Tensix frente a CUDA.
- Prototipado de manipulacion robotica: combinado con LeRobot, el tokenizer y el preprocesamiento, permite reconstruir una politica funcional para brazos roboticos en laboratorio.
- Benchmarking de cuantizacion: al ofrecer pesos en FP32 y BF16, sirve para medir el impacto de la precision numerica en la calidad de las acciones generadas.
- Educacion e investigacion academica: el tamano reducido (0,81 GB) y la licencia Apache 2.0 facilitan su uso en entornos docentes y proyectos de investigacion sin coste de licencia.
- Integracion en sistemas embebidos de robotica: la omision de la cabeza del modelo de lenguaje reduce el footprint, lo que resulta adecuado para dispositivos con memoria limitada.
- Reproducibilidad de experimentos: el cargador incluido y la estructura de carpetas documentada permiten replicar configuraciones de inferencia de forma controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio ocupa 0,81 GB en disco, por lo que la huella en memoria de los componentes es del orden de 1 GB, sin contar el tokenizer ni el resto del pipeline de LeRobot.
- GPU recomendadas: no disponible; el destino principal es hardware Tenstorrent Tensix, no GPUs convencionales.
- Compatibilidad con GPU de consumo: los componentes podrian cargarse en GPUs con al menos 4-8 GB de memoria, pero no se documenta soporte oficial.
- Opciones de despliegue: carga mediante PyTorch y safetensors con el script `load_components.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo VLA.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/smolvla-base-Tenstorrent-Tensix | no disponible (componentes parciales, 0,81 GB) | no disponible | Componentes VLA para Tenstorrent Tensix | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | VLA completo para robotica | Apache 2.0 | Hugging Face |
| OpenVLA | no disponible | no disponible | VLA de proposito general | no disponible | no disponible |
| Pi0 (Physical Intelligence) | no disponible | no disponible | VLA para control robotico | no disponible | no disponible |

La comparacion directa con OpenVLA o Pi0 no puede establecerse con datos verificables en la informacion proporcionada; se citan como alternativas de la misma categoria (VLA para robotica) pero sin cifras de rendimiento contrastadas.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el tokenizer, el preprocesamiento y la implementacion de LeRobot, ademas de un adaptador de nombres de componentes, para construir una politica funcional.
- Se omite la cabeza del modelo de lenguaje, por lo que no puede emplearse como modelo de lenguaje general.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion y de acciones incorrectas inherente a los modelos VLA; no se documentan evaluaciones de seguridad.
- Sin datos publicados de benchmarks, lo que impide validar su rendimiento frente al modelo base.
- El soporte para hardware Tenstorrent esta en fase temprana; la integracion con el ecosistema Tensix puede requerir trabajo adicional.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las atribuciones del modelo base SmolVLA y de SmolVLM2 indicadas en `NOTICE`.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario limitados.
- No apto para produccion sin validacion previa en el hardware objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/smolvla-base-Tenstorrent-Tensix
- Modelo base SmolVLA: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://arxiv.org/abs/2506.01844
- Implementacion LeRobot: https://github.com/huggingface/lerobot
- Repositorio de codigo Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
