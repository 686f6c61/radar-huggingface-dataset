# yoon57296/idol-fewstep

## Resumen

Idol few-step es un conjunto de dos modelos "estudiante" destilados a partir del transformer de difusion (DiT) de speridlabs/idol, un modelo que convierte una unica fotografia en una representacion 3D mediante gaussian splatting. El autor, yoon57296, publica dos variantes que reducen el coste de inferencia de forma sustancial: una de 5 pasos y otra de 10 pasos, ambas con una sola evaluacion por paso, frente a los 50 pasos con dos evaluaciones (guidance) del modelo original.

La innovacion principal es que la guia (classifier-free guidance) se ha incorporado en los propios pesos del estudiante, de modo que no hace falta duplicar el coste de cada paso. Segun las mediciones del autor en una RTX 5060 Ti de 16 GB, el estudiante de 5 pasos tarda 5,2 s frente a los 65,4 s del original, un aceleracion de 12,7x, con una degradacion de calidad moderada (LPIPS 0,094 frente a 0 del original). El de 10 pasos tarda 8,9 s (7,4x) con LPIPS 0,063.

El modelo solo sustituye el DiT: el resto del pipeline de Idol se descarga del repositorio original, y cada usuario debe solicitar por su cuenta los pesos de DINOv3 ViT-H+/16 a Meta. La licencia es Apache-2.0, aunque el uso de DINOv3 esta sujeto a su propia licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) destilado, integrado en el pipeline de image-to-3D con gaussian splatting de speridlabs/idol |
| Parametros totales | no disponible (el fichero de pesos del DiT ocupa 0,78 GB por variante) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo imagen-a-3D, no de texto) |
| Tipos de cuantizacion | no disponible para los estudiantes; el autor menciona INT8 aplicado al modelo original como referencia comparativa |
| Idiomas soportados | no disponible (la model card no declara idiomas; el informe completo esta en coreano) |
| Licencia | Apache-2.0 (pesos DiT); DINOv3 sujeto a DINOv3 License |
| Formato de pesos | safetensors |
| Pasos de inferencia | 5 (k5) o 10 (k10), una evaluacion por paso, cfg_strength 0, rescale_t 3.0 |
| Tamano del repositorio | 1,6 GB (dos ficheros de 0,78 GB) |

## Arquitectura y entrenamiento

El modelo base, speridlabs/idol, es un pipeline de image-to-3D que combina un codificador de imagenes DINOv3 ViT-H+/16 con un diffusion transformer que predice gaussianas 3D. Los estudiantes publicados aqui reemplazan unicamente el DiT; el resto de componentes (codificador, decodificador de gaussianas, etc.) se toma del repositorio original de Speridlabs.

El entrenamiento emplea destilacion de trayectoria: se almacenaron una vez las trayectorias de 50 pasos del modelo original y el estudiante aprendio la velocidad media a lo largo de cada decimo (o quinto) de trayectoria. El conjunto de datos consta de 1.053 trayectorias (4 de ellas para validacion), cada una partiendo de su propio ruido inicial, generadas a partir de 999 imagenes sintetizadas con FLUX.2 [klein] 4B y 54 imagenes de demostracion del SDK de Idol. El estudiante de 10 pasos se inicializo desde los pesos de Idol y se entreno durante 5.000 iteraciones; el de 5 pasos partio del estudiante de 10 pasos y se entreno 4.000 iteraciones. Optimizador AdamW con tasa de aprendizaje 1e-5.

La innovacion clave es la incorporacion de la guia en los pesos, lo que elimina la segunda evaluacion por paso del modelo original y permite que 5 o 10 pasos de Euler con cfg_strength 0 reproduzcan razonablemente el resultado de 50 pasos con guidance. Otros numeros de pasos no funcionan bien segun el autor.

## Capacidades

- Generacion de mallas/representaciones 3D con gaussian splatting a partir de una unica imagen (image-to-3D).
- Inferencia en 5 o 10 pasos de Euler con una sola evaluacion por paso (sin classifier-free guidance explicita).
- Prediccion de camara y renderizado desde multiples direcciones (el autor evalua con 8 direcciones).
- Aceleracion de 12,7x (5 pasos) y 7,4x (10 pasos) frente al original de 50 pasos en hardware consumer.
- Compatibilidad con el ecosistema de Idol: el fichero se carga en el DiT de Idol y se usa con los scripts del repositorio Orbit.
- No soporta tool calling, agentes, texto ni vision mas alla del codificador DINOv3; es un modelo puramente de generacion 3D.

## Casos de uso

- Prototipado rapido de assets 3D: un artista sube una foto de un objeto y obtiene una representacion 3D en 5,2 s en una RTX 5060 Ti, lo que permite iterar decenas de variantes en minutos durante la fase conceptual.
- Generacion de assets para videojuegos o realidad aumentada: el estudiante de 10 pasos ofrece un equilibrio calidad/velocidad (8,9 s, LPIPS 0,063) adecuado para pipelines por lotes donde se prioriza el volumen sobre la fidelidad absoluta.
- Previsualizacion en herramientas de diseno: al caber en una GPU consumer de 16 GB, se puede integrar en un plugin de escritorio que convierta fotos de producto en vistas 3D preliminares sin infraestructura cloud.
- Investigacion en destilacion de modelos generativos: el repositorio Orbit incluye el informe, las mediciones y los scripts, lo que lo convierte en un caso de estudio reproducible de destilacion de trayectoria con guia incorporada.
- Generacion de datasets 3D sinteticos: al ser rapido, se pueden producir miles de gaussianas a partir de imagenes generadas con FLUX.2 [klein] 4B para entrenar otros modelos o aumentar datasets de vision 3D.
- Demostraciones interactivas y demos web: la latencia de 5 s permite una experiencia casi interactiva en un servidor con una sola GPU consumer, util para demos de producto o pruebas de concepto.
- Comparacion de metodos de aceleracion: el autor incluye la variante INT8 + 10 pasos del original (11,8 s, LPIPS 0,037) como referencia, util para decidir entre destilacion y cuantizacion en produccion.

