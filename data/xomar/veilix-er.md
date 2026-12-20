# XOmar/VEILIX-ER

## Resumen

VEILIX-ER es un modelo de reconocimiento de entidades nombradas (NER) para texto bancario multilingue, desarrollado por el usuario XOmar. Se trata de un checkpoint experimental derivado por fine-tuning de `distilbert/distilbert-base-multilingual-cased` (revision `45c032ab32cc946ad88a166f7cb282f58c753c2e`), entrenado sobre un corpus curado de 100.000 documentos derivado del dataset VEILIX-BankBench. Su proposito es detectar entidades sensibles en documentacion financiera, como nombres de personas, direcciones, identificadores fiscales, cuentas bancarias, tarjetas, importes o documentos de identidad indios (AADHAAR, PAN, UPI).

El modelo reporta un 92,76 % de micro-F1 exact-span sobre un conjunto de test bloqueado de 12.500 documentos bancarios. A pesar de ese resultado, la propia model card advierte de que las revisiones independientes de privacidad, idioma y licencia siguen pendientes y de que la promocion a produccion no se ha superado: VEILIX mantiene por defecto un enfoque basado solo en reglas. Es relevante como pieza de investigacion sobre anonimizacion y cumplimiento en entornos financieros, no como solucion lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT, tipo token-classification) |
| Parametros totales | 134.754.843 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (el modelo base es multilingue con casing) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | distilbert/distilbert-base-multilingual-cased |
| Pipeline | token-classification |
| Tamano del repositorio | 0,5 GB |
| Etiquetas NER | PERSON_NAME, ADDRESS, EMAIL, PHONE, DATE_OF_BIRTH, AADHAAR, PAN, BANK_ACCOUNT, CARD, UPI, CUSTOMER_ID, FINANCIAL_AMOUNT, SSN |

## Arquitectura y entrenamiento

VEILIX-ER es un fine-tuning de DistilBERT multilingue con casing para clasificacion de tokens (etiquetado BIO o equivalente sobre 13 categorias de entidad). DistilBERT es un encoder transformer obtenido por destilacion de conocimiento de BERT, con aproximadamente la mitad de parametros que el modelo original y una velocidad de inferencia superior, lo que lo hace adecuado para tareas de etiquetado secuencial con requisitos de latencia bajos.

El entrenamiento parte de la revision `45c032ab32cc946ad88a166f7cb282f58c753c2e` del checkpoint base y utiliza un corpus curado de 100.000 documentos derivado de VEILIX-BankBench (dataset de XOmar, atribuido a Perhaps.v4 bajo licencia CC BY 4.0). Los conjuntos de evaluacion externos se mantuvieron fuera del entrenamiento y de la seleccion de hiperparametros. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset, ni sobre el uso de tecnicas como RLHF o DPO, que no son habituales en modelos encoder para NER.

## Capacidades

- Reconocimiento de entidades nombradas en texto bancario y financiero multilingue.
- Deteccion de 13 tipos de entidad: PERSON_NAME, ADDRESS, EMAIL, PHONE, DATE_OF_BIRTH, AADHAAR, PAN, BANK_ACCOUNT, CARD, UPI, CUSTOMER_ID, FINANCIAL_AMOUNT y SSN.
- Clasificacion de tokens a nivel de span (exact-span evaluation).
- Inferencia compatible con la libreria `transformers` mediante `AutoModelForTokenClassification` y `AutoTokenizer`.
- Uso con umbral de seleccion calibrado de 0,9 y un artefacto con digest `9ae576d024458bdffeb1f44ee75eec6de013e5a0e0635bf1eee47a439d2ca045` en el componente LocalRecognizer de VEILIX.
- No se documentan capacidades de generacion de texto, tool calling, razonamiento multi-paso, vision ni audio; el modelo es exclusivamente de etiquetado de tokens.

## Casos de uso

