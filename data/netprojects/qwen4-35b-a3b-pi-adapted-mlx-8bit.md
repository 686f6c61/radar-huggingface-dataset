# netprojects/Qwen4-35B-A3B-pi-adapted-MLX-8bit

## Resumen

Qwen4-35B-A3B-pi-adapted-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (formato MLX) de un modelo derivado de Qwen4-35B-A3B. El autor del artefacto es el usuario netprojects, que parte del modelo base harness-hub/Qwen4-35B-A3B-pi-adapted, a su vez resultado de fusionar un adaptador denominado "Harness Hub all-effort Pi" sobre los pesos actualizados de Qwen4-35B-A3B. El modelo resuelve el problema de ejecutar un modelo de tipo mezcla de expertos (MoE) de gran tamano en hardware de Apple mediante cuantizacion MLX y un runner especifico.

La nomenclatura indica una arquitectura qwen4_moe con 35B de parametros nominales y A3B (aproximadamente 3B de parametros activos por token), aunque el recuento real de parametros en safetensors asciende a 56.823.261.843. El pipeline declarado es image-text-to-text, por lo que el paquete conserva vision en BF16 junto con una cabeza MTP (multi-token prediction) tambien en BF16. La licencia es Apache 2.0.

Es relevante para desarrolladores que trabajan en inferencia local sobre Apple Silicon y necesitan un modelo multimodal con capacidad de tool calling y continuacion de resultados, empaquetado en un formato listo para MLX. No obstante, el propio autor advierte que solo se han realizado pruebas de humo (smoke tests), sin benchmarks ni afirmaciones de mejora de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (mezcla de expertos, transformer) |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | aproximadamente 3B (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX), matrices de lenguaje con ancho de bits uniforme en matrices seleccionadas; vision y cabeza MTP en BF16; tabla n-gram de 4 bits mapeada en memoria por el runner |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), tamano de repo 52,7 GB |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos de tipo qwen4_moe con 35B de parametros nominales y aproximadamente 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. Sobre los pesos actualizados de Qwen4-35B-A3B se fusiono el adaptador Harness Hub all-effort Pi; las 40 proyecciones de atencion se fusionaron en BF16 antes de la cuantizacion. El paquete conserva la torre de vision en BF16 y la cabeza MTP (multi-token prediction) actualizada, tambien en BF16. La cuantizacion del lenguaje aplica un ancho de bits uniforme sobre matrices seleccionadas, de modo que no todo el paquete esta en 8 bits.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo original. El runner local emplea una tabla n-gram de 4 bits mapeada en memoria y desactiva la decodificacion especulativa; la inferencia MTP no fue probada segun la model card.

## Capacidades

- Generacion de texto conversacional en formato multimodal (pipeline image-text-to-text).
- Procesamiento de imagen y texto combinados, con torre de vision conservada en BF16.
- Tool calling estructurado: el autor confirma que el paquete paso una prueba de llamada a herramienta estructurada con continuacion de resultado.
- Razonamiento multi-paso con continuacion de resultados de herramientas.
- Capacidad de prediccion multi-token (MTP) por la cabeza incluida, aunque no verificada en este build.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en Mac con Apple Silicon: el modelo se ejecuta mediante el runner oMLX 0.8.5 y dependencias Python compatibles con Qwen4, aprovechando la cuantizacion MLX para reducir el consumo de memoria en equipos con memoria unificada amplia.
- Automatizacion de agentes con tool calling: el paquete supero una prueba de llamada a herramienta estructurada con continuacion, por lo que puede integrarse en flujos donde el modelo invoca funciones y consume sus resultados en varios pasos.
- Procesamiento de documentos con imagen y texto: al conservar la torre de vision, puede emplearse para tareas de image-text-to-text como descripcion de capturas, extraccion de informacion de imagenes o respuesta a preguntas sobre contenido visual.
- Prototipado de asistentes conversacionales multi-turno: la naturaleza MoE con aproximadamente 3B activos permite iterar rapidamente en local sin depender de servicios en la nube.
- Evaluacion de adaptadores Pi: util como artefacto de referencia para comparar el adaptador Harness Hub all-effort Pi frente a otras variantes (xhigh preview, AtomicChat Pi adapter) en entornos MLX.
- Investigacion en cuantizacion: sirve para estudiar el impacto de fusionar proyecciones en BF16 antes de cuantizar y de mantener vision y MTP en BF16 dentro de un paquete MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que solo se realizaron pruebas de humo y que no hay afirmaciones de mejora de rendimiento del adaptador Pi.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 52,7 GB, por lo que se requiere un Mac con memoria unificada holgada (orientativamente 64 GB o mas) para cargar los pesos completos junto con el runner y la tabla n-gram.
- GPU recomendadas: Apple Silicon (series M con memoria unificada amplia). No aplica a A100, H100 ni RTX 4090, ya que el formato es MLX y el runner es especifico para macOS.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no en GPUs NVIDIA de consumo por incompatibilidad de formato.
- Opciones de despliegue: runner oMLX 0.8.5 con dependencias Python y de procesador compatibles con Qwen4, invocando `python run_qwen4.py --prompt 'Reply with READY.'`.
- Latencia y throughput: no disponibles; el runner desactiva la decodificacion especulativa y la inferencia MTP no fue probada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| netprojects/Qwen4-35B-A3B-pi-adapted-MLX-8bit | 56,8B totales / aprox. 3B activos | no disponible | apache-2.0 | Hugging Face, formato MLX | Cuantizacion MLX 8-bit con vision y MTP en BF16 |
| harness-hub/Qwen4-35B-A3B-pi-adapted | no disponible | no disponible | no disponible | Hugging Face | Modelo base sin cuantizar del que deriva este artefacto |
| Qwen/Qwen4-35B-A3B | 35B nominales / aprox. 3B activos | no disponible | no disponible | Hugging Face | Modelo original de Qwen sobre el que se fusiona el adaptador |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se han ejecutado pruebas de humo; no hay benchmarks ni garantias de calidad frente al modelo base o a otras variantes.
- La inferencia MTP y el cliente Pi no fueron probados, por lo que su comportamiento en produccion es incierto.
- La decodificacion especulativa esta desactivada en el runner incluido, lo que puede reducir el throughput respecto a configuraciones optimizadas.
- El paquete no esta cuantizado de forma homogenea: el lenguaje usa 8 bits en matrices seleccionadas, mientras que vision y MTP permanecen en BF16, lo que complica el calculo exacto de memoria.
- El modelo esta atado al ecosistema MLX y Apple Silicon; no es portable directamente a GPUs NVIDIA ni a frameworks como vLLM o TGI.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; conviene validar el comportamiento multilingue antes de usarlo en produccion.
- Aunque la licencia es Apache 2.0, debe verificarse la licencia del modelo base Qwen4-35B-A3B y del adaptador para uso comercial.
- El adaptador Pi procede de Harness Hub y su procedencia y metodos de entrenamiento no estan documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-MLX-8bit
- Modelo base: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de ejecucion Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
