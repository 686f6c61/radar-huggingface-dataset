# tmy100000001/LitDD_BERT

## Resumen

LitDD BERT es un clasificador binario de secuencias disenado para la primera etapa de LitDD, un pipeline de mineria de literatura biomedica que mapea articulos de PubMed a entradas de trastornos del desarrollo en Gene2Phenotype (DDG2P). Lo desarrolla el grupo de bioinformatica biomedica responsable del pipeline LitDD y se describe en el articulo de Yates et al. (en revision). Su funcion concreta es responder a una unica pregunta sobre cada registro: si describe evidencia de casos humanos de un trastorno genetico del desarrollo.

Tecnicamente es un fine-tuning de `thomas-sounack/BioClinical-ModernBERT-large`, un encoder ModernBERT de 395.833.346 parametros, adaptado como modelo de clasificacion de secuencias con dos etiquetas (`NOT_RELEVANT` y `RELEVANT`). Trabaja sobre titulo y resumen (TIAB) concatenados y admite truncacion a 8192 tokens, lo que permite procesar resumenes largos sin perder informacion. La revision publicada es `v2.5`, con pesos identicos a la rama `main`.

Su relevancia practica radica en la escala: el pipeline criba los 31,9 millones de registros elegibles de PubMed (ingles, posteriores a 1980) y solo pasa los positivos a una compuerta de genes y a un LLM (`openai/gpt-oss-20b`) que decide la entrada concreta de enfermedad. El clasificador reduce el ruido de forma sustancial: solo el 0,51 % de registros aleatorios de PubMed se clasifican como positivos, frente al 3,13 % de un clasificador basado en GPT-4 Turbo (EvAgg).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), cabeza de clasificacion de secuencias |
| Parametros totales | 395.833.346 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | entrenado con truncacion a 8192 tokens; limite arquitectonico de ModernBERT no disponible en la informacion |
| Tipos de cuantizacion | no disponible (la model card solo menciona inferencia en fp32 con vLLM) |
| Idiomas soportados | no disponible (el corpus de entrenamiento y cribado es en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | thomas-sounack/BioClinical-ModernBERT-large |
| Tarea | clasificacion binaria de secuencias (text-classification) |
| Etiquetas | 0 = NOT_RELEVANT, 1 = RELEVANT |
| Revision publicada | v2.5 (rama main); v1-seed42 conservada solo para reproducibilidad |
| Requisito de libreria | transformers >= 4.48 |
| Tamano del repo | 6,3 GB |

## Arquitectura y entrenamiento

El modelo parte de BioClinical-ModernBERT-large, un encoder de la familia ModernBERT especializado en texto biomedico y clinico, y anade una cabeza de clasificacion para una tarea binaria. La entrada es el titulo y el resumen unidos por un espacio, con truncacion a 8192 tokens. La inferencia a escala de corpus se realiza con vLLM en fp32 mediante `litdd.pipeline.bert_predict_vllm`.

El conjunto de entrenamiento contiene 37.335 filas (TIAB, etiqueta), con un 24,0 % de positivos. Se compone de la porcion de entrenamiento del conjunto anotado por clinicos; positivos curados de DDG2P, anotaciones HPO y ClinGen restringidos a genes del fold de entrenamiento de una particion agrupada por gen, incluidos 232 articulos revisados que reportan variantes en terminos moleculares en lugar de casos clinicos; y 20.000 resumenes de PubMed muestreados al azar y estratificados por decada como negativos, excluyendo todos los registros de evaluacion. Los hiperparametros son learning rate 3e-5, weight decay 0,1, 5 epocas, batch 32, fp32 y semilla 44. La seleccion se hizo con validacion cruzada StratifiedGroupKFold de 5 folds dentro del conjunto de entrenamiento, con reajuste sobre el conjunto completo y evaluacion unica sobre el test.

La innovacion metodologica destacable no esta en la arquitectura sino en la construccion de negativos: sin los 20.000 negativos de corpus, la misma receta alcanza un F1 de test practicamente identico (0,916 frente a 0,914) pero clasifica como positivo el 22,6 % de registros aleatorios de PubMed. Es decir, el F1 de test por si solo no refleja el comportamiento real a escala de corpus, y el diseno del conjunto de negativos es lo que controla la tasa de falsos positivos en produccion.

## Capacidades

- Clasificacion binaria de titulo y resumen de PubMed para detectar evidencia de casos humanos de trastornos geneticos del desarrollo.
- Procesamiento de entradas largas con truncacion a 8192 tokens, adecuado para resumenes extensos.
- Cribado a escala de corpus: disenado para ejecutarse sobre los 31,9 millones de registros elegibles de PubMed.
- Integracion en pipeline por etapas: su salida alimenta una compuerta de genes y despues un LLM que elige la entrada DDG2P concreta.
- Inferencia de alto rendimiento con vLLM en fp32.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un clasificador.
- Capacidades multilingues: no disponible; el entrenamiento y el uso previsto se limitan a ingles.

## Casos de uso

- Cribado de primera pasada de PubMed a escala de corpus: el modelo filtra los 31,9 millones de registros elegibles y descarta la gran mayoria de ruido antes de invocar etapas mas costosas (compuerta de genes y LLM), lo que reduce el coste computacional del pipeline.
- Priorizacion de literatura para curacion en Gene2Phenotype: los positivos del clasificador se dirigen a la compuerta de genes y al LLM que asigna la entrada DDG2P, de modo que el equipo de curacion revisa un volumen manejable de articulos.
- Monitorizacion continua de nueva literatura: al ejecutarse sobre registros recientes de PubMed, permite detectar publicaciones nuevas con evidencia de casos de trastornos del desarrollo y mantener actualizadas las anotaciones.
- Investigacion en mineria de literatura biomedica: sirve como componente reproducible (codigo en GitHub y archivado en Zenodo) para estudios que necesiten un filtro de relevancia sobre texto biomedico.
- Construccion de conjuntos de datos curados: los positivos cribados pueden usarse como punto de partida para anotaciones posteriores por clinicos, con la advertencia de que el modelo no decide la enfermedad.
- Filtrado previo en pipelines de extraccion de variantes: al identificar resumenes con evidencia de casos, reduce el volumen de texto que pasa a modulos de extraccion de variantes y genes.
- Evaluacion comparativa de clasificadores: su rendimiento documentado frente a EvAgg y frente a otros encoders fine-tuneados lo hace util como referencia en experimentos de clasificacion biomedica.

## Benchmarks y rendimiento

Conjunto de test anotado retenido (2.739 registros):

| Metrica | Valor |
|---|---|
| Precision | 0,892 |
| Recall | 0,937 |
| F1 | 0,914 |
| F1 medio en semillas 42, 43 y 44 | 0,920 (SD 0,004) |
| Registros aleatorios de PubMed clasificados como positivos | 0,51 % (IC 95 %: 0,38-0,69 %) |

Particiones retenidas mas estrictas (medias de tres semillas):

| Particion | Precision | Recall | F1 |
|---|---|---|---|
| Titulo y resumen (estandar) | 0,897 | 0,944 | 0,920 |
| Gen retenido | 0,822 | 0,964 | 0,887 |
| Enfermedad (entrada G2P) retenida | 0,834 | 0,930 | 0,879 |
| Particion temporal (entrenamiento <=2019, test >=2020) | 0,908 | 0,961 | 0,934 |

Recall sobre articulos curados de forma independiente (DDG2P, HPO, ClinGen), no usados en entrenamiento ni test: 0,763 [0,742; 0,782] sobre los 1.752 articulos y 0,915 [0,895; 0,931] sobre los 972 que nombran un gen DDG2P en titulo o resumen.

Comparacion con encoders base fine-tuneados de forma identica (medias de tres semillas):

| Encoder | Precision | Recall | F1 |
|---|---|---|---|
| BiomedBERT | 0,908 | 0,940 | 0,924 |
| BioBERT | 0,904 | 0,944 | 0,923 |
| BioClinical-ModernBERT-large | 0,893 | 0,940 | 0,916 |
| ModernBERT-large | 0,882 | 0,934 | 0,907 |
| LitDD BERT (este modelo) | 0,892 | 0,937 | 0,914 |

Comparacion con EvAgg (clasificador de articulos basado en GPT-4 Turbo) sobre entradas identicas:

| Metrica | LitDD BERT | EvAgg |
|---|---|---|
| Precision en test | 0,892 | 0,534 |
| Recall en test | 0,937 | 0,995 |
| Registros aleatorios de PubMed clasificados como positivos | 0,51 % | 3,13 % |

Pipeline completo sobre el test, exigiendo coincidencia exacta con las entradas curadas: precision 0,865, recall 0,806, F1 0,835. La model card menciona ademas una auditoria ciega de los articulos liberados, cuyos resultados no se detallan en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,6 GB solo para pesos (395,8 M de parametros), mas memoria de activaciones y del tokenizador; con entradas de hasta 8192 tokens la activacion crece de forma notable, por lo que se recomienda al menos 8-16 GB en fp32 segun el tamano de lote.
- La model card solo documenta inferencia en fp32 con vLLM; no se proporcionan datos de cuantizacion ni de despliegue en otros formatos.
- GPU recomendadas: no disponible en la informacion. Por tamano, el modelo cabe con holgura en GPUs de consumo como RTX 3090 o RTX 4090, y en GPUs de datacenter (A100, H100) para lotes grandes y cribado a escala de corpus.
- Cabe en GPU de consumo: si, por el numero de parametros; el limite practico es la longitud de secuencia y el tamano de lote.
- Opciones de despliegue: transformers (>= 4.48) y vLLM en fp32; el tag `text-embeddings-inference` y `endpoints_compatible` sugiere compatibilidad con Text Embeddings Inference y con endpoints gestionados, aunque no se detalla en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 en test | Tasa de positivos en PubMed aleatorio | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LitDD BERT | 395,8 M | truncacion a 8192 tokens | 0,914 | 0,51 % | Apache 2.0 | Hugging Face |
| BioClinical-ModernBERT-large (fine-tune identico) | no disponible | no disponible | 0,916 | no disponible | no disponible | Hugging Face |
| BiomedBERT (fine-tune identico) | no disponible | no disponible | 0,924 | no disponible | no disponible | no disponible |
| BioBERT (fine-tune identico) | no disponible | no disponible | 0,923 | no disponible | no disponible | no disponible |
| EvAgg (GPT-4 Turbo) | no disponible (modelo propietario) | no disponible | no disponible | 3,13 % | propietaria | no disponible |

LitDD BERT no supera en F1 a BiomedBERT ni a BioBERT en el test, pero su ventaja declarada es el control de falsos positivos a escala de corpus (0,51 % frente a 3,13 % de EvAgg) y su integracion en un pipeline completo con compuerta de genes y LLM.

## Limitaciones y advertencias

- No decide que enfermedad describe un articulo: esa tarea corresponde al paso LLM del pipeline y el clasificador no es especifico de enfermedad.
- No debe usarse para decision clinica ni diagnostica.
- No es adecuado por si solo para tareas sensibles a la precision: a la prevalencia de PubMed, sus positivos incluyen muchos registros que la compuerta de genes y el LLM eliminan despues.
- La revision `v1-seed42` no es intercambiable con `v2.5`: clasifica como positivos muchos mas registros aleatorios de PubMed y solo debe usarse para reproducir la version del manuscrito original.
- Requiere `transformers >= 4.48`; versiones anteriores fallan con `KeyError: 'modernbert'`.
- El recall sobre articulos curados independientemente baja a 0,763 sobre el total de 1.752 articulos; la mayoria de los articulos no detectados no nombran ningun gen, por lo que el pipeline no podria mapearlos a una enfermedad en ningun caso.
- Sesgos conocidos: no disponibles en la informacion.
- Riesgo de alucinacion: no aplica en sentido estricto al ser un clasificador, pero existe riesgo de falsos positivos y falsos negativos en la clasificacion.
- Limitaciones de idioma: el corpus y el uso previsto son en ingles; no se documentan otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card restringe el uso previsto a cribado de literatura y prohibe el uso clinico o diagnostico.
- La model card menciona una auditoria ciega de los articulos liberados cuyos resultados no se detallan en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tmy100000001/LitDD_BERT
- Modelo base: https://huggingface.co/thomas-sounack/BioClinical-ModernBERT-large
- Codigo del pipeline LitDD: https://github.com/biomedicalinformaticsgroup/LitDD_mining
- Archivo Zenodo del codigo: https://doi.org/10.5281/zenodo.17779641
- Gene2Phenotype (DDG2P): https://www.ebi.ac.uk/gene2phenotype/
