# TimeLordRaps/mace-materials-sim

## Resumen

`mace-materials-sim` es un proyecto de investigacion independiente publicado por TimeLordRaps que extrae, en forma de simulador ejecutable, el potencial interatomico universal MACE-MP (variante small, arquitectura `ScaleShiftMACE` con 2 capas de interaccion y 3,85 millones de parametros). El objetivo no es entrenar un modelo nuevo, sino reescribir en NumPy puro el forward pass completo de MACE-MP —base de Bessel radial con cutoff polinomico de grado 5, armonicos esfericos reales hasta L=3, productos tensoriales, contracciones simetricas de orden de cuerpo nu=3, readouts y condiciones periodicas de contorno— y verificar de forma fail-closed que reproduce el checkpoint original.

El repositorio combina tres piezas: una especificacion numerica del forward pass, una puerta de verificacion que compara energia y fuerzas analiticas frente a diferencias finitas centrales, y un motor de dinamica que ejecuta relajaciones FIRE de geometria y celda, ademas de basin hopping con guarda de colisiones. Sobre esa base se validan constantes de red, rankings de polimorfos, energias de formacion de vacantes y superficies en sistemas como Si, NaCl, Cu, Al, MgO y GaAs.

Su relevancia actual reside en la linea de trabajo de "simulador extraido de pesos" (Program-As-Weights): convertir modelos cientificos opacos en codigo inspeccionable y reproducible sin reentrenamiento, lo que facilita auditoria, portabilidad y ejecucion en entornos sin dependencias de frameworks de aprendizaje profundo. El proyecto se declara no afiliado a ACEsuit ni a los autores de MACE, y no redistribuye MACE-MP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MACE-MP small (`ScaleShiftMACE`), potential interatomico con 2 capas de interaccion; forward pass reimplementado en NumPy puro |
| Parametros totales | 3,85 M (modelo MACE-MP small referenciado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el alcance lo fija el cutoff radial y la enumeracion de aristas con PBC de imagen minima) |
| Tipos de cuantizacion | no disponible (ejecucion en float64) |
| Idiomas soportados | no disponible (dominio fisico: quimica general y ciencia de materiales) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (se verifica contra el checkpoint de MACE-MP; el repo ocupa 0,0 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es MACE-MP en su variante small, un potencial interatomico de machine learning de tipo equivariante con 2 capas de interaccion y 3,85 M de parametros. La especificacion NumPy reproduce el forward pass completo: base de Bessel con cutoff polinomico p=5, armonicos esfericos reales normalizados por componente hasta L<=3, producto tensorial escalar-por-armonico, mezcla lineal por bloques de L, contracciones simetricas de orden de cuerpo nu=3, readouts lineales y MLP, escala y desplazamiento, energias de referencia por elemento y enumeracion de aristas periodicas con imagen minima.

No se ha realizado ningun entrenamiento ni ajuste de curvas en este proyecto: los pesos provienen del checkpoint MACE-MP original y el trabajo consiste en la extraccion y verificacion del simulador. La verificacion es fail-closed y cubre tres comparaciones: wrapper frente a instancia independiente del calculador, fuerzas analiticas frente a diferencias finitas centrales, y especificacion NumPy frente al checkpoint. Los errores relativos de energia medidos son 1,10e-7 (Si4), 1,24e-6 (Si2O2), 6,21e-8 (Si diamante con PBC) y 8,22e-8 (NaCl rocksalt con PBC), todos por debajo del umbral de 1e-5. El motor de simulacion anade relajacion FIRE de geometria y celda (con `FrechetCellFilter` opcional) y basin hopping con guarda de colisiones.

## Capacidades

- Evaluacion de energia y fuerzas de sistemas atomicos con condiciones periodicas de contorno mediante una implementacion en NumPy puro, sin dependencias de frameworks de aprendizaje profundo.
- Relajacion de geometria y de celda (FIRE, con filtro de celda opcional) para obtener estructuras de equilibrio.
- Busqueda global de estructuras cristalinas (crystal structure prediction) mediante basin hopping con guarda de colisiones y saltos acotados.
- Calculo de constantes de red, rankings de polimorfos, energias de formacion de vacantes y energias de superficie.
- Cobertura de quimica general: validacion en sistemas organicos con C, N, O, H (por ejemplo `CH3CONHCH3`, 12 atomos) y en sistemas inorganicos como Si, NaCl, Cu, Al, MgO y GaAs.
- Verificacion fail-closed integrada que permite auditar la fidelidad del simulador frente al checkpoint.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Relajacion de estructuras cristalinas en pipelines de materiales: el simulador ejecuta FIRE sobre geometria y celda para llevar estructuras con hasta un 3 % de deformacion a su estado de equilibrio; en la suite OOD recupera constantes de red con errores de -0,06 % (Cu), +0,09 % (Al), +0,99 % (MgO) y +1,49 % (GaAs) frente a los valores experimentales.
- Ranking de polimorfos: permite ordenar fases por energia relajada por atomo, por ejemplo en Si (diamante -5,37089 eV/atomo por delante de beta-Sn -5,13203 y fcc -4,94661) y en NaCl (rocksalt -3,38079 frente a zincblende -3,29492 y cesium chloride -3,23259).
- Prediccion de estructuras ionicas desde coordenadas aleatorias: el basin hopping acotado con saltos de 1,5 A recupera el estado fundamental rocksalt de NaCl con Delta E = 0,0000 eV/atomo y RMSD de 0,0004 A.
- Calculo de defectos y superficies: estima energias de formacion de monovacancias (2,0705 eV en Si con 64->63 atomos, frente a 2,1359 eV sin relajar) y energias de superficie de losas, como Si(100) con gamma = 1,636 J/m2.
- Auditoria y reproduccion de potenciales interatomicos: la puerta de verificacion compara energia y fuerzas analiticas frente a diferencias finitas, lo que resulta util para validar portabilidades, cambios de backend o versiones del checkpoint antes de usarlas en produccion cientifica.
- Ejecucion en entornos restringidos: al estar escrito en NumPy puro, puede desplegarse en infraestructura sin GPU ni frameworks de aprendizaje profundo, por ejemplo en contenedores de calculo cientifico o en entornos educativos.
- Exploracion interactiva de paisajes de energia: el repositorio enlaza un Space de Hugging Face ("MACE EOS Explorer") para inspeccionar ecuaciones de estado y minimos de energia.

## Benchmarks y rendimiento

| Verificacion / benchmark | Resultado | Umbral / referencia |
|---|---|---|
| Spec NumPy vs checkpoint (Si4) | energia rel. 1,10e-7; fuerza FD rel. 1,19e-6 | < 1e-5 / < 1e-4 |
| Spec NumPy vs checkpoint (Si2O2) | energia rel. 1,24e-6; fuerza FD rel. 3,71e-7 | < 1e-5 / < 1e-4 |
| Spec NumPy vs checkpoint (Si diamante, PBC) | energia rel. 6,21e-8 | < 1e-5 |
| Spec NumPy vs checkpoint (NaCl rocksalt, PBC) | energia rel. 8,22e-8 | < 1e-5 |
| Minimo de barrido EOS (Si diamante / NaCl rocksalt) | 5,431 A / 5,640 A | exacto en el paso de barrido |
| Relajacion interna (desplazamiento de 0,05 A) | Si -42,735 -> -42,955 eV; NaCl -26,987 -> -27,035 eV | f_max < 1e-3 eV/A |
| Comprobacion gruesa de proteinas C-alfa (ubiquitina) | cristal -141,4 eV vs senuelo a 3 A -122,0 eV | solo verificador grueso |

| Material | Prototipo | Error rel. energia spec | a0 relajada (A) | a0 exp. (A) | Error |
|---|---|---:|---:|---:|---:|
| Cu | FCC (4 atomos) | 7,87e-8 | 3,6129 | 3,615 | -0,06 % |
| Al | FCC (4 atomos) | 1,78e-8 | 4,0537 | 4,050 | +0,09 % |
| MgO | Rocksalt (8 atomos) | 4,40e-8 (FD PBC 2 atomos 5,00e-7 eV/A) | 4,2536 | 4,212 | +0,99 % |
| GaAs | Zincblende (8 atomos) | 3,19e-8 | 5,7372 | 5,653 | +1,49 % |

Otros resultados reportados: en CSP acotado, el Si covalente direccional queda atrapado en cuencas desordenadas de mayor energia (+0,3016 y +0,3202 eV/atomo, RMSD de 0,356 y 0,438 A), lo que delimita honestamente el alcance del metodo entre sistemas ionicos y covalentes. En la validacion organica `CH3CONHCH3` (12 atomos), la puerta de trazado NumPy da rel_E = 1,16e-8 y FD_F = 1,09e-4 (PASS).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo tiene 3,85 M de parametros y la ejecucion de referencia es en float64 sobre NumPy puro, por lo que la huella de memoria es pequena y depende del numero de atomos y de la enumeracion de aristas, no del modelo.
- GPU recomendadas: no disponible; no se especifican requisitos de GPU. La implementacion es de CPU por diseno (NumPy puro).
- Cabe en GPU consumer: no disponible como dato explicito; por tamano de parametros (3,85 M) el modelo es trivial en memoria, aunque el proyecto no documenta despliegue en GPU.
- Opciones de despliegue: ejecucion directa con Python 3.11+ y NumPy; el repositorio incluye scripts de verificacion (`trace_gate.py`), simulador (`simulator.py`) y benchmark OOD (`scripts/ood_materials_benchmark.py`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / alcance | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mace-materials-sim (este proyecto) | 3,85 M (MACE-MP small) | cutoff radial y PBC; simulador NumPy extraido | errores de energia ~1e-7 frente al checkpoint; a0 con error < 1,5 % | Apache 2.0 | Hugging Face y GitHub |
| MACE-MP (original) | 3,85 M (variante small) | potencial universal con PBC | referencia de la que se extrae el simulador | terminos propios de MACE-MP, no redistribuido | ACEsuit / MACE |
| CellSim | no disponible | simulador extraido de pesos (linea Program-As-Weights) | no disponible | no disponible | GitHub (TimeLordRaps) |
| ESMFold2 Simulator | no disponible | simulador extraido para plegamiento de proteinas | no disponible | no disponible | GitHub (TimeLordRaps) |

No se dispone de datos comparativos de benchmarks frente a otros potenciales interatomicos (por ejemplo, M3GNet o CHGNet) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni capacidades multilingues. Cualquier uso fuera de simulacion atomistica es inadecuado.
- La energia de formacion de vacantes en Si (2,0705 eV) es mas blanda que la referencia DFT PBE (~3,2-3,6 eV), atribuida al entrenamiento de uMLIP sobre Materials Project y a la perdida de rigidez en la ruptura de enlaces.
- El basin hopping acotado no recupera el estado fundamental en sistemas covalentes direccionales como Si, donde queda atrapado en cuencas desordenadas; el metodo esta pensado para sistemas ionicos.
- La comprobacion con ubiquitina es solo un verificador grueso de C-alfa, no una validacion de plegamiento de proteinas.
- El proyecto es independiente y no esta afiliado ni respaldado por ACEsuit ni por los autores de MACE; MACE-MP no se redistribuye y su uso queda sujeto a sus propios terminos.
- La licencia Apache 2.0 cubre el codigo del proyecto; el uso comercial del checkpoint MACE-MP subyacente debe verificarse por separado.
- El repositorio ocupa 0,0 GB y tiene 32 descargas y 0 likes, lo que indica un proyecto muy reciente y con poca validacion externa; conviene auditar los resultados antes de usarlo en produccion cientifica.
- No se documentan cuantizaciones, latencias ni requisitos de GPU, por lo que no hay garantias de rendimiento en despliegues a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TimeLordRaps/mace-materials-sim
- Repositorio GitHub: https://github.com/TimeLordRaps/mace-materials-sim
- Space de demostracion (MACE EOS Explorer): https://huggingface.co/spaces/TimeLordRaps/mace-materials-sim-demo
- Paper (PDF): paper/mace_materials_sim.pdf (dentro del repositorio)
- Proyecto relacionado CellSim: https://github.com/TimeLordRaps/cellgemma-plus
- Proyecto relacionado ESMFold2 Simulator: https://github.com/TimeLordRaps/esmfold2-simulator
- Proyecto relacionado Universal Brain Sim: https://github.com/TimeLordRaps/universal-brain-sim
