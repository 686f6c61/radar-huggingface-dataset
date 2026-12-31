# netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-MLX-3bit

## Resumen

Nemotron-Labs-Dory2.0-4B-LayerFit-MLX-3bit es una cuantizacion a 3 bits en formato MLX del modelo Dory 2.0 4B de NVIDIA, realizada por NetProjects (Paris Michalas) para ejecucion en Apple Silicon. Se distribuye como un unico checkpoint de 1,9 GB en safetensors con codigo personalizado (`dory2.py`) y licencia OpenMDW 1.1. Dory 2.0 es un modelo de lenguaje de 4.000 millones de parametros con una arquitectura "looped": un bloque compartido de 24 capas que se ejecuta entre 1 y 4 veces por token, de modo que un mismo conjunto de pesos permite intercambiar velocidad por precision sin cargar un segundo modelo.

El modelo combina capas recurrentes Gated DeltaProduct con seis capas de atencion, y NVIDIA declara contextos validados de hasta 256.000 tokens. Por defecto activa un modo de razonamiento (etiquetas think) y soporta llamadas a herramientas. La variante aqui descrita aplica la receta LayerFit, que asigna un ancho de bits por capa segun su sensibilidad medida y redondea cada peso en funcion de la importancia de las entradas, manteniendo la maquinaria de bucle (loop conditioning, entrada y salida de bucle, actualizacion de estado y adaptadores por capa) a 8 bits.

