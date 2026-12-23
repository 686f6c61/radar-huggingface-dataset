# srihar2k3/sensitive-splat

## Resumen

SensitiveSplat es un metodo de 3D Gaussian Splatting (3DGS) feed-forward y controlable, presentado en AAAI 2027, que permite podar el presupuesto de gaussianas en inferencia mediante un Rendering Sensitivity Score (RSS) sin necesidad de optimizacion por escena. El modelo resuelve el problema de la síntesis de vistas novedosas (novel view synthesis) a partir de imagenes no calibradas, combinando la velocidad de los enfoques feed-forward con la capacidad de controlar el numero de primitivas 3D generadas. El repositorio publicado contiene exclusivamente los checkpoints preentrenados (`re10k.ckpt` y `acid.ckpt`), no el codigo de inferencia ni la aplicacion.

El modelo se distribuye bajo licencia MIT, con un tamano de repositorio de 5.3 GB. No se proporcionan datos sobre arquitectura interna, numero de parametros, idiomas ni pipeline de Hugging Face en la informacion disponible. El proyecto esta construido sobre NoPoSplat y esta orientado a investigacion en vision por computador, no a tareas de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Feed-forward 3D Gaussian Splatting (basada en NoPoSplat) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | MIT |
| Formato de pesos | checkpoints `.ckpt` (PyTorch) |
| Tamano del repositorio | 5.3 GB |
| Checkpoints incluidos | `re10k.ckpt` (RealEstate10K), `acid.ckpt` (ACID) |

## Arquitectura y entrenamiento

SensitiveSplat es un metodo de 3D Gaussian Splatting feed-forward, es decir, predice las gaussianas 3D directamente a partir de un conjunto de imagenes de entrada en una sola pasada, sin optimizacion por escena. Se apoya en NoPoSplat (repositorio `cvg/NoPoSplat`) como base arquitectonica. La innovacion principal es el Rendering Sensitivity Score (RSS), una puntuacion que permite podar el numero de gaussianas en tiempo de inferencia para controlar el presupuesto de primitivas sin reentrenar ni optimizar por escena.

Se publican dos checkpoints entrenados en datasets estandar de novel view synthesis: `re10k.ckpt`, entrenado sobre RealEstate10K, y `acid.ckpt`, entrenado sobre ACID. No se dispone de informacion sobre el numero de tokens, composicion del dataset, uso de RLHF/DPO ni detalles de la funcion de perdida en la informacion proporcionada.

## Capacidades

- Sintesis de vistas novedosas (novel view synthesis) a partir de imagenes no calibradas.
- Generacion feed-forward de gaussianas 3D sin optimizacion por escena.
- Poda controlable del presupuesto de gaussianas en inferencia mediante el Rendering Sensitivity Score (RSS).
- Aplicable a escenas de interior y exterior segun los datasets de entrenamiento (RealEstate10K y ACID).
- No dispone de capacidades de generacion de texto, codigo, matematicas, tool calling, agentes ni multilingues, al no ser un modelo de lenguaje.
- No se documentan modos especiales como thinking mode, vision-language o audio.

## Casos de uso

- Reconstruccion 3D a partir de fotos: dado un conjunto de imagenes de una escena, el modelo predice directamente un campo de gaussianas 3D que permite renderizar vistas nuevas sin optimizacion por escena, lo que acelera la generacion de contenido 3D.
- Generacion de contenido para realidad aumentada y virtual: el checkpoint `re10k.ckpt`, entrenado en escenas de interior de RealEstate10K, es adecuado para reconstruir habitaciones y espacios arquitectonicos a partir de videos o fotos.
- Control de presupuesto de memoria en despliegue: el RSS permite podar gaussianas en inferencia para ajustar el numero de primitivas al limite de VRAM disponible, algo util en dispositivos con recursos limitados.
- Investigacion en novel view synthesis: los checkpoints sirven como linea base reproducible para comparar metodos feed-forward de 3DGS sobre RealEstate10K y ACID.
- Prototipado de pipelines de captura 3D: integrable en flujos que reciben imagenes no calibradas y necesitan una representacion 3D rapida para visualizacion o edicion posterior.
- Evaluacion de tecnicas de poda de gaussianas: el RSS puede estudiarse como criterio de seleccion de primitivas en experimentos academicos comparados con tecnicas de pruning alternativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 5.3 GB, pero no se detalla el consumo de memoria en inferencia ni el tamano de cada checkpoint por separado.
- GPU recomendadas: no disponible. Al tratarse de un metodo de 3DGS feed-forward, se espera que requiera GPU con soporte CUDA, pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el codigo de inferencia esta en el repositorio de GitHub `BadrinathS/SensitiveSplat_Code`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de vision 3DGS).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SensitiveSplat | 3DGS feed-forward controlable | no disponible | no aplica | MIT | Checkpoints en HF, codigo en GitHub |
| NoPoSplat | 3DGS feed-forward (base) | no disponible | no aplica | no disponible | Repositorio `cvg/NoPoSplat` |
| Metodos 3DGS por escena (p. ej. 3D Gaussian Splatting original) | Optimizacion por escena | no disponible | no aplica | no disponible | Multiples implementaciones publicas |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La comparativa se limita a la categoria y disponibilidad.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no soporta generacion de texto, codigo, razonamiento linguistico ni tool calling.
- El repositorio contiene solo checkpoints; es necesario clonar el codigo de GitHub para ejecutar inferencia.
- No se documentan sesgos conocidos, riesgos de alucinacion ni limitaciones de contexto o idioma en la informacion disponible.
- La licencia MIT permite uso comercial, pero se recomienda revisar las licencias de las dependencias (NoPoSplat y datasets RealEstate10K/ACID) antes de desplegar en produccion.
- Los datasets de entrenamiento (RealEstate10K y ACID) estan orientados a escenas de interior y arquitectura; el rendimiento fuera de esos dominios no esta documentado.
- No se especifican requisitos de hardware ni latencias, lo que dificulta estimar costes de despliegue.
- El modelo procede de un trabajo academico (AAAI 2027) con 0 descargas y 2 likes en el momento de la consulta; la madurez y el soporte de la comunidad son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/srihar2k3/sensitive-splat
- Codigo: https://github.com/BadrinathS/SensitiveSplat_Code
- Pagina del proyecto: https://badrinaths.github.io/SensitiveSplat/
- Repositorio base NoPoSplat: https://github.com/cvg/NoPoSplat
