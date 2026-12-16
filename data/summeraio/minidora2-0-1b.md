# summerAIO/minidora2-0.1b

## Resumen

minidora2-0.1b es un modelo de lenguaje causal de tipo byte-level desarrollado por summerAIO, con aproximadamente 101,6 millones de parametros (escala 0.1B). Su caracteristica principal es que opera sobre bytes UTF-8 en lugar de tokens subword, con un vocabulario de solo 260 entradas (256 bytes mas 4 tokens especiales), lo que elimina la dependencia de un tokenizador BPE y permite procesar cualquier texto sin problemas de vocabulario fuera de rango.

El modelo se distribuye en formato safetensors bajo licencia MIT y esta etiquetado para ingles y japones. Requiere cargarse con `trust_remote_code=True`, ya que emplea codigo personalizado (`minidora2_1m`) para definir la arquitectura en Hugging Face Transformers. El repositorio ocupa 0,2 GB, lo que refleja su escala reducida y su facilidad de despliegue en hardware modesto.

Su relevancia radica en explorar el enfoque byte-level a escala pequena: al no depender de tokenizacion subword, evita artefactos de tokenizador y facilita el estudio de modelos compactos entrenados desde cero. No obstante, el entrenamiento es propietario y no se han divulgado detalles sobre datos, arquitectura interna ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal byte-level (clase personalizada `minidora2_1m`, requiere `trust_remote_code=True`) |
| Parametros totales | 101.664.248 (~0,1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; compatible con cuantizacion posterior via herramientas estandar, no documentada por el autor) |
| Idiomas soportados | Ingles (en), japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

minidora2-0.1b es un modelo de lenguaje causal compatible con `AutoModelForCausalLM` de Hugging Face. La entrada se representa a nivel de byte UTF-8 con un vocabulario de 260 entradas (256 valores de byte mas 4 tokens especiales), lo que implica que el modelo genera y consume secuencias de bytes en lugar de tokens subword. La arquitectura interna concreta (numero de capas, dimensiones de atencion, tipo de normalizacion) no esta documentada por el autor y solo es accesible inspeccionando el codigo personalizado del repositorio.

Los detalles de entrenamiento son propietarios y no se han divulgado: no hay informacion sobre numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas. Tampoco se documenta la longitud de contexto soportada ni si se empleo decodificacion especulativa u otras optimizaciones.

## Capacidades

- Generacion de texto autoregresiva en ingles y japones, con ejemplos de la model card orientados a preguntas tecnicas (por ejemplo, como invertir una lista en Python).
- Procesamiento byte-level sin tokenizador subword: cualquier cadena UTF-8 es representable sin tokens fuera de vocabulario.
- Compatibilidad con la API estandar de Transformers (`AutoTokenizer` y `AutoModelForCausalLM`).
- Soporte de sampling configurable: temperatura, top-p, penalizacion de repeticion y `no_repeat_ngram_size`.
- No se documenta soporte de tool calling, function calling, modo agente, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Experimentacion academica con modelos byte-level: util para estudiar como se comporta un LM causal de 0,1B sin tokenizador subword, comparando curvas de aprendizaje y errores frente a modelos con BPE.
- Prototipado rapido en entornos con recursos limitados: al ocupar 0,2 GB en safetensors y ~0,1B de parametros, puede cargarse en CPU o en GPU de gama baja para pruebas de pipeline de generacion.
- Generacion de texto en japones e ingles en aplicaciones de demostracion: la model card incluye un ejemplo de prompt en japones para preguntas de programacion, adecuado para validar la calidad del modelo en ambos idiomas.
- Investigacion sobre robustez a ruido y errores de codificacion: el enfoque byte-level permite alimentar secuencias arbitrarias de bytes y observar como el modelo maneja caracteres no ASCII o secuencias malformadas.
- Base para fine-tuning ligero: su tamano reducido y licencia MIT permiten adaptarlo con LoRA o fine-tuning completo en una unica GPU consumer para tareas especificas de generacion de texto.
- Evaluacion de infraestructura de despliegue: sirve como modelo de prueba para validar integraciones con Transformers, pipelines de inferencia y flujos de carga con `trust_remote_code=True` antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,2 GB en bfloat16 o float32 para los pesos; el consumo real depende de la longitud de secuencia y del contexto, que no esta documentado.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM libre; el modelo cabe con holgura en RTX 3060, RTX 4090, A100 y H100, aunque no aprovecha su capacidad.
- Cabe en GPU consumer y tambien en CPU: la model card incluye logica para seleccionar `cuda` o `cpu` y `bfloat16` o `float32` segun disponibilidad.
- Opciones de despliegue: Transformers con `trust_remote_code=True` es la via documentada. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el codigo personalizado puede requerir adaptaciones para esos motores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| minidora2-0.1b | ~0,1B | No disponible | en, ja | MIT | safetensors | Byte-level, requiere `trust_remote_code` |
| Modelos comparables de ~0,1B | No disponible | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa rigurosa con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Entrenamiento propietario y no divulgado: no hay informacion sobre datos, composicion, sesgos ni procesos de alineacion, lo que impide evaluar riesgos de sesgo o toxicidad.
- Riesgo de alucinacion: al ser un modelo de ~0,1B sin datos de evaluacion publicados, la fidelidad factual no esta verificada y es esperable que sea limitada.
- Longitud de contexto no documentada: no se conoce la ventana maxima efectiva, lo que complica su uso en tareas que requieran contexto largo.
- Cobertura idiomatica limitada: solo se declaran ingles y japones; el rendimiento en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: MIT permite uso comercial, pero el codigo personalizado cargado con `trust_remote_code=True` debe auditarse antes de ejecutarlo en produccion, ya que implica ejecutar codigo del repositorio.
- Despliegue: la dependencia de `trust_remote_code=True` y de una clase personalizada (`minidora2_1m`) puede limitar la compatibilidad con motores de inferencia optimizados y requerir trabajo adicional de integracion.
- Sin benchmarks ni descargas ni likes registrados en el Hub: el modelo no cuenta con validacion externa que respalde su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/summerAIO/minidora2-0.1b
