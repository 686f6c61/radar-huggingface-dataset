# Teo-Bou/eflowdepth-experiments

## Resumen

E-FlowDepth (repositorio `Teo-Bou/eflowdepth-experiments`) es una coleccion de checkpoints de investigacion para la estimacion conjunta de flujo optico y profundidad estereo a partir de camaras de eventos. Lo publica el usuario Teo-Bou como material experimental, no como modelo de produccion ni como entrada oficial de un leaderboard. El repositorio agrupa 18 checkpoints actuales y 18 anteriores, acompanados de hojas de entrenamiento, historiales y scripts de evaluacion.

El punto de partida es un modelo E-FlowDepth supervisado entrenado con pesos de DSEC, sobre el que se aplican procesos de fine-tuning con distintas restricciones: numero de vistas, consistencia izquierda-derecha, perdidas de ciclo estereo-temporales, comprobacion forward-backward y mezcla de datos entre DSEC y E-MOTION. Cada configuracion se replica con semillas explicitas (17, 42 y 73) cuando procede, lo que permite analizar varianza entre ejecuciones.

El interes practico del repositorio es metodologico: documenta como cambian los errores de flujo y profundidad al anadir restricciones de consistencia y al mezclar datasets, con evaluacion sobre 116 timestamps de tres secuencias de E-MOTION y 120 de dos secuencias de DSEC. El tamano del repositorio es de 44,5 GB por acumular checkpoints y evidencias de entrenamiento, no por el tamano de un unico modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (red E-FlowDepth para flujo optico y profundidad estereo con camaras de eventos; detalles internos no especificados) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pth`), cargados como `state_dict` con `torch.load` |

## Arquitectura y entrenamiento

El repositorio describe experimentos de adaptacion de un modelo E-FlowDepth que parte de pesos supervisados de DSEC. Las variantes se diferencian por las restricciones de entrenamiento: configuraciones de tres y cuatro vistas, termino de consistencia izquierda-derecha (`lr`, que en la nomenclatura del autor no significa learning rate sino left-right), perdida de ciclo estereo-temporal, perdida de ciclo en coordenadas y comprobacion forward-backward (`fb`). La variante `hybrid` combina perdidas de ciclo en coordenadas y en Census. Los runs principales realizan 1.500 actualizaciones sobre nueve secuencias interiores de E-MOTION, y se repiten con semillas 17, 42 y 73.

Tambien se documentan controles de mezcla de datos DSEC a porcentajes del 0 %, 20 %, 50 % y 100 % de los lotes, con el resto procedente de E-MOTION, usando la semilla 42. La evaluacion emplea 116 timestamps de tres secuencias de E-MOTION y 120 de dos secuencias de DSEC como datos de desarrollo; las anotaciones de destino se usan para evaluar, no en la funcion de perdida durante el entrenamiento. No se especifican tokens, composicion completa del dataset ni uso de RLHF/DPO, por lo que esos datos figuran como no disponibles.

## Capacidades

- Estimacion de flujo optico a partir de camaras de eventos.
- Estimacion de profundidad estereo asociada al flujo.
- Reconstruccion escenica 3D densa bajo el esquema evaluado por el autor.
- Soporte de evaluacion con metricas de error sobre pixeles validos por fotograma, promediadas entre fotogramas.
- Diferenciacion de objetos en movimiento independiente (IMO) en la evaluacion.
- Variantes con restricciones de consistencia: izquierda-derecha, ciclo estereo-temporal, ciclo en coordenadas, forward-backward y combinacion hibrida Census/coordenadas.
- Controles de entrenamiento con mezclas DSEC/E-MOTION para analizar transferencia y dominios.
- No se documentan capacidades de generacion de lenguaje, tool calling, agentes ni procesamiento de audio.

## Casos de uso

- Investigacion en vision por computador con camaras de eventos: el repositorio permite reproducir experimentos de flujo optico y profundidad estereo con semillas controladas y comparar restricciones de consistencia.
- Analisis de ablation sobre perdidas de consistencia: las variantes `lr`, `cycle`, `fb` y `hybrid` permiten medir el impacto de cada termino sobre error global y error en objetos en movimiento.
- Estudio de mezcla de dominios DSEC/E-MOTION: los controles al 0 %, 20 %, 50 % y 100 % sirven para evaluar hasta que punto datos DSEC mejoran la adaptacion sobre secuencias interiores de E-MOTION.
- Replicacion academica de pipelines de evaluacion: los scripts y CSV incluidos permiten contrastar metodologias de evaluacion y evitar comparaciones con poblaciones filtradas de forma distinta.
- Desarrollo de prototipos de percepcion estereo con eventos: los checkpoints pueden cargarse como `state_dict` en un modelo E-FlowDepth compatible para experimentar con reconstruccion 3D.
- Auditoria de resultados previos: las carpetas de experimentos antiguos, runs incompletos e informes archivados permiten rastrear cambios de configuracion entre revisiones.
- Docencia o formacion en vision estereo y flujo optico: las hojas de entrenamiento por run documentan decisiones experimentales y resultados intermedios.

## Benchmarks y rendimiento

Los datos publicados en la model card son resultados de desarrollo, no puntuaciones en un conjunto de test independiente. El autor advierte de que las puntuaciones historicas filtradas no deben interpretarse como precision densa.

| Metrica | Configuracion | Valor |
|---|---|---|
| Error de flujo en objetos en movimiento | Ciclo estereo-temporal | 112,54 px/s |
| Error de flujo en objetos en movimiento | Ciclo + comprobacion forward-backward | 108,57 px/s |
| Error global de flujo | Ciclo estereo-temporal | 76,85 px/s |
| Error global de flujo | Ciclo + comprobacion forward-backward | 80,09 px/s |
| Error de escena en referencia | Prediccion de flujo cero | 2,03 m/s |

Los valores de objetos en movimiento y error global corresponden a medias de tres semillas en el conjunto de desarrollo. El autor senala que las entradas de entrenamiento no fueron identicas en todos los runs.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 44,5 GB por la acumulacion de 18 checkpoints actuales, 18 anteriores y material de entrenamiento, no por un unico modelo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga directa en PyTorch mediante `huggingface_hub.hf_hub_download` y `torch.load(..., weights_only=True)`, con reconstruccion del `state_dict` y eliminacion del prefijo `module.` si procede.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto o dominio | Licencia | Disponibilidad |
|---|---|---|---|---|
| E-FlowDepth experiments (este repo) | Flujo optico y profundidad estereo con eventos | 116 timestamps E-MOTION y 120 DSEC en desarrollo | MIT | Hugging Face |
| No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la informacion proporcionada modelos comparables con datos suficientes para una comparativa cuantitativa.

## Limitaciones y advertencias

- No son modelos de produccion ni resultados oficiales de leaderboard; son runs de investigacion.
- Las anotaciones de destino se usan para evaluacion, no en la perdida de entrenamiento, pero los datos evaluados son de desarrollo y no un test independiente.
- Las entradas de entrenamiento no fueron identicas en todos los runs, lo que limita comparaciones estrictas.
- El script de referencia de E-MOTION ignora por defecto velocidades predichas superiores a 30 m/s, lo que cambia la poblacion evaluada entre modelos; el CSV del autor no aplica ese filtro y usa flujo de escena finito en profundidades de 0,5 a 13 m.
- Predecir flujo cero obtiene 2,03 m/s en la metrica de escena, por debajo de todas las reconstrucciones 3D aprendidas en esta evaluacion; esto indica un regimen de evaluacion poco exigente en esa metrica.
- Los runs incompletos no son checkpoints finales y no deben usarse como resultados.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias de robustez, calibracion ni rendimiento fuera de los dominios E-MOTION y DSEC evaluados.
- No se documentan sesgos, cobertura idiomatica ni comportamiento fuera de camaras de eventos y vision estereo.
- Riesgo de alucinacion no aplica en sentido linguistico, pero si existe riesgo de predicciones densas incorrectas en regiones sin validacion.

## Enlaces

- Hugging Face: https://huggingface.co/Teo-Bou/eflowdepth-experiments
- Revision anterior: https://huggingface.co/Teo-bou/eflowdepth-experiments/tree/db5791ca30cd318ac51a1ab242faecd5a18aa7bc
- Script de evaluacion de E-MOTION: https://github.com/heudiasyc/emotion_utils/blob/979b2cef4559df7943e2a035479a4993b7651a1d/python/evaluation/eval_scene_flow.py#L31-L33
- E-MOTION: https://emotion.hds.utc.fr/
- DSEC: https://dsec.ifi.uzh.ch/
- Ficheros internos citados en la model card: `benchmark.csv`, `aliases.csv`, `old/README.md`, `archive/reports`, `figures`
- Paper, blog y demo: no disponibles en la informacion proporcionada.
