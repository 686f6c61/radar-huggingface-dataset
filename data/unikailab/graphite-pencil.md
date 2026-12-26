# UnikAILab/graphite-pencil

## Resumen

Graphite Pencil es un modelo de aprendizaje por refuerzo desarrollado por UnikAILab (UnikAI Lab) bajo la variante interna BIB-3, orientado a la seleccion de consignas de control en entornos industriales. No es un modelo de lenguaje: no procesa texto ni genera respuestas, sino que en cada decision elige entre los ajustes ya permitidos por la instalacion (bombas de agua, ajuste de maquinaria, reposicion de inventario). Todo el modelo cabe en un unico fichero `graphite-pencil.npz` de unos 0.2 GB y se ejecuta en CPU con unicamente numpy como dependencia.

La propuesta tecnica se apoya en tres restricciones de diseno: no usa retropropagacion (no-backprop), no requiere nube ni GPU, y no puede inventar ajustes fuera del conjunto declarado por el sitio. Incorpora un mecanismo de validacion en produccion que reserva aproximadamente una decima parte del tiempo de decision a la regla habitual de la instalacion, de modo que la mejora se mide en el propio emplazamiento y se revierte automaticamente si el modelo rinde claramente peor. Ademas soporta aprendizaje continuo en marcha.

Su relevancia actual es acotada pero concreta: ofrece una alternativa ligera y auditable a DQN para tareas de control repetitivas, con resultados publicados por el autor en tres simuladores (bombas de agua, Siemens Industrial Benchmark y `gym-invmgmt`). El propio autor advierte de que solo se ha probado en simuladores y nunca en una planta real. La ficha se publico en Hugging Face el 23 de diciembre de 2026 y, en el momento de la consulta, registra 0 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el autor la describe como "small brain" sin red neuronal con retropropagacion; variante BIB-3, sin detalle de capas ni tipo de funcion de aproximacion) |
| Parametros totales | No disponible (el repo ocupa 0.2 GB, incluido el fichero `graphite-pencil.npz`) |
| Parametros activos | No disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (no aplica: no es un modelo de texto; la entrada es un vector de lecturas del emplazamiento) |
| Tipos de cuantizacion | No disponible (el artefacto se distribuye como `.npz`; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (no procesa lenguaje natural) |
| Licencia | CC BY-SA 4.0 (cc-by-sa-4.0) |
| Formato de pesos | `.npz` (fichero `graphite-pencil.npz`); instaladores `.whl` para Windows (`cp310-abi3-win_amd64`) y universal (`py3-none-any`) |

Otros metadatos: `pipeline_tag` = `reinforcement-learning`, `library_name` = `graphite-pencil`, tags `reinforcement-learning`, `control`, `industrial`, `energy`, `water`, `continual-learning`, `no-backprop`.

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla del nombre de la variante (BIB-3) y de la declaracion explicita de que no emplea retropropagacion ("no-backprop"). El modelo funciona como un selector de acciones discretas: en cada paso de decision recibe un vector de lecturas y devuelve uno de los ajustes predefinidos por el sitio. Un mismo fichero aloja tres trabajos entrenados: `pumps` (bombas de agua), `shop` (reposicion de inventario) y `machine` (ajuste de maquinaria sobre el Siemens Industrial Benchmark).

El entrenamiento descrito en la model card se apoya en evaluacion sobre casos no vistos ("exam", con aprendizaje desactivado) y en aprendizaje continuo en produccion: el usuario puede enviar una recompensa escalar por cada decision (`reward`) y el modelo actualiza su politica en marcha. Para el trabajo `machine`, el autor indica que el modelo aprendio unicamente de sus propias "facturas" (costes observados), sin simulador de practica. Para `pumps`, si se proporciona la tarifa, el modelo construye un gemelo ("twin") del emplazamiento a partir de las lecturas propias y practica sobre el; esta practica dura aproximadamente medio minuto y bloquea la siguiente respuesta hasta completarse. Para nuevos trabajos el usuario puede crear un `job` indicando numero de lecturas y de ajustes (`pencil.job("fan", readings=4, settings=3)`), empezando en blanco si se omite `start_from`.

No se documentan en la informacion disponible el numero de tokens, composicion de dataset, ni el uso de tecnicas como RLHF o DPO (no aplica al no ser un modelo de lenguaje).

## Capacidades

- Seleccion de consignas de control entre un conjunto finito de ajustes permitidos por la instalacion; el modelo no puede generar ajustes fuera de ese conjunto.
- Aprendizaje por refuerzo sin retropropagacion, ejecutable en CPU con numpy.
- Aprendizaje continuo en produccion mediante recompensas escalares enviadas por decision.
- Aprendizaje de nuevos trabajos arbitrarios definiendo el numero de lecturas y de ajustes.
- Modo `advise_only` (solo recomendacion) y modo activo, configurable mediante `site.json`.
- Construccion de un gemelo digital del emplazamiento a partir de lecturas y tarifa (en el trabajo `pumps`) para practicar antes de actuar.
- Mecanismo de seguridad por defecto: si falta una lectura o esta fuera de rango, se ejecuta el ajuste por defecto del sitio; se reserva aproximadamente un 10% del tiempo a la regla habitual para medir la mejora y revertir si el modelo rinde claramente peor.
- Interfaz de linea de comandos (`new`, `run`, `serve`) con una linea JSON de entrada y una de salida, y servidor HTTP local.
- No soporta generacion de texto, vision, audio, tool calling ni agentes conversacionales; no es un modelo multimodal ni multilingue.

## Casos de uso

- Gestion energetica de estaciones de bombeo: el modelo elige la consigna de cada bomba a partir de las lecturas del emplazamiento. El autor reporta un coste de 563 frente a 603 de la regla ajustada del sitio en 16 plantas nuevas, es decir, alrededor de un 7% menos, con mejora en 14 de esas 16 plantas.
- Ajuste de maquinaria con desgaste oculto y costes retardados: sobre el Siemens Industrial Benchmark, el modelo reduce el coste por paso un 8% respecto a la regla del sitio (146.0 frente a 158.7) en 64 tramos nuevos de carga, con mejora en 63 de ellos.
- Reposicion de inventario en comercio minorista: en 10 tiendas nuevas del simulador `gym-invmgmt` obtiene una mejora de aproximadamente el 3% en beneficio respecto a la regla ajustada (-9.6 frente a -9.3, donde valores negativos indican beneficio).
- Implantacion con red de seguridad en activos existentes: el despliegue con `advise_only` permite evaluar recomendaciones sin actuar, y el reparto de aproximadamente un 10% del tiempo a la regla del sitio permite cuantificar el ahorro en la propia instalacion antes de activar el control.
- Adaptacion a instalaciones distintas de las de entrenamiento: omitiendo `start_from`, el modelo arranca en blanco y aprende la instalacion con recompensas por decision, util en activos de control antiguo o con curva propia.
- Practica previa sin tocar el activo fisico: en bombas, el gemelo construido a partir de las lecturas del sitio (con tarifa disponible) permite entrenar aproximadamente medio minuto antes de actuar; el autor reporta 502 al dia durante un ano en 12 plantas nuevas, frente a 506 congelado y 572 de la regla ajustada.
- Integracion en sistemas de control basados en archivos o HTTP: la salida JSON (`preset`, `by`, `brain_says`) y el comando `serve` local facilitan el enganche con SCADA o scripts existentes sin dependencias de nube.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a tres tareas de simulacion, evaluadas sobre casos no vistos con el aprendizaje desactivado. Costes: menor es mejor.

| Trabajo | Pencil | Regla ajustada del sitio | Mejor sin red neuronal | DQN (con retropropagacion) |
|---|---|---|---|---|
| Bombas de agua (dinero por dia) | 563 | 603 | 600 | 565 |
| Ajuste de maquinaria (coste por paso) | 146.0 | 158.7 | 150.9 | 145.6 |
| Reposicion de tienda (dinero por dia; negativo es beneficio) | -9.6 | -9.3 | -9.3 | -9.6 |

Notas del autor: las puntuaciones son medias de tres "cerebros" y el fichero publicado es el primero de ellos. El modelo supera a la regla ajustada en los tres trabajos (aproximadamente 7% en bombas, 8% en maquinaria y 3% en tienda) y queda empatado con DQN, no por encima. En el trabajo `pumps`, el gemelo sin "cerebro" obtuvo 500, comparable al gemelo con modelo (502): cuando las curvas de bomba son conocidas, segun el autor, puede que no se necesite el modelo. En `machine`, un planificador con acceso a todas las variables ocultas obtined 145.4, lo que deja poco margen de mejora.

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, al no ser aplicables a este tipo de modelo.

## Requisitos de hardware

- Inferencia en CPU: el autor indica explicitamente que se ejecuta en CPU con numpy, sin nube. No se especifica VRAM porque no se requiere GPU.
- GPU: no disponible / no aplicable. No se documentan requisitos ni recomendaciones de GPU (A100, H100, RTX 4090 u otras).
- Tamanio del artefacto: 0.2 GB para el repositorio completo, lo que permite ejecucion en equipos industriales modestos.
- Rendimiento: la rueda de Windows incorpora una version en Rust mas rapida; la rueda universal (`py3-none-any`) es numpy puro, aproximadamente tres veces mas lenta. No se publican cifras de latencia por decision ni de throughput.
- Coste de practica: alrededor de medio minuto tras la practica sobre el gemelo, durante el cual la siguiente respuesta queda bloqueada hasta completarla.
- Despliegue: instalacion mediante `pip install` de la rueda correspondiente; comandos `graphite-pencil new`, `run` y `serve`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplica).
- Nota: las cuentas de coste y rendimiento del autor estan en entornos simulados; no hay mediciones en planta real.

