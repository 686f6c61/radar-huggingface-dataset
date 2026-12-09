# TiGa-RCE/orpheus-3b-0.1-ft-oQ4e

## Resumen

Orpheus-3b-0.1-ft-oQ4e es una cuantizacion mixta del checkpoint orpheus-3b-0.1-ft, publicada por el usuario TiGa-RCE en Hugging Face. El modelo base es un transformer de tipo Llama con 3.300.867.072 parametros (aproximadamente 3,3 mil millones), orientado presumiblemente a generacion de texto y, por el nombre "orpheus", posiblemente a sintesis de voz, aunque la informacion disponible no confirma la tarea concreta. Esta version concreta no es un modelo entrenado desde cero, sino una conversion de pesos a formato MLX con cuantizacion de precision mixta.

La relevancia de esta ficha radica en que se trata de un artefacto de cuantizacion para el ecosistema MLX (Apple Silicon), no de un modelo original. El autor ha aplicado la herramienta oQ de oMLX v0.8.6rc1 para generar un checkpoint con un promedio efectivo de 4,800 bits por peso, combinando capas en 4, 5 y 6 bits segun su sensibilidad. El resultado ocupa 1,981 GB en disco, lo que lo hace adecuado para inferencia en equipos con memoria unificada de gama alta de Apple.

No se dispone de informacion sobre el desarrollador original del modelo base, el proceso de entrenamiento, los datos utilizados ni los benchmarks. La model card se limita a describir la distribucion de bits de la cuantizacion. Cualquier evaluacion de capacidades debe remitirse al modelo original orpheus-3b-0.1-ft, cuyos detalles no se incluyen en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (segun tag "llama"); detalles no disponibles |
| Parametros totales | 3.300.867.072 (3,301B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta: affine 4-bit (grupo 64), 5-bit (grupo 64), 6-bit (grupo 64) y BF16 residual; promedio efectivo 4,800 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (libreria mlx); repo de 2,0 GB |
| Tamano en disco | 1,981 GB (1,845 GiB) |
| Fecha de publicacion | 2026-12-09 |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base mas alla del tag "llama", que sugiere una familia de transformer decoder-only con las convenciones habituales de Llama (RMSNorm, RoPE, SwiGLU). No se especifican numero de capas, dimensiones ocultas, cabezas de atencion ni vocabulario. Tampoco se detalla el proceso de entrenamiento del checkpoint original: numero de tokens, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineamiento.

Lo que si documenta la model card es el proceso de cuantizacion. Se aplico oQ (oMLX v0.8.6rc1), una herramienta de cuantizacion de precision mixta que asigna distintos anchos de bit a distintos tensores segun su impacto en la calidad. La distribucion resultante es: 2,425B parametros en 4 bits (73,476% del total, 1,271 GiB), 762M en 5 bits (23,088%, 0,488 GiB), 113M en 6 bits (3,431%, 0,086 GiB) y una fraccion residual insignificante en BF16 (0,005%). El promedio ponderado es de 4,800 bits por peso. La model card indica que el checkpoint fue recuantizado el 2026-12-09 y recomienda volver a descargarlo si se tenia una copia anterior.

## Capacidades

- Generacion de texto autoregresiva: propia de un transformer decoder-only de 3,3B parametros, aunque no se documentan capacidades concretas.
- Razonamiento y conocimiento general: no verificable sin benchmarks; depende del modelo base orpheus-3b-0.1-ft.
- Generacion de codigo y matematicas: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se declaran idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible. El nombre "orpheus" podria sugerir sintesis de voz, pero no hay confirmacion en la informacion.
- Inferencia en Apple Silicon: capacidad efectiva del formato MLX, que permite ejecutar el modelo en hardware Apple con memoria unificada.

## Casos de uso

- Prototipado local en Apple Silicon: el checkpoint esta en formato MLX y ocupa menos de 2 GB, por lo que se puede cargar en un Mac con memoria unificada para experimentar con generacion de texto sin GPU dedicada. Es adecuado por su tamano reducido y su integracion con la libreria mlx.
- Evaluacion de tecnicas de cuantizacion mixta: sirve como caso de estudio para comparar la calidad de oQ frente a cuantizaciones uniformes de 4 bits, ya que la model card documenta la distribucion exacta de bits por tensor.
- Desarrollo de aplicaciones de voz (si el modelo base es TTS): si orpheus-3b-0.1-ft resulta ser un modelo de sintesis de voz, esta version permitiria generar audio en local en un Mac; sin embargo, la informacion disponible no lo confirma y este caso queda como hipotesis a validar contra el modelo original.
- Pruebas de integracion con MLX: util para validar pipelines de inferencia con la libreria mlx (carga de safetensors, tokenizacion, generacion) antes de escalar a modelos mayores.
- Fine-tuning ligero o adaptadores: al ser un checkpoint pequeno, puede servir de base para LoRA o adaptadores en entornos con recursos limitados, siempre que la licencia del modelo original lo permita (dato no disponible).
- Educacion y demostraciones: su tamano de 2 GB facilita su distribucion en talleres o demos sobre cuantizacion y despliegue local de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 2 GB para los pesos en disco; en memoria se debe sumar la cache KV y el overhead de la libreria MLX, por lo que conviene disponer de al menos 4-6 GB de memoria unificada.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el formato MLX. No se garantiza compatibilidad con CUDA sin conversion previa.
- Cabe en GPU consumer: si, en equipos Apple con memoria unificada; en GPUs NVIDIA consumer requeriria conversion del checkpoint MLX a otro formato (por ejemplo GGUF o safetensors estandar), no documentada.
- Opciones de despliegue: libreria mlx y mlx-lm para Apple Silicon. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en el formato actual.
- Latencia y throughput: no disponibles; dependen del chip Apple concreto y de la implementacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| orpheus-3b-0.1-ft-oQ4e | 3,301B | no disponible | MLX safetensors (4,8 bits/peso) | no disponible | Hugging Face (0 descargas) |
| orpheus-3b-0.1-ft (modelo base) | 3,3B (presumible) | no disponible | no disponible | no disponible | no verificada en la informacion |
| Alternativas de ~3B en MLX | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa rigurosa con modelos de la misma categoria. La informacion proporcionada no incluye benchmarks ni especificaciones del modelo base que permitan contrastar rendimiento, contexto o licencia.

## Limitaciones y advertencias

- La cuantizacion a 4,8 bits promedio introduce perdida de calidad respecto al checkpoint original; no se documenta la degradacion medida.
- No hay informacion sobre sesgos del modelo base ni sobre su proceso de alineamiento.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no cuantificado para este checkpoint.
- Limitaciones de contexto e idioma: desconocidas, ya que no se declaran longitudes de contexto ni idiomas soportados.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Es imprescindible consultar la licencia del modelo original orpheus-3b-0.1-ft antes de cualquier uso en produccion.
- Formato propietario del ecosistema MLX: no es directamente utilizable en GPUs NVIDIA sin conversion, lo que limita su portabilidad.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad; el artefacto debe tratarse con cautela y verificarse su integridad.
- El autor indica que el checkpoint fue recuantizado; copias anteriores pueden diferir en calidad.
- No se documenta el pipeline de la tarea, por lo que la funcion real del modelo (texto, voz u otra) no esta confirmada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TiGa-RCE/orpheus-3b-0.1-ft-oQ4e
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
- Modelo base orpheus-3b-0.1-ft: no disponible en la informacion proporcionada
- Paper, blog o demo del modelo original: no disponible
