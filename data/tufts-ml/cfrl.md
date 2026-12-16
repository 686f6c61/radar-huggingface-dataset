# tufts-ml/CFRL

## Resumen

CFRL es un conjunto de checkpoints publicados por el laboratorio tufts-ml que recoge el post-entrenamiento mediante aprendizaje por refuerzo de los modelos de lenguaje de flujo continuo ELF (Embedded Language Flows). El repositorio no contiene un modelo base nuevo, sino los pesos resultantes de aplicar tres variantes de RL (CFRL-GRR, CFRL-SVG-1D y CFRL-SVG-2D) sobre dos tamanos de ELF: ELF-B (105M parametros) y ELF-L (652M parametros), previamente ajustados por SFT en tareas de razonamiento verificables por programa (Countdown, Game24, Sudoku y Knights-and-Knaves).

La relevancia de CFRL radica en su enfoque metodologico: en lugar de generar tokens discretos, ELF opera en un espacio latente continuo mediante flow matching, y CFRL demuestra que es posible propagar recompensas de verificadores a traves de ese proceso de flujo para mejorar el razonamiento. Los resultados del paper muestran incrementos consistentes de precision en las cuatro tareas, con la variante CFRL-SVG-2D como la mas efectiva (por ejemplo, Game24 en ELF-L pasa de 58,6 a 71,0). El repositorio ocupa 57 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje de flujo continuo (ELF, flow matching sobre espacio latente) con post-entrenamiento RL |
| Parametros totales | 105M (ELF-B) y 652M (ELF-L) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en PyTorch float, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`torch.save` dicts con `params`, `ema_params1`, `step`); ficheros `.pt` |

## Arquitectura y entrenamiento

CFRL parte de los modelos ELF (Embedded Language Flows), una familia de modelos de lenguaje que representan el texto en un espacio continuo y generan mediante flow matching en lugar de decodificacion autorregresiva discreta. Sobre esos modelos se aplica primero un ajuste supervisado (SFT) especifico por tarea, que constituye el punto de partida (`base/`) de cada ejecucion de RL. Posteriormente se aplican tres variantes de aprendizaje por refuerzo que propagan recompensas de verificadores programaticos a traves del flujo continuo: CFRL-GRR, CFRL-SVG-1D y CFRL-SVG-2D.

Las variantes SVG emplean un critico adicional (`critic/<task>_1d.pt` y `critic/<task>_2d.pt`) formado por una copia del denoiser mas una cabeza MLP, con modos 1D y 2D. Los ficheros de modelo son diccionarios con parametros, parametros EMA y numero de paso; cuando existen pesos EMA se usan en evaluacion. El entrenamiento se realiza sobre tareas de razonamiento con verificacion automatica: Countdown, Game24, Sudoku y Knights-and-Knaves (esta ultima solo en ELF-B, ya que el SFT de ELF-L ya la resuelve). No se dispone de datos sobre el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto en espacio continuo mediante flow matching (no autorregresiva discreta).
- Razonamiento sobre tareas verificables: Countdown, Game24, Sudoku y Knights-and-Knaves.
- Mejora de la precision en razonamiento tras el post-entrenamiento RL, especialmente con CFRL-SVG-2D.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma general; el razonamiento se limita a las tareas entrenadas.
- Capacidades multilingues: no disponible.
- Capacidades especiales: checkpoints especificos por tarea y por variante de RL, con criticos separados para las variantes SVG.

## Casos de uso

- Investigacion en RL para modelos de lenguaje continuo: el repositorio permite reproducir los experimentos del paper y comparar CFRL-GRR, CFRL-SVG-1D y CFRL-SVG-2D sobre las mismas tareas y checkpoints base.
- Evaluacion de tecnicas de propagacion de recompensas: util para estudiar como se comporta el gradiente de un verificador a traves de un proceso de flow matching en lugar de una politica discreta.
- Generacion de soluciones de Sudoku: los checkpoints `svg2d/sudoku.pt` alcanzan 68,7 (ELF-B) y 77,9 (ELF-L) de precision de test, utiles como baseline en tareas de resolucion de restricciones.
- Resolucion de Game24: los checkpoints `svg2d/game24.pt` logran 58,2 (ELF-B) y 71,0 (ELF-L), aplicables como componente en pipelines de razonamiento aritmetico verificado.
- Tareas de Knights-and-Knaves (solo ELF-B): los checkpoints `svg2d/kk.pt` alcanzan 77,5, utiles en investigacion sobre razonamiento logico con verificacion.
- Countdown aritmetico: los checkpoints `svg2d/countdown.pt` alcanzan 49,7 (ELF-B) y 74,4 (ELF-L), utiles como referencia en tareas de manipulacion numerica con verificador.
- Estudio de criticos en espacio continuo: los ficheros `critic/<task>_1d.pt` y `_2d.pt` permiten analizar el papel de la dimensionalidad del critico en el rendimiento final.

