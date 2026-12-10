# Tonic/halo-kernel-w-sft-luciole1b

## Resumen

Halo-kernel-w-sft-luciole1b es un adaptador LoRA de ajuste supervisado (SFT) entrenado sobre el modelo base OpenLLM-France/Luciole-1B-Instruct-1.1, un transformer de 1.000 millones de parametros especializado en frances. Lo desarrolla el usuario Tonic como participacion en la White Circle Halo Competition (pista ft-hf, fecha limite el 10 de diciembre de 2026), con Josephrp como lider de equipo y entrenamiento realizado en una RTX 4090 de Daytona.

El adaptador esta orientado a una tarea muy concreta: la escritura de kernels (kernel-writer), es decir, la generacion de codigo de bajo nivel para GPUs a partir de trayectorias verificadas. Se entreno con r=64, learning rate 1e-4 y una epoca sobre 1955 filas verificadas del dataset Tonic/halo-kernel-traj-v2/sft.jsonl, manteniendo el modelo base en bf16.

Su relevancia es acotada y experimental: no es un modelo de proposito general, sino un artefacto de competicion que demuestra como un modelo pequeno (1B) puede especializarse mediante LoRA en una tarea tecnica de nicho con un volumen de datos reducido. El repositorio pesa 0,1 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base Luciole-1B-Instruct-1.1) con adaptador LoRA (r=64) |
| Parametros totales | 1.000 millones en el modelo base; el adaptador LoRA anade un numero no disponible de parametros entrenables |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible en la model card; el modelo base Luciole esta orientado al frances |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 aplicado sobre OpenLLM-France/Luciole-1B-Instruct-1.1, un transformer decoder-only de 1.000 millones de parametros. El entrenamiento se realizo con el script scripts/training/sft.py del proyecto Halo, con learning rate 1e-4, una sola epoca y el modelo base congelado en bf16. El conjunto de entrenamiento consta de 1955 filas verificadas extraidas de Tonic/halo-kernel-traj-v2/sft.jsonl, lo que constituye un volumen muy reducido y altamente especializado.

No se documentan en la informacion disponible detalles sobre la composicion del dataset, el uso de RLHF/DPO, tecnicas de decodificacion especulativa ni innovaciones de atencion. La unica innovacion reseñable es el propio enfoque: especializar un modelo pequeno mediante LoRA en la escritura de kernels para una competicion concreta, en lugar de entrenar un modelo desde cero.

## Capacidades

- Generacion de codigo de bajo nivel orientada a kernels (kernel-writer), la tarea para la que fue ajustado.
- Generacion de texto y razonamiento general heredados del modelo base Luciole-1B-Instruct-1.1.
- Capacidad de seguir instrucciones en formato conversacional, segun el modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el ajuste se limita a una tarea de generacion de kernels.
- Capacidades multilingues: no disponibles en la model card; el modelo base esta orientado al frances.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Generacion asistida de kernels GPU: el adaptador se usaria para proponer implementaciones de kernels a partir de una descripcion o de una trayectoria de referencia, aprovechando el ajuste sobre trayectorias verificadas de la competicion.
- Prototipado rapido en entornos de investigacion: dado su tamano (1B) y su licencia Apache 2.0, sirve para experimentar con generacion de codigo de bajo nivel en una sola GPU consumer.
- Evaluacion de tecnicas de SFT con LoRA: el repositorio documenta hiperparametros concretos (r=64, lr 1e-4, 1 epoca, bf16), lo que lo convierte en una referencia reproducible para estudiar el efecto de un ajuste ligero sobre un modelo pequeno.
- Base para experimentos de competicion: util como punto de partida para participantes de la White Circle Halo Competition que quieran comparar estrategias de ajuste sobre el mismo modelo base.
- Filtrado y revision de codigo de kernels: puede emplearse como generador de candidatos que luego se validan con tests, integrándolo en un pipeline de verificacion automatica.
- Docencia y demos sobre especializacion de modelos: por su reducido tamano y su naturaleza de adaptador, es adecuado para ilustrar como un LoRA cambia el comportamiento de un modelo base en una tarea concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo base de 1B en bf16 se situa en torno a 2-3 GB, y en cuantizacion de 4 bits en torno a 1 GB, estimaciones orientativas no confirmadas por el autor.
- GPU recomendadas: el entrenamiento se realizo en una RTX 4090; la inferencia de un modelo de 1B es viable en GPUs consumer de gama media.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 6-8 GB o mas, aunque el dato no esta confirmado en la model card.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base OpenLLM-France/Luciole-1B-Instruct-1.1 con la libreria peft/transformers; el soporte en vLLM, llama.cpp, Ollama o TGI no esta documentado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tonic/halo-kernel-w-sft-luciole1b | 1B (base) + LoRA r=64 | no disponible | apache-2.0 | Hugging Face (adaptador PEFT) |
| OpenLLM-France/Luciole-1B-Instruct-1.1 | 1B | no disponible | no disponible en la informacion | Hugging Face (modelo base) |
| Alternativas de generacion de codigo de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de comparaciones publicadas que permitan contrastar este adaptador con alternativas de la misma categoria.

## Limitaciones y advertencias

- El ajuste se realizo sobre solo 1955 filas, un volumen muy reducido que limita la generalizacion fuera de la distribucion de la competicion.
- El modelo esta especializado en escritura de kernels; su comportamiento en tareas generales puede degradarse respecto al modelo base.
- Riesgo de alucinacion en la generacion de codigo: los kernels propuestos deben validarse con tests y revision manual antes de usarse en produccion.
- No hay informacion sobre sesgos conocidos ni sobre evaluaciones de seguridad.
- La model card no documenta los idiomas soportados; el modelo base esta orientado al frances, por lo que el rendimiento en castellano no esta garantizado.
- La longitud de contexto no esta disponible, lo que impide planificar usos con documentos largos.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia del modelo base antes de un uso comercial.
- Es un artefacto de competicion sin adopcion (0 descargas, 1 like) ni validacion externa; no debe tratarse como un modelo listo para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/halo-kernel-w-sft-luciole1b
- Modelo base: https://huggingface.co/OpenLLM-France/Luciole-1B-Instruct-1.1
- Dataset de entrenamiento: https://huggingface.co/datasets/Tonic/halo-kernel-traj-v2
- Resultados de busqueda web: no se han encontrado enlaces relevantes al modelo, al proyecto Halo ni a la White Circle Halo Competition; los resultados disponibles corresponden a entidades no relacionadas (Tonic App, agua tonica).
