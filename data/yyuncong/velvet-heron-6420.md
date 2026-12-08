# yyuncong/velvet-heron-6420

## Resumen

Velvet-heron-6420 es un checkpoint de un modelo del mundo (world model) para robótica bimanual desarrollado por el usuario yyuncong. No es un modelo de lenguaje: es un modelo de dinámica directa (forward dynamics) que predice la evolución visual de tres cámaras simultáneas (cabeza, muñeca izquierda y muñeca derecha) a partir de un contexto de recuperación (retrieval) construido sobre una biblioteca de grabaciones. El repositorio ocupa 30,4 GB y se distribuye con licencia OpenMDW-1.1.

El modelo emplea un mecanismo de contexto en el que un selector aprendido ("selector v2") elige fragmentos de la biblioteca de recuperación para rellenar las ranuras de contexto. Se inicializa a partir de un modelo de recuperación de un solo brazo con tres cámaras y se entrena sobre rollouts bimanuales simulados con cámaras de muñeca re-renderizadas. El checkpoint corresponde a la iteración 20000 de un entrenamiento de 20320 iteraciones.

Es relevante porque aborda la predicción de dinámica bimanual multi-vista con un enfoque de recuperación en contexto, lo que permite condicionar la generación en grabaciones reales o simuladas en lugar de depender únicamente de pesos paramétricos. La evaluación incluida compara el selector aprendido con un gemelo de pesos fijos, mostrando mejoras medibles en PSNR sobre conjuntos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo del mundo generativo con contexto de recuperación y selector lineal aprendido |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | K fragmentos, con K uniforme en 1..8 |
| Tipos de cuantizacion | no disponible (checkpoint en bf16) |
| Idiomas soportados | no disponible (modelo de robótica, no lingüístico) |
| Licencia | OpenMDW-1.1 (licencia "other") |
| Formato de pesos | checkpoint DCP del trainer convertido a bf16 |

## Arquitectura y entrenamiento

El modelo es un world model bimanual de tres cámaras: una cámara de cabeza y dos cámaras de muñeca (izquierda y derecha) dispuestas como una tira única. El contexto se rellena mediante recuperación en contexto: un selector aprendido ("selector v2") elige fragmentos de una biblioteca de 178.944 grabaciones. El selector v2 es un puntuador lineal sobre características por fragmento: similitudes con la consulta (acción, pose, imagen, muñeca), indicador de grabación propia y distancia al ancla, pertenencia y rango de reglas, y relaciones de hermano, sesión y tarea. Se reajusta durante el entrenamiento del generador: 8 de cada 508 iteraciones son iteraciones de etiquetado que miden la pérdida del generador con 8 fragmentos candidatos y subconjuntos aleatorios, y un ajuste logístico por pares ponderado por valor produce la siguiente versión.

Los datos de entrenamiento son rollouts bimanuales simulados con cámaras de muñeca re-renderizadas: 36.059 unidades y 142.885 rollouts (expertos más variantes contrafactuales), con las proporciones de muestreo de ese conjunto. Un rollout hermano contrafactual cuenta como idéntico a la consulta desde el primer fotograma en que cualquiera de los brazos aún coincide, de modo que el selector no puede elegir fragmentos que reproduzcan el futuro de la consulta. El entrenamiento se realizó en 2 nodos con 8 H100 cada uno, 20.320 iteraciones (20.000 actualizaciones del generador) con semilla fija. Se entrenó un gemelo de pesos iguales fijos para comparación. La pérdida de entrenamiento descendió de 0,0972 en la iteración 1000 a 0,0825 en la 20000.

## Capacidades

- Predicción de dinámica directa visual multi-vista para escenarios bimanuales con tres cámaras.
- Recuperación en contexto de fragmentos de una biblioteca de grabaciones para condicionar la generación.
- Selección aprendida de contexto mediante un puntuador lineal sobre características de similitud y relaciones.
- Manejo de acciones de pose de efector final realizadas (heredado de la inicialización monobrazo).
- Generación de rollouts contrafactuales con control sobre la coincidencia de brazos para evitar filtración del futuro.
- Evaluación de PSNR por cámara (cabeza, muñeca izquierda, muñeca derecha).
- No soporta tool calling, function calling, agentes lingüísticos ni capacidades multilingües.

## Casos de uso

