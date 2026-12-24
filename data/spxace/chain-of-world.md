# SpXace/Chain-of-World

## Resumen

Chain-of-World (CoW) es un sistema de edicion de video que aplica las consecuencias fisicas de una edicion a lo largo de toda la escena: si se elimina un objeto, tambien desaparecen sus efectos secundarios (ondas, sombras, reflejos) mientras se preserva el resto del contenido. Lo desarrolla el equipo de SpXace y se publica como un par de checkpoints: un razonador fisico basado en un ajuste completo de Qwen3-VL-8B-Instruct y un LoRA de rango 32 para el transformer de difusion de video MiniMax H3 Ref2VA.

El sistema alcanza un 77,1 % de exito de edicion y una puntuacion de fisica de 0,810 sobre 140 casos de CoW-Bench, un benchmark publicado junto al modelo. Es relevante porque aborda un fallo habitual de los editores de video por difusion: la edicion local que ignora las dependencias fisicas globales de la escena.

El repositorio ocupa 17,8 GB, con pesos en safetensors (17,53 GB para el razonador y 310 MB para el LoRA del editor) y se distribuye bajo Apache 2.0 para el codigo, con los pesos sujetos a la licencia comunitaria de MiniMax H3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema de dos etapas: razonador multimodal (Qwen3-VL-8B-Instruct ajustado) + LoRA de rango 32 sobre transformer de difusion de video (MiniMax H3 Ref2VA) |
| Parametros totales | No disponible de forma agregada; el razonador parte de un modelo de 8B y el LoRA del editor ocupa 310 MB |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (codigo); pesos sujetos a la MiniMax H3 Community License Agreement |
| Formato de pesos | safetensors (`reasoner.safetensors`, `editor.safetensors`) |

## Arquitectura y entrenamiento

Chain-of-World separa el problema en dos componentes. El primero es un razonador fisico obtenido mediante ajuste completo de Qwen3-VL-8B-Instruct, que interpreta la instruccion de edicion y el video de entrada para derivar las consecuencias fisicas de la edicion. El segundo es un LoRA de rango 32 entrenado sobre el transformer de difusion de video de MiniMax H3 Ref2VA, que aplica la edicion en el espacio de difusion respetando esas consecuencias. La inferencia se orquesta con un script que carga el razonador como directorio de Transformers y el LoRA como pesos adicionales sobre el modelo base no Turbo de MiniMax H3 Ref2VA.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La innovacion destacada es el propio planteamiento chain-of-world: propagar las consecuencias fisicas de una edicion a traves de la escena en lugar de limitarse a la region editada.

## Capacidades

- Edicion de video guiada por instrucciones en lenguaje natural.
- Razonamiento fisico sobre escenas: propagation de consecuencias de una edicion (ondas, reflejos, sombras) a toda la escena.
- Preservacion de contenido no afectado por la edicion (por ejemplo, reflejos de juncos al eliminar un ave).
- Razonamiento multimodal sobre video de entrada mediante el razonador basado en Qwen3-VL-8B-Instruct.
- Generacion de video editado mediante difusion con el LoRA sobre MiniMax H3 Ref2VA.
- Salida opcional del prompt generado por el razonador (`--save-prompt`).
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Postproduccion de video de naturaleza: eliminar un animal o un objeto de una toma y regenerar automaticamente sus efectos fisicos (ondas, sombras) sin rehacer la escena completa.
- Limpieza de planos para publicidad: retirar elementos no deseados de una toma manteniendo coherencia fisica con el entorno.
- Edicion de video cientifico o divulgativo: anadir objetos como una canica rodando sobre una mesa y generar las interacciones fisicas correspondientes.
- Prototipado rapido de VFX: evaluar ediciones candidatas con el razonador antes de invertir en un render completo.
- Investigacion en generacion de video: utilizar CoW-Bench y el sistema como referencia para medir consistencia fisica en editores de video.
- Formacion y demostraciones: generar ejemplos didacticos donde la edicion respeta las leyes fisicas de la escena.
- Integracion en pipelines de edicion asistida: el razonador produce un prompt intermedio (`--save-prompt`) que puede revisarse o reutilizarse antes de la etapa de difusion.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| Exito de edicion | 77,1 % | CoW-Bench (140 casos) |
| Puntuacion de fisica | 0,810 | CoW-Bench (140 casos) |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones cuantitativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Los pesos en disco suman 17,53 GB (razonador) y 310 MB (LoRA del editor); el editor requiere ademas el modelo base MiniMax H3 Ref2VA completo.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el tamano del razonador (8B) y del modelo base de difusion sugiere requisitos superiores a los de una GPU de consumo tipica, pero no se confirma.
- Opciones de despliegue: no disponible; la model card solo documenta un script de inferencia (`inference.py`) con dependencias propias y descarga via `hf download`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el razonador es un modelo multimodal de 8B y puede producir consecuencias fisicas incorrectas.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: el codigo de Chain-of-World es Apache 2.0, pero los pesos quedan excluidos de esa licencia y el editor depende de MiniMax H3, sujeto a la MiniMax H3 Community License Agreement. Es necesario revisar esa licencia antes de un uso comercial.
- El editor requiere la version no Turbo de MiniMax H3 Ref2VA como modelo base.
- Repositorio con 0 descargas y 3 likes en el momento de la consulta; el ecosistema de uso es muy incipiente.
- El benchmark propio (CoW-Bench) esta publicado por el mismo equipo, por lo que las cifras no proceden de una evaluacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SpXace/Chain-of-World
- Codigo en GitHub: https://github.com/SpXace/Chain-of-World
- Ejemplos de video: https://github.com/SpXace/Chain-of-World#examples
- Script de inferencia: https://github.com/SpXace/Chain-of-World/blob/main/inference.py
- Dataset CoW-Bench: https://huggingface.co/datasets/SpXace/CoW-Bench
- Paper (arXiv 2612.26047): https://arxiv.org/abs/2612.26047
- Modelo base del razonador: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Modelo base del editor: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Submodelo Ref2VA: https://huggingface.co/MiniMaxAI/MiniMax-H3/tree/main/Ref2VA
- Licencia de MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
