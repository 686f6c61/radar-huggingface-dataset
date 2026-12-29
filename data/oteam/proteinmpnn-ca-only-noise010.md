# oteam/proteinmpnn-ca-only-noise010

## Resumen

oteam/proteinmpnn-ca-only-noise010 es una implementacion no oficial de ProteinMPNN, un modelo de inverse folding (diseno de secuencias de proteinas condicionado a una estructura de backbone fija) desarrollado originalmente por Justas Dauparas, David Baker y colaboradores. La variante publicada por el equipo OFoldX se distingue por dos decisiones concretas: solo codifica el atomo CA de cada residuo del backbone (no el esqueleto completo N-CA-C-O) y se entreno anadiendo ruido gaussiano de 0,10 A a las coordenadas durante el entrenamiento para mejorar la robustez frente a geometrias imperfectas.

El modelo emplea una arquitectura de red neuronal de paso de mensajes sobre un grafo espacial de vecinos mas cercanos: un encoder de 3 bloques codifica la geometria del backbone y un decoder de 3 bloques genera los residuos de forma autoregresiva siguiendo un orden causal muestreado. Con 128 dimensiones ocultas, 48 vecinos por nodo y 1.642.720 parametros, es un modelo muy compacto que se ejecuta sin problemas en CPU o en cualquier GPU consumer.

