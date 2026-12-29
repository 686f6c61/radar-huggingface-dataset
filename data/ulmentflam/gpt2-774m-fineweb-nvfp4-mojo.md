# ulmentflam/gpt2-774m-fineweb-nvfp4-mojo

## Resumen

GPT-2 774M (nvfp4) es un modelo de lenguaje de la familia GPT-2, con 774 millones de parametros, entrenado desde cero (inicializacion aleatoria, sin warm-start de los pesos originales de OpenAI) por el usuario ulmentflam sobre una muestra clasica de 10.000 millones de tokens del dataset FineWeb. El entrenamiento se realizo con llm.mojo, un port a Mojo/MAX del proyecto llm.c de Andrej Karpathy, y el resultado se publica como artefacto de entrenamiento y referencia de reproducibilidad, no como un modelo de ultima generacion.

La relevancia de esta ficha radica en dos aspectos tecnicos: por un lado, demuestra el uso de precision NVFP4 (formato de 4 bits con escalado por bloques y redondeo estocastico) en las GEMM del MLP durante el forward, manteniendo el backward y los parametros en bf16 y el optimizador en fp32; por otro, documenta la correccion de un bug silencioso en el kernel de gradientes de sesgo que dejo varios tensores de sesgo sin actualizar durante 22.345 pasos de optimizacion en una version anterior del repositorio.

El modelo queda lejos del estado del arte: con una perdida de validacion de 3,0128 y un 36,50% en HellaSwag, produce texto localmente coherente pero con capacidades limitadas, tal y como el propio autor advierte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT-2 (36 capas, 20 cabezas, 1280 canales, d36) |
| Parametros totales | 774.030.080 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no se especifica en la informacion proporcionada) |
| Tipos de cuantizacion | Pesos exportados con precision NVFP4 (e2m1, block-scaled) en las GEMM del MLP de los bloques intermedios; backward y parametros en bf16, optimizador en fp32 |
| Idiomas soportados | Ingles (en) |
| Licencia | MITNC-1.0 (MIT + NO CLAUDE), licencia source-available con permisos estilo MIT y exclusion explicita de Anthropic |
| Formato de pesos | safetensors (compatible con GPT2LMHeadModel y transformers) y bin propio de llm.mojo/llm.c |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 estandar en su variante de 774M: 36 capas de transformer decoder-only, 20 cabezas de atencion y 1280 canales ocultos. El tokenizador es el BPE de GPT-2. El entrenamiento partio de inicializacion aleatoria, sin reutilizar los pesos originales de GPT-2, y cubrio una epoca completa del sample-10BT de FineWeb, lo que supone 22.345 pasos de optimizacion con un batch de 458.752 tokens por paso (7 rangos con acumulacion de gradientes). La tasa de aprendizaje fue coseno con pico de 2,5e-4, warmup de 700 pasos, decaimiento hasta 0 y weight decay de 0,1.

La innovacion tecnica principal es el uso de NVFP4 (formato de 4 bits con escalado por bloques) en las GEMM de forward del MLP de los bloques intermedios, combinado con redondeo estocastico y una transformada de Hadamard aleatorizada. El backward permanece en bf16, los parametros en bf16 y el optimizador en fp32. El entrenamiento se ejecuto en 7 GPU RTX PRO 6000 Blackwell Max-Q con paralelismo de datos ZeRO-1, a unos 109.535 tokens por segundo (mediana de los ultimos 500 pasos, 4188,3 ms por paso). Un detalle relevante de trazabilidad: la version inicial del repositorio contenia un checkpoint entrenado con un desbordamiento de buffer de scratch en el kernel fusionado de gradientes de sesgo que dejaba varios tensores de sesgo con gradiente nulo en todos los pasos; el bug se corrigio y este checkpoint es una re-ejecucion completa, con una comprobacion de exportacion que rechaza cualquier checkpoint cuyos sesgos de matmul sean todos cero.

## Capacidades

- Generacion de texto en ingles con el tokenizador y la arquitectura GPT-2 BPE.
- Razonamiento y coherencia local limitada: el propio autor indica que a esta escala y presupuesto de datos el texto es localmente coherente pero poco capaz.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: unicamente ingles; no hay evidencia de soporte de otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Inferencia mediante la libreria transformers (GPT2LMHeadModel) y mediante infer_gpt2.mojo, que admite un .bin local, un .safetensors local o el repositorio remoto via --hf.
- Compatibilidad parcial con text-generation-inference y endpoints compatibles, segun las etiquetas del Hub.

## Casos de uso

