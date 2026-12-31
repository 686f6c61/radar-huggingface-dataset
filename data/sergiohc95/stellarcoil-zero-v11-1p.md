# SergioHC95/stellarcoil-zero-v11-1p

## Resumen

StellarCoil-Zero-v11-1p es un solucionador algebraico de conjuntos de bobinas (coilset) para stellarators, empaquetado como grafo ONNX y publicado por el usuario SergioHC95 bajo el identificador `SergioHC95/stellarcoil-zero-v11-1p`. No es un modelo de lenguaje ni una red neuronal entrenada: se trata de un grafo algebraico puro con un unico parametro escalar, cero nodos `Constant` y cero pesos aprendidos, disenado para resolver el problema inverso de bobinas del benchmark CoilStellaration en la pista `fixed_shape` (periodos de campo `NFP=3`, cinco bobinas por medio periodo).

Su relevancia radica en que aborda el benchmark sin aprendizaje automatico, mediante fisica algebraica (ley de Biot-Savart, reparametrizacion de longitud de arco tipo Newton, conjuntos activos y planos de corte) y lo hace en un fichero `model.onnx` de apenas 476.416 bytes (0,45 MiB). El autor reporta factibilidad estricta de 1,0000 en `val_dev` y 0,9993 en `val_test`, con una latencia en CPU x86_64 de 800 ms con 4 hilos.