- Predicción de trayectorias visuales bimanuales en simulación: el modelo genera la evolución de las tres cámaras a partir de un ancla y fragmentos recuperados, útil para planificación y evaluación de políticas en entornos simulados.
- Aumento de datos para entrenamiento de políticas: los rollouts contrafactuales permiten generar variantes de una escena sin reproducir el futuro de la consulta, ampliando la diversidad del conjunto de entrenamiento.
- Evaluación de políticas robóticas: comparar la predicción del modelo con la ejecución real en conjuntos como dosw1, robodojo o yam para medir la fidelidad de la dinámica aprendida.
- Estudio de mecanismos de recuperación en contexto: el selector v2 y su gemelo de pesos fijos permiten analizar el impacto de la selección aprendida frente a la selección uniforme.
- Investigación en world models para manipulación bimanual: sirve como base para experimentos sobre condicionamiento por recuperación y dinámica multi-vista.
- Réplica de experimentos de dinámica directa: el checkpoint, la configuración y el selector permiten reproducir la evaluación con K = 8 y consultas solo de ancla.

## Benchmarks y rendimiento

Evaluación held-out en el checkpoint con K = 8, consultas solo de ancla y selector reejecutado en cada ronda. PSNR por cámara (cabeza / muñeca izquierda / muñeca derecha) y diferencia pareada frente al gemelo de pesos iguales:

| Conjunto | Consultas | PSNR | Diferencia pareada vs gemelo |
|---|---|---|---|
| dosw1 (real) | 210 | 25,30 / 21,92 / 20,92 | +0,64 / +0,81 / +0,67 |
| robodojo real | 600 | 23,01 / 24,45 / 23,27 | +0,51 / +0,79 / +1,27 |
| yam (real) | 600 | 26,19 / 22,41 / 21,73 | +0,71 / +0,60 / +0,50 |
| robodojo sim | 600 | 29,84 / 27,42 / 26,37 | -0,10 / -0,42 / +0,04 |
| cuatro conjuntos agrupados | 2010 | no disponible | +0,40 / +0,38 / +0,61 |

Pérdida de entrenamiento (media sobre las 500 iteraciones previas a cada marca, excluyendo iteraciones de etiquetado):

| Iteración | 1000 | 2000 | 4000 | 8000 | 12000 | 16000 | 20000 |
|---|---|---|---|---|---|---|---|
| Pérdida | 0,0972 | 0,0924 | 0,0896 | 0,0877 | 0,0854 | 0,0842 | 0,0825 |

## Requisitos de hardware

- El entrenamiento se realizó en 2 nodos con 8 H100 cada uno (16 H100 en total).
- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 30,4 GB en bf16.
- GPU recomendadas: H100 para reproducción fiel del entrenamiento; para inferencia no se especifican requisitos.
- No se indica si cabe en GPU de consumo (RTX 4090, etc.).
- Opciones de despliegue: no disponible; el checkpoint es un DCP del trainer convertido a bf16, con `config.pkl` y `router.npz` en la raíz del repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| velvet-heron-6420 | no disponible | K en 1..8 fragmentos | PSNR 20,92-29,84 según conjunto y cámara | OpenMDW-1.1 | Hugging Face |
| Gemelo de pesos iguales fijos (mismo autor) | no disponible | K en 1..8 fragmentos | Inferior en conjuntos reales (diferencias pareadas negativas para el selector) | no disponible | no disponible |
| Otros world models bimanuales | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de robótica, no lingüístico: no soporta generación de texto, código, matemáticas ni capacidades multilingües.
- El contexto está limitado a K fragmentos con K uniforme en 1..8; no se especifica una ventana mayor.
- En el conjunto robodojo sim el selector rinde peor que el gemelo de pesos iguales en las cámaras de cabeza y muñeca izquierda (-0,10 y -0,42 de PSNR), lo que indica que la ventaja del selector no es uniforme entre dominios.
- El selector debe cargarse desde `router.npz`; usar solo `config.pkl` reconstruye el selector versión 0, lo que altera la evaluación respecto al modelo entrenado.
- Los datos de entrenamiento son simulados; el rendimiento en entornos reales puede diferir, aunque la evaluación incluye conjuntos reales.
- Licencia OpenMDW-1.1: es necesario revisar los términos del enlace de licencia para uso comercial y redistribución.
- Riesgo de alucinación visual: al ser un modelo generativo, las predicciones pueden divergir de la dinámica real, especialmente en escenarios no representados en la biblioteca de recuperación.
- No se han publicado datos sobre sesgos, latencia ni requisitos de VRAM para inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yyuncong/velvet-heron-6420
- Licencia OpenMDW-1.1 (NVIDIA Cosmos): https://github.com/NVIDIA/Cosmos/blob/main/LICENSE
