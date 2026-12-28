# Qualzz20/atlas-fiber-2D

## Resumen

atlas-fiber-2D es un modelo de segmentación de imágenes desarrollado por Qualzz20 para el trazado de fibras anchas en superficies de papiro a partir de tomografías computarizadas (CT) en escala de grises. El modelo predice un mapa denso de probabilidad de cinta, la geometría de la línea central, la anchura local y evidencia de interrupciones, y se acompaña de código de trazado que exporta fibras individuales como polilíneas de anchura variable.

Se trata de un encoder–decoder residual de 6,86 millones de parámetros (6.881.752 según los metadatos del Hub; 6.864.232 según la model card) que opera a resolución de entrada y predice ocho canales. Su relevancia actual radica en su aplicación al Vesuvius Challenge, donde la reconstrucción de la estructura física del papiro es un paso previo a la lectura de los textos carbonizados de Herculano. El modelo forma parte de un ecosistema que incluye el conjunto de datos ATLAS-30K y un repositorio de código para reproducir el entrenamiento y la evaluación.

El checkpoint se publica bajo licencia MIT, con pesos en formato safetensors, y está entrenado íntegramente sobre anotaciones derivadas de ATLAS-30K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | encoder–decoder residual (predicción densa a resolución de entrada, 8 canales) |
| Parametros totales | 6.881.752 (metadatos del Hub); 6.864.232 (model card) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión; ventana de entrenamiento de 448 × 448 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder–decoder residual que recibe un plano en escala de grises renderizado y predice ocho canales a la resolución de entrada: probabilidad densa de cinta, geometría de línea central, anchura local y evidencia de interrupciones, entre otros. El entrenamiento parte de inicialización aleatoria con ventanas de 448 × 448 px, 22 muestras por actualización, optimizador AdamW, tasa de aprendizaje máxima de 0,0013 y 14.500 actualizaciones. La validación selecciona los pesos de media móvil y los umbrales globales de trazado, que se almacenan junto con los pesos en `model.safetensors`.

Toda la supervisión de fibras proviene de la tabla de superficies de ATLAS-30K, cuyas anotaciones de fibras fueron generadas con un modelo privado. La partición evita fugas agrupando parches con identificador de grupo común o cajas delimitadoras 3D cercanas en el mismo split. El conjunto de entrenamiento contiene 27.597 superficies y 95.359 trazas de fibra; el de validación, 881 superficies y 2.892 trazas; el de test, 881 superficies y 3.013 trazas. Los 36 papiros contribuyen imágenes de entrenamiento.

## Capacidades

- Predicción de un mapa denso de probabilidad de cinta a resolución de entrada.
- Estimación de geometría de línea central y anchura local de cada fibra.
- Detección de evidencias de interrupción y propuesta de enlaces entre tramos separados.
- Exportación de fibras individuales como polilíneas de anchura variable en SVG y JSON (identificadores, puntuaciones, tramos visibles y enlaces propuestos).
- Mantenimiento de identidad compartida entre tramos visibles separados cuando el enlace supera el umbral configurado.
- Entrada en PNG o TIFF de 8 o 16 bits en escala de grises; los píxeles a cero marcan material ausente.
- Soporte de coordenadas TIFXYZ mediante los argumentos `--tifxyz` y `--volume`.
- Modo `--fields` para obtener mapas densos de puntuación y geometría, y `--max-gap 0` para desactivar el enlazado.

## Casos de uso

- Reconstrucción de la estructura del papiro en el Vesuvius Challenge: el modelo traza fibras anchas sobre superficies aplanadas de CT y permite reconstruir la disposición física del papiro antes de abordar la lectura de texto.
- Segmentación de superficies en pipelines de investigación: integrado en un flujo que renderiza planos en escala de grises desde volúmenes CT y exporta trazas vectoriales para análisis posteriores.
- Análisis de daño y continuidad: la predicción de interrupciones y los enlaces propuestos permiten estudiar roturas y reconstruir tramos separados de una misma fibra, siempre con verificación independiente.
- Medición de anchura de fibra: la salida de anchura local con error absoluto medio de 0,51 px en líneas centrales emparejadas sirve para caracterizar la morfología de la fibra.
- Generación de anotaciones asistidas: las trazas exportadas en JSON y SVG pueden usarse como punto de partida para revisión humana o para entrenar modelos adicionales.
- Procesamiento por lotes de parches en CPU: el ejemplo de la model card procesa una imagen de 390 × 340 px en CPU y devuelve 5 fibras en 7 tramos visibles, lo que permite ejecutar el trazado en equipos sin GPU.
- Investigación sobre tomografía de papiros: el modelo y su código de evaluación sirven como línea base reproducible para comparar métodos de trazado de fibras.

