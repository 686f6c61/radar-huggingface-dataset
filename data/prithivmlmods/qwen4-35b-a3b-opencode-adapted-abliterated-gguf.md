# prithivMLmods/Qwen4-35B-A3B-opencode-adapted-abliterated-GGUF

## Resumen

Qwen4-35B-A3B-opencode-adapted-abliterated-GGUF es una cuantizacion en formato GGUF de un checkpoint fusionado y "abliterated" (sin rechazo) derivado de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de la familia Qwen. El autor, prithivMLmods, parte del adaptador LoRA `harness-hub/Qwen4-35B-A3B-opencode-adapted`, que fue entrenado con AsyncGRPO sobre entornos Harbor/OpenEnv para servir de columna vertebral al agente de programacion OpenCode en tareas de ingenieria de software y terminal.

El flujo de construccion implica fusionar el adaptador LoRA (r=32, alpha=64) en una variante abliterated del modelo base Qwen4-35B-A3B, eliminando la dependencia de soporte LoRA en el motor de inferencia, y posteriormente cuantizar el resultado con llama.cpp. El resultado es un modelo de 35B parametros totales con 3B activos (segun la nomenclatura A3B), orientado al razonamiento de esfuerzo variable y con soporte de prediccion multi-token (MTP) para decodificacion especulativa integrada.

Su relevancia actual reside en la combinacion de un modelo MoE relativamente eficiente en computo, adaptado especificamente para agentes de codigo con reduccion documentada de tokens de salida y llamadas a herramientas, con la posibilidad de ejecutarse en GGUF en hardware de consumo o servidores modestos mediante llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (capas de atencion completa y capas de atencion lineal, con torre de vision) |
| Parametros totales | 35B (segun nomenclatura del modelo; no verificado en la ficha) |
| Parametros activos | 3B (segun nomenclatura A3B; no disponible cifra exacta oficial) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q4_K_S, Q8_0, Q8_K_XL, mmproj-bf16, mmproj-q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con archivos mmproj para vision) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con capas de atencion completa y capas de atencion lineal (10 capas de atencion completa segun la descripcion del adaptador). Incluye una torre de vision que permanecio congelada durante el entrenamiento del adaptador, lo que permite procesamiento de imagen y texto. El adaptador LoRA original, con rango 32 y alpha 64, se aplico a las proyecciones q_proj, k_proj, v_proj y o_proj de las 10 capas de atencion completa, mientras los expertos MoE, las capas de atencion lineal y la torre de vision se mantuvieron congelados.

El entrenamiento del adaptador se realizo con refuerzo por politicas (AsyncGRPO) en entornos Harbor/OpenEnv, cubriendo de forma simultanea los tres niveles de esfuerzo de razonamiento (low, high y xhigh). La fusion del adaptador en el modelo abliterated se aplica en precision fp32 como W + (alpha/r)·B@A por tensor y se convierte de vuelta a BF16, preservando el layout de shards, los nombres de tensores y todos los tensores MTP. El proceso de abliteration elimina las direcciones de rechazo del modelo base, y la cuantizacion GGUF incluye cabezales MTP para decodificacion especulativa sin modelo draft separado.

## Capacidades

- Generacion de texto conversacional y razonamiento con niveles de esfuerzo configurables (low, high, xhigh).
- Capacidades de procesamiento de imagen y texto (pipeline image-text-to-text) mediante archivos de proyeccion multimodal (mmproj).
- Soporte de agentes y razonamiento multi-paso, entrenado especificamente como backend de OpenCode para tareas de ingenieria de software y terminal.
- Prediccion multi-token (MTP) integrada para decodificacion especulativa local.
- Operacion como modelo "uncensored" mediante abliteration, con direcciones de rechazo eliminadas.
- Compatible con motores de inferencia que soportan GGUF y transformers.
- Capacidad de ejecucion con llama.cpp, llama-cli y text-generation-inference.

## Casos de uso

