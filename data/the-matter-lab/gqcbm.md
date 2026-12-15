# the-matter-lab/GQCBM

## Resumen

GQCBM es un repositorio de checkpoints de PyTorch publicados por the-matter-lab que contiene los modelos entrenados en el trabajo *Learning Quantum Circuit Structure for Born Machines with a Generative Transformer* (Nakamura, Chang, et al.). No es un modelo de lenguaje al uso: se trata de un transformer generativo (policy) entrenado para proponer estructuras de circuitos cuanticos que aproximan el estado objetivo de una Born machine, es decir, un modelo de aprendizaje automatico aplicado a compilacion y diseno de circuitos cuanticos.

El repositorio aloja 52 checkpoints (1,08 GB en total) que cubren todas las figuras y tablas del articulo. Cada fichero `.pt` empaqueta la politica transformer entrenada, su `config` de entrenamiento y el mejor circuito encontrado (`best_ops`, `best_theta`) junto con su `best_kl`. El modelo resuelve el problema de buscar estructuras de circuitos cuanticos que reproduzcan una distribucion de probabilidad objetivo, un cuello de botella habitual en el diseno de Born machines para computacion cuantica.

Su relevancia es acotada al ambito de investigacion: no es un modelo de proposito general, no tiene pipeline de inferencia estandar ni idiomas, y su utilidad es reproducir los resultados del paper y servir de base para experimentos de aprendizaje generativo de circuitos cuanticos. La licencia es MIT, lo que permite reutilizacion y adaptacion con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer generativo (policy) para generar secuencias de operaciones de circuito cuantico |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en PyTorch float, sin cuantizacion publicada) |
| Idiomas soportados | no aplica (modelo no linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (diccionario con politica, `config`, `best_ops`, `best_theta`, `best_kl`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer generativo que actua como politica para construir circuitos cuanticos paso a paso. El modelo genera secuencias de operaciones cuanticas (`best_ops`) y parametros (`best_theta`) que definen una Born machine; el objetivo de entrenamiento es una metrica de divergencia entre la distribucion del circuito generado y la distribucion objetivo. La model card distingue dos configuraciones de perdida: KL y MMD (`config['loss_metric']`). En los checkpoints entrenados con MMD, el campo `best_kl` almacena la menor KL vista durante el entrenamiento, no la KL del circuito guardado, que debe recalcularse con `compute_circuit_stats.py` a partir de `best_ops` y `best_theta`.

No se especifican en la informacion disponible el numero de parametros, el volumen de datos de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se detallan innovaciones tecnicas concretas mas alla del propio esquema de generacion de circuitos y la doble metrica de perdida (KL frente a MMD). El repositorio incluye `REPRODUCE.md`, que mapea cada checkpoint con la figura o tabla correspondiente y con el script de entrenamiento, y `MANIFEST.sha256` con los hashes de todos los ficheros.

## Capacidades

- Generacion de estructuras de circuitos cuanticos (secuencias de operaciones y parametros) que aproximan una Born machine objetivo.
- Optimizacion de circuitos bajo dos objetivos de perdida: KL y MMD.
- Reproduccion de los resultados experimentales del articulo (52 checkpoints que cubren figuras y tablas).
- No dispone de capacidades de generacion de texto, razonamiento linguistico, codigo, matematicas conversacionales, vision ni audio.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingues: no es un modelo de lenguaje.
- Capacidad especial: empaquetado autocontenido de politica, configuracion y mejor circuito encontrado en un unico `.pt`, con verificacion de integridad mediante SHA-256.

## Casos de uso

- Reproduccion de resultados del paper: cargar los checkpoints de `ckpts/` y ejecutar `compute_circuit_stats.py` para recalcular las metricas KL reportadas en figuras y tablas, usando `REPRODUCE.md` como guia de correspondencia.
- Investigacion en compilacion cuantica: utilizar la politica entrenada como inicializacion para buscar circuitos que aproximen estados objetivo en nuevos problemas de Born machines.
- Comparativa de objetivos de entrenamiento: contrastar checkpoints entrenados con KL frente a MMD para evaluar que metrica produce circuitos mas cercanos a la distribucion objetivo.
- Desarrollo de metodos generativos para circuitos: reutilizar el codigo de `the-matter-lab/GQCBM` y los checkpoints como linea base frente a nuevos algoritmos de busqueda de estructura de circuitos.
- Validacion de pipelines de entrenamiento: emplear los logs de `logs/` (semillas de job 39630 y rerun 796452) y `MANIFEST.sha256` para verificar que un pipeline propio reproduce los valores de referencia con n=5 en el caso gaussiano.
- Docencia y formacion: mostrar de forma practica como un transformer generativo puede aprender estructuras de circuitos cuanticos, partiendo de checkpoints ya entrenados para evitar el coste de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona valores de referencia como la KL del caso gaussiano n=5 (G-QCBM+KL) y remite a `compute_circuit_stats.py` y a los logs del repositorio para su recalculo, pero no se incluyen cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa 1,08 GB y cada checkpoint individual es de tamano reducido, pero no se especifica el numero de parametros ni la VRAM necesaria.
- GPU recomendadas: no disponible. Al ser un transformer de investigacion en PyTorch, es previsible que pueda ejecutarse en GPU consumer, pero no hay datos publicados que lo confirmen.
- Cabe en GPU consumer: no confirmado en la informacion disponible.
- Opciones de despliegue: no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI; el despliegue previsto es mediante PyTorch y el codigo del repositorio `the-matter-lab/GQCBM`, con descarga de checkpoints via `huggingface_hub` y `scripts/download_ckpts.py`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (transformers generativos para diseno de circuitos cuanticos) con los que establecer una comparativa de parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe esperarse generacion de texto, codigo ni conversacion.
- El campo `best_kl` en checkpoints entrenados con MMD no corresponde a la KL del circuito guardado; hay que recalcularla con `compute_circuit_stats.py` para no reportar metricas erroneas.
- Los checkpoints estan atados a la configuracion y al codigo del repositorio; cambios en el formato de `config` o en las utilidades de evaluacion pueden romper la reproducibilidad.
- Los logs incluidos tienen rutas de cluster, cuentas y particiones reemplazadas por placeholders, por lo que no son ejecutables directamente.
- No hay informacion sobre sesgos, alucinacion o limitaciones de contexto en el sentido habitual de los LLM; el riesgo principal es de validez experimental (metricas mal interpretadas o circuitos no verificados).
- La licencia MIT permite uso comercial y modificacion con atribucion, pero no hay garantias de idoneidad para produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un uso muy limitado y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/the-matter-lab/GQCBM
- Codigo: https://github.com/the-matter-lab/GQCBM
- Paper (referencia en la model card): *Learning Quantum Circuit Structure for Born Machines with a Generative Transformer* (Nakamura, Chang, et al.); enlace directo no disponible en la informacion proporcionada.
