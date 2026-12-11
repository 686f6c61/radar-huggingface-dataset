# scienceverse/bibr-front-tagger-v2

## Resumen

bibr Front-Matter Tagger v2.1 es un modelo de etiquetado de secuencias (token y layout tagging) especializado en extraer los metadatos de la primera pagina de articulos cientificos: titulo, autores y otros campos de front-matter. Lo desarrolla el usuario scienceverse y se construye sobre el encoder multilingue `jhu-clsp/mmBERT-small`, al que se anaden un mecanismo de gating sobre caracteristicas de layout y una capa CRF para la decodificacion de etiquetas BIO. El modelo se distribuye en formato ONNX FP32 (537 MB) y esta pensado para inferencia en CPU.

El problema que resuelve es el de la extraccion estructurada de metadatos bibliograficos a partir del texto y la disposicion de la primera pagina de un PDF, un paso habitual en pipelines de indexacion cientifica, repositorios institucionales y bases de datos bibliograficas. Frente a la version v1, la v2.1 mejora de forma notable en documentos no ingleses y en escaneos OCR historicos, lo que amplia su utilidad en corpus multilingues y en digitalizaciones antiguas.

Su relevancia actual radica en que combina un encoder pequeno (mmBERT-small) con una capa CRF y features de layout, alcanzando precisiones altas (98,16% de `title_exact` en el conjunto `test_journal`) con un coste de 0,72 s por articulo en CPU y paridad bit a bit entre PyTorch y ONNX en 30 de 30 articulos de prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder `jhu-clsp/mmBERT-small` + gating de features de layout + capa CRF para decodificacion BIO |
| Parametros totales | no disponible (modelo base mmBERT-small; tamano del artefacto ONNX FP32: 537 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX FP32) |
| Idiomas soportados | multilingue (entrenado con 20+ idiomas; lista exacta no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP32); modelo base en PyTorch para entrenamiento |

## Arquitectura y entrenamiento

El modelo es un tagger de secuencias construido sobre el encoder multilingue `jhu-clsp/mmBERT-small`. Sobre las representaciones del encoder se aplica un mecanismo de gating que incorpora caracteristicas de layout de la pagina (posicion y disposicion de los bloques de texto) y una capa CRF final que modela las transiciones entre etiquetas BIO, lo que permite imponer coherencia estructural en las secuencias extraidas (por ejemplo, evitar spans de autores mal delimitados). El artefacto distribuido es una exportacion ONNX FP32 de 537 MB.

El entrenamiento se realizo durante 2 epocas sobre 125.305 articulos de primera pagina sin fuga de datos (leak-free), procedentes de PMC, arXiv, DOAJ multilingue, JATS de 610 editoriales, humanidades de HAL, preprints de OSF, layouts sinteticos Typst de casos dificiles y "scan twins" (pares de escaneos). A esas 2 epocas les siguieron 2 epocas adicionales de refinamiento con learning rate bajo (`encoder_lr=1.5e-5`). El conjunto de entrenamiento no presenta solapamiento con `exclusions-b10` ni con el conjunto en cuarentena `audit_gold_v2`. No se menciona en la informacion disponible el uso de RLHF o DPO, lo cual es coherente con una tarea de etiquetado supervisado.

## Capacidades

- Extraccion de front-matter de la primera pagina de articulos cientificos: titulo, autores y otros campos etiquetados en formato BIO.
- Etiquetado token-level y layout-level: combina informacion textual con caracteristicas de disposicion de la pagina.
- Procesamiento multilingue: entrenado con documentos en 20+ idiomas y 610+ editoriales.
- Robustez ante OCR historico: mejora sustancial en escaneos con ruido de reconocimiento optico.
- Inferencia en CPU: 0,72 s por articulo, sin necesidad de GPU.
- Exportacion ONNX con paridad verificada frente a PyTorch (30/30 articulos con `word_agreement = 1.0`).
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, vision, tool calling ni modo thinking; es un modelo especializado de etiquetado.

## Casos de uso

