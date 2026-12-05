# ridloabelian/ziswaf-classifier-v2-onnx

## Resumen

ziswaf-classifier-v2-onnx es un clasificador de texto multilingue especializado en contabilidad sharia (ZISWAF: zakat, infak, sedekah y wakaf) conforme a las normas contables indonesias PSAK 412 y PSAK 409. Lo desarrolla el autor independiente ridloabelian y se distribuye como modelo ONNX cuantizado en INT8 de 112,82 MB, ademas de pesos FP16 en safetensors de 224,16 MB. Parte del modelo base intfloat/multilingual-e5-small, sobre el que se aplico un fine-tuning con los word embeddings congelados (21,50 millones de parametros entrenables sobre un total de 117,5 millones).

El modelo resuelve un problema muy concreto: la codificacion automatica de transacciones bancarias y memorandos contables de entidades ZISWAF en un ERP Odoo, mapeando cada movimiento a cuentas contables, a la direccion del flujo (entrada, salida, operativo, reclasificacion) y a una senal de revision humana por cumplimiento sharia y de gobernanza. Sustituye al prototipo v1 basado en TF-IDF de 256 caracteristicas, ampliando de 8 a 10 clases de cuenta y anadiendo dos cabeceras de clasificacion adicionales (flujo y revision).

Su relevancia practica radica en la combinacion de tres factores: cobertura multilingue real (indonesio, ingles y arabe), un formato ONNX INT8 con paridad casi exacta respecto al modelo FP32 (similitud coseno minima de 0,999815) y un rendimiento declarado muy alto en conjuntos de prueba sin solapamiento con el entrenamiento. Todo ello bajo licencia MIT, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa small, base intfloat/multilingual-e5-small) con 3 cabeceras de clasificacion |
| Parametros totales | 117.512.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Per-channel QInt8 ONNX (112,82 MB); FP16 safetensors (224,16 MB) |
| Idiomas soportados | indonesio (id), ingles (en), arabe (ar), multilingue |
| Licencia | MIT |
| Formato de pesos | ONNX (INT8 y FP32), safetensors (FP16) |

## Arquitectura y entrenamiento

El modelo parte de intfloat/multilingual-e5-small, un encoder transformer de tipo XLM-RoBERTa small con 117,5 millones de parametros. Sobre esa base se anaden tres cabeceras lineales independientes que producen simultaneamente: `account_logits` de dimension 10 (8 cuentas ZISWAF compatibles con v1 mas `dana_nonhalal` y `beban_operasional_lembaga`), `flow_logits` de dimension 4 (inflow_penerimaan, outflow_penyaluran, alokasi_operasional, reklasifikasi_investasi) y `review_logits` de dimension 2 (auto_post_ok frente a needs_human_review).

El entrenamiento se realizo en Apple Silicon con backend MPS, congelando los word embeddings y dejando 21,50 millones de parametros entrenables. El dataset de entrenamiento es propio (ridloabelian/indonesian-ziswaf-standards) y se complementa con suites sinteticas de evaluacion: 80 memorandos reservados de v1, 800 casos de libro mayor limpio, 800 mutaciones bancarias con ruido, 400 casos multilingues y 400 casos de gobernanza y limites sharia. La model card declara auditoria de fuga de datos con solapamiento cero (text_overlap, v1_test_overlap, v1_train_overlap y template_overlap iguales a 0). No se especifica el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO, algo esperable en un clasificador supervisado y no en un modelo generativo.

La innovacion tecnica destacable es la cuantizacion per-channel QInt8 con paridad casi exacta respecto a FP32 (diferencia absoluta maxima de 9,54e-06 entre PyTorch y ONNX FP32, invariancia al padding de 1,43e-06 y similitud coseno minima de 0,999815 entre FP32 y QInt8). Tambien se valida la paridad del tokenizador SentencePiece puro frente a AutoTokenizer de Hugging Face con 0 discrepancias sobre 500 muestras.

## Capacidades