## Benchmarks y rendimiento

Mediciones del autor en RTX 5060 Ti 16 GB, 8 imagenes no usadas en entrenamiento, semilla 42. LPIPS e IoU comparan renders desde 8 direcciones con el resultado de 50 pasos del original para la misma semilla; CLIP compara esos renders con la foto de entrada.

| Configuracion | Tiempo | Aceleracion | LPIPS ↓ | IoU ↑ | CLIP a la foto ↑ |
|---|---|---|---|---|---|
| Original, 50 pasos | 65,4 s | 1x | 0 | 1 | 0,886 |
| Estudiante 5 pasos | 5,2 s | 12,7x | 0,094 | 0,804 | 0,880 |
| Pesos originales, 3 pasos | 5,8 s | 11,4x | 0,103 | 0,853 | 0,801 |
| Estudiante 10 pasos | 8,9 s | 7,4x | 0,063 | 0,889 | 0,880 |
| Pesos originales, 5 pasos | 8,5 s | 7,7x | 0,062 | 0,903 | 0,872 |
| Original INT8 + 10 pasos | 11,8 s | 5,5x | 0,037 | 0,936 | 0,885 |

Para contextualizar: el original difiere de si mismo en LPIPS 0,108 cuando solo cambia la semilla. El estudiante de 5 pasos supera a los pesos originales a 3 pasos (tiempo similar); el de 10 pasos no es claramente mejor que los pesos originales a 5 pasos (LPIPS igual en semilla 42, mejor en semilla 0). El resultado mas cercano al original sin entrenamiento es INT8 + 10 pasos.

## Requisitos de hardware

- VRAM estimada: el autor ejecuta todo en una RTX 5060 Ti de 16 GB; no se publica una cifra minima exacta de VRAM. El DiT ocupa 0,78 GB por variante, pero hay que sumar el codificador DINOv3 ViT-H+/16 y el resto del pipeline de Idol.
- GPU recomendadas: RTX 5060 Ti 16 GB (medida por el autor), asi como A100, H100 o RTX 4090 por margen de memoria y velocidad.
- Cabe en GPU consumer: si, segun la medicion del autor en una RTX 5060 Ti de 16 GB.
- Opciones de despliegue: scripts del repositorio Orbit (`scripts/idol_lite.py`), carga manual del safetensors en el DiT de Idol. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 5,2 s por imagen con el estudiante de 5 pasos y 8,9 s con el de 10 pasos en RTX 5060 Ti 16 GB; el original tarda 65,4 s.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos | Tiempo (RTX 5060 Ti) | LPIPS vs original | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| idol-fewstep k5 | DiT destilado | 5 | 5,2 s | 0,094 | Apache-2.0 | Hugging Face (este repo) |
| idol-fewstep k10 | DiT destilado | 10 | 8,9 s | 0,063 | Apache-2.0 | Hugging Face (este repo) |
| speridlabs/idol (original) | DiT con guidance | 50 | 65,4 s | 0 | Apache-2.0 | Hugging Face |
| speridlabs/idol INT8 | DiT cuantizado | 10 | 11,8 s | 0,037 | Apache-2.0 | Repositorio Orbit |

No se dispone de comparacion con otros modelos image-to-3D (por ejemplo, variantes de gaussian splatting de otros autores) en la informacion proporcionada.

## Limitaciones y advertencias

- Los estudiantes a veces colocan un objeto girado respecto al original: 2 de 8 objetos con 5 pasos y 1 de 8 con 10 pasos; el patinete de 5 pasos tambien difiere algo en forma.
- La evaluacion se hizo con solo 8 imagenes, todas renders limpios o imagenes generadas; no se han medido fotos reales.
- Como el original, la camara predicha no coincide con el tamano del objeto en la foto; el repositorio incluye un paso que lo corrige.
- Solo funcionan bien con 5 o 10 pasos de Euler, rescale_t 3.0 y cfg_strength 0; otros numeros de pasos no dan buenos resultados.
- Requiere solicitar los pesos de DINOv3 ViT-H+/16 a Meta por separado; no se incluyen en el repositorio y su licencia (DINOv3 License) es distinta de Apache-2.0.
- El informe completo esta en coreano; la documentacion en ingles es limitada.
- Riesgo de alucinacion geometrica: al ser un modelo generativo, puede inventar partes no visibles del objeto.
- No hay datos publicados sobre sesgos demograficos o culturales del dataset de entrenamiento (999 imagenes sinteticas con FLUX.2 [klein] 4B y 54 imagenes del SDK de Idol).
- Uso comercial permitido por Apache-2.0 para los pesos DiT, pero conviene revisar la licencia de DINOv3 y del pipeline base de Idol antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yoon57296/idol-fewstep
- Modelo base: https://huggingface.co/speridlabs/idol
- Codigo, mediciones e informe (coreano): https://github.com/packetways/Orbit
- Descarga de DINOv3 (Meta): https://ai.meta.com/resources/models-and-libraries/dinov3-downloads/
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
