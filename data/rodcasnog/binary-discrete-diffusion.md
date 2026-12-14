# rodcasnog/binary-discrete-diffusion

## Resumen

Binary Discrete Diffusion es una coleccion de modelos de difusion discreta basados en transformers, publicada por Rodrigo Casado Noguerales junto con Dimitri von Rütte, Bernhard Schölkopf, Thomas Hofmann y Aran Raoufi. El repositorio acompana al articulo "Binary Discrete Diffusion: Candidate-Set Diffusion for Logic and Planning Tasks" (arXiv 2610.28543) e incluye los pesos entrenados para cada combinacion de tarea y kernel de ruido, lo que permite reproducir los resultados del paper sin reentrenar.

El modelo aborda tareas de logica y planificacion (Sudoku, Boxoban y coloreado de grafos) mediante difusion discreta sobre un espacio binario, ademas de modelado de lenguaje a nivel de caracter y de token sobre Text8, TinyStories y OpenWebText. Se implementa en JAX y Flax, no en PyTorch, y se distribuye como checkpoints de parametros con configuracion Hydra compuesta, lo que lo hace relevante para investigadores que trabajan en generacion discreta no autorregresiva y en kernels de ruido alternativos al enmascaramiento clasico.

El repositorio ocupa 44,2 GB e incluye cinco semillas de entrenamiento para las tareas de logica y una sola ejecucion para las de texto. No es un modelo de chat ni un asistente general: es un artefacto de investigacion orientado a reproducibilidad y a experimentacion con difusion discreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion discreta (diffusion transformer) sobre espacio binario |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en precision de entrenamiento) |
| Idiomas soportados | no disponible (modelado a nivel de caracter y de token BPE de 1k) |
| Licencia | Apache-2.0 |
| Formato de pesos | checkpoints de Flax/Orbax (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es un diffusion transformer que opera sobre representaciones binarias y admite cuatro kernels de ruido: `masked`, `uniform`, `binary_symmetric` y `binary_absorbing`. La innovacion central del paper es la difusion sobre conjuntos candidatos (candidate-set diffusion) aplicada a tareas de logica y planificacion, donde el estado latente se interpreta como un conjunto de candidatos binarios en lugar de una secuencia de tokens. Cada ejecucion se entrena con una configuracion `configs/paper/<task>/<kernel>.yaml` y guarda la configuracion compuesta en `.hydra/config.yaml`.

Los datos de entrenamiento varian por tarea: Sudoku con `sapientinc/sudoku-extreme` y `rodcasnog/sudoku-extreme-split`; Boxoban con `AlignmentResearch/boxoban-astar-solutions`; coloreado de grafos generado al vuelo; Text8 a nivel de caracter; TinyStories con el tokenizer `rodcasnog/tinystories-bpe-1k`; y OpenWebText con `dvruette/openwebtext-bpe-1k`. El numero de pasos de entrenamiento oscila entre 250.000 (OpenWebText) y 2.500.000 (Boxoban), con checkpoints EMA evaluados en el paper. No se indica en la informacion disponible el numero total de tokens, la composicion exacta del dataset ni si hubo RLHF o DPO; por la naturaleza del trabajo, se trata de entrenamiento por maxima verosimilitud con objetivos de ruido (NELBO).

## Capacidades

- Generacion por difusion discreta no autorregresiva sobre estados binarios.
- Resolucion de Sudoku mediante difusion con distintos kernels de ruido.
- Planificacion en Boxoban (entornos tipo Sokoban) con soluciones generadas por difusion.
- Coloreado de grafos como tarea de satisfaccion de restricciones.
- Modelado de lenguaje a nivel de caracter sobre Text8.
- Generacion de texto con tokenizer BPE de 1k sobre TinyStories y OpenWebText.
- Soporte de muestreo configurable via `sampler.nfe`, `sampler.spacing`, `sampler.eta` y `sampler.lam`.
- Evaluacion con NELBO y MAUVE sobre los corpus correspondientes.
- No soporta tool calling ni function calling.
- No es un modelo de agentes ni de razonamiento multi-turno.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Reproduccion de resultados del paper: descargar los checkpoints EMA y ejecutar `binary_diffusion.eval.solve` con los mismos hiperparametros de muestreo para verificar las cifras publicadas en Sudoku, Boxoban y coloreado de grafos.
- Investigacion en kernels de ruido: comparar `masked`, `uniform`, `binary_symmetric` y `binary_absorbing` sobre la misma tarea para estudiar el efecto del kernel en la calidad de la solucion, aprovechando que se distribuyen las cinco semillas de las tareas de logica.
- Estudio de difusion discreta para planificacion: usar Boxoban como banco de pruebas para metodos de planificacion no autorregresiva, dado que el modelo genera soluciones completas en lugar de secuencias token a token.
- Modelado de lenguaje a nivel de caracter: emplear los checkpoints de Text8 para experimentos de generacion de texto sin tokenizer, util para analizar el comportamiento de la difusion en secuencias largas de caracteres.
- Generacion de texto con vocabulario pequeno: usar TinyStories con el tokenizer BPE de 1k para estudiar la calidad de muestras con `sampler.spacing=log` y distintos valores de `eta` y `lam`.
- Extension del entrenamiento: reanudar desde `checkpoints/<step>` con `train.py` para continuar el entrenamiento (por ejemplo, 200k pasos adicionales) y estudiar la evolucion de NELBO y MAUVE.
- Docencia y divulgacion: servir como ejemplo reproducible de difusion discreta en JAX/Flax frente a implementaciones autorregresivas en PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al articulo arXiv 2610.28543 para las cifras de NELBO, MAUVE y tasas de resolucion, pero no las reproduce en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio (44,2 GB) incluye multiples checkpoints y estados de entrenamiento, no el peso de un unico modelo.
- GPU recomendadas: no disponible en la informacion proporcionada; al estar implementado en JAX/Flax, requiere GPU compatible con CUDA y la version de JAX correspondiente.
- Cabe en GPU de consumo: no disponible; depende del tamano del checkpoint concreto, que no se especifica.
- Opciones de despliegue: no aplican vLLM, llama.cpp, Ollama ni TGI, ya que el modelo usa JAX/Flax y un formato de checkpoint propio. El despliegue se realiza mediante el repositorio de codigo `binary-discrete-diffusion` con `uv sync` y los modulos `binary_diffusion.eval.solve`, `binary_diffusion.sample` y `binary_diffusion.train`.
- Latencia y throughput: no disponibles; el muestreo se controla con `sampler.nfe` (numero de evaluaciones de funcion, por ejemplo 256), lo que determina el coste computacional por muestra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Binary Discrete Diffusion | no disponible | no disponible | Difusion discreta para logica, planificacion y texto | Apache-2.0 | Hugging Face + GitHub |
| Modelos de difusion de texto autorregresivos (p. ej. familias de diffusion LM) | no disponible | no disponible | Generacion de texto | variable | variable |
| Modelos de difusion discreta enmascarada (p. ej. SEDD, MDLM) | no disponible | no disponible | Generacion de texto discreta | variable | variable |

No se dispone de datos comparativos de rendimiento en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- No es un modelo de proposito general: no soporta chat, tool calling ni razonamiento multi-turno.
- El modelado de lenguaje se limita a vocabularios BPE de 1k tokens o a nivel de caracter, por lo que la calidad del texto generado sera inferior a la de modelos con vocabularios mayores.
- Los idiomas soportados no estan documentados; los corpus de entrenamiento (Text8, TinyStories, OpenWebText) son predominantemente en ingles.
- Riesgo de alucinacion no evaluado en la informacion disponible; en tareas de logica, el modelo puede producir soluciones invalidas segun el kernel y el numero de pasos de muestreo.
- Los checkpoints de Boxoban con kernel `binary_absorbing` en las semillas 1 y 3 no se reanudan tal cual se descargan, porque `train.py` requiere un paso con ambos checkpoints.
- El formato de pesos es especifico de JAX/Flax y no es directamente compatible con herramientas del ecosistema PyTorch (vLLM, TGI, llama.cpp).
- La licencia Apache-2.0 permite uso comercial, pero el modelo es un artefacto de investigacion sin garantias de robustez en produccion.
- El repositorio es grande (44,2 GB) y contiene estados de entrenamiento completos, lo que complica su descarga y almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rodcasnog/binary-discrete-diffusion
- Repositorio de codigo: https://github.com/rodcasnog/binary-discrete-diffusion
- Articulo arXiv: https://arxiv.org/abs/2610.28543
- Tokenizer TinyStories: https://huggingface.co/rodcasnog/tinystories-bpe-1k
- Tokenizer OpenWebText: https://huggingface.co/dvruette/openwebtext-bpe-1k
- Dataset Sudoku: https://huggingface.co/datasets/sapientinc/sudoku-extreme
- Dataset Sudoku split: https://huggingface.co/datasets/rodcasnog/sudoku-extreme-split
- Dataset Boxoban: https://huggingface.co/datasets/AlignmentResearch/boxoban-astar-solutions
- Dataset Text8: https://huggingface.co/datasets/afmck/text8
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