Su relevancia practica es doble: permite ejecutar un modelo de razonamiento y tool calling de 4B en Macs con memoria unificada moderada (2,6 GB de pico segun el autor) y ofrece un punto de ajuste intermedio en la familia de builds de 2 a 8 bits. Frente a un build plano de 3 bits del mismo tamano, reduce la divergencia KL respecto al original de 0,334 a 0,258 con 2 bucles y de 0,324 a 0,266 con 4 bucles, y acierta el siguiente token un 79,7% frente al 74,4% (2 bucles).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer hibrido: bloque compartido de 24 capas con capas recurrentes Gated DeltaProduct y 6 capas de atencion; ejecuta el bloque 1 a 4 veces por token |
| Parametros totales | 4B nominales (no disponible el desglose exacto; el recuento de parametros del repo figura sin verificar) |
| Parametros activos | no disponible (no es MoE; el bloque compartido se reutiliza en cada bucle) |
| Longitud de contexto | Hasta 256K tokens validados por NVIDIA |
| Tipos de cuantizacion | 3 bits con precision mixta LayerFit; maquinaria de bucle retenida a 8 bits; el repositorio incluye variantes de 8, 6, 4, 3, 2,5 y 2 bits, algunas con TCQ |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (`license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | safetensors para MLX (libreria `mlx-lm==0.32.2`), con codigo personalizado `dory2.py` |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Dory 2.0 de NVIDIA y sigue una arquitectura de bucle con un bloque de 24 capas compartido que se recorre entre 1 y 4 veces por token. Dentro del bloque, las capas se reparten entre capas recurrentes Gated DeltaProduct y seis capas de atencion convencional, lo que da al modelo un comportamiento hibrido de estado recurrente y atencion. El numero de bucles se fija en tiempo de carga (`n_recurrent_loops` o la variable de entorno `DORY2_LOOPS`) o en caliente con `model.set_loops()`, sin modificar los pesos. El checkpoint cuantizado arranca con 2 bucles por defecto, valor recomendado por NVIDIA.

La cuantizacion LayerFit asignada por NetProjects no es un redondeo uniforme: cada capa recibe un ancho de bits propio segun su sensibilidad medida, y cada peso se redondea ponderando la importancia de las entradas sobre texto de muestra. En un modelo con bucle, las capas del bloque compartido se entrenan en cada pasada, por lo que el redondeo se calcula para 2 y 4 bucles simultaneamente. La receta completa se publica en `layerfit-recipe.json`. No se dispone de datos proporcionados sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. NVIDIA reporta que mas bucles mejoran el razonamiento y reducen el numero de tokens generados.

## Capacidades

- Generacion de texto conversacional con modo de razonamiento activado por defecto (etiquetas think); se puede desactivar con `enable_thinking: false` en la plantilla de chat.
- Razonamiento y resolucion de problemas matematicos y de ingenieria de software, con mejora medible al aumentar el numero de bucles.
- Soporte de tool calling y function calling; el autor indica que las llamadas a herramientas funcionan en este build de 3 bits.
- Modo agente con razonamiento multipaso (el autor enlaza resultados de τ³-Banking y SWE-bench Verified en el modelo base).
- Ajuste de razonamiento en tiempo de ejecucion: 1 bucle para maxima velocidad, 3 o 4 cuando prima la exactitud.
- Ejecucion en Apple Silicon via MLX, con servidor compatible con la API de OpenAI (`mlx_lm.server`).
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de razonamiento en local en un Mac: con 2,6 GB de memoria pico y 129 tokens/s a 2 bucles, es viable mantener conversaciones con modo think en un portatil sin GPU dedicada ni conexion a la nube.
- Automatizacion con herramientas (tool calling): el modelo emite llamadas a funciones estructuradas; puede integrarse como cerebro de un agente que consulte APIs o ejecute acciones via servidor OpenAI-compatible en `mlx_lm.server`.
- Tareas de conocimiento profesional evaluadas con GDPval: el modelo sube de 651 a 943 de Elo entre 1 y 4 bucles, por lo que es adecuado para resumen y redaccion documental cuando se activan 3 o 4 bucles.
- Ingenieria de software asistida: el modelo base reporta 65,5 en SWE-bench Verified con 4 bucles; esta build sirve para reparacion de codigo y generacion de parches en flujos locales de desarrollo.
- Analisis de documentos largos: el contexto validado de hasta 256K tokens permite cargar repositorios, contratos o informes extensos en un Mac con memoria unificada suficiente.
- Experimentacion en investigacion sobre modelos con bucle: al poder cambiar `n_recurrent_loops` en tiempo de ejecucion, permite estudiar el compromiso precision-tokens sin descargar otro checkpoint.
- Prototipado de agentes en Mac sin infraestructura: las llamadas a herramientas estan verificadas por el autor en todas sus builds, incluida esta, lo que facilita validar flujos antiteticos antes de mover el modelo a GPU.

## Benchmarks y rendimiento

Resultados del modelo base publicados por NVIDIA (la build cuantizada no los ha re-medido):

| Benchmark | 1 bucle | 2 bucles | 3 bucles | 4 bucles |
|---|---|---|---|---|
| GDPval (Elo) | 651 | 878 | 941 | 943 |
| τ³-Banking | 10,7 | 18,4 | 20,0 | 19,7 |
| AIME25 | no disponible | no disponible | no disponible | 94,6 |
| SWE-bench Verified | no disponible | no disponible | no disponible | 65,5 |

Metricas de fidelidad de la cuantizacion frente al checkpoint bf16 (8.192 posiciones de tokens de documentos y codigo no usados para construir los builds):

| Metrica | 2 bucles | 4 bucles |
|---|---|---|
| Mismo siguiente token | 79,7% | 79,6% |
| Divergencia KL | 0,258 | 0,266 |

Referencia: un build plano de 3 bits del mismo tamano obtiene 74,4% / 76,0% de coincidencia y KL de 0,334 / 0,324, respectivamente.

## Requisitos de hardware

- Pico de memoria: 2,6 GB segun el autor (unico build de la tabla con ese pico; el 4-bit queda en 3,1 GB y el 6-bit en 4,1 GB).
- Requiere Apple Silicon con MLX: el checkpoint esta en formato MLX y no es cargable en CUDA sin conversion.
- La medicion de referencia se hizo en un MacBook Pro M5 Max de 128 GB; el consumo de 2,6 GB sugiere compatibilidad incluso con equipos de 8 a 16 GB de memoria unificada, aunque el autor no publica minimos probados.
- Rendimiento: 129 tokens/s con un prompt que genera 128 tokens a 2 bucles (el mas rapido de la tabla de builds; el 6-bit da 88 tok/s y el 8-bit, 77 tok/s).
- Despliegue: `mlx-lm==0.32.2` con `--trust-remote-code`; servidor OpenAI-compatible con `mlx_lm.server`; no se dispone de versiones GGUF de esta build concreta (el autor las enlaza desde la card del 6-bit).
- GPU dedicadas (NVIDIA, AMD) y motores como vLLM, llama.cpp, Ollama o TGI: no disponibles para este checkpoint MLX.

## Comparativa con modelos similares

Comparacion con builds hermanas del mismo modelo base, segun la tabla de la model card:

| Build | Tamano | Mismo token (2 bucles) | KL (2 bucles) | Velocidad (2 bucles) | Memoria pico |
|---|---|---|---|---|---|
| 8-bit | 4,39 GB | 98,3% | 0,002 | 77 tok/s | 5,1 GB |
| 6-bit (recomendado) | 3,41 GB | 96,3% | 0,006 | 88 tok/s | 4,1 GB |
| 4-bit LayerFit | 2,40 GB | 90,1% | 0,051 | 116 tok/s | 3,1 GB |
| 3-bit LayerFit (esta build) | 1,91 GB | 79,7% | 0,258 | 129 tok/s | 2,6 GB |
| 3-bit LayerFit TCQ | 1,75 GB | 85,2% | 0,114 | 103 tok/s | 2,4 GB |
| 2,5-bit LayerFit TCQ | 1,55 GB | 80,7% | 0,192 | 103 tok/s | 2,2 GB |
| 2-bit LayerFit TCQ | 1,36 GB | 75,2% | 0,350 | 107 tok/s | 2,0 GB |

Comparacion con modelos de otra categoria (mismo tamano o misma tarea): no disponible.

## Limitaciones y advertencias

- Al ser una cuantizacion a 3 bits, la fidelidad respecto al original es marcada: 79,7% de coincidencia en el siguiente token y KL de 0,258 con 2 bucles. Para tareas sensibles a la precision conviene usar la build de 6 bits o la TCQ de 3 bits si se busca mas calidad.
- Los benchmarks de AIME25, SWE-bench Verified, GDPval y τ³-Banking corresponden al modelo base de NVIDIA, no a esta build cuantizada; no se ha medido el impacto real en razonamiento ytool calling.
- El checkpoint no es portable a CUDA/ROCm sin reconversion: los pesos estan en formato MLX y la arquitectura requiere `dory2.py` con `trust_remote_code=True`.
- La maquinaria de bucle se conserva en 8 bits por diseno; el resto no.
- Licencia OpenMDW 1.1: no se ofrecen aqui las condiciones concretas sobre uso comercial y redistribucion; deben consultarse en el enlace de licencia antes de desplegar en produccion.
- Idioma: la informacion disponible no detalla idiomas soportados; el modelo base es de NVIDIA y la card cuantizada no documenta cobertura linguistica.
- Riesgo de alucinacion inherente a un modelo de 4B: el modo think activado por defecto puede consumir muchos tokens antes de responder; NVIDIA recomienda `temperature 1.0` y `top_p 0.95`.
- El autor (NetProjects) no esta afiliado a NVIDIA; la card afirma que el recuento de parametros del repo no esta verificado.

## Enlaces

- Hugging Face de esta build: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Repositorio de la receta LayerFit: https://github.com/internet-projects/layerfit
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Build 6-bit (recomendada, con enlaces a bf16 y GGUF): https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-8bit
- Build 4-bit LayerFit: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-MLX-4bit
- Build 3-bit LayerFit TCQ: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-3bit
- Build 2,5-bit LayerFit TCQ: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2.5bit
- Build 2-bit LayerFit TCQ: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2bit
- Sitio del autor: https://netprojects.com