- Clasificacion multietiqueta de cuentas contables ZISWAF en 10 clases, incluyendo fondos de wakaf permanente y temporero, resultados de gestion de wakaf, penyaluran mauquf alaih, recepcion y distribucion de zakat, infak sedekah vinculado y no vinculado, dana nonhalal y gastos operativos de la entidad.
- Clasificacion de direccion de flujo en 4 clases, mapeadas de forma determinista a 40 pares Debit/Credit del plan contable Odoo OCA mediante label_map.json.
- Deteccion de casos que requieren revision humana por gobernanza o cumplimiento sharia: transferencias en blanco, mutaciones mixtas de multiples fondos, intereses no halal, superacion del 10% de hak nazhir, del 12,5% de hak amil zakat o del 20% de hak amil infak no vinculado, y enajenacion de wakaf no aprobada.
- Soporte multilingue efectivo en indonesio, ingles y arabe, con resultados declarados perfectos en el conjunto de prueba multilingue.
- Robustez ante ruido en extractos bancarios (mutaciones con ruido), con F1 macro de 0,9838 en la suite de 10 clases.
- Inferencia sin PyTorch: solo requiere onnxruntime, sentencepiece y numpy.
- No dispone de generacion de texto, razonamiento generativo, codigo, matematicas, vision, audio, tool calling ni capacidades de agente. Es exclusivamente un clasificador.

## Casos de uso

- Conciliacion bancaria automatizada en ERP Odoo: el modelo recibe la descripcion de cada movimiento bancario y devuelve la cuenta contable y la direccion de flujo, que se traducen directamente a pares Debit/Credit del plan OCA, reduciendo la intervencion manual en el cierre contable mensual.
- Enrutamiento de aprobaciones en entidades ZISWAF: la cabecera de revision marca que transacciones requieren validacion de un responsable sharia o de gobernanza (por ejemplo, intereses no halal o superacion de limites de hak amil), permitiendo construir colas de revision priorizadas.
- Procesamiento de memorandos y extractos en indonesio, ingles y arabe: util en organizaciones con documentacion mixta o en entidades internacionales que operan en varios idiomas, gracias a la cobertura multilingue validada.
- Auditoria y control interno: clasificacion retroactiva de grandes volumenes de transacciones historicas para detectar reclasificaciones indebidas o movimientos hacia cuentas nonhalal.
- Integracion en pipelines de datos contables: al ser ONNX INT8 de 112,82 MB, puede desplegarse en contenedores ligeros o en el borde (edge) junto al ERP, con inferencia por CPU sin GPU.
- Limpieza y normalizacion de datos bancarios ruidosos: la robustez declarada frente a mutaciones con ruido permite usarlo como paso previo de etiquetado en procesos de migracion de datos hacia Odoo.
- Formacion y simulacion: generacion de etiquetas de referencia para entrenar modelos internos o para validar reglas contables antes de automatizarlas en produccion.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Suite de evaluacion | N | Metrica | v1 TF-IDF | v2 FP32 | v2 INT8 ONNX |
|---|---|---|---|---|---|
| Zero-shot v1_test_80 | 80 | Accuracy / Macro F1 (8 clases) | 0,9250 / 0,9261 | 0,9875 / 0,9875 | 0,9875 / 0,9875 |
| Zero-shot v1_test_80 | 80 | Macro F1 (10 clases) | no disponible | 0,9875 | 0,9875 |
| Libro mayor limpio | 800 | Macro F1 (8 / 10 clases) | 0,8900 / no disponible | 0,9497 / 0,9597 | 0,9497 / 0,9597 |
| Libro mayor limpio (flujo) | 800 | Macro F1 (4 clases) | no disponible | 0,9555 | 0,9555 |
| Mutaciones bancarias con ruido | 800 | Macro F1 (8 / 10 clases) | 0,7831 / no disponible | 0,9686 / 0,9749 | 0,9797 / 0,9838 |
| Multilingue id/en/ar | 400 | Macro F1 (8 / 10 clases) | 0,3817 / no disponible | 1,0000 / 1,0000 | 1,0000 / 1,0000 |
| Gobernanza y escalado | 400 | F1 / FAR / AUROC | no disponible | 1,0000 / 0,0000 / 1,0000 | 1,0000 / 0,0000 / 1,0000 |

Desglose por clase en el conjunto de prueba de 10 cuentas (INT8 ONNX):

