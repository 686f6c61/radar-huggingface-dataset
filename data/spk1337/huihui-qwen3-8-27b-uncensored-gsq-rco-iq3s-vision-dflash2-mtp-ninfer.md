# SPK1337/Huihui-Qwen3.8-27B-Uncensored-GSQ-RCO-IQ3S-Vision-DFlash2-MTP-NInfer

## Resumen
Huihui-Qwen3.8-27B-Uncensored-GSQ-RCO-IQ3S-Vision-DFlash2-MTP-NInfer es un artefacto de inferencia empaquetado por el usuario SPK1337 en formato nativo NInfer v3 (`.ninfer`), derivado de una cuantizacion GGUF GSQ-RCO IQ3_S del modelo Huihui-Qwen3.8-27B abliterado. No es un modelo entrenado desde cero ni un checkpoint en safetensors: es un contenedor listo para ejecutar con el motor NInfer-all RTX 4090, un motor C++/CUDA independiente orientado a Windows x64 y GPU Ada Lovelace (SM89).

El paquete integra pesos de texto cuantizados en precision mixta IQ3_S, componentes de vision (pipeline image-text-to-text), y dos backends de decodificacion especulativa seleccionables: DFlash2 y MTP. Su relevancia practica es que permite ejecutar un modelo de 27B con capacidades multimodales en una RTX 4090 de 24 GB con un archivo de 13,99 GiB, con velocidades de decodificacion medidas de 146,6 tokens/s de mediana y 215,5 tokens/s en el percentil 90.

