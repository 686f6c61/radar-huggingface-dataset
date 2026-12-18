# Scarbote/unpaired-text-to-image

## Resumen

`Scarbote/unpaired-text-to-image` es un proyecto de investigacion academica que implementa un pipeline de generacion texto-a-imagen entrenado sin pares anotados (unpaired), es decir, sin correspondencias directas texto-imagen durante el entrenamiento. Lo desarrolla el usuario Scarbote como trabajo del curso Gen AI del MSc2 AI de ECE Paris, y los pesos se publican en Hugging Face como `state_dict` de PyTorch que deben cargarse con las clases definidas en el repositorio GitHub asociado (`PhilV1tt/unpaired-text-to-image`).

El sistema combina dos codificadores de tipo JEPA (Joint Embedding Predictive Architecture), uno de texto y otro de imagen, con un modelo de difusion U-Net de 64 canales que genera las imagenes a partir de las representaciones alineadas. El entrenamiento se realiza sobre el dataset sintetico MPI3D-real (Gondal et al., NeurIPS 2019), que contiene imagenes de objetos 3D con atributos controlados, lo que permite evaluar la fidelidad de la generacion atributo a atributo.

Es relevante ahora porque explora una linea de investigacion activa: eliminar la dependencia de pares texto-imagen masivos mediante espacios latentes compartidos y objetivos predictivos, un enfoque alternativo a los modelos de difusion condicionados por texto tipo CLIP o T5. El repositorio ocupa 2,2 GB y esta etiquetado para el idioma frances (`fr`), con licencia no disponible en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificadores JEPA (texto e imagen) + U-Net de difusion (64 canales) + clasificador de atributos auxiliar |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `state_dict` PyTorch de precision completa) |
| Idiomas soportados | frances (`fr`) |
| Licencia | no disponible |
| Formato de pesos | `state_dict` PyTorch (`.pt`) |

Adicionalmente, el repositorio contiene cuatro ficheros de pesos: `text_jepa_1.pt` (codificador de texto, `text_jepa.Encoder()`, 100 000 pasos, semilla 1), `image_jepa.pt` (codificador de imagen, `image_jepa.Encoder()`, 100 000 pasos), `diffusion_64.pt` (U-Net de difusion, `diffusion.UNet(64)`, 200 000 pasos, 64 canales, sin media movil de pesos) y `classifier.pt` (clasificador de atributos para evaluacion, 50 000 pasos).

## Arquitectura y entrenamiento

La arquitectura se compone de tres modulos principales. En primer lugar, dos codificadores JEPA que proyectan texto e imagen a un espacio latente compartido sin necesidad de pares supervisados: el objetivo de entrenamiento es predecir representaciones en lugar de reconstruir pixeles o tokens, lo que permite alinear modalidades de forma no supervisada. En segundo lugar, un U-Net de difusion de 64 canales que actua como generador condicionado por la representacion de texto. En tercer lugar, un clasificador de atributos entrenado de forma independiente que se emplea unicamente para medir la fidelidad de las imagenes generadas respecto a los atributos descritos.

