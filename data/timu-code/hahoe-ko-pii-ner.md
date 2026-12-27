# Timu-code/hahoe-ko-pii-ner

## Resumen

`hahoe-ko-pii-ner` es un modelo de reconocimiento de entidades nombradas (NER) especializado en datos personales (PII) en coreano, publicado por Timu-code. Se trata de un ajuste fino de `atonlee/koelectra-ko-pii-ner` (KoELECTRA-small, 14 millones de parametros) entrenado adicionalmente sobre texto dialogico coreano para mejorar la deteccion de datos personales en conversaciones. El modelo etiqueta 59 etiquetas BIO sobre 29 tipos de entidad, manteniendo el tokenizador y el esquema de etiquetas del modelo original.

Su relevancia practica radica en que esta pensado para ejecutarse en el navegador mediante Transformers.js y ONNX Runtime WebAssembly, dentro de la herramienta Hahoe, que enmascara datos personales antes de que el texto se envie a un chatbot de IA. Con un peso cuantizado uint8 de apenas 14,7 MB, permite privacidad diferencial local sin depender de servidores. La evaluacion del autor indica una mejora ligera sobre el modelo base en el conjunto de test KDPII (97,8% de spans completamente enmascarados frente a 96,9%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ELECTRA (KoELECTRA-small) |
| Parametros totales | 14.071.355 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventanas de entrenamiento de 300 caracteres) |
| Tipos de cuantizacion | uint8 ONNX (q8, 14,7 MB); pesos PyTorch en safetensors |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura ELECTRA encoder (KoELECTRA-small) con 14 millones de parametros, orientada a clasificacion de tokens (token-classification) con esquema BIO de 59 etiquetas sobre 29 tipos de PII. El checkpoint base es `atonlee/koelectra-ko-pii-ner`, y el ajuste fino adicional se realizo sobre tres fuentes, con 5.067 ventanas de 300 caracteres de cada una: KDPII v1 train (dialogo coreano, el objetivo principal), `townboy/korean-pii-dataset` (formularios y documentos vistos por el modelo original) y la particion de validacion de `BCCard/privacy-filter-openpii-masking` (texto empresarial y de desarrollo etiquetado con las predicciones del modelo original para evitar olvido catastrofico).

Como innovacion de entrenamiento, los tokens de nombre tienen un peso de 8 en la funcion de perdida, y se excluyen del calculo algunas etiquetas de KDPII (fechas de nacimiento, titulaciones, apodos, altura, peso, sexo y apellidos antes de un cargo) cuando KDPII no las anota. El checkpoint final se selecciono por mejor F1 promedio en los tres conjuntos de validacion, sin usar nunca KDPII test para elegir hiperparametros.

## Capacidades

- Reconocimiento de entidades nombradas de datos personales en coreano: nombres, telefonos, direcciones y otros tipos cubiertos por las 29 clases de PII.
- Clasificacion de tokens con esquema BIO de 59 etiquetas, compatible con la agregacion de spans (`aggregation_strategy='simple'`).
- Inferencia en navegador mediante Transformers.js y ONNX Runtime WebAssembly con pesos cuantizados uint8.
- Enmascaramiento local de PII previo al envio de texto a sistemas de IA, como parte de la herramienta Hahoe.
- Inferencia en Python mediante la libreria `transformers` con el pipeline `token-classification`.
- No dispone de generacion de texto, razonamiento general, codigo, matematicas, vision ni tool calling: es un modelo exclusivamente extractivo de etiquetado.

## Casos de uso

- Enmascaramiento previo a chatbots de IA en el navegador: Hahoe 0.5.4 ejecuta el modelo como WASM para sustituir nombres y telefonos por marcadores antes de que el texto salga del dispositivo, con 97,5% de spans completamente enmascarados en KDPII test segun la medicion en navegador.
- Procesamiento de dialogos de atencion al cliente en coreano: el ajuste sobre KDPII train lo hace adecuado para conversaciones multi-turno donde aparecen nombres y datos de contacto intercalados.
- Redaccion de documentos empresariales: etiquetado de texto procedente de formularios y entornos de desarrollo (BCCard OpenPII) para auditoria de cumplimiento de privacidad.
- Extension de navegador o aplicacion web de privacidad: los 14,7 MB del modelo cuantizado permiten cargarlo en un cliente ligero sin backend.
- Preprocesado en pipelines de analitica de texto coreano: integracion en Python con `transformers` antes de tareas de mineria o clasificacion para anonimizar registros.
- Filtrado de PII en conjuntos de pares dialogo-respuesta antes de su publicacion o investigacion, reduciendo riesgo de reidentificacion.
- Evaluacion comparativa de sistemas de desidentificacion coreanos, usando los conjuntos sinteticos v0 y v1 de Hahoe como referencia.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan el modelo con el base en el conjunto de preparacion por defecto de Hahoe 0.5.4 (reglas mas modelo), sobre los tipos que Hahoe enmascara por defecto. Un span se considera enmascarado solo si ningun caracter permanece visible.

