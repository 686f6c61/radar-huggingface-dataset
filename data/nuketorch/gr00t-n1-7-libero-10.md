# NukeTorch/GR00T-N1.7-LIBERO-10

## Resumen

GR00T-N1.7-LIBERO-10 es un paquete de inferencia para Apple Silicon que reúne los pesos de la política robótica GR00T N1.7 de NVIDIA, afinada sobre el conjunto de tareas LIBERO-10, junto con los ficheros auxiliares que el motor NukeTorch 1.0.5 necesita para cargarla. El autor del empaquetado es NukeTorch y el modelo base es nvidia/gr00t17-lerobot-libero_10-640, un fine-tune del modelo fundacional GR00T-N1.7-3B. Los pesos no se han modificado: el repositorio es una distribución lista para descargar con un solo comando.

El modelo resuelve el problema de ejecutar políticas robóticas visión-lenguaje-acción (VLA) sobre hardware de consumo Apple en lugar de depender de GPUs de centro de datos. Con 3.144.016.000 parámetros en safetensors y un repositorio de 12,6 GB, la política se sirve junto a un modelo de texto (Qwen3.6-35B-A3B-4bit-DFlash2 en el flujo de referencia) y expone el endpoint `POST /v1/nuketorch/policy/act`.

Su relevancia actual es doble: por un lado, demuestra que una política VLA de 3B puede responder a decenas de milisegundos por petición en un MacBook Pro con M5 Max; por otro, el empaquetado incluye el tokenizador de Qwen3-VL-2B-Instruct y los ficheros de preprocesado y postprocesado de política, lo que simplifica la reproducibilidad del pipeline completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | política robótica visión-lenguaje-acción (VLA) derivada de GR00T N1.7, construida sobre NVIDIA Cosmos |
| Parametros totales | 3.144.016.000 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors; el benchmark de referencia se ejecuta en FP16) |
| Idiomas soportados | no disponible (modelo orientado a instrucciones de tarea en robótica) |
| Licencia | NVIDIA Open Model License (etiqueta del repo: other) |
| Formato de pesos | safetensors (`model.safetensors`, `policy_*_step_*.safetensors`) |

## Arquitectura y entrenamiento

La política sigue la línea GR00T N1.7 de NVIDIA, un modelo fundacional para control robótico que combina percepción visual, comprensión de instrucciones en lenguaje natural y generación de secuencias de acciones (chunks de acciones). El paquete incluye `config.json`, `policy_preprocessor.json`, `policy_postprocessor.json`, `train_config.json` y dos ficheros `policy_*_step_*.safetensors`, lo que refleja un pipeline de preprocesado de observaciones (dos cámaras de 256×256, vector de estado e instrucción) y postprocesado de acciones. El tokenizador proviene de Qwen3-VL-2B-Instruct (Apache-2.0), reutilizado para el componente lingüístico.

El fine-tune se realizó sobre LIBERO-10, un conjunto de tareas de manipulación de largo horizonte. El autor del empaquetado no documenta el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; esa información correspondería a la model card original de NVIDIA, no incluida en la información disponible. La innovación práctica del repositorio no está en los pesos sino en el runtime: NukeTorch 1.0.5 permite servir la política junto a un modelo de texto con decodificación especulativa (`--draft-model`) y paralelismo de pipeline multi-máquina en la edición Enterprise.

## Capacidades

- Generación de chunks de acciones robóticas a partir de observaciones visuales (dos cámaras), un vector de estado y una instrucción en lenguaje natural.
- Control de manipulación de largo horizonte, entrenado específicamente sobre las tareas de LIBERO-10.
- Percepción visual integrada: procesa fotogramas de 256×256 píxeles por cámara.
- Servicio HTTP con endpoint dedicado `POST /v1/nuketorch/policy/act`.
- Ejecución conjunta con un modelo de texto servido en el mismo proceso, con soporte de modelo borrador para decodificación especulativa.
- Soporte de múltiples clientes concurrentes (hasta 48 clientes por Mac en las pruebas del autor; 192 políticas concurrentes en cuatro máquinas).
- Despliegue en Apple Silicon (M4 Max y M5 Max) con macOS 27.2 o superior.
- No se documentan capacidades de tool calling, agentes multi-paso ni multilingüismo general.

## Casos de uso

- Investigación en manipulación robótica: replicar los resultados de LIBERO-10 sobre hardware Apple sin acceso a GPU NVIDIA, usando el endpoint de política para evaluar políticas VLA en entornos simulados.
- Prototipado rápido de políticas VLA en un portátil: un investigador puede descargar el paquete con `hf download` y levantar el servidor en minutos para probar variaciones de instrucciones y observaciones.
- Servicio de inferencia de bajo coste para laboratorios: con 37,2 chunks de acciones por segundo a 16 clientes concurrentes en un solo M5 Max, es viable atender a varios robots o simuladores desde una única máquina.
- Despliegue multi-robot en clúster de Macs: la edición Enterprise reparte el modelo en pipeline paralelo y alcanza 152,07 chunks/s con cuatro M5 Max y 192 políticas concurrentes.
- Integración en pipelines de evaluación automatizada: el benchmark integrado genera sus propias observaciones (dos fotogramas de ruido, vector de estado e instrucción), lo que permite medir latencia y throughput sin depender de un dataset externo.
- Comparación de runtimes: sirve como referencia para medir la eficiencia de NukeTorch frente a despliegues en H100 (43,7 chunks/s publicados por NVIDIA frente a 53,2 chunks/s del autor en un M5 Max con Nubotics 1.7B).
- Docencia y formación: al ser gratuito para escuelas y universidades, permite montar prácticas de robótica con hardware de consumo.