## Comparativa con modelos similares

| Modelo / enfoque | Tipo | Coste bombas | Coste maquinaria | Coste tienda | Retropropagacion | Distribucion | Licencia |
|---|---|---|---|---|---|---|---|
| Graphite Pencil (BIB-3) | RL sin retropropagacion | 563 | 146.0 | -9.6 | No | Un `.npz` + `.whl` | CC BY-SA 4.0 |
| DQN (referencia del autor) | RL con red neuronal | 565 | 145.6 | -9.6 | Si | No disponible | No disponible |
| Regla ajustada del sitio | Regla heuristica | 603 | 158.7 | -9.3 | No | Especifica del sitio | No aplica |
| Mejor sin red neuronal | Regla de relojeria sin aprendizaje | 600 | 150.9 | -9.3 | No | No disponible | No disponible |
| Planificador con variables ocultas | Planificador | No disponible | 145.4 | No disponible | No disponible | No disponible | No disponible |

Segun el autor, el modelo esta al mismo nivel que DQN en los tres trabajos; sus ventajas son el empaquetado de varios trabajos en un solo fichero, la ausencia de retropropagacion y los mecanismos de seguridad orientados a un sitio en produccion. No se dispone de informacion sobre modelos comparables de terceros en la misma categoria.

## Limitaciones y advertencias

