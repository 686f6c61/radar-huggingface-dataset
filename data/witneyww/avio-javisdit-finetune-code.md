# WitneyWW/AVIO-JavisDiT-finetune-code

## Resumen

AVIO-JavisDiT es un modelo de edicion audio-visual desarrollado por WitneyWW que permite anadir o eliminar objetos de forma conjunta en audio y video. Se trata de un ajuste fino (fine-tuning) del modelo generativo JavisDiT, construido sobre la arquitectura de difusion Wan2.1-T2V-1.3B para la parte visual y AudioLDM2 para la parte auditiva. El repositorio publica no solo los pesos, sino el codigo completo de entrenamiento, los scripts de ablacion y la cadena de evaluacion empleada.

El modelo resuelve la tarea de edicion conjunta audio-visual: dado un video con su pista de audio y una instruccion textual, anade o elimina un objeto y genera el audio correspondiente coherente con la modificacion visual. El ajuste se realizo sobre el conjunto de datos AVIOBench, con 24.444 pares de entrenamiento, 1.389 de validacion y 1.425 de prueba, y el checkpoint final corresponde a la epoca 19 (paso 61.100) del run `text_both_film_adalnsum_0904_fpsfix_refwarm100k`.

Es relevante porque aborda un problema poco cubierto en la literatura: la coherencia entre la edicion visual y la edicion de audio en un mismo pipeline, con un protocolo de inferencia reproducible y una evaluacion completa que incluye estudios humanos ciegos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion conjunta audio-video (JavisDiT sobre Wan2.1-T2V-1.3B y AudioLDM2) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (repo de 182,4 GB con codigo y latentes pre-extraidos) |

## Arquitectura y entrenamiento

El modelo parte de JavisDiT (commit `b505b37`), una arquitectura de difusion que integra un backbone de video Wan2.1-T2V-1.3B y el modelo de audio AudioLDM2, con un adaptador de texto/PE (`pe_adapter.py`). Las modificaciones propias del ajuste fino anaden condicionamiento de la fuente mediante `adaln_sum` y `src_attn` (atencion cruzada), implementadas en `javisdit/models/wan/modules/model.py` y `attention.py`. El modelo aprende a condicionar la generacion en el primer fotograma de referencia (anchor) para tareas de adicion y a prescindir de el para tareas de eliminacion.

El entrenamiento se realizo en 4 GPU H100 con distintos runs de ablacion. El run final emplea un anclaje de referencia (reference anchor) con probabilidad annealed a lo largo de 100.000 pasos. Otros runs exploran: sin ancla de referencia ni curriculum, inyeccion de la fuente por atencion cruzada en lugar de `adaln_sum`, probabilidad constante 0,5 del ancla, y entrenamiento solo de eliminacion. La extraccion de latentes VAE (audio y video, fuente y objetivo) cubre los 27.258 pares del split `0904 fpsfix`. La seleccion de checkpoints se hizo mediante puntuacion pareada sobre validacion.

## Capacidades

- Edicion audio-visual de adicion de objetos: anade un objeto especificado por texto y genera el audio coherente.
- Edicion audio-visual de eliminacion de objetos: elimina un objeto y ajusta la pista de audio para eliminar su contribucion sonora.
- Condicionamiento por primer fotograma de referencia (anchor) en tareas de adicion.
- Generacion de video a partir de latentes pre-extraidos y prompts textuales.
- Generacion de audio sincronizado con la modificacion visual.
- Soporte de protocolo de inferencia reproducible: 50 pasos Euler, `cfg-scale 1.0`, semilla por entrada.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Edicion de video para postproduccion: eliminar un objeto no deseado (por ejemplo, un coche o una persona) y regenerar el audio ambiente coherente sin tener que grabar de nuevo la pista sonora.
- Creacion de contenido publicitario: anadir un producto a una escena existente y generar el sonido asociado (impacto, apertura, etc.) de forma sincronizada.
- Simulacion y prototipado audiovisual: generar variantes de una escena anadiendo o quitando elementos antes de rodar, con audio de referencia para validar el concepto.
- Investigacion en generacion audio-visual conjunta: el repositorio incluye scripts de ablacion, baselines y estudios humanos, lo que permite reproducir y comparar metodos.
- Evaluacion de modelos de difusion audio-visual: la cadena de evaluacion y los manifiestos permiten puntuar checkpoints propios contra el protocolo del paper.
- Limpieza de archivos audiovisuales: eliminar objetos transitorios (marcas, reflejos, objetos de utileria) y ajustar el audio para mantener la coherencia perceptiva.
- Generacion de datasets sinteticos: usar el pipeline de curacion (LangGraph: caption, objeto, SAM3, inpainting, SAM-Audio, quality gates) para producir pares de edicion etiquetados.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. El repositorio incluye tablas de ablacion (`ablations/ablation/0924_final.md`, `tab_ablation_0924.tex`), scripts de baselines y resultados de estudios humanos ciegos, pero los valores concretos no aparecen en la informacion proporcionada.

## Requisitos de hardware

- Entrenamiento: 4 GPU H100 (2 nodos con 2 GPU cada uno) segun los launchers Slurm del repositorio.
- Inferencia: no se especifica VRAM estimada en la informacion disponible. El backbone base Wan2.1-T2V-1.3B y AudioLDM2 sugieren requisitos de GPU de gama alta, pero no hay datos confirmados.
- GPU recomendadas: H100 para entrenamiento; para inferencia no disponible.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: scripts de inferencia propios (`scripts/inference_edit_config.py`) y launchers Slurm; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AVIO-JavisDiT | no disponible | no disponible | Edicion audio-visual conjunta | Apache-2.0 | Hugging Face (repo de codigo y pesos) |
| JavisDiT (upstream) | no disponible | no disponible | Generacion audio-visual | no disponible | GitHub JavisVerse |
| Wan2.1-T2V-1.3B | 1,3B | no disponible | Generacion texto-a-video | no disponible | Hugging Face |
| AudioLDM2 | no disponible | no disponible | Generacion texto-a-audio | no disponible | Hugging Face |

La comparativa se limita a los componentes base citados en el repositorio; no hay datos de rendimiento comparativo en la informacion disponible.

## Limitaciones y advertencias

- Es un snapshot de investigacion, no un paquete: los scripts conservan rutas absolutas y configuracion Slurm del cluster original y deben editarse antes de ejecutarse en otro entorno.
- Los pesos base (`JavisDiT-v1.0-jav`, `Wan2.1-T2V-1.3B`, `audioldm2`) deben descargarse por separado; no estan incluidos en el repo.
- Los pesos preentrenados del pipeline de curacion no estan incluidos.
- El valor de `WANDB_API_KEY` fue eliminado del snapshot.
- Los pasos de entrenamiento no son comparables entre runs con distinto numero de GPU (el run `noref` uso 2 GPU); hay que comparar por epoca.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben verificarse las licencias de los componentes base (Wan2.1, AudioLDM2, JavisDiT) antes de produccion.
- El repositorio ocupa 182,4 GB, lo que supone un coste de almacenamiento y descarga considerable.

## Enlaces

- Hugging Face: https://huggingface.co/WitneyWW/AVIO-JavisDiT-finetune-code
- Dataset AVIOBench: https://huggingface.co/datasets/WitneyWW/AVIOBench
- Checkpoints: https://huggingface.co/WitneyWW/javisdit-0904-fpsfix-ckpts
- Codigo publico recortado: https://github.com/wx83/Audiovisual-Joint-Addition-and-Removal
- JavisDiT upstream: https://github.com/JavisVerse/JavisDiT
