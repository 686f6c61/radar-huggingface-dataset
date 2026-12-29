# teamsleeping/EMS-350M

## Resumen

EMS-350M es un adaptador LoRA de rango 8 entrenado sobre el modelo base LiquidAI/LFM2.5-350M-Base, desarrollado por teamsleeping dentro del proyecto Sleeping AI. Su proposito es la escritura creativa y narrativa: el adaptador especializa un modelo base pequeno de 350 millones de parametros para generar texto narrativo, manteniendo un coste de entrenamiento e inferencia muy bajo (3 millones de parametros entrenables en el LoRA).

El adaptador se distribuye en formato MLX, la biblioteca de Apple para ejecucion de modelos en silicio de la compania, lo que lo orienta a inferencia local en equipos Mac con chip Apple Silicon. Al derivar del modelo base LFM2.5 de Liquid AI, hereda la arquitectura y las condiciones de licencia LFM 1.0 de dicho modelo.

Es relevante ahora porque representa un ejemplo de adaptacion ligera (LoRA de bajo rango) sobre un modelo de 350M optimizado para hardware de consumo, aunque el propio autor indica que se trata de un checkpoint intermedio con el entrenamiento en curso (paso 4.000 de 75.412), por lo que su calidad final no esta consolidada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 8) sobre el modelo base LiquidAI/LFM2.5-350M-Base; la arquitectura del base no se detalla en la informacion disponible |
| Parametros totales | 350M en el modelo base; 3M parametros entrenables en el adaptador LoRA |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | LFM 1.0 (lfm1.0), etiquetada como "other" en Hugging Face |
| Formato de pesos | MLX (adaptador LoRA en ficheros raiz y checkpoints en `checkpoints/`); tamano del repo 0,1 GB |

## Arquitectura y entrenamiento

EMS-350M no es un modelo completo sino un adaptador LoRA de rango 8 con 3 millones de parametros entrenables acoplado al modelo base LiquidAI/LFM2.5-350M-Base. El adaptador se ha entrenado con la biblioteca MLX, orientada a Apple Silicon, y se guarda en el directorio raiz del repositorio, con checkpoints intermedios en la carpeta `checkpoints/`.

El entrenamiento esta en progreso: el autor indica que el checkpoint actual corresponde al paso 4.000 de un total previsto de 75.412. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas adicionales. Tampoco se detallan las caracteristicas arquitectonicas del modelo base LFM2.5-350M-Base (tipo de transformer, mecanismos de atencion, etc.) en la informacion disponible.

## Capacidades

- Generacion de texto orientada a escritura creativa y narrativa, segun la etiqueta `creative-writing` del autor.
- Especializacion por adaptador LoRA rango 8 sobre un base de 350M parametros.
- Ejecucion en MLX para entornos Apple Silicon.
- No se documentan capacidades de razonamiento, codigo, matematicas, vision, tool calling, function calling, agentes, modo thinking, audio ni multilingueismo en la informacion disponible.
- El repositorio declara el pipeline `text-generation`, por lo que la capacidad documentada es la generacion de texto autoregresiva.

## Casos de uso

- Escritura narrativa asistida en local: al ser un LoRA de 3M parametros sobre un base de 350M en MLX, puede ejecutarse en portatiles Mac para asistir en borradores de relatos o ficcion sin depender de la nube.
- Prototipado de personajes y dialogos: el adaptador especializado en escritura creativa permite generar lineas de dialogo de forma iterativa en un entorno de desarrollo local.
- Generacion de descripciones y ambientacion: util para producir pasajes descriptivos breves en proyectos de ficcion por su bajo coste de inferencia.
- Experimentacion con LoRA en MLX: sirve como referencia practica para desarrolladores que quieran reproducir un flujo de fine-tuning ligero sobre un base de 350M.
- Generacion de texto en dispositivos con memoria limitada: el tamano reducido del adaptador (0,1 GB de repo) facilita su despliegue junto al base en equipos de consumo.
- Integracion en pipelines de generacion de contenido creativo donde se requiera un modelo pequeno y local para tareas de redaccion breve.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB; debe cargarse junto con el modelo base de 350M parametros, cuyo peso completo no se detalla en la informacion disponible.
- Al estar en formato MLX, la ejecucion esta orientada a Apple Silicon (chips M1, M2, M3 y posteriores).
- Al ser un modelo de 350M parametros, cabe previsiblemente en GPUs de consumo y en memoria unificada de Mac, aunque no se especifican requisitos de VRAM concretos en la informacion disponible.
- Opciones de despliegue: MLX (biblioteca declarada en el repo). No se documentan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| teamsleeping/EMS-350M | 350M base + 3M LoRA | no disponible | LFM 1.0 | MLX | Adaptador de escritura creativa, checkpoint intermedio |
| LiquidAI/LFM2.5-350M-Base | 350M | no disponible | LFM 1.0 | no disponible | Modelo base sobre el que se entrena el adaptador |
| Alternativas de 350M | no disponible | no disponible | no disponible | no disponible | No se proporcionan otros modelos comparables en la informacion disponible |

## Limitaciones y advertencias

- Checkpoint intermedio: el entrenamiento esta en el paso 4.000 de 75.412, por lo que la calidad del adaptador no es la final y puede degradarse o cambiar en versiones posteriores.
- Licencia LFM 1.0: el modelo base impone sus condiciones; deben revisarse los terminos antes de cualquier uso comercial. El autor indica que los derechos del texto subyacente pertenecen a sus propietarios.
- Modelo base de 350M: la capacidad de razonamiento, coherencia a largo plazo y conocimiento factual es limitada por el tamano.
- Riesgo de alucinacion inherente a modelos de generacion de texto pequenos, agravado por la falta de datos de evaluacion.
- Solo se declara formato MLX, lo que restringe el despliegue fuera del ecosistema Apple Silicon salvo conversion manual no documentada.
- No se documentan idiomas soportados; no puede asumirse un rendimiento multilingue.
- No hay benchmarks publicados que respalden el rendimiento del adaptador.
- Descargas y likes en cero en el momento de la consulta, sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/teamsleeping/EMS-350M
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M-Base
- Proyecto Sleeping AI: https://www.sleeping-ai.com/
- Licencia LFM 1.0: fichero `LICENSE` en el repositorio del modelo base