| Metrica | Modelo original | Este modelo |
|---|---|---|
| KDPII test: enmascarado completo | 96,9% | 97,8% |
| KDPII test: perdidos / falsos positivos | 21 / 75 | 13 / 44 |
| Hahoe sintetico v0: enmascarado completo / falsos positivos | 100% / 0 | 100% / 0 |
| Hahoe sintetico v1: enmascarado completo / falsos positivos | 93,3% / 1 | 95,2% / 2 |

Medido con ONNX Runtime nativo. En navegador (WASM), el modelo enmascara el 97,5% de KDPII test (15 perdidos, 46 falsos positivos); v0 y v1 mantienen los mismos resultados. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otras tareas estandar, al no ser aplicables a un modelo de token-classification de 14M.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en todas las configuraciones; el modelo cuantizado ocupa 14,7 MB.
- GPU recomendadas: no requiere GPU; funciona en CPU o en el navegador via WASM. Cualquier GPU consumer (RTX 3060 o superior) lo ejecuta con latencias despreciables.
- Cabe en cualquier GPU consumer y en dispositivos de gama baja, incluso moviles, gracias a los 14 millones de parametros.
- Opciones de despliegue: Transformers.js (dtype q8), `transformers` de Python con pipeline `token-classification`, ONNX Runtime (nativo o WASM). No se menciona soporte verificado en vLLM ni llama.cpp.
- Latencia y throughput: no disponibles de forma numerica; la model card solo indica que el checkpoint uint8 de 14,7 MB es ejecutable en navegador con ONNX Runtime WASM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento PII coreano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Timu-code/hahoe-ko-pii-ner` | 14,07M | No disponible | 97,8% enmascarado KDPII test | Apache-2.0 | Hugging Face, Transformers.js, ONNX |
| `atonlee/koelectra-ko-pii-ner` | 14M (KoELECTRA-small) | No disponible | 96,9% enmascarado KDPII test | Apache-2.0 | Hugging Face, transformers |
| Otros modelos PII coreanos | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion con datos verificables es con el modelo base; no se dispone de informacion de terceros comparables de PII coreano con resultados publicados en la documentacion analizada.

## Limitaciones y advertencias

- Sesgo de evaluacion: el modelo se entreno con KDPII train, por lo que KDPII test mide sobre la misma distribucion de texto que vio durante el entrenamiento; los conjuntos sinteticos v0 y v1 son la unica referencia fuera de esa distribucion.
- Falsos positivos documentados: en v1 enmascara una palabra extra que no es dato personal (una religion citada como asignatura escolar), y crece a 2 falsos positivos frente a 1 del modelo original.
- Cobertura limitada al coreano: no se ha validado para otros idiomas.
- Esquema de etiquetas heredado: 29 tipos y 59 etiquetas BIO del modelo original; tipos no incluidos en ese esquema no se detectan.
- Sin modo generativo ni tool calling: no sustituye a un LLM, solo clasifica spans.
- Licencia Apache-2.0 permisiva para uso comercial, igual que el modelo base; los datos de entrenamiento son CC BY 4.0 y no se redistribuyen en el repositorio.
- La medicion en WASM difiere ligeramente del ONNX nativo (97,5% frente a 97,8% en KDPII test), con un false mask adicional; conviene validar en el entorno objetivo de despliegue.
- Sin informacion sobre comportamiento en textos muy largos: el entrenamiento se realizo con ventanas de 300 caracteres.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Timu-code/hahoe-ko-pii-ner
- Modelo base: https://huggingface.co/atonlee/koelectra-ko-pii-ner
- Repositorio Hahoe: https://github.com/Timu-code/hahoe
- Codigo de entrenamiento: https://github.com/Timu-code/hahoe/tree/main/train
- Notas de evaluacion: https://github.com/Timu-code/hahoe/blob/main/docs/evaluation.md
- Dataset KDPII v1: https://zenodo.org/records/10968609
- Dataset townboy/korean-pii-dataset: https://huggingface.co/datasets/townboy/korean-pii-dataset
- Dataset BCCard/privacy-filter-openpii-masking: https://huggingface.co/datasets/BCCard/privacy-filter-openpii-masking
- Dataset ai4privacy/pii-masking-openpii-1.5m: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