## Benchmarks y rendimiento

Datos publicados por el autor del empaquetado en el informe enlazado y en la model card. Las cifras de H100 son resultados publicados por NVIDIA, medidas con una petición a la vez.

| Prueba | Configuracion | Resultado |
|---|---|---|
| Una petición, un M5 Max | NukeTorch 1.0.5 | 44,34 ms |
| 16 clientes concurrentes, un M5 Max | NukeTorch 1.0.5 | 37,2 chunks/s; mediana 428 ms |
| Cuatro M5 Max, 192 políticas concurrentes | NukeTorch Enterprise | 152,07 chunks/s |
| Cuatro M5 Max, ejecución más larga | NukeTorch Enterprise | 136,83 chunks/s |
| Reproducción de observaciones grabadas (episodio 0 de LIBERO-10, 48 clientes) | Un M5 Max | 38,4 chunks/s; 45,0 ms por petición |
| Nubotics 1.7B, un M5 Max, un robot | NukeTorch | 53,2 chunks/s (18,81 ms por llamada) |
| GR00T N1.7 en H100, una petición (referencia NVIDIA) | — | 43,7 chunks/s (22,9 ms) |
| GR00T N1.7 en H100, mejor resultado publicado | — | 62,2 chunks/s |

No se han publicado resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K) en la información disponible; el modelo es una política robótica y no un modelo de lenguaje general.

## Requisitos de hardware

- VRAM/unified memory estimada: no disponible de forma explícita; el benchmark se ejecutó en un M5 Max con 48 GB de memoria unificada, cargando la política junto a un modelo de texto adicional.
- GPU recomendadas: Apple Silicon M4 Max o M5 Max (requisito del runtime NukeTorch 1.0.5). No se documenta soporte para GPU NVIDIA, AMD o Intel.
- Cabe en GPU de consumo: sí, en MacBook Pro con M4 Max o M5 Max; no se documenta compatibilidad con Macs de gama inferior.
- Sistema operativo: macOS 27.2 o superior.
- Opciones de despliegue: exclusivamente NukeTorch 1.0.5 (`nuketorch-serve`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 44,34 ms por petición única en un M5 Max; 37,2 chunks/s con 16 clientes concurrentes; 152,07 chunks/s con cuatro M5 Max y 192 políticas concurrentes (FP16, 48 clientes por Mac).
- Nota del autor: la política no se sirve sola en esta versión; requiere un modelo de texto cargado en paralelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GR00T-N1.7-LIBERO-10 (este) | 3,14 B | no disponible | 44,34 ms por petición; 37,2 chunks/s a 16 clientes en M5 Max | NVIDIA Open Model License | Hugging Face, runtime NukeTorch |
| nvidia/gr00t17-lerobot-libero_10-640 (base) | no disponible | no disponible | no disponible en la información | etiquetado apache-2.0 por NVIDIA | Hugging Face |
| nvidia/GR00T-N1.7-3B | ~3 B | no disponible | 43,7 chunks/s en H100 (una petición) | NVIDIA Open Model License | Hugging Face |
| Nubotics 1.7B | 1,7 B | no disponible | 53,2 chunks/s en un M5 Max | no disponible | no disponible en la información |

La comparación directa con otros modelos VLA de tamaño similar (OpenVLA, π0, RDT) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El repositorio es un empaquetado de inferencia, no un modelo nuevo: los pesos son idénticos a los del modelo base y cualquier mejora de rendimiento proviene del runtime NukeTorch.
- Requiere hardware muy específico: Mac con M4 Max o M5 Max y macOS 27.2 o posterior; no se puede ejecutar en GPU NVIDIA, AMD ni en Macs de gama inferior.
- La política no funciona de forma aislada: necesita un modelo de texto cargado en paralelo, lo que incrementa los requisitos de memoria.
- Licencia NVIDIA Open Model License: es necesario revisar sus términos para uso comercial; el runtime NukeTorch es gratuito para uso personal, escuelas y universidades, y empresas con menos de 10 millones de dólares de facturación, pero excluye entidades gubernamentales y organizaciones internacionales.
- El autor advierte explícitamente que el usuario es responsable del uso seguro del modelo con un robot real; no se documentan mecanismos de seguridad física.
- Los benchmarks miden velocidad de respuesta de la política, no éxito de tarea: no se publican tasas de éxito en LIBERO-10 en la información disponible.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible; al ser una política de control, el fallo se manifiesta como acciones incorrectas, no como texto inventado.
- Idiomas soportados: no documentados; las instrucciones de tarea se asumen en inglés por el origen del dataset LIBERO.
- La comparación con H100 del autor mezcla regímenes de concurrencia distintos (una petición frente a muchas), por lo que las cifras de speedup deben interpretarse con cautela.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NukeTorch/GR00T-N1.7-LIBERO-10
- Modelo base: https://huggingface.co/nvidia/gr00t17-lerobot-libero_10-640
- Modelo fundacional: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Tokenizador: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Vídeo de demostración: https://youtu.be/A4xSc33-w7s
- Informe de benchmarks: https://nuketorch.ai/reports/groot-four-m5-max.pdf
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Repositorio del runtime: https://github.com/NukeTorch/nuketorch
