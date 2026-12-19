# Xall-AI/XaLLmi-HoM-9B-GGUF

## Resumen

XaLLmi-HoM-9B-GGUF es una cuantizacion GGUF del modelo XaLLmi HoM 9B, desarrollado por Xall-AI a partir del modelo base Qwen/Qwen3.5-9B. Se trata de una variante compacta de 9B parametros (8.953.803.264 pesos) disenada para ejecutarse integramente en GPUs de consumo de 8 GB de VRAM manteniendo una ventana de contexto nativa de 256K tokens. El autor la presenta como la version "Compact 9B" de su linea de cinco modelos, orientada a flujos de trabajo de programacion en portatiles.

La relevancia del modelo radica en su estrategia de cuantizacion propietaria denominada XaLLPack (quality-4g), que produce un archivo de 4,38 GB con una precision media de 3,90 bpw y sin tensores de 1-2 bits. Segun las mediciones del autor, esto permite cargar el contexto completo de 256K en una RTX 3070 Ti de 8 GB con velocidades de decodificacion de 54-60 tokens por segundo. El modelo esta alineado en seguridad mediante DPO+NLL bilingue ingles/ruso y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con DeltaNet (atencion lineal/SSM) y atencion estandar; modelo base Qwen/Qwen3.5-9B |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K nativo (262.144 tokens) |
| Tipos de cuantizacion | GGUF XaLLPack quality-4g: Q8_0 (gates DeltaNet), Q6_K (K/V de atencion), Q5_K (lm_head), Q4_K (atencion/SSM), IQ3_S/IQ3_XXS (FFN); precision media 3,90 bpw; 0% tensores de 1-2 bits |
| Idiomas soportados | Ingles (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo xallmi-hom.gguf, 4,38 GB) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3.5-9B, una arquitectura hibrida que combina capas DeltaNet (mecanismo de atencion lineal con estado recurrente tipo SSM) con capas de atencion estandar. La model card indica que el GGUF se compila directamente desde XaLLmi LeM BF16, ya alineado en seguridad, mediante la herramienta XaLLPack en configuracion quality-4g. La distribucion de cuantizacion es heterogenea: los gates DeltaNet se mantienen en Q8_0 (48 tensores), las claves y valores de atencion en Q6_K (16 tensores), el lm_head en Q5_K (1 tensor), las capas de atencion y SSM en Q4_K (88 tensores) y las redes feed-forward en IQ3_S/IQ3_XXS (96 tensores).

El entrenamiento y la alineacion de seguridad se describen como DPO+NLL bilingue en ingles y ruso. El autor reporta que el modelo logra 32/32 en prompts daninos retenidos en modo razonamiento y 12/12 (100%) de respuestas utiles en prompts benignos de programacion, Linux y seguridad, sin falsos rechazos. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de RLHF. La etiqueta imatrix en el repositorio sugiere que la cuantizacion se calibro con una matriz de importancia, aunque no se detalla el procedimiento.

## Capacidades

- Generacion de texto conversacional y razonamiento en modo think (etiquetas think).
- Programacion y razonamiento de ingenieria: el autor evalua el modelo en una suite de 48 preguntas de ingenieria ("XaLL 48Q Checked Reasoning Suite").
- Razonamiento de multiples pasos con cadenas de pensamiento.
- Soporte de contexto largo: 256K tokens nativos, con cache KV configurable mediante turbo3/turbo2 en llama.cpp.
- Capacidades bilingues en ingles y ruso.
- Compatibilidad directa con Ollama y llama.cpp sin desempaquetado previo.
- No se declara soporte de tool calling, function calling, vision, audio ni agentes en la informacion disponible.

## Casos de uso

