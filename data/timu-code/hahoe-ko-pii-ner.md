# Timu-code/hahoe-ko-pii-ner

## Resumen

hahoe-ko-pii-ner es un modelo de reconocimiento de entidades nombradas (NER) especializado en la deteccion de datos personales identificables (PII) en coreano. Lo desarrolla Timu-code como componente del proyecto Hahoe, una herramienta que se ejecuta en el navegador para enmascarar datos personales antes de que el texto se envie a un chat de IA. El modelo parte de atonlee/koelectra-ko-pii-ner (KoELECTRA-small, 14 millones de parametros) y se reentrena sobre dialogo coreano para mejorar la deteccion en conversaciones.

Con 14.071.355 parametros y un peso ONNX cuantizado de solo 14,7 MB, el modelo esta disenado para inferencia ligera en el cliente, no para servidores de gran escala. Emplea la arquitectura ELECTRA con 59 etiquetas BIO sobre 29 tipos de entidad, manteniendo el tokenizador y el esquema de etiquetas del modelo original. Su relevancia actual radica en la privacidad en el borde: permite filtrar PII en local, sin enviar texto sensible a servicios externos.

La licencia es Apache-2.0, heredada del modelo base, y los datos de entrenamiento son CC BY 4.0. El modelo esta pensado para un unico idioma (coreano) y una unica tarea (token-classification), lo que acota su alcance pero simplifica su integracion en pipelines de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (KoELECTRA-small) |
| Parametros totales | 14.071.355 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventanas de entrenamiento de 300 caracteres) |
| Tipos de cuantizacion | uint8 ONNX (q8); pesos PyTorch en safetensors |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (model_quantized.onnx, 14,7 MB) |

## Arquitectura y entrenamiento

El modelo es un transformer ELECTRA en configuracion small, con 14 millones de parametros, afinado para token-classification con 59 etiquetas BIO que cubren 29 tipos de entidad PII. Se parte del checkpoint atonlee/koelectra-ko-pii-ner y se realiza un reentrenamiento adicional sobre dialogo coreano, manteniendo intactos el tokenizador y el esquema de etiquetas originales.

El entrenamiento usa ventanas de 300 caracteres, con 5.067 muestras de cada una de tres fuentes: KDPII v1 (dialogo coreano, el texto objetivo), townboy/korean-pii-dataset (formularios y documentos del modelo original, para evitar olvido catastrofico) y BCCard/privacy-filter-openpii-masking (split de validacion, texto empresarial y de desarrollo etiquetado con las propias predicciones del modelo original). Los tokens de nombre tienen un peso 8 en la funcion de perdida. Se conserva el checkpoint con mejor F1 medio sobre los tres conjuntos de validacion. Algunas etiquetas de KDPII se excluyen de la perdida (fechas de nacimiento, titulaciones, apodos, altura, peso, sexo y apellidos ante un cargo), segun se detalla en el codigo de entrenamiento. No se menciona uso de RLHF ni DPO.

## Capacidades

- Deteccion de entidades PII en coreano: 29 tipos de entidad con 59 etiquetas BIO.
- Token classification con agregacion de spans (aggregation_strategy simple en Python).
- Inferencia en navegador mediante Transformers.js con cuantizacion q8.
- Enmascaramiento de PII antes de enviar texto a servicios de IA (caso de uso central de Hahoe).
- Procesamiento de texto conversacional (dialogo) y de documentos/formularios.
- Soporte de texto empresarial y de desarrollo (correos, tickets, codigo) gracias al split de BCCard.
- No dispone de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Enmascaramiento de PII en el navegador antes de enviar prompts a un chat de IA: el modelo se ejecuta via Transformers.js con el ONNX uint8 de 14,7 MB, de modo que el texto con datos personales se filtra en local y solo el texto enmascarado sale del cliente.
- Atencion al cliente automatizada en coreano: el modelo detecta nombres, telefonos y numeros de identificacion en conversaciones multi-turno antes de que el historial se procese en un backend o se registre en logs.
- Cumplimiento de privacidad en pipelines de datos: integrado como paso previo a la ingesta, permite anonimizar formularios y documentos coreanos (fuente townboy) antes de almacenarlos o analizarlos.
- Redaccion de logs y telemetria: se puede aplicar sobre trazas de aplicaciones para sustituir identificadores personales por etiquetas, reduciendo el riesgo en entornos de desarrollo y produccion.
- Preprocesado para entrenamiento de modelos: permite limpiar corpus de dialogo coreano (KDPII) de PII antes de usarlos en fine-tuning, evitando memorizacion de datos sensibles.
- Filtrado en herramientas de desarrollo: al haber sido entrenado con texto de BCCard, detecta PII en tickets, correos y descripciones de commits, util para escanear repositorios o sistemas de issues.
- Extension de navegador o aplicacion web de privacidad: su tamano reducido y su formato ONNX lo hacen adecuado para distribuirse como asset estatico y ejecutarse sin GPU.

