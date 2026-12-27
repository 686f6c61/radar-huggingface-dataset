# Xylolabs/Ling-3.0-tiny-MLX-4bit

## Resumen

Ling-3.0-tiny-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo base inclusionAI/Ling-3.0-tiny, publicada por Xylolabs. El modelo original pertenece a la familia Ling 3.0 de inclusionAI y emplea una arquitectura de tipo híbrido (etiqueta `bailing_hybrid`) orientada a generación de texto y conversación. Esta version cuantizada reduce el peso de los pesos a 4.062 GP de 8.868 GB del formato de 8 bits del mismo autor, con una perdida medida de calidad frente a BF16 (KL medio de 0,0425 y 91,2 % de acuerdo top-1).

La ficha se centra en la version MLX, pensada para ejecutarse en equipos Apple Silicon mediante `mlx-lm`. El objetivo de esta publicacion es ofrecer una alternativa de bajo consumo de memoria para inferencia local en Mac con GPU unificada, manteniendo una fidelidad razonable respecto al modelo original en BF16. Es relevante ahora porque permite desplegar modelos de la familia Ling en portatiles Mac de 16 GB de RAM con contexto de hasta 32K tokens.

No se dispone de informacion sobre el numero de parametros totales ni activos del modelo base en la documentacion proporcionada; el tamano del repositorio (5,5 GB) corresponde a los pesos cuantizados, no al numero de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_hybrid (hibrida, segun etiquetas del repositorio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32K tokens en un Mac de 16 GB (segun la model card) |
| Tipos de cuantizacion | 4-bit MLX (por debajo de 4,5 bpw) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (`custom_code`, libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo base Ling-3.0-tiny emplea una arquitectura etiquetada como `bailing_hybrid`, lo que indica un diseno hibrido (combinacion de mecanismos de atencion con otros modulos recurrentes o de estado, aunque la model card no detalla la composicion exacta). La version publicada por Xylolabs es una cuantizacion post-entrenamiento a 4 bits en formato MLX, sin informacion sobre el proceso de cuantizacion especifico (calibracion, metodo de redondeo o datasets empleados) mas alla de la mencion al repositorio `tensix-bfp-gptq`.

No se han proporcionado datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo original paso por fases de RLHF o DPO. Tampoco se detalla si la cuantizacion utiliza group sizes concretos, aunque la nota "below 4.5 bpw" sugiere un promedio de bits por peso inferior a 4,5.

La innovacion principal de esta publicacion es la comparativa sistematica de fidelidad frente a BF16 en distintos niveles de cuantizacion (3, 4, 6 y 8 bits), medida con divergencia KL en WikiText-2, chat y texto reservado, y con el porcentaje de acuerdo top-1 entre los tokens predichos por cada version y por el modelo en BF16.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y generacion de codigo: no se documentan capacidades especificas ni benchmarks en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente; la model card sugiere usar el modelo desde agentes de programacion mediante un prompt de arranque.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo de razonamiento, vision, audio): no disponible.
- Ejecucion local en Apple Silicon mediante `mlx-lm`.

## Casos de uso

- Inferencia local en Mac: cargar el modelo con `mlx_lm.generate --model Xylolabs/Ling-3.0-tiny-MLX-4bit` en un Mac de 16 GB y generar texto o mantener conversaciones sin depender de la nube, aprovechando los 5,521 GB de pesos.
- Prototipado de asistentes conversacionales en escritorio: usar la ventana de 32K tokens para mantener historiales largos en aplicaciones de chat locales sobre Apple Silicon.
- Evaluacion de cuantizacion: comparar la divergencia KL y el acuerdo top-1 de esta version 4-bit frente a las variantes 3, 6 y 8 bits del mismo autor para decidir el compromiso entre memoria y fidelidad.
- Automatizacion de tareas de texto en entornos sin GPU dedicada: integrar el modelo en scripts locales de resumen, clasificacion o generacion de borradores que se ejecuten en el portatil del desarrollador.
- Flujos asistidos por agentes de programacion: emplear el prompt de arranque incluido en la model card para que un agente descargue y ejecute el modelo en `mlx-lm`, util como paso de validacion en pipelines de pruebas locales.
- Investigacion sobre modelos hibridos: usar esta version cuantizada como punto de partida para experimentos de inferencia con arquitecturas `bailing_hybrid` en hardware de consumo Apple.

## Benchmarks y rendimiento

La model card publica una comparativa de fidelidad de cuantizacion frente a BF16 (no se publican benchmarks de tareas como MMLU, HumanEval o GSM8K):

| Pesos | Tamano (GB) | KL medio | Top-1 medio |
|---|---:|---:|---:|
| Xylolabs MLX 3-bit | 4,062 | 0,1368 | 84,5 % |
| **Xylolabs MLX 4-bit** | **5,521** | **0,0425** | **91,2 %** |
| Xylolabs MLX 6-bit | 6,607 | 0,0127 | 95,1 % |
| Xylolabs MLX 8-bit | 8,868 | 0,0083 | 96,1 % |

La metrica KL mide la divergencia frente a BF16 en WikiText-2, chat y texto reservado (menor es mejor). Top-1 indica la frecuencia con la que ambos modelos eligen el mismo token. Los pesos de 3 y 4 bits estan por debajo de 4,5 bpw.

## Requisitos de hardware

- VRAM/RAM unificada: 5,521 GB de pesos en 4-bit MLX; la model card indica que un Mac de 16 GB admite contexto de 32K tokens.
- GPU recomendadas: Apple Silicon (Mac con memoria unificada); el formato MLX esta disenado para GPU de Apple. No se documenta soporte para GPU NVIDIA/AMD.
- Cabe en GPU de consumo: si, en Mac con al menos 16 GB de memoria unificada; no se documenta para tarjetas graficas discretas de consumo.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la documentacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano en disco | Cuantizacion | KL medio (vs BF16) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Xylolabs Ling-3.0-tiny MLX 3-bit | 4,062 GB | 3-bit MLX (<4,5 bpw) | 0,1368 | MIT | Hugging Face |
| **Xylolabs Ling-3.0-tiny MLX 4-bit** | **5,521 GB** | **4-bit MLX (<4,5 bpw)** | **0,0425** | **MIT** | **Hugging Face (410 descargas)** |
| Xylolabs Ling-3.0-tiny MLX 6-bit | 6,607 GB | 6-bit MLX | 0,0127 | MIT | Hugging Face |
| Xylolabs Ling-3.0-tiny MLX 8-bit | 8,868 GB | 8-bit MLX | 0,0083 | MIT | Hugging Face |
| inclusionAI/Ling-3.0-tiny (base) | no disponible | BF16 (referencia) | 0 | MIT (segun el repo cuantizado) | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de fidelidad: KL medio de 0,0425 y 91,2 % de acuerdo top-1 frente a BF16, lo que puede afectar a tareas sensibles a la precision (codigo, matematicas).
- No es una cuantizacion recomendable para tareas criticas en produccion sin validacion propia: el 3-bit y el 6-bit pueden ser mas adecuados segun el equilibrio memoria/calidad requerido.
- El formato MLX esta orientado a Apple Silicon; no es portable a CUDA sin reconversion.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni restricciones de contexto mas alla de los 32K en 16 GB.
- Licencia MIT del repositorio cuantizado; conviene verificar la licencia del modelo base inclusionAI/Ling-3.0-tiny antes de uso comercial.
- Modelo con 410 descargas y 0 likes en el momento de la ficha: comunidad reducida, lo que limita el soporte y la validacion independiente.
- El repositorio incluye `custom_code`, por lo que la ejecucion puede requerir confiar en codigo remoto al cargarlo.
- El recuento de parametros no esta verificado en la informacion disponible; no debe inferirse el tamano del modelo a partir del tamano del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-4bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Variante 3-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-3bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-8bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/ling-3.0-tiny-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark completo: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-4bit/blob/main/BENCHMARKS.md
