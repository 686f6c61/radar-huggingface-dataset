# zonca/torch-harmonics-healpix

## Resumen

`torch-harmonics-healpix` es un repositorio de pesos entrenados (no un modelo de lenguaje) publicado por el autor `zonca` que reproduce los resultados del artículo de Krachmalnicoff y Tomasi (2019) sobre redes convolucionales esfericas en espacio espectral y en espacio de pixeles para mapas HEALPix. Los pesos estiman parametros cosmologicos (picos de los espectros de temperatura y polarizacion, y el parametro de reionizacion tau) a partir de mapas simulados de fondo cosmico de microondas (CMB) con resolucion N_side = 16 y, en un caso, N_side = 32.

El paquete es de utilidad para investigadores en cosmologia y astrofisica computacional que quieran validar, comparar o reentrenar arquitecturas de CNN esferica sobre mapas HEALPix usando PyTorch. La libreria asociada permite entrenar una red nueva en aproximadamente una hora con una GPU. Los pesos incluidos no estan pensados para datos reales: solo son validos para mapas gaussianos, isotropos, con la misma resolucion, mascara, ruido y rango de parametros que los usados en entrenamiento.

El repositorio ocupa 1,3 GB e incluye pesos en formato PyTorch (`.pt`) junto con ficheros JSON con la configuracion, el historial de entrenamiento y los errores sobre mapas de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN esferica (SpectralCNN en espacio armonico y red en espacio de pixeles `nnhealpix`), mas una red de regresion sobre pseudo-espectros |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: mapas HEALPix de 3072 pixeles para N_side = 16; 12288 pixeles para N_side = 32) |
| Tipos de cuantizacion | no disponible (pesos en precision completa PyTorch `.pt`) |
| Idiomas soportados | no aplica (modelo numerico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (state_dict) acompanado de JSON con metadatos |

## Arquitectura y entrenamiento

El repositorio contiene cuatro familias de redes descritas en la model card: `spectral` (SpectralCNN de la libreria `torch-harmonics-healpix`), `general` (la misma con `isotropic=False`), `nnhealpix` (red en espacio de pixeles) y `regression` (red pequena que opera sobre pseudo-espectros en lugar de sobre los mapas). Cada red se entrena para uno de tres tests: Test 1 estima el pico del espectro de temperatura a partir de T; Test 2 estima los picos de los espectros E y B a partir de Q y U; Test 3 estima tau a partir de Q y U.

El entrenamiento usa mapas gaussianos simulados generados con `healpy.synfast` (sin ventana de pixel), con 10^5 mapas por epoca y priors uniformes: 5 a 20 para los picos (10 a 40 en N_side = 32) y 0,03 a 0,08 para tau. Existen cuatro protocolos: `fresh` (mapas nuevos en cada epoca), `long` (el mismo con el doble de epocas), `stored` (los mismos 10^5 mapas) y `kt19` (protocolo del articulo original). Las redes se entrenan para tres semillas (42, 123 y 777), distintas fracciones de cielo observado (`f_sky`) y distintos niveles de ruido blanco por pixel (`rms`). La salida de las redes tiene media cero y varianza unitaria; la conversion a parametros fisicos se hace con transformaciones afines explicitas en la model card (por ejemplo, `peaks = 12.5 + 15 / sqrt(12) * output`).

## Capacidades

- Estimacion de parametros cosmologicos (picos de espectros de T, E y B, y tau) a partir de mapas HEALPix simulados.
- Procesamiento de mapas en espacio armonico esferico (SpectralCNN) y en espacio de pixeles (`nnhealpix`).
- Soporte de mapas con cielo recortado mediante el parametro `mask`.
- Reproduccion exacta de los resultados experimentales del articulo Krachmalnicoff y Tomasi (2019).
- Entrenamiento de redes nuevas con la libreria asociada para mapas propios del usuario.
- No dispone de tool calling, agentes, capacidades multilingues ni modos de razonamiento: es un modelo numerico especializado.

## Casos de uso

- Validacion de pipelines de analisis CMB: usar los pesos preentrenados como referencia para comprobar que una implementacion propia de CNN esferica reproduce los errores publicados en el articulo antes de pasar a datos reales.
- Comparacion de arquitecturas: evaluar en igualdad de condiciones `spectral`, `general`, `nnhealpix` y `regression` sobre los mismos mapas simulados para decidir que arquitectura conviene adoptar en un estudio nuevo.
- Estimacion rapida de picos espectrales en simulaciones: sustituir ajustes iterativos de espectros por una inferencia directa de la red `spectral` o `nnhealpix` sobre mapas Q/U o T.
- Estimacion de tau en simulaciones de polarizacion: usar las redes del Test 3 para obtener una estimacion puntual de tau a partir de mapas Q y U con ruido y mascara controlados.
- Estudio de sensibilidad al ruido y a la fraccion de cielo: los pesos cubren multiples combinaciones de `f_sky` y `rms`, lo que permite medir como degrada la precision al aumentar el ruido o reducir la cobertura.
- Punto de partida para reentrenamiento: cargar los pesos como inicializacion y reentrenar con la libreria para adaptarlos a una resolucion (por ejemplo N_side = 32 o superior), un ruido o una mascara distintos.
- Docencia y reproduccion cientifica: usar el repositorio como ejemplo autocontenido de CNN esferica aplicada a datos HEALPix en PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los ficheros JSON asociados a cada red contienen los errores sobre los mapas de test, pero no se incluyen cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 1,3 GB en disco, por lo que la inferencia de una red individual cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM para inferencia; el entrenamiento de una red nueva se completa en aproximadamente una hora con una sola GPU segun la model card.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU moderna con 4-8 GB de VRAM; no se especifica un minimo exacto.
- Opciones de despliegue: PyTorch nativo (carga con `torch.load` y `load_state_dict`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zonca/torch-harmonics-healpix` | CNN esferica para mapas HEALPix | no disponible | Mapas HEALPix N_side = 16 (3072 pixeles) y N_side = 32 (12288 pixeles) | MIT | Hugging Face + GitHub |
| Redes del articulo Krachmalnicoff y Tomasi (2019) | CNN esferica de referencia | no disponible | Mapas HEALPix N_side = 16 | no disponible en la informacion | Articulo arXiv:1902.04083 |
| Otras librerias de CNN esferica (por ejemplo, `torch-harmonics`) | Libreria generica, no pesos entrenados | no aplica | Mapas esfericos en general | no disponible en la informacion | GitHub |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Los pesos solo son validos para mapas gaussianos, isotropos, con la misma resolucion, mascara, ruido y rango de parametros usados en entrenamiento.
- No estan pensados para datos reales del cielo; la model card lo indica explicitamente.
- Las salidas son estimaciones puntuales de la media posterior, sin incertidumbres asociadas.
- Los espectros asumidos son los de `healpy.synfast` sin ventana de pixel; usar otra convencion invalida las predicciones.
- No se especifican sesgos conocidos ni riesgos de alucinacion (no aplica a un modelo numerico), pero si existe riesgo de extrapolacion fuera del dominio de entrenamiento.
- No se indica el numero de parametros ni el coste computacional exacto de cada red.
- La licencia MIT permite uso comercial, pero el uso responsable recae en el usuario al tratarse de pesos entrenados sobre simulaciones.

## Enlaces

- Hugging Face: https://huggingface.co/zonca/torch-harmonics-healpix
- Libreria y codigo: https://github.com/zonca/torch-harmonics-healpix
- Articulo de referencia: https://arxiv.org/abs/1902.04083
- Conjuntos de test (mascaras): https://doi.org/10.5281/zenodo.25252749
- README del codigo del articulo: https://github.com/zonca/torch-harmonics-healpix/blob/main/paper/README.md
- Redes de benchmark: https://github.com/zonca/torch-harmonics-healpix/blob/main/paper/benchmark/networks.py