## Benchmarks y rendimiento

Los datos publicados miden la concordancia con las anotaciones de ATLAS-30K sobre las 881 imágenes de test a resolución original (una vista por imagen). No constituyen una medida de identidad física de la fibra, que carece de verdad de referencia independiente.

| Medición | Precisión | Recuperación | F1 |
|---|---:|---:|---:|
| Longitud de línea central visible | 94,89 % | 98,23 % | 96,53 % |
| Fibras individuales | 95,41 % | 97,91 % | 96,64 % |
| Enlaces entre interrupciones | 84,95 % | 86,81 % | 85,87 % |

Métricas adicionales:

| Métrica | Valor |
|---|---|
| Dice de cinta (umbral 0,5) | 95,80 % |
| Error absoluto medio de anchura en líneas centrales emparejadas | 0,51 px |
| Fibras de referencia emparejadas | 2.950 de 3.013 |
| Enlaces de referencia emparejados | 237 de 273 |

Criterios de evaluación: las líneas centrales se emparejan dentro de 3 px y se ponderan por longitud de arco; el emparejamiento uno a uno de fibras exige al menos la mitad de la longitud visible de cada traza; los enlaces se puntúan por separado con ambos extremos dentro de 10 px en cualquier orden.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 6,86 millones de parámetros y predicción a resolución de entrada, el consumo es reducido y compatible con CPU.
- GPU recomendadas: no disponible; el ejemplo de la model card se ejecutó en CPU.
- Compatibilidad con GPU de consumo: previsiblemente sí (el tamaño de pesos es de decenas de megabytes), aunque no se publican requisitos oficiales.
- Despliegue: inferencia mediante el script `predict.py` del repositorio oficial con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; la model card solo indica que el ejemplo en CPU procesó una imagen de 390 × 340 px y devolvió 5 fibras en 7 tramos visibles, sin tiempos.
- Entorno: Python 3.12 y una build de PyTorch adecuada al dispositivo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los benchmarks publicados solo comparan el modelo con las anotaciones de ATLAS-30K.

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| atlas-fiber-2D | 6,88 M | 448 × 448 px (entrenamiento) | F1 96,53 % en línea central, Dice 95,80 % | MIT | Hub de Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las fibras muy finas, muy curvadas, con grandes cambios de tamaño de píxel, superficies rasgadas o láminas superpuestas degradan la precisión.
- La mayoría de los parches tienen fibras aproximadamente horizontales, lo que introduce un sesgo de orientación.
- El paso de origen varía entre 7,9 y 9,6 µm por píxel; fuera de ese rango el rendimiento no está caracterizado.
- Todas las imágenes de test contienen al menos una fibra anotada, por lo que los falsos positivos en superficies vacías no están medidos.
- Un enlace propuesto necesita verificación independiente antes de establecer continuidad física.
- Los identificadores de fibra son locales a una única imagen de entrada.
- La evaluación mide concordancia con anotaciones generadas por un modelo privado, no identidad física de la fibra.
- Riesgo de alucinación en sentido literal no aplica (no es un modelo generativo de texto), pero sí existe el riesgo de trazar fibras inexistentes en superficies sin anotación supervisada.
- Sesgos conocidos no documentados; el dataset procede de 36 papiros del Vesuvius Challenge, lo que limita la generalización a otros materiales o escaneos.
- Licencia MIT para código y pesos; los escaneos CT enlazados mantienen sus propios términos de datos y citación, que deben respetarse.
- Discrepancia menor entre el número de parámetros de los metadatos del Hub (6.881.752) y de la model card (6.864.232).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Qualzz20/atlas-fiber-2D
- Pesos: https://huggingface.co/Qualzz20/atlas-fiber-2D/blob/main/model.safetensors
- Licencia: https://huggingface.co/Qualzz20/atlas-fiber-2D/blob/main/LICENSE
- Informe de test completo: https://huggingface.co/Qualzz20/atlas-fiber-2D/blob/main/test.json
- Código y entrenamiento: https://github.com/Qualzz/atlas-fiber-2D
- Código de evaluación: https://github.com/Qualzz/atlas-fiber-2D/blob/main/atlas_fiber/metrics.py
- Dataset ATLAS-30K: https://huggingface.co/datasets/Qualzz20/ATLAS-30K
- Tabla de superficies de ATLAS-30K: https://huggingface.co/datasets/Qualzz20/ATLAS-30K/tree/b1761069bea4b9aa3fe8f788c8417e5dd18b7fed/surfaces
- Datos y condiciones del Vesuvius Challenge: https://scrollprize.org/data
- Volumen PHerc1756p (distribución Volcomp de Forrest McDonald): https://dl.ash2txt.org/community-uploads/forrest/volcomp/PHerc1756p/volumes/