- Indexacion de repositorios institucionales: extraer titulo y autores de la primera pagina de PDFs depositados para poblar registros de un repositorio (DSpace, EPrints) de forma automatica, usando el tagger sobre el texto y el layout de la pagina.
- Enriquecimiento de bases de datos bibliograficas: procesar lotes de articulos de PMC, arXiv o DOAJ para completar metadatos faltantes, aprovechando la cobertura multilingue y de multiples editoriales del entrenamiento.
- Digitalizacion de fondos historicos: aplicar el modelo a escaneos con OCR ruidoso (por ejemplo, corpus de humanidades de HAL) donde la mejora de +10 pp en `span_f1` y `title_exact` frente a v1 resulta determinante.
- Verificacion de metadatos en pipelines editoriales: comparar el titulo y los autores extraidos por el tagger con los declarados en el JATS para detectar discrepancias antes de la publicacion.
- Preprocesado para motores de busqueda academica: generar campos estructurados (titulo, autores) que alimenten el indice de busqueda a partir de PDFs sin metadatos.
- Extraccion en entornos sin GPU: desplegar el modelo ONNX en servidores CPU o en contenedores ligeros donde no hay acelerador disponible, con un coste de 0,72 s por articulo.
- Limpieza de corpus para entrenamiento de otros modelos: normalizar los metadatos de grandes colecciones de articulos antes de usarlas como datos de entrenamiento o evaluacion.

## Benchmarks y rendimiento

Resultados publicados en la model card (comparativa v1 frente a v2.1 Polish):

| Benchmark | v1 | v2.1 Polish | Ganancia |
|---|---:|---:|---:|
| Multilingue `non_en_40` `title_exact` | 72,50% | 85,00% | +12,50 pp |
| Multilingue `non_en_40` `title_author_span_f1` | 56,49% | 66,95% | +10,46 pp |
| Multilingue `non_en_40` `authors_loose` | 47,50% | 55,00% | +7,50 pp |
| Multilingue `non_en_40` `word_f1` / `span_f1` | 68,76% / 59,24% | 76,12% / 64,62% | +7,36 / +5,38 pp |
| Ingles moderno `en_40` `span_f1` / `title_exact` | 85,70% / 92,50% | 88,45% / 92,50% | +2,75 / +0,00 pp |
| OCR historico `ocr_40` `span_f1` / `title_exact` | 55,21% / 57,50% | 65,54% / 67,50% | +10,33 / +10,00 pp |
| `test_journal` (1.198 articulos) | — | 98,16% `title_exact` / 0,9772 `word_f1` / 0,9199 `span_f1` | — |
| `test` (4.926 articulos) | — | 90,89% `title_exact` / 0,9144 `word_f1` / 0,8472 `span_f1` | — |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo distribuido (ONNX FP32 en CPU); en GPU, el artefacto de 537 MB requiere aproximadamente 1 GB de memoria.
- GPU recomendadas: no se especifican; el modelo esta disenado para CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) puede ejecutarlo con holgura.
- Cabe en GPU consumer: si, con un consumo de memoria muy reducido.
- Opciones de despliegue: ONNX Runtime (libreria declarada), con posibilidad de exportacion a otros runtimes ONNX compatibles; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 0,72 s por articulo en CPU segun la model card; no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bibr Front-Matter Tagger v2.1 | no disponible (base mmBERT-small) | no disponible | Etiquetado BIO de front-matter cientifico | Apache 2.0 | Hugging Face (ONNX) |
| bibr Front-Matter Tagger v1 | no disponible | no disponible | Etiquetado BIO de front-matter cientifico | no disponible | Referenciado en la model card |
| GROBID | no disponible | no disponible | Extraccion de metadatos y estructuracion de PDF cientificos | Apache 2.0 | Open source (Java) |

La comparacion con GROBID es la mas relevante por categoria de tarea, aunque no se dispone de una evaluacion head-to-head en la informacion proporcionada. No se dispone de datos de benchmarks cruzados con alternativas, por lo que la comparativa de rendimiento con otros modelos queda como "no disponible".

## Limitaciones y advertencias

- Modelo especializado: solo realiza etiquetado de front-matter; no genera texto ni responde a instrucciones.
- Cobertura limitada a la primera pagina: no procesa el resto del documento.
- Rendimiento desigual por idioma y dominio: el `title_exact` multilingue es del 85,00% y el de OCR historico del 67,50%, frente al 98,16% en el conjunto de revistas; el rendimiento en documentos muy degradados o layouts atipicos puede ser inferior.
- Riesgo de error en spans de autores: el `authors_loose` multilingue es del 55,00%, por lo que la extraccion de listas de autores es la tarea mas fragil.
- Sesgos: no se documentan analisis de sesgo; el entrenamiento esta dominado por fuentes editoriales y repositorios academicos, lo que puede infrarepresentar formatos no indexados.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento de origen (PMC, arXiv, HAL, OSF) si se redistribuye el modelo o sus derivados.
- No se documentan limitaciones de longitud de contexto ni la lista exacta de idiomas soportados.
- El modelo se publico con 0 descargas y 1 like en el momento de la consulta, por lo que su validacion por la comunidad es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scienceverse/bibr-front-tagger-v2
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