- Solo probado en simuladores. Ninguna bomba, tienda ni maquina real ha sido operada por el modelo; el autor recomienda empezar en `advise_only` y mantener los limites de seguridad propios.
- El trabajo `machine` conoce una sola maquina (la simulada por Siemens); cualquier maquina real requiere su propio aprendizaje.
- En bombas, el tanque salio de su rango seguro 0.27 minutos por dia en la peor prueba congelada; la regla ajustada nunca lo hizo. El modelo no puede compensar una bomba de seguridad desgastada.
- En bombas, el ano de demanda 2012 del examen tambien se uso para examinar versiones anteriores; las plantas si son nuevas, pero el ano de demanda no es completamente independiente.
- Los precios del trabajo de bombas son inventados ("made up"), segun se indica en la model card (texto truncado en la informacion disponible).
- Riesgo de alucinacion: no aplica en el sentido habitual, pero el modelo esta restringido a elegir ajustes ya permitidos y nunca puede inventar una consigna; aun asi, la seleccion puede no ser optima en condiciones no vistas.
- Idioma y contexto: no aplica; no procesa contexto textual ni tiene cobertura linguistica medible.
- Licencia CC BY-SA 4.0: permite uso comercial con atribucion y obliga a compartir obras derivadas bajo la misma licencia y a indicar cambios. Conviene revisar implicaciones si el modelo se incrusta en un producto propietario.
- Senales de madurez: 0 descargas y 0 likes al consultar; el activo se publico el 23 de diciembre de 2026, por lo que no hay evidencia comunitaria de validacion independiente.
- Dependencias de plataforma: la version Rust solo esta en la rueda de Windows; en Linux y macOS la rueda numpy es aproximadamente tres veces mas lenta.
- El reparto de aproximadamente un 10% del tiempo a la regla habitual reduce el ahorro maximo alcanzable y debe tenerse en cuenta al estimar el retorno economico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UnikAILab/graphite-pencil
- Repositorio de ficheros: https://huggingface.co/UnikAILab/graphite-pencil/tree/main
- Codigo fuente en GitHub: https://github.com/tgakathunderr/graphite-pencil
- Identificador de variante: `graphite_pencil/bib3/PINNED.txt` (en el repositorio GitHub)
- Informe de bombas de agua: `reports/kaggle-2/REPORT.md` (en el repositorio GitHub)
- Informe de gemelo y explotacion: `reports/on-the-job/REPORT.md` (en el repositorio GitHub)
- Informe de maquinaria: `reports/next-jobs/MACHINE.md` (en el repositorio GitHub)
- Notas preliminares de maquinaria: `reports/next-jobs/SETTLED.md` (en el repositorio GitHub)
- Siemens Industrial Benchmark: https://github.com/siemens/industrialbenchmark
