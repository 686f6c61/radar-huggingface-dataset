# netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-2.5bit

## Resumen

Qwen4-35B-A3B-hermes-adapted LayerFit MLX 2.5bit es una cuantizacion de 2,5 bits del modelo Qwen4-35B-A3B, un modelo Mixture of Experts (MoE) de 35.000 millones de parametros totales y 3.000 millones activos desarrollado por el equipo Qwen, sobre el que se ha fusionado el adaptador Hermes de Harness Hub. La build la ha publicado NetProjects el 22 de diciembre de 2026 y esta pensada para Apple Silicon, con un formato MLX que ocupa 27,8 GB ya que el adaptador viene integrado en los pesos y no requiere cargarlo por separado.

El modelo resultante conserva las capacidades originales de Qwen4 (entrada de texto e imagen, llamadas a herramientas y cabecera MTP para decodificacion especulativa) y anade el ajuste del adaptador Hermes para operar como cerebro del Hermes Agent de Nous Research en los tres niveles de esfuerzo disponibles: low, high y xhigh. La cuantizacion via LayerFit reparte los bits segun la sensibilidad medida de cada capa: las rutas siempre activas (atencion, atencion lineal, expertos compartidos, hiperconexiones) se mantienen en 8 bits, los expertos enrutados reducen a 2 bits y una tabla n-gram de 12,8 GB queda en 4 bits y puede mapearse en memoria.

Su relevancia es practica: permite ejecutar un MoE de 35B con adaptador de agente en Macs con memoria unificada de 32 GB o mas, manteniendo una fidelidad del 77,4% en top-1 y una KL media de 0,270 frente al modelo fusionado en BF16 en texto y codigo. La licencia Apache 2.0 facilita el uso comercial y la integracion en flujos de trabajo propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (qwen4_moe), segun las etiquetas del repositorio; el modelo base Qwen4 se describe con atencion lineal y hiperconexiones en las rutas always-on del esquema LayerFit |
| Parametros totales | 35B (segun el nombre del modelo; recuento sin verificar, no inferir tamano de pesos a partir de el) |
| Parametros activos | 3B (A3B, segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LayerFit MLX 2,5 bits: 8 bits en atencion, atencion lineal, expertos compartidos e hiperconexiones; 2 bits en expertos enrutados (16 de 120 matrices en 3 bits); tabla n-gram de 12,8 GB en 4 bits |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX, libreria mlx) |

## Arquitectura y entrenamiento

El modelo es un MoE Qwen4 de 35B con 3B activos. La cuantizacion LayerFit aplica una asignacion no uniforme de bits: las componentes que siempre se ejecutan (mecanismos de atencion y atencion lineal, expertos compartidos e hiperconexiones) permanecen a 8 bits, mientras que las 120 matrices de los expertos enrutados bajan a 2 bits, con 16 de ellas promovidas a 3 bits por su mayor sensibilidad. La tabla n-gram, de 12,8 GB, se almacena a 4 bits y admite memory mapping.

El adaptador Hermes de Harness Hub se fusiono en los pesos BF16 de Qwen4 (revision e45bb952, con pesos MTP actualizados) mediante la formula W + (alpha/r)·B·A en float32 para las 40 proyecciones de atencion que entrena. El adaptador, de la revision 0f0d0679, no se distribuye aparte. Segun Harness Hub, en el modelo sin cuantizar este adaptador reduce un 24-29% los tokens de salida por intento resuelto en SWE-bench Pro y un 12-38% en Terminal-Bench 2.1, con variaciones de precision entre -5 y +2,6 puntos segun el nivel de esfuerzo. NetProjects no ha replicado esas cifras sobre la version cuantizada.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Entrada de imagen: el pipeline es image-text-to-text.
- Llamadas a herramientas y function calling, verificado en la build.
- Uso de agentes: disenado como cerebro del Hermes Agent con niveles de esfuerzo low, high y xhigh.
- Decodificacion especulativa mediante la cabecera MTP incluida.
- Razonamiento y generacion de codigo segun el comportamiento del modelo base Qwen4.
- Razonamiento multi-paso con resultados de herramientas.

## Casos de uso

- Agente de programacion en local en un Mac: el modelo puede gestionar ciclos de edicion, ejecucion de pruebas y lectura de errores mediante tool calling, y la cabecera MTP reduce la latencia de generacion en un entorno de desarrollo sin GPU dedicada.
- Automatizacion de tareas de terminal: el modelo implementa el patron de trabajo del Hermes Agent, usando llamadas a herramientas para ejecutar comandos y consumir su salida en el siguiente paso.
- Asistencia con capturas de pantalla: al aceptar entrada de imagen, puede responder preguntas sobre interfaces, registros de errores o diagramas que el usuario le pasa junto al texto.
- Servidor personal de chat con contexto de codigo y documentos en Apple Silicon, sirviendo mediante oMLX y aprovechando que la tabla n-gram puede mapearse en memoria.
- Plataforma de evaluacion de adaptadores: la familia de builds LayerFit de NetProjects (3, 4, 5, 6 y 8 bits) permite estudiar el impacto de la cuantizacion frente al modelo BF16 en las mismas pruebas.
- Investigacion de agentes economicos en memoria: con un peso de 27,8 GB cabe en Macs de 32 GB o superiores, lo que permite reproducir experimentos de agentes sin acceso a servidores.
- Enrutamiento de peticiones con control de esfuerzo: los tres niveles de Hermes permiten ajustar por peticion el equilibrio entre tokens generados y precision en tareas de razonamiento.

