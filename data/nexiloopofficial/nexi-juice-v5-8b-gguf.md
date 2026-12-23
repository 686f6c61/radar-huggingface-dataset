# nexiloopofficial/nexi-juice-v5-8b-GGUF

## Resumen

NEXI Juice v5 (8B) es un ajuste fino de Qwen3-8B orientado exclusivamente a la generacion de paginas web completas y autocontenidas (HTML con CSS en linea) a partir de un brief de una linea. Lo desarrolla nexiloopofficial dentro de la linea de modelos NEXI, y se distribuye unicamente en formato GGUF Q4_K_M para inferencia en CPU con llama.cpp, sin necesidad de GPU ni servicios en la nube.

El modelo se entrena con LoRA de rango 16 fusionado en los pesos base, y su pipeline de datos exige que cada ejemplo de entrenamiento haya sido renderizado en navegador y superado un control de calidad antes de entrar en la mezcla. La quinta iteracion de la linea se posiciona como una mejora de robustez respecto al campeon anterior de 4B: mantiene la media de rubrica (89,1 en ambos) pero mejora el contraste renderizado (90,6% frente a 85,5%) y reduce a la mitad las paginas con bucles de copia.

Es relevante ahora porque demuestra un caso de uso muy acotado (generacion de diseno web local) con evaluacion multi-semilla reproducible, y porque documenta explicitamente sus fallos, algo poco habitual en ajustes finos comunitarios. No es un modelo de chat general: fue entrenado solo para generacion de diseno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen3-8B) |
| Parametros totales | 8B (heredados de Qwen/Qwen3-8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; el ejemplo de uso configura n_ctx=8192 |
| Tipos de cuantizacion | Q4_K_M (GGUF, llama.cpp) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only denso, y se ajusta mediante LoRA de rango 16 que posteriormente se fusiona en los pesos base. No hay cambios de arquitectura: la innovacion esta en el pipeline de datos, donde cada ejemplo fue renderizado en navegador y filtrado por calidad antes de incorporarse al conjunto de entrenamiento.

Se evaluaron los checkpoints 150, 225 y 300; el 225 gano el barrido y la comparacion multi-semilla. Los checkpoints posteriores no mejoran, con un acantilado de sobreajuste medido que se repitio en tres generaciones de la linea. La evaluacion usa 2 semillas x 10 briefs x 20 muestras por modelo, con puntuacion por rubrica y medicion de contraste sobre paginas renderizadas, replicada en dos maquinas distintas. No se indica el numero de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Generacion de paginas HTML completas y autocontenidas: CSS en linea, sin recursos externos, con media queries para diseno responsive.
- Produccion de una especificacion de direccion de diseno en JSON seguida del documento HTML que la implementa.
- Tipografia, paleta de color, layout multiseccion y redaccion de copy (tipicamente 150-200 palabras de texto real por pagina).
- Especializado en briefs de marketing, landing pages, portfolios, editoriales, dashboards, e-commerce y SaaS.
- No es un modelo de chat general: no hay soporte documentado de tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Prototipado rapido de landing pages: a partir de un brief de una linea el modelo emite un spec JSON y el HTML completo, que se extrae del primer `<html` al `</html>` y se abre en el navegador para revision inmediata.
- Generacion de portfolios y paginas editoriales en entornos sin GPU: al ejecutarse con llama.cpp en CPU sobre 6-7 GB de RAM, encaja en portatiles de 8 GB y resulta adecuado para talleres o aulas sin acceso a aceleradores.
- Creacion de dashboards y vistas SaaS de caracter estatico: el modelo cubre layout multiseccion y copy real, util como punto de partida antes de conectar datos reales.
- Maquetas de e-commerce y paginas de producto: sirve para generar variantes visuales rapidas que luego se refinan manualmente, aprovechando el control de contraste medido (90,6% de aprobados WCAG en render).
- Generacion de paginas de marketing para campanas: permite producir varias propuestas por brief con temperatura 0,7 y seleccionar la mejor segun rubrica, ya que el modelo fue entrenado especificamente en ese dominio.
- Pipeline de generacion offline en CI o entornos air-gapped: al no depender de la nube ni de GPU, puede integrarse en scripts de build que produzcan paginas estaticas de demostracion o documentacion.
- Evaluacion de calidad de diseno generado: el propio modelo y su metodologia de medicion (rubrica, contraste renderizado, multi-semilla) sirven como referencia para comparar otros generadores de HTML.

## Benchmarks y rendimiento

Los datos provienen de evaluacion controlada sobre briefs reservados, temperatura 0,7, puntuacion por rubrica y medicion de contraste sobre paginas renderizadas en navegador, con 2 semillas x 10 briefs x 20 muestras por modelo, replicado en dos maquinas.

| Metrica | Campeon anterior (4B v4r4) | NEXI Juice v5 (ck225) |
|---|---|---|
| Media de rubrica | 89,1 | 89,1 (empate exacto, t pareada = -0,02) |
| Tasa de aprobado de contraste WCAG (render) | 85,5% | 90,6% |
| Peor contraste por pagina | 29% (catastrofico) | 60% |
| Paginas con violaciones de bucle de copia | 8/20 | 4/20 |
| Picos de puntuacion | ~96 | dos 100 perfectos |

La replicacion en una segunda maquina con distinto hardware y las mismas semillas no mostro diferencias significativas entre checkpoints. La conclusion del autor es que v5 es una mejora de robustez, no de techo de calidad, a cambio de duplicar el tamano respecto al campeon de 4B. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para inferencia en CPU. RAM estimada de 6-7 GB en inferencia con Q4_K_M (5,0 GB de archivo), justo en maquinas de 8 GB y comodo en 16 GB.
- GPU recomendadas: no se especifican; el tag `cpu-inference` y el ejemplo con llama.cpp indican ejecucion en CPU x86 moderna con AVX2.
- Cabe en GPU consumer: no hay datos publicados; al ser un GGUF Q4_K_M de 5 GB, tecnicamente podria cargarse en GPUs con 8 GB o mas via llama.cpp, pero no esta documentado por el autor.
- Opciones de despliegue: llama.cpp y llama-cpp-python (ejemplo oficial con `n_ctx=8192`, `n_threads=8`); el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: el autor indica velocidad de decodificacion "a velocidad de lectura o superior" en CPU x86 modernas, sin cifras exactas de tok/s, que dependen de nucleos y AVX2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NEXI Juice v5 (8B) | 8B | No disponible (ejemplo con 8192) | Generacion de diseno web / HTML | Apache-2.0 | GGUF en Hugging Face |
| NEXI Juice v4r4 (4B) | 4B | No disponible | Generacion de diseno web / HTML | Apache-2.0 (base Qwen3-4B-Instruct-2507) | Campeon anterior de la misma linea |
| Qwen3-8B (base) | 8B | No disponible en esta ficha | Modelo generalista de texto y razonamiento | Apache-2.0 | Pesos en Hugging Face |

La comparativa mas directa es con el campeon anterior de la propia linea (4B v4r4): misma media de rubrica, mejor contraste y menos bucles de copia, a cambio del doble de tamano. Frente al Qwen3-8B base, Juice v5 sacrifica generalidad para especializarse en generacion de HTML disenado. No se dispone de datos de otros modelos comparables de generacion de diseno web en la informacion proporcionada.

## Limitaciones y advertencias

- Circularidad de copy residual: incluso las mejores paginas repiten frases literalmente entre secciones; solo aproximadamente el 9% de las generaciones crudas superan el validador de calidad mas estricto. Es la debilidad principal reconocida de la linea.
- Las puntuaciones de benchmark de una sola muestra se inflan entre 5 y 8 puntos respecto a la verdad visual; la medicion multi-semilla es obligatoria para comparaciones reales.
- No es un modelo de chat general: fue entrenado exclusivamente en generacion de diseno, por lo que su comportamiento fuera de ese dominio no esta garantizado.
- La restriccion principal de calidad es el dato de entrenamiento, no la capacidad: duplicar parametros no produjo ganancia en la media de rubrica.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion en copy y datos de marca: no cuantificado en la model card, pero el fallo documentado de bucles de copia apunta a ese tipo de deriva.
- Limitaciones de contexto e idioma: no disponibles; no se documentan idiomas soportados ni longitud de contexto oficial.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso; el modelo base es Qwen3-8B, tambien Apache-2.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el recuento de parametros no esta verificado; el tamano de 8B se infiere del modelo base declarado.
- El modelo se publica solo en Q4_K_M; no hay variantes de mayor o menor cuantizacion en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/nexiloopofficial/nexi-juice-v5-8b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Informe completo de evidencia (telemetria, puntuaciones por brief, estadisticas multi-semilla, contraste y ejemplos verificados con capturas): https://github.com/PupppyLoverr/NEXI-Models-Drivers/blob/main/docs/design-lab/V4_REPORT.md