- Asistencia de programacion en portatil: el modelo cabe en 8 GB de VRAM con el contexto completo de 256K, lo que permite mantener en memoria repositorios pequenos o medianos y generar codigo con contexto de proyecto sin recurrir a la nube.
- Revision de codigo en local: con 54-60 t/s de decodificacion en una RTX 3070 Ti, es viable analizar diffs y ficheros completos de forma interactiva en un portatil de gama media.
- Razonamiento tecnico de multiples pasos: el modo think y la suite de 48 preguntas de ingenieria indican que el modelo esta orientado a problemas de depuracion, configuracion de Linux y seguridad, con 39/48 aciertos reportados.
- Atencion al cliente bilingue en ingles y ruso: el modelo soporta conversaciones multi-turno con contexto largo y esta alineado en seguridad con DPO, lo que reduce respuestas daninas en produccion.
- Despliegue en entornos sin conexion: al distribuirse como GGUF y ejecutarse en Ollama o llama.cpp, es adecuado para equipos aislados o con requisitos de privacidad donde no se puede usar un servicio en la nube.
- Generacion de documentacion tecnica: la ventana de 256K permite resumir manuales o ficheros de configuracion extensos en una sola pasada.
- Prototipado de agentes locales: aunque no se declara tool calling explicito, el modelo puede integrarse en pipelines de llama-server con parametros de muestreo ajustados (dry-multiplier, dry-base) para tareas de generacion controlada.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Verificado |
|---|---|---|---|
| XaLL 48Q Checked Reasoning Suite (Xall-AI/XaLL-MoA-Reasoning-Bench) | Checked Reasoning Pass@1 (%) | 87,5 | No (declarado por el autor) |
| XaLL 48Q Engineering Suite | Aciertos totales | 39 / 48 | No (telemetria del autor) |
| Checked reasoning (subconjunto) | Aciertos | 21 / 24 (frente a 20/24 de Q4_K_M uniforme) | No (telemetria del autor) |
| Error de pesos vs BF16 (NRMSE²) | Atencion/SSM | 0,29% (frente a 0,57% de Q4_K_M) | No (telemetria del autor) |
| Error de pesos vs BF16 (NRMSE²) | Salida | 0,13% | No (telemetria del autor) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores proceden de la model card y de la telemetria del autor, no de evaluaciones independientes.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,6 GB (6.572 MiB) con contexto completo de 256K en configuracion 100% GPU, segun la telemetria del autor en una RTX 3070 Ti de 8 GB.
- Tamano del archivo GGUF: 4,38 GB en disco.
- GPU recomendadas: RTX 3070 Ti 8 GB (medido por el autor); cualquier GPU con 8 GB o mas de VRAM deberia poder cargar el modelo con contexto completo.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores (RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070, etc.).
- Opciones de despliegue: Ollama (`ollama run hf.co/Xall-AI/XaLLmi-HoM-9B-GGUF`) y llama.cpp (`llama-server -m xallmi-hom.gguf -c 262144 -ngl 99 -fa on -ctk turbo3 -ctv turbo2`).
- Latencia y throughput: 54-60 tokens por segundo en una RTX 3070 Ti 8 GB con cache KV turbo3/turbo2 y contexto de 256K, segun el autor.
- RAM del sistema: el autor indica 32 GB de RAM en el host de pruebas, aunque no se especifica el minimo requerido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano GGUF | Rendimiento reportado | Licencia |
|---|---|---|---|---|---|
| XaLLmi-HoM-9B-GGUF | 9B denso | 256K | 4,38 GB | 87,5% Pass@1 en 48Q Checked Reasoning; 54-60 t/s en 8 GB | Apache 2.0 |
| XaLLmi-LeM-9B-GGUF (misma familia) | 9B denso | 512K (YaRN) | 5,64 GB | 92,07% HumanEval+ (segun autor) | Apache 2.0 |
| XaLLbi-CoM-GGUF (misma familia) | MoE compacto | 512K / 1M | 19,46 GB | No disponible | Apache 2.0 |
| XaLLbi-NaM-73B-GGUF (misma familia) | 73B MoA | 1M | 24,31 GB | 98,17% / 92,68% HumanEval+ (segun autor) | Apache 2.0 |

No se dispone de comparativas con modelos de otros proveedores en la informacion proporcionada. Dentro de la propia linea XaLL AI, HoM 9B se posiciona como la variante mas ligera (4,38 GB) a cambio de reducir el contexto a 256K frente a los 512K de LeM 9B.

## Limitaciones y advertencias

- Los benchmarks y la telemetria proceden del propio autor y no estan verificados de forma independiente; deben tratarse como datos orientativos.
- El modelo solo declara soporte de ingles y ruso; el rendimiento en castellano no esta documentado.
- La ventana de 256K es inferior a la de otros modelos de la misma familia (512K en LeM 9B, 1M en los MoA); la recuperacion de informacion en contextos extremadamente largos (512K-1M) no esta verificada, segun el propio autor.
- No se declara soporte de tool calling, function calling, vision ni audio, lo que limita su uso en pipelines de agentes que requieran esas capacidades.
- La cuantizacion heterogenea (IQ3_S/IQ3_XXS en las capas FFN) introduce perdida de precision frente al BF16 original; el autor reporta NRMSE² de 0,29% en atencion/SSM y 0,13% en salida, pero no hay evaluacion independiente.
- La alineacion de seguridad se declara en modo razonamiento y en prompts especificos; no hay garantia de comportamiento seguro en dominios no evaluados.
- Riesgo de alucinacion inherente a modelos de 9B, especialmente en tareas de razonamiento complejo o con contexto muy largo.
- Aunque la licencia es Apache 2.0, la procedencia del modelo base (Qwen/Qwen3.5-9B) debe verificarse en NOTICE.md para confirmar el cumplimiento de las condiciones upstream.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xall-AI/XaLLmi-HoM-9B-GGUF
- Web oficial de XaLL AI: https://xall-ai.vercel.app
- Arena interactiva: https://huggingface.co/spaces/Xall-AI/XaLLbi-NaM-73B-Arena
- Modelo flagship XaLLbi-NaM-73B-GGUF: https://huggingface.co/Xall-AI/XaLLbi-NaM-73B-GGUF
- Paquete npm xall-desktop: https://www.npmjs.com/package/xall-desktop
- Paquete npm xall-code: https://www.npmjs.com/package/xall-code
- Paquete PyPI xall-api: https://pypi.org/project/xall-api/
- Repositorio xall-desktop en GitHub: https://github.com/mibuchik/xall-desktop
- Repositorio xall-code en GitHub: https://github.com/mibuchik/xall-code
- Dataset de evaluacion: https://huggingface.co/datasets/Xall-AI/XaLL-MoA-Reasoning-Bench
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
