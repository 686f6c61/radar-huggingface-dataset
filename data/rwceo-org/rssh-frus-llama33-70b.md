# rwceo-org/rssh-frus-llama33-70b

## Resumen

RSSH FRUS Llama-3.3-70B es un ajuste fino del modelo Llama-3.3-70B-Instruct de Meta, desarrollado por Redwood Cultural Exchange Organization (RWCEO) a traves de su laboratorio RSSH Historical AI Lab. El modelo esta especializado en el procesamiento de documentacion diplomatica historica del corpus Foreign Relations of the United States (FRUS), con enfasis en la romanizacion Wade-Giles de entidades chinas, la prediccion calibrada de eventos diplomaticos y la extraccion estructurada de informacion de tratados y puertos de tratado del periodo de entreguerras.

El modelo parte de la arquitectura transformer densa de Llama-3.3-70B, con 70.553.706.496 parametros, y ha sido post-entrenado mediante una combinacion de SFT (supervised fine-tuning) con sobremuestreo de clases raras y GRPO (Group Relative Policy Optimization) con recompensas verificables. El entrenamiento se realizo sobre AMD Instinct MI355X con ROCm, lo que resulta relevante como caso practico de entrenamiento a gran escala fuera del ecosistema NVIDIA.

Su interes actual reside en que aborda una tarea de nicho poco cubierta por los modelos generalistas: la extraccion fiable de entidades historicas en sistemas de romanizacion obsoletos, la calibracion de probabilidades en pronostico diplomatico y la generacion de JSON estructurado con citas textuales verificables y sin anacronismos. Incluye modo de razonamiento con etiquetas think y esta publicado bajo licencia Llama 3.3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.3), decodificador autoregresivo |
| Parametros totales | 70.553.706.496 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama-3.3-70B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas; el corpus de entrenamiento es documentacion diplomatica estadounidense, predominantemente en ingles) |
| Licencia | llama3.3 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 141,1 GB |
| Modelo base | unsloth/Llama-3.3-70B-Instruct |
| Metodo de post-entrenamiento | SFT con balanceo de categorias + GRPO con recompensas verificables |
| Hardware de entrenamiento | AMD Instinct MI355X (ROCm) |
| Version de datasets | v1.0.0 (splits train aislados por volumen) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama-3.3-70B-Instruct sin modificaciones estructurales: un transformer denso de decodificador con 70.553 millones de parametros. El trabajo realizado por RWCEO se concentra en el post-entrenamiento, no en la arquitectura. El pipeline consta de dos fases. La primera es un SFT con balanceo de categorias que aplica sobremuestreo sobre las clases micro de eventos de los Treaty Ports, poco representadas, e incorpora trazas de razonamiento calibradas y destiladas para el benchmark Cassandra. La segunda fase es un GRPO implementado con la libreria TRL, con recompensas deterministas y verificables que cubren seis dimensiones: validez del esquema JSON, fundamentacion de citas mediante coincidencia literal de subcadenas (verbatim substring quote grounding), evitacion de anacronismos, calibracion por Brier Score, F1 de las etiquetas category y unit_code en Treaty Ports, y coincidencia de canonical_zh y QID de Wikidata en Wade-Giles.