## Benchmarks y rendimiento

Precision de test en ELF-B (Tabla 1 del paper):

| Tarea | base | CFRL-GRR | CFRL-SVG-1D | CFRL-SVG-2D |
|---|---|---|---|---|
| Countdown | 42,8 | 42,6 | 47,4 | 49,7 |
| Sudoku | 64,0 | 67,9 | 64,1 | 68,7 |
| Knights-and-Knaves | 68,2 | 71,4 | 76,5 | 77,5 |
| Game24 | 44,0 | 47,4 | 51,2 | 58,2 |

Precision de test en ELF-L (Tabla 2 del paper):

| Tarea | base | CFRL-GRR | CFRL-SVG-1D | CFRL-SVG-2D |
|---|---|---|---|---|
| Countdown | 60,5 | 63,3 | 72,6 | 74,4 |
| Sudoku | 71,0 | 70,3 | 79,3 | 77,9 |
| Game24 | 58,6 | 66,9 | 70,5 | 71,0 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para estos checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: ELF-B (105M parametros, ficheros de unos 420 MB) requiere aproximadamente 1-2 GB en float32; ELF-L (652M parametros, ficheros de unos 2,6 GB) requiere aproximadamente 3-5 GB en float32.
- GPU recomendadas: cualquier GPU consumer con al menos 4-8 GB de VRAM es suficiente para ELF-B; ELF-L cabe en GPUs consumer de gama media-alta (RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100) sin problemas.
- Cabe en GPU consumer: si, en ambas variantes.
- Opciones de despliegue: el repositorio solo contiene pesos; la carga y evaluacion se realizan con el codigo CFRL (`cfrl/common.py:load_weights`, `scripts/evaluate.sh`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Almacenamiento: descarga completa de ELF-B unos 10 GB; ELF-L unos 47 GB; repositorio total 57 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CFRL (ELF-B) | 105M | no disponible | Flow matching continuo + RL | MIT | Hugging Face (tufts-ml/CFRL) |
| CFRL (ELF-L) | 652M | no disponible | Flow matching continuo + RL | MIT | Hugging Face (tufts-ml/CFRL) |
| ELF-B / ELF-L (base) | 105M / 652M | no disponible | Flow matching continuo | MIT | Hugging Face (embedded-language-flows) |

No se dispone de comparativas con modelos autorregresivos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Los checkpoints estan especializados por tarea (Countdown, Game24, Sudoku, Knights-and-Knaves); no son modelos de proposito general.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento fuera de las tareas entrenadas.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al tratarse de modelos pequenos y especializados, la generalizacion fuera de dominio es limitada.
- ELF-L no incluye checkpoints para Knights-and-Knaves porque el SFT ya la resuelve; no hay ejecuciones RL para esa tarea en ELF-L.
- La carga requiere `torch.load(path, map_location="cpu", weights_only=False)`, lo que implica confiar en el origen de los ficheros.
- No se publican versiones cuantizadas (GGUF, AWQ, GPTQ) ni integraciones con servidores de inferencia estandar.
- El codigo de entrenamiento y evaluacion es externo al repositorio (GitHub de tufts-ml); sin ese codigo los pesos no son directamente utilizables.
- Licencia MIT: permite uso comercial, pero el modelo no esta disenado para aplicaciones de produccion generales.

## Enlaces

- Hugging Face: https://huggingface.co/tufts-ml/CFRL
- Paper: https://arxiv.org/abs/2610.19080
- Repositorio de codigo: https://github.com/tufts-ml/CFRL-Backpropagating-Verifier-Rewards-Through-Continuous-Flow-Language-Models
- Modelos ELF base: https://huggingface.co/embedded-language-flows