El entrenamiento se realiza sobre MPI3D-real (Gondal et al., NeurIPS 2019), un dataset sintetico de imagenes 3D con atributos controlados (forma, color, tamano, posicion, etc.) y licencia CC BY 4.0. Los codificadores se entrenan 100 000 pasos cada uno, el U-Net de difusion 200 000 pasos y el clasificador 50 000 pasos. No se especifica en la informacion disponible el numero total de tokens ni si se aplicaron tecnicas de RLHF o DPO, algo poco habitual en modelos de generacion de imagen.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales en frances, condicionada por un espacio latente alineado sin pares anotados.
- Aprendizaje no supervisado de alineacion texto-imagen mediante objetivos predictivos tipo JEPA.
- Evaluacion cuantitativa de fidelidad de atributos mediante un clasificador auxiliar (`classifier.pt`).
- Generacion con guiado (guidance) configurable: los resultados reportados usan guidance 2.
- Capacidad de generalizacion a configuraciones no vistas durante el entrenamiento (65 configuraciones de test).
- Soporte de generacion por lotes (`--n` configurable en el script `generate.py`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada ni audio.

## Casos de uso

- Investigacion academica en generacion texto-a-imagen sin supervisión pareada: el modelo sirve como banco de pruebas reproducible para comparar objetivos JEPA frente a enfoques contrastivos tipo CLIP, dado que el repositorio incluye el codigo de entrenamiento y evaluacion.
- Generacion controlada de objetos 3D sinteticos: sobre MPI3D-real, el modelo permite generar imagenes con atributos especificos (forma, color, tamano) descritos en frances, util para aumentar datasets de vision con configuraciones novedosas.
- Validacion de metricas de fidelidad atributo-a-atributo: el clasificador `classifier.pt` permite medir de forma automatica si las imagenes generadas respetan los cinco atributos descritos, con un 87,3 % de acierto reportado sobre 260 imagenes.
- Docencia y formacion en modelos generativos: el pipeline es lo bastante compacto (2,2 GB de pesos, U-Net de 64 canales) para ejecutarse en entornos de laboratorio y mostrar de forma transparente las etapas de codificacion JEPA y difusion.
- Prototipado de alineacion multimodal sin datos pareados: equipos que quieran explorar alternativas a los datasets masivos de pares texto-imagen pueden reutilizar los codificadores JEPA como base para nuevos dominios.
- Experimentos de evaluacion de generalizacion: las 65 configuraciones de test no vistas permiten estudiar el comportamiento del modelo fuera de la distribucion de entrenamiento, con una tasa de emparejamiento del 95,9 ± 0,5 % en configuraciones no ancladas.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los reportados por el autor en la model card:

| Metrica | Resultado | Condiciones |
|---|---|---|
| Emparejamiento de configuraciones no ancladas | 95,9 ± 0,5 % | 18 anclas, 20 muestreos, 65 configuraciones de test no vistas |
| Fidelidad de los cinco atributos en imagenes generadas | 87,3 % | 260 imagenes, guidance 2, evaluado con `classifier.pt` |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, FID, CLIPScore) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 2,2 GB en disco y el U-Net de difusion tiene 64 canales, lo que sugiere un modelo de tamano moderado apto para GPU de consumo, aunque no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible. Por el tamano del repo y la naturaleza del U-Net, es plausible que funcione en GPUs de consumo tipo RTX 3060 o superiores, pero el autor no lo documenta.
- Cabe en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: carga directa con PyTorch mediante las clases del repositorio (`text_jepa.Encoder()`, `image_jepa.Encoder()`, `diffusion.UNet(64)`) y el script `generate.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. Los modelos de generacion texto-a-imagen habituales (Stable Diffusion, DALL-E, Imagen) no son directamente comparables porque este proyecto opera sobre un dataset sintetico de atributos controlados y con un objetivo de entrenamiento sin pares, y no se han publicado metricas comunes (FID, CLIPScore) que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Scarbote/unpaired-text-to-image | no disponible | no disponible | no disponible | Hugging Face (2,2 GB) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente sobre MPI3D-real, un dataset sintetico de objetos 3D con atributos controlados; no generaliza a imagenes naturales ni a dominios fuera de esa distribucion.
- El idioma soportado es unicamente frances (`fr`); no se documenta soporte multilingue.
- La licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de cualquier uso en produccion.
- Los pesos son `state_dict` de PyTorch que requieren cargarse con las clases del repositorio GitHub; no son compatibles directamente con pipelines de difusion estandar ni con formatos GGUF o safetensors.
- El U-Net de difusion se entreno sin media movil de pesos (EMA), lo que puede afectar a la estabilidad de la generacion respecto a implementaciones con EMA.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible; al tratarse de un dataset sintetico, los sesgos estan acotados a las distribuciones de atributos de MPI3D-real.
- El proyecto es un trabajo de curso academico (MSc2 AI, ECE Paris); no hay garantia de mantenimiento ni soporte a largo plazo.
- Los resultados de fidelidad (87,3 %) se miden con un clasificador propio (`classifier.pt`) que tambien fue entrenado por el autor, por lo que la evaluacion no es completamente independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Scarbote/unpaired-text-to-image
- Repositorio GitHub del proyecto: https://github.com/PhilV1tt/unpaired-text-to-image
- Dataset MPI3D (Gondal et al., NeurIPS 2019): https://github.com/rr-learning/disentanglement_dataset
- Dataset en Hugging Face: https://huggingface.co/datasets/waleedgondal/mpi3d
