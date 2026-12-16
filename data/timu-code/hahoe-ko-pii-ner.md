# Timu-code/hahoe-ko-pii-ner

## Resumen

`hahoe-ko-pii-ner` es un modelo de reconocimiento de entidades nombradas (NER) especializado en la deteccion y el enmascarado de datos personales (PII) en texto coreano. Lo publica el usuario Timu-code en Hugging Face y es un ajuste fino de `atonlee/koelectra-ko-pii-ner`, a su vez basado en KoELECTRA-small con 14 millones de parametros. El objetivo practico es servir como filtro de privacidad antes de enviar texto a un servicio de IA conversacional: el proyecto Hahoe lo ejecuta en el navegador del usuario para enmascarar nombres, telefonos y otros identificadores antes de que el texto salga del dispositivo.

El modelo conserva el esquema de etiquetado del modelo original (59 etiquetas BIO sobre 29 tipos de entidad) y su tokenizador, pero se ha entrenado de forma adicional sobre dialogos coreanos del dataset KDPII, manteniendo a la vez el rendimiento sobre formularios y documentos mediante mezcla de datos y predicciones del modelo base. Se distribuye en formato ONNX cuantizado en uint8 (14,7 MB) y en safetensors, lo que permite inferencia tanto en Python con Transformers como en JavaScript con Transformers.js.

Su relevancia actual radica en que cubre un nicho poco atendido: la desidentificacion de PII en coreano con un modelo pequeno (14M parametros) que cabe en el navegador y puede integrarse en pipelines de privacidad sin depender de infraestructura GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | KoELECTRA-small (transformer tipo ELECTRA, encoder) |
| Parametros totales | 14.071.355 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventanas de entrenamiento de 300 caracteres) |
| Tipos de cuantizacion | uint8 ONNX (`onnx/model_quantized.onnx`, 14,7 MB); pesos PyTorch en safetensors |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (cuantizado uint8) |
| Tarea | token-classification (NER de PII) |
| Etiquetas | 59 etiquetas BIO sobre 29 tipos de entidad |
| Modelo base | atonlee/koelectra-ko-pii-ner |
| Libreria | transformers.js |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ELECTRA en su variante small (KoELECTRA-small), con 14,07 millones de parametros. No es un modelo generativo: realiza etiquetado por token (token classification) para detectar y clasificar spans de texto que corresponden a datos personales. Mantiene exactamente el tokenizador y el conjunto de 59 etiquetas BIO sobre 29 tipos de entidad del modelo base `atonlee/koelectra-ko-pii-ner`.

El ajuste fino se realizo con ventanas de 300 caracteres, 5.067 ventanas de cada uno de tres datasets: KDPII v1 (dialogo coreano, el texto objetivo), `townboy/korean-pii-dataset` (formularios y documentos que el modelo original ya conocia, para evitar olvido catastrofico) y el split de validacion de `BCCard/privacy-filter-openpii-masking` (texto empresarial y de desarrolladores, etiquetado con las propias predicciones del modelo base). Los tokens de nombre tienen un peso 8 veces mayor en la perdida. Se conservo el checkpoint con mejor F1 medio sobre los tres conjuntos de validacion. Algunas etiquetas de KDPII se excluyeron de la perdida (fechas de nacimiento, titulaciones, apodos, altura, peso, sexo y apellidos antes de un cargo) por inconsistencias de etiquetado. El codigo de entrenamiento esta en la carpeta `train/` del repositorio Hahoe.

## Capacidades

- Deteccion y clasificacion de entidades de datos personales (PII) en texto coreano: nombres, telefonos, fechas y otros identificadores segun el esquema de 29 tipos.
- Etiquetado por token con esquema BIO (59 etiquetas), compatible con `aggregation_strategy='simple'` en el pipeline de Transformers.
- Inferencia en navegador mediante Transformers.js con cuantizacion uint8.
- Inferencia en Python mediante la libreria `transformers`.
- Enmascarado de PII como paso previo a enviar texto a un chat de IA (integracion con el proyecto Hahoe).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes: es exclusivamente un clasificador de tokens.
- Capacidad multilingue limitada al coreano.

## Casos de uso

- Filtro de privacidad en clientes de chat con IA: el modelo se ejecuta en el navegador via Transformers.js y enmascara nombres, telefonos y demas PII antes de que el prompt se envie al servidor, reduciendo la exposicion de datos sensibles.
- Desidentificacion de dialogos para investigacion: permite anonimizar conversaciones coreanas (por ejemplo, del corpus KDPII) antes de compartirlas o publicarlas, cumpliendo con requisitos de privacidad.
- Procesamiento de formularios y documentos coreanos: el modelo conserva el rendimiento sobre formularios y documentos gracias a la mezcla de `townboy/korean-pii-dataset` en el entrenamiento.
- Cumplimiento normativo en pipelines de datos: como paso de preprocesado en ETL para detectar y enmascarar PII en texto empresarial y de desarrolladores antes de almacenarlo o analizarlo.
- Redaccion de documentos legales o medicos en coreano: deteccion de identificadores personales antes de exportar o compartir documentos con terceros.
- Integracion en aplicaciones web ligeras: al pesar 14,7 MB en ONNX uint8, puede desplegarse en entornos sin GPU y ejecutarse en cliente, ideal para extensiones de navegador o herramientas de privacidad.
- Reentrenamiento o ampliacion del esquema de etiquetas: al mantener el tokenizador y el esquema del modelo base, sirve como punto de partida para ajustes adicionales sobre otros dominios coreanos.