Un aspecto metodologico destacable es la estricta separacion por volumen de los splits de entrenamiento: se usan unicamente los splits train de los tres benchmarks publicados en version v1.0.0, con cero solapamiento con los splits test, lo que da validez a los resultados reportados. El entrenamiento se ejecuto sobre AMD Instinct MI355X con ROCm, un dato relevante para quienes evaluan alternativas de hardware en entrenamiento de modelos de 70B. No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas adicionales como DPO o decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento en dominios de historia diplomatica, con modo de razonamiento basado en etiquetas think.
- Reconocimiento y normalizacion de entidades historicas en romanizacion Wade-Giles, incluyendo el campo canonical_zh y el enlace a QID de Wikidata.
- Prediccion calibrada de eventos diplomaticos con salida de probabilidades (Brier Score y ECE como metricas de calibracion).
- Extraccion estructurada de informacion de tratados y puertos de tratado: categoria de evento, codigo de unidad y citas textuales fundamentadas.
- Generacion de JSON estrictamente valido (100% de tasa de JSON valido en el conjunto de evaluacion).
- Fundamentacion de citas mediante coincidencia literal con el texto fuente, con tasa de alucinacion de citas del 0% en los benchmarks evaluados.
- Evitacion de anacronismos en la descripcion de entidades y eventos historicos (0% en Treaty Ports).
- Soporte de tool calling y function calling: no documentado en la informacion disponible, aunque heredado potencialmente del modelo base.
- Capacidades de agente y razonamiento multi-paso: no documentadas explicitamente en la informacion disponible.
- Capacidades multilingues: no documentadas; el dominio de entrenamiento es documentacion diplomatica en ingles.

## Casos de uso

- Digitalizacion y enriquecimiento de archivos diplomaticos: el modelo convierte parrafos del corpus FRUS en registros JSON estructurados con entidades normalizadas (canonical_zh, QID), lo que permite indexar y cruzar documentos historicos en bases de datos relacionales o grafos de conocimiento.
- Normalizacion de nombres en Wade-Giles a chino canonico: util en proyectos de humanidades digitales que necesitan reconciliar toponimos y nombres personales del periodo 1923-1949 con identificadores modernos de Wikidata.
- Pronostico diplomatico calibrado para investigacion historica: el modelo produce distribuciones de probabilidad sobre desenlaces de eventos con Brier Score de 0,1663, adecuado para estudios contrafactuales y analisis de riesgo historico donde la calibracion importa mas que la exactitud puntual.
- Extraccion de clausulas de tratados y eventos de puertos de tratado: con 87,4% de exactitud de categoria y 0% de anacronismos, sirve para poblar bases de datos de historia economica y relaciones internacionales del periodo de entreguerras.
- Verificacion de citas en publicaciones academicas: la tasa de alucinacion de citas del 0% y la fundamentacion por subcadena literal permiten usar el modelo como asistente de verificacion documental, senalando el fragmento exacto que respalda cada afirmacion.
- Generacion de resumenes con trazabilidad para archivos y bibliotecas: cada salida incluye citas verbatim, lo que facilita la revision por parte de archivistas y la auditoria de contenido historico.
- Construccion de pipelines de evaluacion para NLP historico: los tres benchmarks publicados (Wade-Giles, Cassandra, Treaty Ports) y el formato JSON estricto permiten usar el modelo como referencia en la evaluacion de otros sistemas de extraccion de entidades historicas.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre los splits test reservados, ejecutados con scripts/eval.py:

| Benchmark | Metrica | Resultado |
|---|---|---|
| Wade-Giles (n=226) | Exactitud global | 98,2% |
| Wade-Giles | Exactitud en hard_ambiguous | 100,0% (21/21, 0% de trampa) |
| Wade-Giles | Exactitud de QID de Wikidata | 65,2% |
| Cassandra (n=26) | Brier Score (menor es mejor) | 0,1663 |
| Cassandra | ECE de 5 bins (menor es mejor) | 0,0691 |
| Cassandra | Alucinacion de citas | 0,0% |
| Treaty Ports (n=111) | F1 de codigo de unidad | 0,3111 |
| Treaty Ports | Exactitud de categoria | 87,4% |
| Treaty Ports | Alucinacion de citas / anacronismo | 0,0% / 0,0% |
| Todas las tareas | Tasa de JSON valido | 100,0% |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en MMLU, HumanEval, GSM8K ni en los benchmarks propios ejecutados sobre modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16): aproximadamente 141 GB solo para pesos, mas memoria para cache KV y activaciones; requiere multiples GPU o una GPU de gran capacidad.
- Cuantizacion a 8 bits: aproximadamente 70-75 GB de VRAM; viable en una sola GPU de 80 GB (A100 80GB, H100 80GB, MI300X).
- Cuantizacion a 4 bits: aproximadamente 38-42 GB de VRAM; cabe en una RTX 4090 (24 GB) solo con offloading parcial a CPU, y de forma holgada en una A6000 (48 GB) o dos RTX 4090 en paralelo.
- GPU recomendadas: A100 80GB, H100 80GB, AMD MI300X/MI355X para precision completa o 8 bits; RTX 4090, RTX 6000 Ada y A6000 para cuantizaciones bajas.
- Despliegue: el repositorio solo publica safetensors, por lo que las opciones directas son vLLM, TGI o transformers con aceleracion. Para llama.cpp u Ollama seria necesario generar cuantizaciones GGUF propias a partir de los safetensors, ya que no se distribuyen en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de entrenamiento: el autor documenta entrenamiento en AMD Instinct MI355X con ROCm, lo que confirma viabilidad de la pila AMD para este tamano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RSSH FRUS Llama-3.3-70B | 70,55B | no disponible | NLP historico FRUS, Wade-Giles, pronostico diplomatico | llama3.3 | Hugging Face (0 descargas) |
| Llama-3.3-70B-Instruct (base) | 70,55B | 128K (segun model card oficial de Meta) | Proposito general, instrucciones | llama3.3 | Hugging Face, ampliamente distribuido |
| Modelos de NLP historico especializados | no disponible | no disponible | Extraccion de entidades historicas | variable | no disponible |

La comparacion directa con alternativas especializadas en NLP historico no esta disponible en la informacion proporcionada. Frente a su modelo base, la diferencia medible esta en las metricas de dominio: JSON valido al 100%, 0% de alucinacion de citas y 98,2% de exactitud en Wade-Giles, si bien el modelo base no ha sido evaluado en estos benchmarks dentro de la informacion disponible.

## Limitaciones y advertencias

- El F1 de codigo de unidad en Treaty Ports es bajo (0,3111), lo que indica dificultades para asignar correctamente el codigo de unidad en eventos de puertos de tratado; no es fiable para esa subtarea sin revision humana.
- La exactitud de enlace a QID de Wikidata en Wade-Giles es del 65,2%, por lo que un tercio de las entidades no se resuelven correctamente contra Wikidata.
- El benchmark Cassandra tiene solo 26 ejemplos de evaluacion, lo que limita la significacion estadistica de las metricas de calibracion reportadas.
- El modelo esta entrenado sobre documentacion diplomatica estadounidense en ingles; su comportamiento fuera de ese dominio y en otros idiomas no esta documentado.
- Riesgo de alucinacion en dominios fuera del corpus FRUS: la fundamentacion por cita literal solo se ha verificado en los benchmarks de entrenamiento.
- Sesgos potenciales derivados del corpus historico: la documentacion diplomatica de 1923-1949 contiene perspectivas y terminologia de la epoca que pueden reflejarse en las salidas.
- Licencia llama3.3: el uso comercial esta sujeto a los terminos de la Llama 3.3 Community License, que incluye restricciones y obligaciones de atribucion; debe revisarse antes de cualquier despliegue comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de los resultados por parte de terceros.
- No se distribuyen cuantizaciones GGUF ni versiones optimizadas para inference engines ligeros; el despliegue en consumer GPU requiere conversion manual.
- No se documentan la longitud de contexto efectiva, los idiomas soportados ni el pipeline de la tarea en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rwceo-org/rssh-frus-llama33-70b
- Dataset Wade-Giles Historical Entity Bench: https://huggingface.co/datasets/rwceo-org/wade-giles-historical-entity-bench
- Dataset RSSH FRUS Cassandra 1945-1949: https://huggingface.co/datasets/rwceo-org/rssh-frus-cassandra-1945-1949
- Dataset RSSH FRUS Treaty Ports 1923-1937: https://huggingface.co/datasets/rwceo-org/rssh-frus-treatyports-1923-1937
- Modelo base: https://huggingface.co/unsloth/Llama-3.3-70B-Instruct
- Organizacion RWCEO / RSSH Historical AI Lab: https://www.rssh.org