- Agente autonomo de correccion de errores en repositorios: el modelo fue entrenado con reduccion (segun el adaptador) de 24-34% de tokens de salida en SWE-bench Pro y 30-45% en Terminal-Bench 2.1, lo que se traduce en menor coste computacional por intento resuelto en pipelines de resolucion de issues.
- Integracion en entornos CI/CD para herramientas de terminal: con soporte de tool calling y habito entrenado de usar menos llamadas a herramientas (9-20% menos segun la model card), es adecuado para agentes que ejecutan comandos, analizan salidas y propagan errores.
- Despliegue local en estaciones de trabajo de ingenieria: el formato GGUF Q4_K_M (36.1 GB) permite ejecutar el modelo en GPUs de consumo de gran capacidad de memoria o en configuraciones multi-GPU, sin necesidad de infraestructura en la nube.
- Revision automatizada de codigo con contexto visual: la torre de vision y los archivos mmproj permiten analizar capturas de pantalla de errores, diagramas o interfaces junto con codigo fuente.
- Desarrollo asistido con modo de razonamiento variable: los niveles low, high y xhigh permiten equilibrar latencia y precision segun la etapa del flujo de trabajo (por ejemplo, low para autocompletado, xhigh para depuracion compleja).
- Investigacion sobre alineacion y seguridad en modelos "uncensored": las variantes abliterated se usan en estudios de robustez, sesgo y efecto de la eliminacion de rechazo en tareas sensibles.
- Servicio de inferencia en text-generation-inference: el modelo mantiene compatibilidad con el ecosistema transformers/TGI, lo que facilita el despliegue en infraestructura estandarizada.

## Benchmarks y rendimiento

Los datos disponibles corresponden al adaptador evaluado sobre el modelo base Qwen/Qwen4-35B-A3B estandar y no se han re-evaluado sobre este checkpoint fusionado y abliterated.

| Benchmark | low | high | xhigh |
|---|---|---|---|
| Terminal-Bench 2.1 | 67.9% | 74.5% | 75.0% |
| SWE-bench Pro | 74.5% | 77.8% | 79.1% |

Ademas, segun la model card del adaptador: reduccion del 24-34% de tokens de salida por intento resuelto en SWE-bench Pro (hard 51), del 30-45% en Terminal-Bench 2.1 y del 9-20% en llamadas a herramientas, con precision avg@3 dentro de 3 puntos del modelo base en cada nivel de esfuerzo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 36-40 GB para Q4_K_M (36.1 GB de pesos) y 35-39 GB para Q4_K_S (34.7 GB); unos 60-65 GB para Q8_0 y 80-85 GB para Q8_K_XL.
- El modelo es MoE con 3B parametros activos, por lo que la VRAM dominante depende del almacenamiento total de pesos, no del computo por token.
- GPU recomendadas: A100 80 GB, H100, H200 o configuraciones multi-GPU (por ejemplo, 2x RTX 4090 24 GB en tensor paralelo para Q4).
- GPU de consumo: Q4_K_S (34.7 GB) cabe en una RTX 5090 o en configuraciones con 2x RTX 4090; una unica RTX 4090 de 24 GB no es suficiente para las cuantizaciones completas, aunque podria requerir offload a CPU o cuantizaciones de menor bit no incluidas en el repositorio.
- Opciones de despliegue: llama.cpp, llama-cli, text-generation-inference, transformers; los archivos mmproj se usan junto con los pesos para vision.
- Latencia y throughput estimados: no disponibles; la decodificacion especulativa MTP puede acelerar la generacion, pero no hay mediciones publicadas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-opencode-adapted-abliterated-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF | Hugging Face, 0 descargas, 1 like |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | BF16/safetensors (no confirmado) | no disponible |
| harness-hub/Qwen4-35B-A3B-opencode-adapted (adaptador) | 35B totales / 3B activos | no disponible | no disponible | LoRA | no disponible |

No se dispone de datos detallados de alternativas comparables para establecer una tabla con metricas de rendimiento cruzadas.

## Limitaciones y advertencias

- La abliteration elimina las direcciones de rechazo, lo que puede aumentar el riesgo de generar contenido sensible o inapropiado y afectar a la alineacion del modelo.
- Los benchmarks reportados fueron medidos sobre el adaptador y el modelo base estandar, no sobre este checkpoint fusionado y abliterated, por lo que su rendimiento real no esta verificado.
- El idioma soportado es unicamente ingles (en), lo que limita su uso en castellano y otras lenguas.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse que el modelo base y el adaptador compartan condiciones compatibles.
- El modelo esta orientado a agentes y terminales; no se han documentado garantias de seguridad para su uso en entornos de produccion sin filtros adicionales.
- El repositorio tiene 0 descargas y 1 like, y fue creado en diciembre de 2026: la validacion por la comunidad es practicamente inexistente.
- El recuento de parametros de la ficha de Hugging Face no esta verificado y no se debe inferir el tamano de pesos o VRAM del mismo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-opencode-adapted-abliterated-GGUF
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor: https://huggingface.co/prithivMLmods