Su relevancia practica radica en que el input minimo (solo coordenadas CA) lo hace compatible con estructuras donde el backbone completo no esta disponible o es de baja calidad, y el ruido de entrenamiento reduce la sensibilidad a inexactitudes en las coordenadas de entrada, algo comun en estructuras predichas por modelos como AlphaFold o en backbones generados por diffusion. Se distribuye en formato safetensors a traves de la libreria `ofoldx` y bajo licencia AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de paso de mensajes (message-passing neural network) autoregresiva sobre grafo espacial de vecinos mas cercanos; encoder y decoder de 3 bloques cada uno |
| Parametros totales | 1.642.720 (1,642 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (la longitud maxima de secuencia esta limitada por el numero de residuos de la estructura de entrada, no declarado en la documentacion) |
| Tipos de cuantizacion | no disponible (pesos safetensors; no se documentan GGUF ni formatos cuantizados) |
| Idiomas soportados | no aplica (modelo de proteina, no de lenguaje natural); el campo de idiomas del Hub figura como no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ProteinMPNN representa los residuos de una estructura proteica como un grafo de vecinos mas cercanos en el espacio (48 vecinos por residuo). El encoder es una pila de 3 bloques de paso de mensajes que propaga informacion geometrica entre residuos cercanos; el decoder, tambien de 3 bloques, predice la identidad de cada residuo en un orden causal muestreado, de modo que los residuos ya decodificados condicionan la prediccion de los siguientes. En esta variante CA-only, la entrada geometrica se limita al atomo CA de cada residuo, y la dimension oculta es de 128.

El entrenamiento sigue el esquema del ProteinMPNN original (modelo autoregresivo para diseno de secuencia dado backbone fijo), pero anade ruido gaussiano de 0,10 A sobre las coordenadas de entrenamiento, lo que convierte a esta variante en una de las opciones "robustecidas" de la familia publicada por OFoldX. La model card no detalla el numero de tokens o estructuras de entrenamiento, la composicion del dataset ni si se empleo RLHF/DPO; estos datos figuran como no disponibles. Una estimacion publicada por el autor para la entrada sintetica de ejemplo del API es de 0,168 GFLOPs y 0,084 GMACs por forward pass en la arquitectura estandar (para la variante CA-only esos valores no se desglosan).

## Capacidades

- Diseno de secuencia de proteinas condicionado a un backbone fijo (inverse folding), con generacion autoregresiva en orden causal muestreado.
- Scoring de secuencias: calculo de log-verosimilitud negativa global y por posicion para una estructura y una secuencia dadas.
- Soporte de restricciones sintacticas durante la generacion: posiciones fijas, identidades ligadas (tied identities), restricciones de aminoacido por posicion y perfiles de secuencia.
- Compatibilidad con backbones reducidos al atomo CA, lo que permite trabajar con estructuras parciales o de baja resolucion.
- Robustez ante ruido geometrico de hasta 0,10 A en las coordenadas de entrada (dependiendo del checkpoint, hasta 0,30 A en otras variantes de la familia).
- Muestreo de multiples ordenes de decodificacion (`num_decoding_orders`) para estimar incertidumbre o generar candidatos diversos.
- No dispone de capacidades de lenguaje natural, vision, tool calling ni razonamiento multi-paso en el sentido habitual de un LLM; su dominio es exclusivamente biologico computacional.

## Casos de uso

- Rediseno de secuencias sobre backbones predichos por AlphaFold o ESMFold: al aceptar solo coordenadas CA, el modelo puede disenar secuencias compatibles con estructuras predichas cuyo backbone completo puede ser impreciso, y el ruido de entrenamiento (0,10 A) mitiga el error de prediccion.
- Diseno de proteinas de novo a partir de backbones generados por diffusion: los backbones generados no siempre tienen geometria ideal; esta variante tolera mejor esas desviaciones y se integra en pipelines de diseno generativo como paso de asignacion de secuencia.
- Filtrado y priorizacion de candidatos en bibliotecas de diseno: mediante el pipeline `score` con multiples ordenes de decodificacion se obtiene una log-verosimilitud negativa por residuo que permite descartar secuencias mal plegables antes de sintesis.
- Diseno guiado con restricciones funcionales: posiciones fijas para sitios activos o residuos cataliticos, identidades ligadas para simetrias y perfiles de secuencia para conservar motivos de familia, util en ingenieria de enzimas y anticuerpos.
- Prototipado rapido en entornos academicos con recursos limitados: con 1,642 M de parametros y 0,084 GMACs estimados, el modelo se ejecuta en CPU o en una GPU portatil, lo que permite iterar sobre disenos sin infraestructura de alto rendimiento.
- Complemento en campanas de diseno de proteinas solubles: aunque esta variante es CA-only con ruido 0,10 A, convive en el mismo ecosistema (libreria `ofoldx`) con las variantes `solublempnn`, lo que facilita comparar y combinar objetivos de solubilidad y plegamiento.
- Validacion de pipelines de inverse folding en investigacion de metodos: al ser una reimplementacion no oficial con parametros y FLOPs documentados, sirve como referencia reproducible para comparar implementaciones alternativas de ProteinMPNN.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye metricas de recuperacion de secuencia, perplejidad, tasa de plegabilidad ni comparaciones numericas con el ProteinMPNN original u otros modelos de inverse folding. Los unicos datos cuantitativos publicados son de coste computacional (0,168 GFLOPs y 0,084 GMACs por forward en la arquitectura estandar, medidos con `multimolecule.utils` sobre una entrada sintetica pequena).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa para los 1,642 M de pesos (aproximadamente 6,6 MB solo en pesos float32); el consumo dominado por el grafo de vecinos y las estructuras de entrada suele ser mayor que el de los propios pesos, pero sigue siendo muy bajo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no se requiere A100, H100 ni GPU de datacenter. Tambien funciona en CPU en tiempos razonables para estructuras de cientos de residuos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (desde GTX 1050 hasta RTX 4090), y tambien en portatiles sin GPU dedicada.
- Opciones de despliegue: la via documentada es la libreria `ofoldx` (`pip install ofoldx`) mediante los pipelines `design` y `score`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. El coste publicado por forward es de 0,168 GFLOPs (arquitectura estandar) sobre la entrada sintetica de ejemplo, pero no se reportan tiempos reales de ejecucion ni throughput para estructuras de tamano realista.

## Comparativa con modelos similares

| Modelo | Backbone de entrada | Parametros | Contexto / grafo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/proteinmpnn-ca-only-noise010 | Solo CA | 1,642 M | 48 vecinos | AGPL-3.0 | Hugging Face (ofoldx) |
| oteam/proteinmpnn-ca-only-noise020 | Solo CA | 1,642 M (segun tabla de variantes) | 48 vecinos | AGPL-3.0 | Hugging Face (ofoldx) |
| oteam/proteinmpnn (variante estandar) | N, CA, C, O | 1,674 M | 48 vecinos | AGPL-3.0 | Hugging Face (ofoldx) |
| oteam/solublempnn (variante estandar) | N, CA, C, O | 1,674 M | 48 vecinos | AGPL-3.0 | Hugging Face (ofoldx) |
| ProteinMPNN original (dauparas/ProteinMPNN) | N, CA, C, O | ~1,674 M en la configuracion documentada | 48 vecinos | MIT (repositorio original) | GitHub |

La diferencia clave entre esta variante y las demas de la familia es el nivel de ruido de entrenamiento (0,10 A frente a 0,02, 0,20 o 0,30 A) y el uso exclusivo del atomo CA como entrada. No se han publicado comparativas de rendimiento numerico entre las variantes en la informacion disponible.

## Limitaciones y advertencias

- Implementacion no oficial: la model card declara explicitamente que el equipo original de ProteinMPNN no escribio esta ficha y que se trata de una reimplementacion de OFoldX; conviene validar los resultados frente al repositorio oficial antes de usarla en produccion o en publicaciones.
- Sesgo de dominio: entrenada sobre estructuras del Protein Data Bank, por lo que puede penalizar secuencias o arquitecturas proteinicas poco representadas en el PDB (por ejemplo, proteinas de membrana o secuencias intrincadamente desordenadas).
- Riesgo de disenos no plegables: como todo modelo de inverse folding, las secuencias generadas no estan garantizadas como plegables; se recomienda validacion ortogonal (prediccion estructural, criterios de solubilidad) antes de sintesis.
- Limitacion de informacion geometrica: al usar solo atomos CA, el modelo dispone de menos informacion sobre la orientacion de cadenas laterales y la quimica local del backbone que las variantes completas; en tareas sensibles a la geometria fina del esqueleto puede rendir peor.
- Restricciones de licencia: AGPL-3.0 impone obligaciones de copyleft fuerte; el uso comercial en productos cerrados o servicios en red requiere revisar el cumplimiento de la licencia, ya que las obligaciones de distribucion de codigo fuente derivado se activan en servicios ofrecidos por red.
- Ausencia de benchmarks: no hay datos de rendimiento publicados para esta variante, lo que impide cuantificar el efecto real del ruido 0,10 A frente a otras variantes de la familia.
- Documentacion incompleta: no se detallan datos de entrenamiento, composicion del dataset, longitud maxima de secuencia ni requisitos de cuantizacion; en produccion habria que medirlos empiricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/proteinmpnn-ca-only-noise010
- Variante CA-only con ruido 0,20 A: https://huggingface.co/oteam/proteinmpnn-ca-only
- Variante CA-only con ruido 0,02 A: https://huggingface.co/oteam/proteinmpnn-ca-only-noise002
- Variante estandar: https://huggingface.co/oteam/proteinmpnn
- Variante soluble: https://huggingface.co/oteam/solublempnn
- Codigo ofoldx.models.proteinmpnn: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/proteinmpnn
- Libreria OFoldX: https://ofoldx.valtech.ai/
- Paper original (Science): https://doi.org/10.1126/science.add2187
- Repositorio oficial de ProteinMPNN: https://github.com/dauparas/ProteinMPNN