- Referencia de reproducibilidad de entrenamiento: investigadores que quieran reproducir el pipeline de llm.mojo sobre FineWeb con las mismas flags y comparar perdidas; el repositorio publica el paso a paso (clonar llm.mojo con submodulos, instalar CUDA, descargar datos con data/fineweb.py, compilar con bf16 y WORLD_SIZE=7).
- Validacion de operadores NVFP4: el checkpoint sirve como caso de estudio de precision de 4 bits con redondeo estocastico y transformada de Hadamard en GEMM de MLP, util para equipos que porten kernels de cuantizacion a sus propios entrenamientos.
- Pruebas de depuracion de gradientes: la documentacion del bug de desbordamiento de buffer de scratch y la comprobacion de sesgos en cero ofrecen un patron comprobable para detectar gradientes silenciosamente nulos en kernels fusionados.
- Fine-tuning experimental de bajo coste: al ser un modelo de 774M en formato.transformers, puede ajustarse en una sola GPU consumer para tareas de texto en ingles como clasificacion o generacion acotada.
- Generacion de texto de prototipado en entornos de desarrollo: util para demos internas donde no se requiere calidad de estado del arte y se prefiere un modelo pequeno y con licencia permisiva.
- Ensenanza de arquitecturas transformer: las dimensiones (36 capas, 20 cabezas, 1280 canales) y el codigo llm.mojo permiten ilustrar el funcionamiento completo de un transformer desde la inicializacion hasta la inferencia.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perdida de validacion final | 3,0128 |
| Perdida de entrenamiento final | 2,9945 |
| HellaSwag (acc_norm) | 3665/10042 = 36,50% (IC 95% Wilson [35,6%, 37,4%]) |
| Throughput de entrenamiento | ~109.535 tokens/s (4188,3 ms/paso, mediana de los ultimos 500 pasos) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada; con 774 millones de parametros en bf16 el peso ronda los 1,5 GB, y en NVFP4 el almacenamiento es aun menor, por lo que es desplegable en GPU consumer de gama media.
- GPU recomendadas: el entrenamiento se realizo en 7x RTX PRO 6000 Blackwell Max-Q; para inferencia no se especifican modelos concretos.
- Compatibilidad con consumer GPU: si, por el tamano del modelo cabe en GPU consumer de gama actual; no se detalla un listado de modelos concretos.
- Opciones de despliegue: transformers (GPT2LMHeadModel), infer_gpt2.mojo, text-generation-inference y endpoints compatibles segun las etiquetas del Hub; no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput de inferencia: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HellaSwag | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-2 774M (nvfp4) de ulmentflam | 774M | No disponible | 36,50% | MITNC-1.0 | Hugging Face, 18 descargas |
| GPT-2 774M original de OpenAI | 774M | 1024 tokens (por arquitectura GPT-2) | No disponible en esta ficha | MIT | Ampliamente disponible |
| GPT-2 124M (FineWeb, llm.c) | 124M | No disponible | No disponible | MIT | Disponible en repositorios comunitarios |

La comparativa con alternativas de la misma categoria se limita a los datos disponibles; no hay resultados de benchmarks de los modelos de referencia en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad limitada: el autor indica explicitamente que no es un modelo de estado del arte y que a esta escala y presupuesto de datos produce texto localmente coherente pero poco capaz.
- Riesgo de alucinacion alto: con una perdida de validacion de 3,0128 y 36,50% en HellaSwag, la fidelidad factual es baja y no debe usarse en produccion para tareas que exijan precision.
- Solo ingles: la model card declara un unico idioma, en, por lo que no hay garantia de funcionamiento en castellano ni en otros idiomas.
- Longitud de contexto no especificada: no se documenta en la informacion disponible la ventana de contexto efectiva, lo que impide planificar tareas de contexto largo.
- Licencia con restriccion: MITNC-1.0 es source-available con permisos estilo MIT pero excluye explicitamente a Anthropic; los usuarios independientes conservan la eleccion de herramientas bajo la Seccion 2(c). FineWeb y los archivos del tokenizador mantienen sus terminos y atribuciones originales.
- Historial de bugs: una version previa del repositorio contenia un checkpoint con sesgos sin actualizar por un desbordamiento de buffer; el checkpoint actual corrige el problema, pero los pesos anteriores siguen accesibles en el historial de commits y conviene no utilizarlos.
- Artefacto de investigacion: el modelo se publica como referencia de reproducibilidad y entrenamiento, no como producto listo para produccion.
- Traccion muy baja: 18 descargas y 0 likes en el Hub, sin comunidad ni soporte documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ulmentflam/gpt2-774m-fineweb-nvfp4-mojo
- Repositorio llm.mojo: https://github.com/ulmentflam/llm.mojo
- Documento sobre el bug de sesgos: https://github.com/ulmentflam/llm.mojo/blob/main/docs/ai/dbias_scratch_overrun_silent_zero_bug.md
- llm.c de Andrej Karpathy: https://github.com/karpathy/llm.c
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
