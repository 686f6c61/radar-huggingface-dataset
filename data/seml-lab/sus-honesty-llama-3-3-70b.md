# SEML-Lab/sus-honesty-llama-3.3-70b

## Resumen

SEML-Lab/sus-honesty-llama-3.3-70b es un conjunto de intervenciones de activation steering diseñadas para aumentar la honestidad de meta-llama/Llama-3.3-70B-Instruct, publicado por el laboratorio SEML-Lab. No es un modelo entrenado desde cero, sino un conjunto de artefactos de steering (vectores de direccion y configuraciones) que se aplican mediante hooks sobre el modelo base de 70.000 millones de parametros para modular su comportamiento en tiempo de inferencia. El repositorio acompania al articulo *Reliable Activation Steering under Sampling* (arXiv:2612.27282) e incluye tres variantes de checkpoints de steering: RLOO, GRPO y GSPO, cada una con su fichero `steering.safetensors` y su `config.json`.

El modelo base es Llama-3.3-70B-Instruct, un transformer denso de 70.000 millones de parametros con ventana de contexto de 128.000 tokens y licencia Llama 3.3 Community License. Las intervenciones propuestas se centran en el rasgo "honesty" (honestidad), es decir, reducir respuestas deshonestas o evasivas mediante la suma de un vector de direccion en las activaciones internas durante la generacion.

