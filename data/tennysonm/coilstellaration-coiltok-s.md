# TennysonM/coilstellaration-coiltok-s

## Resumen

CoilTok-S es un modelo neuronal de un solo paso (single-pass) desarrollado por TennysonM que genera configuraciones de bobinas (coilsets) para confinamiento magnetico en reactores de fusion tipo stellarator. A diferencia de los enfoques clasicos de optimizacion iterativa, el modelo produce un coilset completo en una unica pasada hacia delante de una red neuronal, sin bucles, sin simulacion de campo y sin seleccion de candidatos, directamente en formato ONNX. El modelo cubre las 17 formas de plasma del benchmark CoilStellaration y sirve tanto para la pista `fixed_shape` como para `variable_shape` con un unico archivo de pesos.

Con 4,8 millones de parametros y un archivo ONNX de 9,97 MiB (pesos en float16, computo en float32), el modelo esta disenado para ser extremadamente ligero y rapido: menos de 1 ms por diseno en 8 hilos de CPU de portatil. Se entrena exclusivamente con el split `train` del dataset CoilStellaration (12.314 fronteras de plasma con sus vectores de requisitos) y utiliza una funcion de perdida calculada directamente sobre las bobinas predichas (error de campo, distancia bobina-bobina, distancia bobina-plasma y curvatura). Es relevante porque demuestra que un modelo de apenas 4,8 M de parametros puede resolver un problema de diseno inverso de fisica de plasmas en tiempo real, abriendo la puerta a exploracion masiva de disenos y a aplicaciones interactivas en ingenieria de fusion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ligero: 4 bloques de atencion + MLP, anchura 384, con tokenizacion por bobina (un token por bobina) |
| Parametros totales | 4,8 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; procesa un conjunto fijo de tokens de bobina) |
| Tipos de cuantizacion | no disponible (pesos almacenados en float16, computo en float32) |
| Idiomas soportados | no disponible (modelo numerico/cientifico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | ONNX (un unico archivo, 9,97 MiB, SHA-256 `d3e6989b261f633e0117e59cfaa3c85e8104b4fb44a460d286adba3cfbb2c75f`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer ligero de 4 bloques de atencion mas MLP con anchura 384. Cada bobina se representa como un token cuyo vector de entrada combina los coeficientes de Fourier de la frontera de plasma (desplazados en fase al angulo toroidal de esa bobina), los cuatro requisitos del diseno, el numero de periodos de campo y el numero de bobinas. Los mismos pesos se comparten para todas las bobinas y todas las formas. La capa final lineal produce cada bobina como una deformacion de un circulo en su propio marco de referencia, junto con su corriente. El grafo ONNX no contiene bucles, condicionales ni operaciones de escaneo, y multiplica dos de los cuatro objetivos por constantes antes de que la red los vea (distancia bobina-bobina x 1,15; curvatura x 0,93).

El entrenamiento utiliza exclusivamente el split `train` de CoilStellaration (12.314 fronteras con sus vectores de requisitos; 702 fronteras adicionales se reservaron para desarrollo y el resto para una comprobacion final). La perdida se calcula a partir de las bobinas predichas, no de etiquetas: error de campo, distancia bobina-bobina (todos los pares e imagenes), distancia bobina-plasma y curvatura frente a los requisitos, con un pequeno margen, sobre rejillas desplazadas aleatoriamente. Durante el primer 60 % del entrenamiento, un segundo termino acerca la salida de muestras no modificadas al coilset propio del split de entrenamiento. Se aplica aumento de datos con la simetria exacta de desplazamiento de medio periodo, mezclas de dos fronteras de entrenamiento y pequenos pasos a lo largo de la diferencia de dos fronteras. El optimizador combina Muon y AdamW, con 38.370 pasos de 4 x 1.024 muestras, 1,6 h de entrenamiento en una RTX 3090 y semilla 0. El entrenamiento se reanudo una vez en el paso 14.766 con una implementacion mas rapida de la misma perdida.

## Capacidades

- Generacion de coilsets completos para stellarators en una sola pasada hacia delante, sin optimizacion iterativa ni simulacion de campo.
- Cobertura de las 17 formas de plasma del benchmark CoilStellaration y de las dos pistas (`fixed_shape` y `variable_shape`) con un unico archivo ONNX.
- Tokenizacion por bobina con pesos compartidos: el modelo generaliza a distinto numero de bobinas y de periodos de campo.
- Salida directa de la geometria de cada bobina (deformacion de un circulo en su marco local) y de su corriente.
- Inferencia en menos de 1 ms por diseno en 8 hilos de CPU de portatil.
- Ejecucion portable via ONNX Runtime, sin dependencias de GPU para inferencia.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas o multimodales; es un modelo numerico especifico de dominio.

## Casos de uso

- Exploracion masiva de disenos de bobinas: generar decenas de miles de coilsets por segundo en CPU permite barrer ampliamente el espacio de requisitos (distancia bobina-plasma, curvatura, distancia bobina-bobina) y filtrar despues los candidatos factibles con un scorer fisico.
- Preoptimizacion en pipelines de diseno de stellarators: usar la salida del modelo como punto de partida para un optimizador clasico, reduciendo el numero de iteraciones necesarias al partir de una configuracion ya cercana a la factible.
- Diseno interactivo en herramientas de ingenieria: al tardar menos de 1 ms por diseno, el modelo puede integrarse en una interfaz que actualice el coilset en tiempo real mientras el ingeniero ajusta los requisitos.
- Generacion de datos sinteticos para entrenar o validar otros modelos: producir pares frontera-coilset a gran escala para aumentar datasets de fisica de plasmas.
- Filtrado rapido en competiciones o benchmarks: evaluar rapidamente la factibilidad de configuraciones candidatas antes de lanzar simulaciones de campo costosas.
- Educacion e investigacion en fusion: permitir que grupos sin acceso a clusters de GPU experimenten con diseno inverso de bobinas en un portatil.
- Prototipado de controles en tiempo real: la latencia sub-milisegundo y el formato ONNX facilitan su despliegue en sistemas embebidos o de control.

## Benchmarks y rendimiento

Resultados locales del autor sobre fronteras de entrenamiento reservadas (no oficiales). La tabla muestra la factibilidad estricta (scorer en float32, distancia plasma-frontera de entrada) en la comprobacion final sobre 709 fronteras nunca usadas para ninguna decision (8.078 filas; una frontera, 14 filas, tiene la misma forma que una de entrenamiento bajo otro id):

| Pista | loose | medium | tight | all | mean score |
|---|---|---|---|---|---|
| fixed_shape | 0,948 | 0,479 | 0,425 | 0,632 | 0,878 |
| variable_shape | 0,957 | 0,607 | 0,385 | 0,647 | 0,874 |

Resultados en la mitad de las 702 fronteras de desarrollo (las dos constantes de escalado se eligieron en la otra mitad):

| Pista | loose | medium | tight | all | filas |
|---|---|---|---|---|---|
| fixed_shape | 0,926 | 0,554 | 0,455 | 0,642 | 1.328 |
| variable_shape | 0,944 | 0,606 | 0,382 | 0,650 | 4.058 |

La mayoria de los fallos restantes corresponden a error de campo en requisitos medium y tight. No se han publicado resultados de benchmarks oficiales del leaderboard en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el archivo ONNX ocupa 9,97 MiB y el computo se realiza en float32.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU moderna (RTX 3090, A100, H100) aceleraria la inferencia, pero no es necesaria.
- Cabe en cualquier GPU consumer, incluida una GPU integrada, y en CPU de portatil.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), con soporte en Python y otros lenguajes; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: menos de 1 ms por diseno en 8 hilos de CPU de portatil, segun el autor.
- Entrenamiento: 1,6 h en una unica RTX 3090, lo que indica que el reentrenamiento es viable en hardware consumer.

## Comparativa con modelos similares

No se dispone de datos sobre modelos comparables en la informacion proporcionada. El autor menciona que existen otras entradas en el leaderboard publico de CoilStellaration y cita el proyecto `phanerozoic/coilstellaration-direct` (MIT) como referencia para la idea de evaluar imagenes de simetria dentro del kernel de campo, pero no se aportan cifras de parametros, contexto, rendimiento ni licencia de esas alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoilTok-S | 4,8 M | no aplica | factibilidad 0,632-0,647 (held-out local) | MIT | ONNX publico en Hugging Face |
| Otras entradas del leaderboard CoilStellaration | no disponible | no disponible | no disponible | no disponible | no disponible |
| phanerozoic/coilstellaration-direct | no disponible | no disponible | no disponible | MIT | no disponible |

## Limitaciones y advertencias

- Los resultados reportados son locales y no oficiales; no han sido validados en el leaderboard publico del benchmark.
- La factibilidad cae notablemente en requisitos medium y tight (0,479 y 0,425 en fixed_shape; 0,607 y 0,385 en variable_shape), por lo que el modelo no es fiable para requisitos estrictos sin postoptimizacion.
- La mayoria de fallos restantes se deben a error de campo, lo que puede requerir verificacion fisica adicional antes de usar un coilset en produccion.
- El modelo se entreno solo con el split `train` de CoilStellaration; su generalizacion a formas de plasma fuera de las 17 del benchmark no esta documentada.
- Los pesos son el ultimo paso del entrenamiento, sin seleccion de checkpoint, lo que puede implicar que no sea el punto optimo de la curva de validacion.
- No se han documentado sesgos sociales (no aplica a un modelo numerico), pero si existe el riesgo de que los disenos generados incumplan requisitos fisicos en regimenes no vistos.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo no incluye garantias de factibilidad fisica ni de seguridad en aplicaciones reales de fusion.
- No dispone de soporte linguistico, multimodal ni de agentes; cualquier uso fuera del diseno de bobinas para stellarators no esta soportado.

## Enlaces

- Hugging Face: https://huggingface.co/TennysonM/coilstellaration-coiltok-s
- Dataset CoilStellaration: https://huggingface.co/datasets/proxima-fusion/coilstellaration
- Proyecto de referencia citado por el autor: https://github.com/phanerozoic/coilstellaration-direct (repositorio MIT mencionado en la model card; URL inferida del identificador `phanerozoic/coilstellaration-direct`)
- No se han encontrado en la informacion proporcionada papers, blogs ni demos adicionales.