| Clase de cuenta | N | F1 libro limpio | F1 mutaciones con ruido |
|---|---|---|---|
| wakaf_permanen | 80 | 1,0000 | 1,0000 |
| wakaf_temporer | 80 | 1,0000 | 0,9873 |
| hasil_pengelolaan_wakaf | 80 | 1,0000 | 0,9697 |
| penyaluran_mauquf_alaih | 80 | 1,0000 | 0,9809 |
| penerimaan_zakat | 80 | 1,0000 | 1,0000 |
| penyaluran_asnaf_zakat | 80 | 0,8377 | 1,0000 |
| infak_sedekah_terikat | 80 | 1,0000 | 0,9474 |
| infak_sedekah_tidak_terikat | 80 | 0,7597 | 0,9524 |
| dana_nonhalal | 80 | 1,0000 | 1,0000 |
| beban_operasional_lembaga | 80 | 1,0000 | 1,0000 |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para el modelo INT8 ONNX (112,82 MB de pesos) y alrededor de 0,5 GB para la variante FP16 en safetensors (224,16 MB de pesos), sumando activaciones y buffers de inferencia.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. En caso de usar GPU, una RTX 4090, A100 o H100 quedan sobredimensionadas para este modelo, aunque acelerarian el throughput en lotes grandes.
- Cabe en cualquier GPU de consumo, incluida una GTX 1650 o una iGPU moderna, y tambien en dispositivos de borde.
- Opciones de despliegue: onnxruntime (CPU o GPU) con sentencepiece y numpy; no requiere PyTorch. Para el formato safetensors, transformers con PyTorch. No se documenta soporte especifico para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo (encoder small, INT8), se espera inferencia en decenas de milisegundos por muestra en CPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| ziswaf-classifier-v2-onnx | 117,5 M | no disponible | Clasificacion contable sharia (3 cabeceras) | MIT | ONNX INT8/FP32, safetensors FP16 | Hugging Face |
| ridloabelian/ziswaf-account-classifier-onnx (v1) | no disponible (TF-IDF 256 caracteristicas) | no disponible | Clasificacion de 8 cuentas ZISWAF | no disponible | ONNX | Hugging Face |
| intfloat/multilingual-e5-small (base) | 117,5 M | 512 tokens (tipico de XLM-R small) | Embeddings multilingues | MIT | safetensors | Hugging Face |

La comparativa con modelos genericos de clasificacion multilingue no es directa, ya que este modelo esta especializado en un dominio contable muy concreto. Frente a su predecesor v1, mejora el F1 macro de 0,9261 a 0,9875 en el conjunto reservado de 80 memorandos y anade dos cabeceras funcionales. Frente al modelo base, la diferencia es la especializacion mediante fine-tuning y la cuantizacion INT8 con paridad casi exacta.

## Limitaciones y advertencias

- Dominio muy restringido: solo clasifica cuentas, flujos y senales de revision del marco PSAK 412/409; no es util fuera de contabilidad ZISWAF.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (verified: false en la model card). Los valores de F1 de 1,0000 en las suites multilingue y de gobernanza deben tomarse con cautela por posible sobreajuste a los conjuntos sinteticos.
- El conjunto de evaluacion es en gran parte sintetico y generado por el propio autor; el rendimiento en datos reales de produccion podria diferir.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea en casos ambiguos (por ejemplo, penyaluran_asnaf_zakat e infak_sedekah_tidak_terikat muestran F1 de 0,8377 y 0,7597 en el libro limpio).
- La longitud de contexto no esta documentada; se desconoce el limite efectivo de tokens por muestra.
- Dependencia de la calidad del texto de entrada: descripciones bancarias muy abreviadas o con formatos no vistos pueden degradar el rendimiento.
- Licencia MIT permite uso comercial sin restricciones, pero el autor no ofrece garantias ni soporte.
- No dispone de mecanismos de explicabilidad mas alla de las probabilidades por cabecera; en entornos regulados puede requerirse revision humana adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/ziswaf-classifier-v2-onnx
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Modelo predecesor v1: https://huggingface.co/ridloabelian/ziswaf-account-classifier-onnx
- Dataset: https://huggingface.co/datasets/ridloabelian/indonesian-ziswaf-standards