Es relevante ahora porque propone una via ligera para el control de comportamiento (steering) sin reentrenar el modelo y con evaluacion bajo muestreo (sampling), abordando el problema de la fiabilidad de estas intervenciones cuando la decodificacion es estocastica. El tamano del repositorio es de 0,0 GB, lo que sugiere que los ficheros de steering son pequenos y que el modelo base no se redistribuye aqui.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Llama-3.3-70B-Instruct) con intervenciones de activation steering |
| Parametros totales | 70.000 millones (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | MIT (repositorio de steering); el uso del modelo base queda sujeto a la Llama 3.3 Community License |
| Formato de pesos | safetensors (vectores de steering en `steering.safetensors` mas `config.json`) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo nuevo sino tres conjuntos de vectores de steering entrenados con algoritmos de refuerzo sin critico: RLOO, GRPO y GSPO. Cada carpeta (`rloo`, `grpo`, `gspo`) contiene el fichero `steering.safetensors` con los vectores de intervencion y un `config.json` con los hiperparametros. Las intervenciones se aplican mediante hooks en las capas internas del transofrmer base, desplazando las activaciones en la direccion asociada al rasgo de honestidad durante la decodificacion.

El articulo *Reliable Activation Steering under Sampling* (Sakalyan, Herbster, Tosato, Gidel y Schwinn, 2026, arXiv:2612.27282) introduce el metodo SUS, orientado a que el steering sea fiable cuando la generacion usa muestreo estocastico (temperatura, top-p, etc.), no solo en decodificacion greedy. No se proporcionan en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset, RLHF/DPO ni detalles de la arquitectura de recompensa.

## Capacidades

- Generacion de texto y razonamiento heredados de Llama-3.3-70B-Instruct, con el sesgo adicional hacia respuestas mas honestas aportado por el steering.
- Reduccion de respuestas evasivas o deshonestas mediante la intervencion de activacion (según el rasgo objetivo del repositorio).
- Tres variantes de steering seleccionables (`rloo`, `grpo`, `gspo`) para ajustar el comportamiento según el metodo de entrenamiento.
- Integracion mediante hooks de PyTorch sobre el modelo base; requiere el repositorio `SEML-Lab/sus`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (depende del modelo base).
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada (depende del modelo base).
- Modo de pensamiento (thinking mode), vision o audio: no disponible.

## Casos de uso

- **Moderacion y verificacion de respuestas**: aplicar el steering sobre Llama-3.3-70B-Instruct para reducir la probabilidad de respuestas evasivas o poco sinceras en sistemas de QA, midiendo el efecto con el protocolo de evaluacion del articulo SUS.
- **Generacion de informes tecnicos**: usar los vectores de honestidad para que el modelo senale incertidumbre en lugar de inventar detalles en tareas de resumen y documentacion.
- **Investigacion en interpretabilidad**: emplear los tres checkpoints (`rloo`, `grpo`, `gspo`) para comparar el efecto de distintos algoritmos de RL en la direccion de steering aprendida.
- **Evaluacion de fiabilidad bajo muestreo**: replicar los experimentos del articulo para validar como cambia la honestidad con temperatura y top-p, util en pipelines de generacion estocastica.
- **Pipelines de agentes con control de comportamiento**: integrar los hooks de steering en un agente basado en Llama-3.3-70B-Instruct para reforzar la honestidad en multi-turno, aprovechando los 128.000 tokens de contexto del modelo base.
- **Ajuste fino de sistemas productivos**: aplicar el steering como capa opcional sin reentrenar el modelo, permitiendo activar o desactivar la intervencion segun el caso de uso.
- **Validacion academica de metodos de steering**: usar los ficheros `steering.safetensors` y `config.json` como referencia reproducible para comparar SUS con otras tecnicas de control de activaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El articulo asociado (arXiv:2612.27282) podria contenerlos, pero no se proporcionan cifras en el material disponible; no se inventan numeros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia del modelo base de 70.000 millones de parametros, la inferencia en precision completa requeriria mas de 140 GB de VRAM; en cuantizacion de 4 bits rondaria los 35-40 GB, pero estos valores no son datos oficiales del repositorio.
- GPU recomendadas: no disponible en la informacion proporcionada. Para el modelo base completo se suelen requerir A100/H100 de 80 GB o configuraciones multi-GPU.
- Consumer GPU: no disponible; con el modelo base de 70B a 4 bits podria caber en GPUs con 48 GB o mas, pero no se confirma en la informacion.
- Opciones de despliegue: el repositorio proporciona un flujo con `uv sync`, hooks de PyTorch y las funciones `load_model`, `load_steering`, `use_hooks` y `generate` del paquete `steering`. No se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SEML-Lab/sus-honesty-llama-3.3-70b | 70B (base) + vectores de steering | 128.000 (base) | Activation steering para honestidad | MIT (steering); Llama 3.3 Community License (base) | Hugging Face, 0 descargas, 0 likes |
| meta-llama/Llama-3.3-70B-Instruct | 70B | 128.000 | Modelo base instruct | Llama 3.3 Community License | Hugging Face (oficial) |
| Otras tecnicas de steering o control de comportamiento sobre Llama 3.3 | no disponible | no disponible | Activation steering / prompting | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La informacion disponible no documenta sesgos conocidos del steering ni efectos secundarios sobre capacidades del modelo base.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el objetivo del steering es precisamente reducir deshonestidad, pero no se aportan metricas.
- Efecto potencial sobre otras capacidades (razonamiento, codigo, multilingue) no evaluado en la informacion disponible.
- El repositorio solo distribuye los vectores de steering y sus configuraciones, no los pesos del modelo base; es necesario descargar meta-llama/Llama-3.3-70B-Instruct por separado y cumplir su licencia.
- La licencia MIT del repositorio no exime del cumplimiento de la Llama 3.3 Community License para el uso del modelo base.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-10; madurez y soporte de la comunidad no verificables.
- La integracion requiere ejecutar hooks sobre el modelo en PyTorch, lo que anade complejidad frente a un despliegue estandar.
- No se especifican idiomas soportados ni tipos de cuantizacion compatibles con el steering.

## Enlaces

- Hugging Face: https://huggingface.co/SEML-Lab/sus-honesty-llama-3.3-70b
- Repositorio GitHub: https://github.com/SEML-Lab/sus
- Pagina del proyecto: https://seml-lab.github.io/sus-project-page/
- Articulo arXiv: https://arxiv.org/abs/2612.27282
- Modelo base: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
