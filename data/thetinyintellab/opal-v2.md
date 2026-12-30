# TheTinyIntelLab/opal-v2

## Resumen

Opal v2 es un modelo de prediccion de crecimiento genetico desarrollado por TheTinyIntelLab, orientado a investigacion en biologia computacional. No es un modelo de lenguaje: se trata de un ensamblado de arboles de decision (seven-member tree ensemble) que estima puntuaciones de crecimiento para pares de genes a partir de datos de cribado genetico (screens) de un solo gen y un pequeno conjunto de pares medidos.

El flujo de uso es especifico: se proporcionan puntuaciones de crecimiento de genes individuales y aproximadamente 20 pares medidos de un cribado; el modelo adapta el ensamblado con esos datos y predice el crecimiento de los pares que se han reservado (held back), con intervalos nominales del 90%. El repositorio ocupa 0,1 GB e incluye pesos, codigo y un ejemplo ejecutable en CPU con Python 3.11 o superior.

Su relevancia actual es acotada pero clara: ofrece una alternativa ligera y reproducible (sin GPU) para priorizar interacciones gen-gen en estudios de CRISPR, con evaluacion publicada sobre holdouts concretos (GSE154112 y BURGOLD25) y licencia GPL-3.0-only para codigo y pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblado de arboles de decision de siete miembros (seven-member tree ensemble), adaptado con datos de calibracion |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | GPL-3.0-only (codigo y pesos); datos de ejemplo y caracteristicas externas bajo los terminos de los avisos de terceros |
| Formato de pesos | Snapshot `v2.0.0` con pesos y hashes de ficheros; paquete Python `opal_research-2.0.0-py3-none-any.whl`; caracteristicas en `depmap_24q4_features.npz` |

## Arquitectura y entrenamiento

El modelo es un ensamblado de siete arboles de decision que se adapta a los datos del usuario: recibe puntuaciones de crecimiento de genes individuales y unos 20 pares medidos procedentes de un cribado, y con ellos ajusta el ensamblado para predecir los pares reservados. El ejemplo incluido utiliza 20 pares medidos y 17 caracteristicas integradas (built-in features), y devuelve predicciones junto con intervalos nominales del 90%.

La evaluacion publicada compara dos configuraciones de caracteristicas: la de 17 caracteristicas redujo el error limpio un 5,07% frente a la linea base de nueve caracteristicas en 16 laboratorios de desarrollo, mientras que la configuracion de investigacion con 84 caracteristicas lo redujo un 18,19%. En el holdout de un solo disparo GSE154112, el error limpio fue 0,9968 veces la linea base y el error con calibracion corrupta fue 0,9570 veces la linea base. En BURGOLD25, la linea base fue superior en todos los presupuestos no nulos. El snapshot incluye el commit de origen y los hashes de ficheros junto a los pesos. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset de entrenamiento ni el uso de RLHF/DPO (no aplicables a este tipo de modelo).

## Capacidades

- Prediccion de crecimiento para pares de genes reservados (held-back pairs) a partir de puntuaciones de un solo gen y unos 20 pares medidos.
- Adaptacion del ensamblado de siete arboles con los datos de calibracion proporcionados por el usuario.
- Estimacion de incertidumbre mediante intervalos nominales del 90%.
- Soporte de dos configuraciones de caracteristicas: 17 caracteristicas integradas y 84 caracteristicas en la configuracion de investigacion.
- Ejecucion en CPU con Python 3.11 o superior mediante el paquete `opal_research`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues (no aplica).

## Casos de uso