El modelo se enmarca en la linea de trabajo sobre generacion de bobinas para reactores de fusion por confinamiento magnetico, citando los articulos CoilStellaration (arXiv:2611.12689) y ConStellaration (arXiv:2506.19583). Su interes practico es servir como linea base determinista, verificable y ligera frente a enfoques basados en redes neuronales o en optimizacion numerica iterativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo algebraico puro en ONNX (sin pesos aprendidos, sin nodos `Constant`) |
| Parametros totales | 1 parametro escalar de nivel superior (1 parametro recursivo en todos los subgrafos) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (grafo ONNX en coma flotante; el autor menciona guardas de desbordamiento en float32) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`, 476.416 bytes, SHA-256 `29b8c498c2929fc36c702e6bb34e4c3d075c5b69dc3f283e089df3bc5609a97f`) |

## Arquitectura y entrenamiento

El artefacto es un grafo ONNX de fisica algebraica estricta: un parametro escalar de nivel superior, un parametro recursivo contando todos los subgrafos y ningun nodo `Constant`, lo que el autor denomina "100 % pure algebraic physics". No hay, por tanto, fase de entrenamiento supervisado ni pesos que ajustar. El grafo implementa el calculo del campo magnetico mediante la ley de Biot-Savart, junto con mecanismos de resolucion del problema de factibilidad: reparametrizacion de longitud de arco mediante Newton con umbral, ranking de conjuntos activos priorizando restricciones violadas, desplazamiento adaptativo de margen de plano de corte (`1.5·v_ex`), Biot-Savart exacto en dos niveles y un fallback de "artilleria pesada" de etapa 4 controlado por nodos `If`.

Respecto a la version anterior (`stellarcoil-zero-v10-1p`), el autor enumera cuatro mejoras: una correccion de paridad exacta de dos operaciones para `q < 0` en la malla impar `161×161` de DESC (`d_cp`, con paridad inferior a `1e-7` frente a DESC oficial), una guarda de desbordamiento de Biot-Savart en float32 invariante a escala mediante `I / mean(|I|)`, la ya citada reparametrizacion de longitud de arco para eliminar el agrupamiento de cuadraturas y el esquema de conjuntos activos con desplazamiento de plano de corte y fallback condicional.

La validacion se declara bajo la politica `no_eval_training`: cero exposicion a la particion oficial `eval`, con evaluacion exclusiva en particiones internas disjuntas por frontera derivadas de `train` de `proxima-fusion/coilstellaration` (`val_dev` y `val_test`), usando la utilidad oficial `metrics_utils_v2` de DESC (`desc-opt==0.17.1`).

## Capacidades

- Resolucion del problema inverso de bobinas para stellarators en la pista `fixed_shape` (`NFP=3`, `Nc=5`).
- Evaluacion de factibilidad estricta y calculo de puntuacion media conforme a las metricas oficiales de DESC (`metrics_utils_v2`).
- Calculo de campo magnetico mediante ley de Biot-Savart en dos niveles de precision.
- Reparametrizacion de longitud de arco para evitar agrupamiento de cuadraturas en la integracion numerica.
- Seleccion de conjuntos activos con priorizacion de restricciones violadas y desplazamiento adaptativo de margen de plano de corte.
- Ejecucion de respaldo condicional mediante ramas `If` del grafo ONNX.
- Ejecucion en CPU x86_64 sin GPU, con latencia declarada de 1.200 ms a 2 hilos y 800 ms a 4 hilos.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Generacion de bobinas para la pista `fixed_shape` del benchmark CoilStellaration: el grafo recibe la configuracion del problema y devuelve un conjunto de bobinas evaluable con `metrics_utils_v2`; es adecuado porque el autor reporta factibilidad estricta de 1,0000 en `val_dev` y 0,9993 en `val_test` sin exposicion a `eval`.
- Linea base determinista en experimentos de optimizacion: al no contener pesos aprendidos ni nodos `Constant`, cualquier diferencia frente a un metodo neuronal es atribuible al metodo y no a la inicializacion; util para comparar enfoques de generacion de bobinas.
- Verificacion de pipelines de evaluacion: con paridad inferior a `1e-7` frente a DESC oficial en la malla `161×161` para `q < 0`, sirve para comprobar que una implementacion de metricas reproduce la referencia.
- Ejecucion en entornos sin GPU: con 0,45 MiB de grafo ONNX y 800 ms a 4 hilos en CPU x86_64, es viable en contenedores de CI, portatiles o nodos de computo sin acelerador.
- Prototipado rapido de configuraciones de reactor: al ser un fichero unico y ligero, permite iterar sobre variantes del problema sin aprovisionar infraestructura de entrenamiento.
- Evaluacion comparativa de metodos de coilset generation: el autor lo compara explicitamente con `coilnewton_v4` en latencia con procesos frescos intercalados, por lo que sirve como referencia de rendimiento en CPU.
- Despliegue en Hugging Face Spaces: el autor proyecta un tiempo de pared de aproximadamente 4.909 s (1,36 h) para la pista `fixed_shape`, por debajo del limite de 4,00 h del espacio.

## Benchmarks y rendimiento

| Particion (`n`, `desc-opt==0.17.1`) | Factibilidad estricta | Puntuacion media | `feas@0.9` | Fallos |
| --- | ---: | ---: | ---: | ---: |
| `val_dev` (2.540 / 2.540) | 1,0000 (2.540 / 2.540) | 1,00000 | 1,0000 | 0 |
| `val_test` (2.743 / 2.743) | 0,9993 (2.741 / 2.743) | 0,99999 | 1,0000 | 0 |

Latencia declarada en CPU x86_64, medida con procesos frescos intercalados frente a `coilnewton_v4`: 1.200 ms con 2 hilos (un 10 % mas rapido que `v10`) y 800 ms con 4 hilos. Tiempo de pared proyectado en Hugging Face Spaces para `fixed_shape`: aproximadamente 4.909 s (1,36 h, frente al limite de 4,00 h).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el grafo se ejecuta en CPU y ocupa 0,45 MiB en disco.
- GPU recomendadas: no disponibles ni necesarias; el autor solo reporta mediciones en CPU x86_64.
- Compatibilidad con GPU de consumo: no disponible; no se documenta ejecucion en acelerador.
- Opciones de despliegue: runtime de ONNX (ONNX Runtime) sobre CPU x86_64; el autor menciona despliegue en Hugging Face Spaces.
- Latencia y throughput: 1.200 ms por evaluacion con 2 hilos y 800 ms con 4 hilos en CPU x86_64; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
| --- | --- | ---: | --- | --- | --- | --- |
| StellarCoil-Zero-v11-1p | Grafo algebraico ONNX | 1 escalar | No aplica | Factibilidad estricta 1,0000 en `val_dev`, 0,9993 en `val_test` | Apache-2.0 | Hugging Face (`SergioHC95/stellarcoil-zero-v11-1p`) |
| stellarcoil-zero-v10-1p | Grafo algebraico ONNX | No disponible | No aplica | No disponible; el autor indica que `v11` es un 10 % mas rapido en latencia | No disponible | Referenciado por el autor |
| `coilnewton_v4` | Solucionador numerico | No disponible | No aplica | Usado como referencia de latencia en la comparacion del autor | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Cobertura restringida a una unica pista: solo `fixed_shape` con `NFP=3` y `Nc=5`; no se declara soporte para otras configuraciones del benchmark.
- El grafo esta acoplado a la version `desc-opt==0.17.1` de las metricas oficiales; cambios de version pueden invalidar la paridad reportada.
- La validacion se realizo sobre particiones internas derivadas de `train`, no sobre la particion oficial `eval`; el rendimiento en `eval` no esta verificado.
- El repositorio figura con 0 descargas y 0 likes y un tamano de repo de 0,0 GB, lo que sugiere un artefacto muy reciente o poco contrastado por terceros.
- No hay informacion sobre sesgos, alucinacion o limitaciones idiomaticas porque el artefacto no es un modelo de lenguaje; esas categorias no aplican.
- La licencia Apache-2.0 permite uso comercial, pero no se documentan garantias de idoneidad para entornos de produccion ni para diseno real de reactores.
- Las cifras de rendimiento y latencia proceden exclusivamente del autor y no se han reproducido de forma independiente en la informacion disponible.
- No se especifican requisitos de version del runtime ONNX ni del conjunto de operadores soportado, lo que puede afectar a la portabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/SergioHC95/stellarcoil-zero-v11-1p
- Benchmark CoilStellaration (Space): https://huggingface.co/spaces/proxima-fusion/coilstellaration-bench
- Dataset: https://huggingface.co/datasets/proxima-fusion/coilstellaration
- Articulo CoilStellaration (Ewers et al.): https://arxiv.org/abs/2611.12689
- Articulo ConStellaration (Cadena et al.): https://arxiv.org/abs/2506.19583