La distribucion es comunitaria y la licencia declarada es Apache 2.0. El modelo base pertenece a la familia Qwen3.8 de 27B, pero la informacion disponible no detalla la arquitectura interna original ni los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con decodificacion especulativa DFlash2 y MTP; arquitectura interna detallada no disponible |
| Parametros totales | 27B (segun denominacion del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el autor recomienda arrancar con 32K |
| Tipos de cuantizacion | IQ3_S con precision mixta, esquema GSQ-RCO |
| Idiomas soportados | en, de, zh |
| Licencia | apache-2.0 |
| Formato de pesos | NInfer v3 (`.ninfer`), no es safetensors ni GGUF directamente cargable |
| Tamano en disco | 13,99 GiB (repo 15,0 GB) |
| Libreria | ninfer |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento
El artefacto parte de un GGUF cuantizado en IQ3_S con esquema GSQ-RCO generado a partir de una variante abliterated de Huihui-Qwen3.8-27B. Sobre esos pesos de texto, el paquete anade componentes de vision, MTP (multi-token prediction) y DFlash2 como backends de especulacion. El registro de conversion incluido en el repositorio documenta el origen de los pesos y los componentes empaquetados.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineamiento. La variante "abliterated" implica que se han eliminado o atenuado mecanismos de rechazo del modelo original, pero el procedimiento concreto no esta documentado en la informacion proporcionada. La innovacion tecnica destacable del paquete es la integracion de dos backends de decodificacion especulativa (DFlash2 con 5 tokens draft y MTP) seleccionables mediante `--spec`, junto con la activacion opcional de vision mediante `--vision`.

## Capacidades
- Generacion de texto en ingles, aleman y chino.
- Procesamiento de imagen y texto (pipeline image-text-to-text) con vision activable mediante `--vision`.
- Decodificacion especulativa con DFlash2 (5 tokens draft) o MTP, seleccionables por separado.
- Razonamiento y generacion de codigo: no disponible como capacidad verificada en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- API local compatible con OpenAI a traves del servidor NInfer.
- Monitor integrado en `/monitor` para inspeccionar uso de GPU, VRAM, temperatura, throughput, tasa de aceptacion de DFlash2 y ocupacion de KV.
- Comportamiento sin filtros de rechazo (variante abliterated/uncensored).

## Casos de uso
- Inferencia local en RTX 4090: el paquete esta dimensionado para 24 GB de VRAM con un archivo de 13,99 GiB, lo que permite ejecutar un 27B cuantizado en una GPU de consumo con margen para KV cache y vision.
- Servicio local compatible con OpenAI: el motor NInfer expone una API local OpenAI-compatible, lo que facilita integrar el modelo en aplicaciones existentes que ya hablan ese protocolo sin reescribir clientes.
- Analisis de imagenes con texto asociado: al activar `--vision`, el pipeline image-text-to-text permite describir, resumir o extraer informacion de imagenes acompanadas de instrucciones textuales.
- Prototipado de agentes y asistentes en Windows: los binarios portables x64 con CUDA 13.4 y SM89 permiten desplegar el modelo en estaciones de trabajo Windows sin instalar el CUDA Toolkit.
- Evaluacion de decodificacion especulativa: la posibilidad de alternar entre DFlash2 y MTP permite medir el impacto de cada backend en la tasa de aceptacion y en la latencia de decodificacion sobre una carga concreta.
- Generacion de texto multilingue en ingles, aleman y chino: util para tareas de traduccion, resumen o redaccion en esos tres idiomas.
- Monitorizacion de servidores de inferencia: el panel `/monitor` integrado permite observar en tiempo real utilizacion de GPU, VRAM, temperatura y throughput sin procesos Python adicionales.

## Benchmarks y rendimiento
Los datos disponibles corresponden a mediciones de inferencia del autor en una RTX 4090 de 24 GB con CUDA 13.4, perfil SM89 y DFlash2 con 5 tokens draft, registradas entre el 30 y el 31 de octubre de 2026. Son resultados dependientes de la carga de trabajo y no constituyen una comparativa de calidad del modelo.

| Metrica | Resultado observado |
|---|---|
| Velocidad de decodificacion mediana | 146,6 tokens/s |
| Velocidad de decodificacion percentil 90 | 215,5 tokens/s |
| Velocidad de prefill largo (mediana, >4.096 tokens computados, 316 peticiones) | 2.345 tokens/s |
| Peticiones completadas | 1.831 |
| Tokens generados | 2.754.629 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el archivo de modelo ocupa 13,99 GiB; con KV cache y vision el autor apunta a un perfil de 24 GB de VRAM.
- GPU recomendada: NVIDIA RTX 4090 (Ada Lovelace, SM89) con 24 GB.
- Compatibilidad con GPU de consumo: si, la RTX 4090 es el objetivo declarado; no se indica soporte para otras GPU de consumo.
- Requisito de compilacion: CUDA 13.4 y perfil SM89; el binario portable no requiere el CUDA Toolkit instalado.
- Opciones de despliegue: motor NInfer-all RTX 4090 (binarios Windows x64 portables, API local OpenAI-compatible). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 146,6 tokens/s de decodificacion mediana y 215,5 tokens/s en el percentil 90; prefill largo de 2.345 tokens/s en la medicion del autor.
- Contexto recomendado al arrancar: 32K, segun las instrucciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.8-27B-Uncensored-GSQ-RCO-IQ3S-Vision-DFlash2-MTP-NInfer | 27B | no disponible (arranque recomendado 32K) | NInfer v3 | Apache 2.0 | Vision, DFlash2 y MTP; 13,99 GiB en disco |
| Huihui-Qwen3.8-27B-Swift1.5-Abliterated-IQ3S-DFlash2-NInfer | 27B | no disponible | NInfer v3 | Apache 2.0 | Conversion Swift 1.5 separada, tambien con DFlash2, MTP y vision opcional; ~13,99 GiB |
| Modelo base Qwen3.8-27B | 27B | no disponible | no disponible | no disponible | Origen de la variante abliterated; datos de entrenamiento no disponibles |

El autor advierte que los benchmarks de ambos artefactos NInfer se obtuvieron con cargas y builds distintos, por lo que no establecen una clasificacion directa de velocidad o calidad entre ellos.

## Limitaciones y advertencias
- El artefacto es un formato NInfer (`.ninfer`) y no se puede cargar directamente con safetensors, llama.cpp, vLLM ni Ollama; requiere un build compatible de NInfer-all RTX 4090.
- La variante es abliterated/uncensored: se han atenuado los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido inapropiado o danino y exige controles adicionales en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad ni de tasas de alucinacion en la informacion disponible.
- Idiomas soportados limitados a ingles, aleman y chino; no se declara soporte de espanol.
- La licencia Apache 2.0 se declara sobre el artefacto empaquetado, pero no se detallan las condiciones de la variante abliterated ni del modelo base en la informacion proporcionada.
- Los datos de rendimiento son mediciones de un unico entorno (RTX 4090, CUDA 13.4, SM89) y de una carga concreta; no son extrapolables a otras GPU ni a otras cargas.
- La longitud de contexto efectiva no esta documentada; el autor solo recomienda arrancar con 32K.
- El soporte de tool calling, agentes y razonamiento multi-paso no esta verificado en la informacion disponible.
- La verificacion de humo del paquete en GPU real no certifica todas las variantes del modelo ni garantiza una mejora de velocidad.

## Enlaces
- Hugging Face: https://huggingface.co/SPK1337/Huihui-Qwen3.8-27B-Uncensored-GSQ-RCO-IQ3S-Vision-DFlash2-MTP-NInfer
- Modelo relacionado (Swift 1.5): https://huggingface.co/SPK1337/Huihui-Qwen3.8-27B-Swift1.5-Abliterated-IQ3S-DFlash2-NInfer
- Repositorio del motor NInfer-all RTX 4090: https://github.com/spk-c/ninfer-all-rtx4090
- Descargas de binarios Windows: https://github.com/spk-c/ninfer-all-rtx4090/releases/latest
- Documentacion de configuracion RTX 4090: https://github.com/spk-c/ninfer-all-rtx4090/blob/master/docs/rtx4090.md
- Benchmarks reproducibles: https://github.com/spk-c/ninfer-all-rtx4090#rtx-4090-benchmarks
- Guia local de LLM en RTX 4090: https://spk-c.github.io/ninfer-all-rtx4090/
- Configurador de VRAM y lanzamiento: https://spk-c.github.io/ninfer-all-rtx4090/configurator.html
- Guia del monitor: https://spk-c.github.io/ninfer-all-rtx4090/monitor.html
- Previsualizacion interactiva del monitor: https://spk-c.github.io/ninfer-all-rtx4090/monitor-demo.html