- Priorizacion de interacciones gen-gen en cribados CRISPR: dado un cribado con puntuaciones de genes individuales y unos 20 pares medidos, el modelo estima el crecimiento de los pares no medidos para decidir que combinaciones validar experimentalmente.
- Diseno de experimentos de seguimiento: los intervalos nominales del 90% permiten seleccionar pares con alta incertidumbre o con prediccion extrema como candidatos para validacion en laboratorio.
- Analisis de datos de DepMap Public 24Q4: el ejemplo incluido usa la cache de caracteristicas derivada de DepMap (CC BY 4.0) para reproducir el flujo completo en CPU.
- Evaluacion reproducible en entornos sin GPU: al ejecutarse en CPU con Python 3.11+, es adecuado para laboratorios con recursos de computo limitados o para pipelines de analisis ligeros.
- Comparacion de configuraciones de caracteristicas: permite medir el efecto de pasar de 17 a 84 caracteristicas sobre el error limpio en un conjunto de laboratorios de desarrollo.
- Analisis de robustez ante calibracion corrupta: el modelo se evaluo en el holdout GSE154112 con calibracion corrupta (error 0,9570 veces la linea base), lo que lo hace util para estudiar sensibilidad a datos de calibracion ruidosos.
- Investigacion metodologica sobre adaptacion de ensamblados: el codigo y los pesos con hashes permiten reproducir y auditar el ajuste del ensamblado de siete arboles en estudios comparativos.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Configuracion de 17 caracteristicas frente a linea base de 9 caracteristicas (16 laboratorios de desarrollo) | Reduccion del error limpio del 5,07% |
| Configuracion de investigacion de 84 caracteristicas frente a linea base | Reduccion del error limpio del 18,19% |
| Holdout GSE154112 (un solo disparo), error limpio | 0,9968 veces la linea base |
| Holdout GSE154112 (un solo disparo), error con calibracion corrupta | 0,9570 veces la linea base |
| BURGOLD25 | La linea base fue superior en todos los presupuestos no nulos |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo se ejecuta en CPU y el repositorio ocupa 0,1 GB.
- GPU recomendadas: no aplica; el flujo de ejemplo esta disenado para CPU.
- Cabe en consumer GPU: no aplica (no requiere GPU).
- Opciones de despliegue: paquete Python `opal_research` instalado con `python -m pip install ./opal_research-2.0.0-py3-none-any.whl` y ejecucion con `python example.py ./depmap_24q4_features.npz`; requiere Python 3.11 o superior.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (prediccion de crecimiento de pares de genes mediante ensamblados de arboles adaptados a cribados CRISPR).

## Limitaciones y advertencias

- En el conjunto BURGOLD25 la linea base supero al modelo en todos los presupuestos no nulos, lo que indica que la ventaja del modelo no es universal.
- El modelo depende de la calidad de los datos de calibracion: en GSE154112 el error con calibracion corrupta fue 0,9570 veces la linea base, y el autor reporta explicitamente el efecto de la calibracion corrupta.
- Requiere proporcionar puntuaciones de un solo gen y aproximadamente 20 pares medidos; con menos datos o datos de baja calidad la adaptacion del ensamblado puede degradarse.
- La configuracion de 17 caracteristicas solo mejora un 5,07% el error limpio frente a la linea base en 16 laboratorios de desarrollo, frente al 18,19% de la configuracion de 84 caracteristicas.
- Licencia GPL-3.0-only para codigo y pesos: restringe el uso comercial y obliga a liberar obras derivadas bajo la misma licencia.
- Los datos de ejemplo y las caracteristicas externas (DepMap Public 24Q4, CC BY 4.0) mantienen los terminos registrados en los avisos de terceros, que deben revisarse antes de su redistribucion.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion (no aplica a un modelo predictivo numerico) ni limitaciones de idioma o contexto (no aplica).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/TheTinyIntelLab/opal-v2
- Codigo fuente (tag v2.0.0): https://github.com/TheTinyIntelLab/opal/tree/v2.0.0
- Preprint: https://github.com/TheTinyIntelLab/opal/blob/v2.0.0/docs/preprint.md
- Model card completa: https://github.com/TheTinyIntelLab/opal/blob/v2.0.0/docs/model_card.md