## Benchmarks y rendimiento

Resultados publicados por el autor para la configuracion por defecto de Hahoe 0.5.4 (reglas mas este modelo) sobre los tipos que Hahoe enmascara por defecto. Un span se considera completamente enmascarado solo si ninguno de sus caracteres queda visible; un enmascarado parcial cuenta como fuga.

| Conjunto | Modelo original | Este modelo |
|---|---|---|
| KDPII test: completamente enmascarado | 96,9% | 97,8% |
| KDPII test: fugas / falsos enmascarados | 21 / 75 | 13 / 44 |
| Hahoe synthetic set v0: enmascarado / falsos | 100% / 0 | 100% / 0 |
| Hahoe synthetic set v1: enmascarado / falsos | 93,3% / 1 | 95,2% / 2 |

Nota del autor: el modelo aprendio de KDPII train, por lo que KDPII test mide su rendimiento sobre el mismo tipo de texto. Los conjuntos sinteticos v0 y v1 muestran su comportamiento en otro tipo de texto; en v1 enmascara una palabra adicional que no es dato personal (una religion nombrada como asignatura escolar).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cualquier configuracion; el modelo ONNX cuantizado ocupa 14,7 MB y los pesos PyTorch son del orden de decenas de MB.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (incluso integradas) es suficiente.
- Cabe en cualquier GPU consumer y en navegador (Transformers.js con dtype `q8`).
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`), libreria `transformers` de Python, ONNX Runtime. No se documenta soporte especifico de vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de token classification de este tamano).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| Timu-code/hahoe-ko-pii-ner | 14,07M | NER de PII en coreano | Apache-2.0 | Hugging Face (ONNX + safetensors) |
| atonlee/koelectra-ko-pii-ner | no disponible (base KoELECTRA-small) | NER de PII en coreano | no disponible | Hugging Face |
| ai4privacy/pii-masking-openpii-1.5m (dataset, no modelo) | no aplica | datos de PII multilingue | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de NER de PII en coreano en la informacion proporcionada. El unico punto de comparacion cuantitativo es el modelo base `atonlee/koelectra-ko-pii-ner`, frente al cual este modelo mejora en KDPII test (97,8% frente a 96,9% de spans completamente enmascarados) y en el conjunto sintetico v1 (95,2% frente a 93,3%).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si hay riesgo de falsos positivos (enmascarar texto que no es PII) y falsos negativos (dejar PII sin enmascarar). En el conjunto v1 el modelo produce 2 falsos enmascarados frente a 1 del original.
- Limitaciones de contexto o idioma: solo coreano; entrenado con ventanas de 300 caracteres, por lo que textos muy largos deben trocearse.
- Restricciones de licencia: pesos bajo Apache-2.0 (heredada del modelo base). Los datos de entrenamiento son CC BY 4.0 y no se redistribuyen en el repositorio.
- Caveat de evaluacion: el modelo se entreno con KDPII train, por lo que los resultados en KDPII test no son una medida independiente; los conjuntos sinteticos v0 y v1 son la referencia para texto de otro dominio.
- Algunas etiquetas de KDPII se excluyeron de la perdida (fechas de nacimiento, titulaciones, apodos, altura, peso, sexo y apellidos antes de un cargo), lo que puede afectar la deteccion de esos tipos.
- Es un modelo exclusivamente de clasificacion de tokens: no genera texto ni soporta tool calling, agentes o razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Timu-code/hahoe-ko-pii-ner
- Modelo base: https://huggingface.co/atonlee/koelectra-ko-pii-ner
- Repositorio Hahoe: https://github.com/Timu-code/hahoe
- Codigo de entrenamiento: https://github.com/Timu-code/hahoe/tree/main/train
- Notas de evaluacion de Hahoe: https://github.com/Timu-code/hahoe/blob/main/docs/evaluation.md
- Dataset KDPII: https://zenodo.org/records/10968609
- Dataset townboy/korean-pii-dataset: https://huggingface.co/datasets/townboy/korean-pii-dataset
- Dataset BCCard/privacy-filter-openpii-masking: https://huggingface.co/datasets/BCCard/privacy-filter-openpii-masking
- Dataset ai4privacy/pii-masking-openpii-1.5m: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