- Anonimizacion de documentacion bancaria: el modelo permite enmascarar nombres, direcciones, cuentas y tarjetas antes de almacenar o compartir expedientes, reduciendo la exposicion de datos personales en pipelines internos.
- Cumplimiento normativo (RGPD, PCI-DSS): deteccion de PAN, tarjetas, cuentas y documentos de identidad para auditar registros y verificar que los datos sensibles estan correctamente clasificados.
- Enrutamiento de solicitudes de atencion al cliente: al identificar entidades como CUSTOMER_ID o FINANCIAL_AMOUNT en correos y formularios, el sistema puede dirigir el ticket al departamento adecuado.
- Extraccion de metadatos en KYC y onboarding: localizacion de AADHAAR, PAN, DATE_OF_BIRTH y direcciones en documentos digitalizados para alimentar formularios estructurados.
- Deteccion de fugas de informacion en registros: analisis de logs y transcripciones para localizar correos, telefonos o importes que no deberian aparecer en claro.
- Preprocesado para modelos generativos: aplicar VEILIX-ER como capa previa de redaccion antes de pasar texto bancario a un LLM, evitando que datos sensibles entren en prompts.
- Investigacion en NER financiero multilingue: servir como punto de partida para experimentos de etiquetado en dominios financieros con idiomas diversos.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Metrica | Resultado |
|---|---|---|
| Test bloqueado de 12.500 documentos bancarios | Exact-span micro-F1 | 92,76 % |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card advierte de que el test bloqueado no establece el rendimiento sobre datos de produccion.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,54 GB solo para pesos (134,75 M de parametros), mas overhead de activaciones y tokenizer; en la practica, entre 1 y 2 GB.
- En fp16/bf16: alrededor de 0,27 GB de pesos; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100). El modelo es pequeno y no requiere GPUs de datacenter.
- Tambien es viable en CPU para cargas por lotes moderadas, dado el tamano reducido de DistilBERT.
- Opciones de despliegue: `transformers` (con `use_safetensors=True` y `trust_remote_code=False`), servidores de inferencia compatibles con `transformers` (por ejemplo, TGI o endpoints de Hugging Face), y exportacion a ONNX si se necesita optimizacion. No se documenta soporte GGUF ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VEILIX-ER | 134,75 M | no disponible | NER bancario multilingue (13 etiquetas) | no disponible | Hugging Face (XOmar/VEILIX-ER) |
| distilbert-base-multilingual-cased | ~134 M | 512 tokens (estandar de DistilBERT) | Modelo base multilingue (no NER) | Apache 2.0 (modelo base) | Hugging Face |
| bert-base-multilingual-cased | ~178 M | 512 tokens (estandar de BERT) | Modelo base multilingue (no NER) | Apache 2.0 (modelo base) | Hugging Face |
| Modelos NER genericos (p. ej. spaCy o XLM-R fine-tuned) | variable | variable | NER generalista | variable | variable |

La comparativa se limita a modelos base y alternativas genericas, ya que no se dispone de datos de benchmarks de VEILIX-ER frente a otros NER financieros especializados. No disponible informacion sobre modelos comparables especificos de NER bancario multilingue con las mismas etiquetas.

## Limitaciones y advertencias

- La model card indica explicitamente que las revisiones independientes de privacidad, lenguaje y licencia siguen pendientes.
- La promocion a produccion no se ha superado; VEILIX mantiene por defecto un enfoque basado solo en reglas.
- El modelo puede omitir spans sensibles y marcar como entidades texto benigno, especialmente en formatos y dominios poco familiares.
- El resultado del test bloqueado (92,76 % micro-F1) no garantiza el rendimiento sobre datos reales de produccion.
- La licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar el uso comercial.
- Los idiomas soportados no estan declarados explicitamente; aunque el modelo base es multilingue, no hay evaluacion publicada por idioma.
- La longitud de contexto no se documenta en la ficha del modelo; el modelo base DistilBERT tiene un limite estandar de 512 tokens, pero no se confirma en la informacion disponible.
- El acceso requiere una cuenta autenticada de Hugging Face y el uso de una revision concreta (commit SHA) en lugar de un placeholder.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la deteccion de entidades.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XOmar/VEILIX-ER
- Dataset VEILIX-BankBench: https://huggingface.co/datasets/XOmar/VEILIX-BankBench/tree/f1d314ca73000fe7ec7285deca5e6747ad806f10
- Modelo base: https://huggingface.co/distilbert/distilbert-base-multilingual-cased
