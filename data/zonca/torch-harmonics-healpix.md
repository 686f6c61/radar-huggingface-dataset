# zonca/torch-harmonics-healpix

## Resumen

`zonca/torch-harmonics-healpix` es un repositorio de pesos entrenados en PyTorch que acompaña a la librería del mismo nombre, desarrollada por el autor de Hugging Face `zonca` (Andrea Zonca). No es un modelo de lenguaje: se trata de una colección de redes neuronales convolucionales esféricas entrenadas para estimar parámetros cosmológicos a partir de mapas simulados de la radiación de fondo de microondas (CMB) en formato HEALPix. Reproduce los experimentos del artículo de Krachmalnicoff y Tomasi (2019), arXiv:1902.04083.

Las redes cubren tres tareas: estimación del pico del espectro de temperatura (Test 1), de los picos de los espectros E y B a partir de mapas de polarización Q y U (Test 2) y de la profundidad óptica de reionización tau (Test 3). Se entrenaron para resolución N_side = 16 y, en un caso, N_side = 32. El repositorio incluye variantes espectrales (`SpectralCNN`), de píxel (`nnhealpix`), isotrópicas y un pequeño regresor sobre pseudoespectros, con distintos protocolos de entrenamiento, fracciones de cielo y niveles de ruido.

Su relevancia es acotada: son pesos de referencia para reproducir el artículo y validar la librería, no modelos listos para datos reales. El propio autor indica que para mapas propios hay que reentrenar con la librería, proceso que estima en aproximadamente una hora en una GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN esférica sobre malla HEALPix (variantes `SpectralCNN` espectral, de píxel `nnhealpix`, isotrópica con `isotropic=False` y regresión sobre pseudoespectros) |
| Parametros totales | no disponible (no se publica el recuento; el repo ocupa 1,3 GB con múltiples checkpoints) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de mapas HEALPix de N_side = 16 (3072 píxeles por mapa, 6144 valores para Q y U) y N_side = 32 en una variante |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en precisión de entrenamiento (checkpoints `.pt` de PyTorch) |
| Idiomas soportados | no aplica (modelo numérico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) con `state_dict` y JSON asociado por checkpoint con ajustes, historial de entrenamiento y errores en los mapas de test |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional esférica que opera directamente sobre mapas HEALPix, frente a los enfoques clásicos que trabajan sobre pseudoespectros. La variante `spectral` implementa la `SpectralCNN` de la librería `torch-harmonics-healpix`, que realiza convoluciones en el dominio espectral de armónicos esféricos; `nnhealpix` es la red en espacio de píxeles; `general` es la misma red espectral con `isotropic=False`; y `regression` es una red pequeña que toma como entrada `net.features(qu)` (características extraídas de los mapas enmascarados) en lugar de los mapas crudos. Se configuran con `nside`, `n_out` y `spins` (por ejemplo, `spins=(2,)` y `n_out=2` para estimar picos E y B a partir de Q y U; `spins=(0,)` y `n_out=1` para el pico de temperatura).

El entrenamiento utiliza mapas gaussianos simulados generados con `healpy.synfast` (sin ventana de píxel), con priors uniformes: entre 5 y 20 para los picos en N_side = 16 (10 a 40 en N_side = 32) y entre 0,03 y 0,08 para tau. Cada época emplea 10^5 mapas nuevos en los protocolos `fresh` y `long` (este último con el doble de épocas), mientras que `stored` reutiliza los mismos 10^5 mapas y `kt19` sigue el protocolo del artículo de referencia. El ruido blanco por píxel se especifica en μK para el Test 3 y, en los Tests 1 y 2, la rms de señal está entre 3 y 6. Se publican tres semillas (42, 123 y 777). No se menciona RLHF, DPO ni ajuste por preferencias, algo ajeno a este tipo de modelo. Las salidas están normalizadas con media cero y varianza unitaria y se reescalan a los parámetros físicos mediante transformaciones lineales explícitas en la model card.

## Capacidades

- Estimación del pico del espectro de temperatura a partir de mapas de intensidad (Test 1).
- Estimación conjunta de los picos de los espectros E y B a partir de mapas de polarización Q y U en ordenamiento RING (Test 2).
- Estimación de la profundidad óptica de reionización tau a partir de Q y U (Test 3).
- Procesamiento nativo de mapas HEALPix a N_side = 16, con una variante para N_side = 32 en el 10 % del cielo (Test 2).
- Soporte de cielo recortado mediante máscara: se multiplican los mapas por la máscara y se pasa `mask=mask` a la red.
- Salida de estimaciones puntuales de la media posterior, sin barras de error ni incertidumbre.
- Extracción de características intermedias (`net.features`) para alimentar el regresor sobre pseudoespectros.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión ni tool calling.

## Casos de uso