## Benchmarks y rendimiento

Closiness frente al modelo fusionado BF16, con los mismos token ids:

| Conjunto de prueba | Posiciones | Concordancia top-1 | KL media (top-64) |
|---|---|---|---|
| Texto plano y codigo (24 ventanas) | 7.488 | 77,4% | 0,270 |
| Respuestas de chat (12 prompts) | 451 | 82,3% | 0,345 |

Cifras del adaptador Hermes medidas por Harness Hub sobre el modelo sin cuantizar (no verificadas por NetProjects en esta build):

| Benchmark | Ahorro de tokens de salida | Cambio de precision (low / high / xhigh) |
|---|---|---|
| SWE-bench Pro | 24-29% | +2,6 / +2,6 / -0,7 puntos |
| Terminal-Bench 2.1 | 12-38% | -1,0 / -5,0 / -1,5 puntos |

No se han publicado resultados de benchmarks estandard (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Diseno exclusivo para Apple Silicon; usa la libreria MLX y el runtime Qwen4 de oMLX 0.8.5.
- Peso del repositorio: 27,8 GB, lo que exige un Mac con memoria unificada de 32 GB como minimo razonable, mas margen para el runtime y el gravy de activaciones.
- En Macs con menos memoria, las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX permiten descargar partes del modelo a SSD.
- La tabla n-gram de 12,8 GB en 4 bits puede mapearse en memoria.
- Opciones de despliegue: oMLX 0.8.5 via Homebrew, o el runner offline incluido `run_qwen4.py` con transformers 5.25.1, xgrammar 0.2.9, torch 2.15.0 y torchvision 0.29.2.
- No hay versiones para vLLM, llama.cpp ni TGI; para llama.cpp existe una build GGUF separada de NetProjects del mismo modelo adaptado.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-hermes-adapted LayerFit MLX 2.5bit (esta) | 35B / 3B activos | no disponible | apache-2.0 | MLX safetensors (2,5 bits) | 27,8 GB, fidelidad 77,4% top-1 frente a BF16 |
| Qwen4-35B-A3B-hermes-adapted LayerFit MLX 3bit | 35B / 3B | no disponible | apache-2.0 | MLX safetensors (3 bits) | mas fidelidad y mayor huella, sin cifras publicadas |
| Qwen4-35B-A3B-hermes-adapted LayerFit MLX 8bit | 35B / 3B | no disponible | apache-2.0 | MLX safetensors (8 bits) | practicamente sin perdida de precision, peso cercano al BF16 |
| Qwen4-35B-A3B-hermes-adapted GGUF | 35B / 3B | no disponible | apache-2.0 | GGUF | para llama.cpp; no es MLX ni funciona en Apple Silicon con ese runtime |

## Limitaciones y advertencias

- Solo se ejecuta en Apple Silicon con MLX; no hay compatibilidad documentada con CUDA ni con motores de servidor estandar.
- La cuantizacion de 2,5 bits reduce la concordancia top-1 al 77,4% en texto y codigo; tareas sensibles a precision logica pueden degradarse respecto al BF16.
- Las cifras del adaptador Hermes provienen de Harness Hub y se midieron sin cuantizacion; no hay evaluacion de esta build en SWE-bench o Terminal-Bench.
- En Terminal-Bench 2.1, el nivel high del adaptador pierde 5 puntos de precision segun Harness Hub.
- La licencia Apache 2.0 se aplica al conjunto; conviene revisar el archivo LICENSE del repositorio antes de uso comercial.
- El modelo no esta afiliado a Alibaba, Qwen, Harness Hub ni Nous Research.
- Las etiquetas de razonamiento que el modelo pueda emitir deben gestionarse en el cliente: este build esta pensado para el Hermes Agent, que ya conoce su formato.
- Sin datos de idiomas soportados ni de longitud de contexto.
- LayerFit es una marca registrada de NetProjects; la receta de cuantizacion esta publicada en GitHub bajo su propio repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-2.5bit
- Modelo base adaptado: https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted
- Modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hermes Agent: https://github.com/NousResearch/hermes-agent
- Repositorio LayerFit: https://github.com/internet-projects/layerfit
- Guia de ejecucion de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Build LayerFit MLX 3bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-3bit
- Build LayerFit MLX 4bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit
- Build LayerFit MLX 5bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-5bit
- Build LayerFit MLX 6bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-6bit
- Build LayerFit MLX 8bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-8bit
- Build GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF
- Sitio de NetProjects: https://netprojects.com
