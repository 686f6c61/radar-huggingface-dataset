# netprojects/Muse-Glimmer-1.5-30B-Vision-MLX

## Resumen

Muse-Glimmer-1.5-30B-Vision-MLX es un complemento de vision (vision add-on) para los builds de texto de Muse Glimmer 1.5 30B en MLX, publicado por NetProjects. No es un modelo completo: contiene unicamente el codificador de vision que convierte imagenes en representaciones que el modelo de texto puede interpretar. El repositorio ocupa 1,7 GB y se descarga y carga de forma perezosa solo cuando se envia la primera imagen.

El modelo base es meta-models/Muse-Glimmer-1.5-30B-INT4, una cuantizacion INT4 del Muse Glimmer 1.5 30B de Meta Superintelligence Labs. Los pesos del codificador de vision proceden de esa release INT4 de Meta, con sus codigos de peso de 4 y 8 bits sin modificar, reempaquetados para MLX. El complemento esta disenado para funcionar junto a los builds de texto LayerFit TCQ de NetProjects (2-bit y 2.5-bit) en Apple Silicon mediante mlx-vlm.

Es relevante para desarrolladores que despliegan modelos multimodales en Mac con Apple Silicon y necesitan anadir entrada de imagen sin duplicar el coste de almacenamiento ni de memoria: el add-on solo se carga cuando hay una imagen en la peticion, y las conversaciones de texto siguen funcionando sin el.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de vision (vision encoder) para modelo multimodal; arquitectura interna no disponible |
| Parametros totales | No disponible (el repo de 1,7 GB contiene solo el codificador de vision; el modelo de texto asociado es de 30B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos con codigos de 4 y 8 bits heredados de la release INT4 de Meta; builds de texto asociados en 2-bit y 2.5-bit LayerFit TCQ |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0, con Usage Policy de Meta incluida en el repo |
| Formato de pesos | MLX (reempaquetado para Apple Silicon); libreria mlx, mlx-vlm |

## Arquitectura y entrenamiento

El repositorio contiene exclusivamente el codificador de vision de Muse Glimmer 1.5, la parte del modelo multimodal que transforma una imagen en una representacion legible por el modelo de texto. Los pesos son los del codificador de vision de la release INT4 oficial de Meta, con sus codigos de peso de 4 y 8 bits intactos, reempaquetados para el formato MLX. No se ha realizado reentrenamiento ni fine-tuning: es una conversion de formato y empaquetado.

El complemento se integra con los builds de texto de NetProjects, generados con su receta LayerFit (https://github.com/internet-projects/layerfit), que produce cuantizaciones TCQ de 2 y 2.5 bits. La carga es perezosa: el codificador se descarga y se mantiene en memoria solo tras la primera imagen y permanece hasta cerrar el modelo. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) del modelo original.

## Capacidades

- Entrada de imagen: convierte imagenes en representaciones para el modelo de texto asociado (pipeline declarado: image-feature-extraction).
- Generacion de texto y razonamiento: heredados del modelo de texto Muse Glimmer 1.5 30B al que acompana.
- Conversaciones multimodales: chats con y sin imagenes mediante el servidor de mlx-vlm.
- Carga perezosa del codificador: las conversaciones solo de texto no requieren el add-on.
- Ejecucion en Apple Silicon mediante MLX y mlx-vlm.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras modalidades: no disponible en la informacion proporcionada.

## Casos de uso

- Descripcion de imagenes en local en Mac: con mlx-vlm generate se envia una foto y un prompt ("What is in this picture?") y el modelo de texto asociado genera la respuesta; el codificador de vision solo se carga al recibir la primera imagen.
- Servidor multimodal para chat interno: `mlx_vlm server` expone un endpoint que atiende conversaciones con y sin imagenes, util para prototipos en equipos con Apple Silicon sin GPU dedicada.
- Analisis de capturas y documentos escaneados: el pipeline image-feature-extraction permite extraer caracteristicas de imagenes para tareas de clasificacion o recuperacion combinadas con el modelo de texto.
- Asistentes de accesibilidad: descripcion de contenido visual en tiempo real en un MacBook, aprovechando que el add-on ocupa solo 1,7 GB y se mantiene en memoria tras la primera carga.
- Evaluacion de modelos multimodales en investigacion: permite comparar el comportamiento del codificador de vision de Meta en cuantizacion INT4 frente a los builds LayerFit 2-bit y 2.5-bit en el mismo entorno MLX.
- Procesamiento offline de imagenes: tras `hf download`, el add-on queda disponible sin conexion para lotes de imagenes en pipelines locales.
- Integracion en aplicaciones macOS nativas: al ser MLX, puede embeberse en apps de Apple Silicon con requisitos de memoria moderados (10,5-12,0 GB pico con imagen segun el build de texto).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada (MacBook Pro M5 Max, 128 GB, chat corto en MLX-VLM):
  - Build de texto 2-bit LayerFit TCQ: 8,5 GB solo texto; 10,5 GB con imagen (9,2 GB en disco con el add-on).
  - Build de texto 2.5-bit LayerFit TCQ: 9,9 GB solo texto; 12,0 GB con imagen (10,8 GB en disco con el add-on).
- El add-on en si ocupa 1,7 GB en disco y se carga solo al recibir la primera imagen.
- GPU recomendadas: Apple Silicon (el autor reporta mediciones en MacBook Pro M5 Max); no se indican requisitos para GPU NVIDIA/AMD porque el formato es MLX.
- Cabe en GPU de consumo: si, en Mac con memoria unificada suficiente (el pico medido es de 10,5-12,0 GB).
- Opciones de despliegue: mlx-vlm (CLI `generate` y `server`), mlx-lm para los builds de texto sin vision; no aplica vLLM, llama.cpp, Ollama ni TGI por ser formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Vision-MLX (este) | Codificador de vision de 1,7 GB; texto 30B asociado | No disponible | Si (add-on) | Apache 2.0 | Hugging Face, MLX |
| Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text | 30B (texto) | No disponible | No (requiere este add-on) | Apache 2.0 | Hugging Face, MLX |
| Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit-text | 30B (texto) | No disponible | No (requiere este add-on) | Apache 2.0 | Hugging Face, MLX |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | 30B | No disponible | Si (release original) | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo ni de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un complemento, no un modelo autonomo: sin un build de texto compatible no genera respuestas.
- Solo funciona en Apple Silicon con MLX y mlx-vlm; no es portable a CUDA ni a otros runtimes sin conversion.
- La carga perezosa implica que la primera peticion con imagen descarga 1,7 GB si no se ha precargado con `hf download`.
- El codificador de vision conserva los codigos de 4 y 8 bits de la release INT4 de Meta; no se ha validado su calidad frente a la version sin cuantizar en la informacion disponible.
- Licencia Apache 2.0 con Usage Policy de Meta incluida; revisar las restricciones de uso de la policy antes de uso comercial.
- NetProjects no esta afiliado a Meta; el repositorio es un build de terceros.
- Riesgo de alucinacion, sesgos conocidos y limitaciones de idioma: no disponibles en la informacion proporcionada.
- Longitud de contexto y rendimiento real: no disponibles; no asumir cifras sin medir en el entorno objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Build de texto 2-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text
- Build de texto 2.5-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit-text
- Receta LayerFit: https://github.com/internet-projects/layerfit
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- NetProjects: https://netprojects.com/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