- Reproducción de resultados del artículo de Krachmalnicoff y Tomasi (2019): cargar los checkpoints y ejecutar la inferencia con los mismos mapas de test para validar las cifras publicadas; es el propósito explícito del repositorio.
- Validación de la librería `torch-harmonics-healpix`: usar las redes como referencia numérica al modificar capas, el ordenamiento de píxeles o el tratamiento de máscaras, comprobando que la salida coincide con los pesos publicados.
- Punto de partida para transferencia o reentrenamiento con datos propios: los checkpoints se cargan con `SpectralCNN(nside=16, n_out=..., spins=...)` y sirven de inicialización para entrenar sobre mapas reales o simulaciones distintas, tarea que el autor estima en una hora en una GPU.
- Experimentos de simulación rápida en cosmología: evaluar sesgos y dispersión de estimadores basados en CNN frente a estimadores tradicionales de pseudoespectros, usando los mapas gaussianos de `healpy.synfast` como banco de pruebas.
- Comparación de arquitecturas espectral frente a píxel: entrenar y evaluar `spectral`, `general` y `nnhealpix` con el mismo protocolo para medir el impacto de procesar en armónicos esféricos frente a espacio de píxeles en N_side = 16.
- Docencia y demostraciones sobre convoluciones esféricas: los checkpoints permiten ilustrar cómo una CNN sobre HEALPix produce estimaciones de parámetros cosmológicos sin interpolación a una proyección plana.
- Estudio de escalado de resolución: usar la variante `_nside32` para evaluar la degradación de la estimación de picos E y B al pasar de N_side = 16 a N_side = 32 en el 10 % del cielo con máscara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los ficheros JSON asociados a cada checkpoint contienen el historial de entrenamiento y los errores sobre los mapas de test, pero no se incluyen las cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con N_side = 16, la entrada es de 3072 píxeles por mapa (6144 valores en Q y U) y el tamaño de cada checkpoint individual no está documentado; el repositorio completo ocupa 1,3 GB por la acumulación de variantes y semillas.
- GPU recomendadas: no se especifican. El autor indica que el reentrenamiento completo tarda aproximadamente una hora en una única GPU, sin detallar el modelo.
- Cabe en GPU de consumo: previsiblemente sí para inferencia, dado el tamaño reducido de las entradas y de las redes, aunque no hay datos publicados de VRAM ni de latencia que lo confirmen.
- Opciones de despliegue: PyTorch nativo con la librería `torch-harmonics-healpix` instalada desde GitHub (`pip install git+https://github.com/zonca/torch-harmonics-healpix`) y descarga de pesos con `huggingface_hub.hf_hub_download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zonca/torch-harmonics-healpix` | Redes CNN esféricas para estimación de parámetros CMB (Tests 1-3) | N_side = 16 y N_side = 32 (un caso) | no disponible | MIT | Pesos en Hugging Face, librería en GitHub |
| Redes de Krachmalnicoff & Tomasi (2019) | CNN sobre mapas HEALPix y pseudoespectros, protocolo `kt19` | N_side = 16 | no disponible | no disponible en la información | Reproducidas aquí en la variante `kt19` |
| `healpy.synfast` | Simulador de mapas gaussianos (no es un estimador aprendido) | Cualquiera | no aplica | no disponible en la información | Público (paquete healpy) |
| Estimadores clásicos de pseudoespectros | Métodos estadísticos sin aprendizaje profundo | Cualquiera | no aplica | no disponible en la información | Público |

No se dispone de información sobre otros paquetes de pesos preentrenados comparables para estimación de parámetros CMB con CNN esféricas en esta categoría.

## Limitaciones y advertencias

- Uso restringido a datos simulados: el autor advierte explícitamente de que las redes no están pensadas para datos reales.
- Validez condicionada al dominio de entrenamiento: solo son válidas para mapas gaussianos e isótropos, con la misma resolución, máscara, nivel de ruido y rango de parámetros que en el entrenamiento.
- Espectros generados con `healpy.synfast` sin ventana de píxel; usar una generación distinta introduce desajuste de dominio.
- Las salidas son estimaciones puntuales de la media posterior, sin incertidumbres ni intervalos de credibilidad.
- Reutilización incorrecta de los reescalados: la transformación de salida depende del test y del N_side (por ejemplo, `12.5 + 15 / 12**0.5 * output` en N_side = 16 y `25 + 30 / 12**0.5 * output` en N_side = 32), y las redes `kt19` de los Tests 1 y 2 devuelven el pico directamente.
- La entrada debe respetar el ordenamiento RING y, en los Tests 1 y 3, configurarse con `spins` y `n_out` distintos; un error de configuración invalida la salida.
- No hay informe de sesgos, alucinación ni comportamiento multilingüe porque el modelo no genera texto.
- Licencia MIT: permisiva para uso comercial y modificación, con la obligación de mantener el aviso de copyright y de licencia; no se documentan restricciones adicionales.
- El repositorio mezcla múltiples variantes y semillas, de modo que es necesario seleccionar el fichero correcto (`networks/t{test}_{network}_{protocol}_fsky{f_sky}_noise{rms}_seed{seed}.pt`) y su JSON asociado para reproducir un experimento concreto.
- No se publican métricas de latencia, huella de memoria ni número de parámetros, lo que dificulta la planificación de despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/zonca/torch-harmonics-healpix
- Librería en GitHub: https://github.com/zonca/torch-harmonics-healpix
- README del código del artículo: https://github.com/zonca/torch-harmonics-healpix/blob/main/paper/README.md
- Redes adicionales del benchmark: https://github.com/zonca/torch-harmonics-healpix/blob/main/paper/benchmark/networks.py
- Script de entrenamiento: https://github.com/zonca/torch-harmonics-healpix/blob/main/paper/train.py
- Artículo de referencia: https://arxiv.org/abs/1902.04083
- Conjuntos de test con máscaras: https://doi.org/10.5281/zenodo.25252749