## Benchmarks y rendimiento

Resultados publicados en la model card para la configuracion por defecto de Hahoe (reglas mas el modelo) sobre los tipos que Hahoe enmascara por defecto. Un span cuenta como completamente enmascarado solo si no queda ningun caracter visible; un span parcialmente enmascarado cuenta como fuga.

| Metrica | Modelo original | Este modelo |
|---|---|---|
| KDPII test: completamente enmascarado | 96,4% | 97,8% |
| KDPII test: fallos / falsos enmascaramientos | 26 / 62 | 13 / 36 |
| Hahoe set sintetico v0: enmascarado / falsos | 100% / 0 | 100% / 1 |
| Hahoe set sintetico v1: enmascarado / falsos | 94,3% / 6 | 95,2% / 11 |

Advertencia del autor: el modelo aprendio de KDPII train, por lo que KDPII test lo mide sobre el mismo tipo de texto. En el set sintetico v1 enmascara mas cadenas numericas que no son datos personales (numeros de seguimiento, de pedido, hashes de commit). No se han publicado resultados de MMLU, HumanEval ni GSM8K, ya que el modelo no esta orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cualquiera de los formatos; el ONNX uint8 ocupa 14,7 MB y los pesos PyTorch son del orden de decenas de MB.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (GTX 1060 en adelante, RTX 3060, RTX 4090) es sobredimensionada para este modelo.
- Cabe en cualquier GPU consumer e incluso en navegador y dispositivos de gama baja.
- Opciones de despliegue: Transformers.js (navegador, dtype q8), transformers en Python con pipeline token-classification, ONNX Runtime. No se documenta soporte especifico de vLLM, TGI o llama.cpp en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera inferencia en milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Timu-code/hahoe-ko-pii-ner | 14,1 M | no disponible | NER PII coreano | Apache-2.0 | Hugging Face, ONNX |
| atonlee/koelectra-ko-pii-ner | no disponible | no disponible | NER PII coreano | no disponible | Hugging Face |
| Modelos NER PII multilingues (p. ej. basados en XLM-R) | cientos de M | no disponible | NER PII multilingue | variable | Hugging Face |

El modelo base atonlee/koelectra-ko-pii-ner es la referencia directa: mismo esquema de etiquetas y tokenizador, pero sin el reentrenamiento sobre dialogo. Este modelo mejora el enmascaramiento completo en KDPII test (97,8% frente a 96,4%) y reduce los fallos de 26 a 13. Frente a modelos multilingues de mayor tamano, hahoe-ko-pii-ner sacrifica cobertura idiomatica a cambio de un tamano de 14,7 MB apto para navegador. No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta coreano; no cubre otros idiomas.
- El rendimiento en KDPII test esta medido sobre el mismo tipo de texto que el entrenamiento (dialogo), por lo que puede no generalizar igual a otros dominios.
- En el set sintetico v1 enmascara en exceso cadenas numericas no personales (numeros de pedido, seguimiento, hashes), lo que puede degradar texto tecnico.
- Riesgo de alucinacion de etiquetas: como todo modelo NER, puede marcar spans incorrectos o perder entidades no vistas en entrenamiento.
- Algunas categorias de PII (fechas de nacimiento, titulaciones, apodos, altura, peso, sexo, apellidos ante cargo) se excluyen de la perdida, por lo que su deteccion puede ser menos fiable.
- Licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento son CC BY 4.0 y no se redistribuyen; conviene revisar las condiciones de las fuentes (KDPII, townboy, BCCard) para usos derivados.
- No esta pensado para tareas generativas, razonamiento, codigo ni vision; su uso fuera de token-classification no es adecuado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Timu-code/hahoe-ko-pii-ner
- Modelo base: https://huggingface.co/atonlee/koelectra-ko-pii-ner
- Repositorio Hahoe: https://github.com/Timu-code/hahoe
- Codigo de entrenamiento: https://github.com/Timu-code/hahoe/tree/main/train
- Dataset KDPII: https://zenodo.org/records/10968609
- Dataset townboy/korean-pii-dataset: https://huggingface.co/datasets/townboy/korean-pii-dataset
- Dataset BCCard/privacy-filter-openpii-masking: https://huggingface.co/datasets/BCCard/privacy-filter-openpii-masking
