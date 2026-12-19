# Truongwinner/amao-madlad400-ct2

## Resumen

`Truongwinner/amao-madlad400-ct2` es una conversion no oficial a formato CTranslate2 con cuantizacion int8 del modelo de traduccion `google/madlad400-3b-mt` (MADLAD-400 3B-MT, Kudugunta et al., 2023). El autor, Truongwinner, publica este repositorio para alimentar una aplicacion de escritorio offline que traduce frases cortas de ingles a vietnamita sobre CPU, sin necesidad de GPU ni conexion a red.

El modelo subyacente es un transformer encoder-decoder de traduccion automatica multilingue, con 3.000 millones de parametros, entrenado por Google sobre el corpus auditado MADLAD-400. Esta version concreta no ha sido reentrenada ni afinada: solo se han convertido los pesos a CTranslate2 4.8.2 con cuantizacion int8 y se han copiado el tokenizador SentencePiece (`spiece.model`) y `tokenizer.json` sin cambios.

Su relevancia practica es acotada pero clara: demuestra un flujo de despliegue de traduccion neuronal de 3B en CPU con un modelo multilingue de licencia Apache 2.0, util para aplicaciones de escritorio, entornos sin GPU y pipelines de traduccion de bajo coste. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no dispone de model card detallada mas alla de las notas de conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq) de traduccion, base google/madlad400-3b-mt |
| Parametros totales | 3B (heredados del modelo base; no se detalla el desglose en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | int8 (pesos cuantizados en la conversion a CTranslate2) |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base MADLAD-400 es multilingue; el caso de uso documentado es ingles a vietnamita) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (`model.bin`), con `config.json`, `shared_vocabulary.json`, `spiece.model`, `tokenizer.json` |
| Tamano del repositorio | 3,0 GB |
| Libreria | ctranslate2 (conversion con CTranslate2 4.8.2) |
| Modelo base | google/madlad400-3b-mt (revision fa184c675da0b5c9e1c8694fccd4e12e2d422094) |
| Pipeline | translation |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base `google/madlad400-3b-mt`: un transformer encoder-decoder de traduccion automatica de 3B de parametros, entrenado por Google sobre MADLAD-400, un corpus multilingue a nivel de documento auditado (Kudugunta et al., 2023). La model card de este repositorio no aporta detalles adicionales sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo etapas de RLHF o DPO; remite a la model card original para esa informacion.

La unica intervencion tecnica documentada es la conversion de pesos al formato CTranslate2 4.8.2 con cuantizacion int8, junto con la copia sin modificar del tokenizador SentencePiece y de `tokenizer.json`. No hay reentrenamiento ni fine-tuning. El autor advierte de que reconvertir con versiones mas recientes de transformers o CTranslate2 puede producir un `model.bin` ligeramente distinto (un escalar adicional `decoder/scale_outputs`), por lo que recomienda usar los ficheros publicados en lugar de regenerarlos.

El uso previsto se basa en prefijar la frase origen con la etiqueta del idioma destino, por ejemplo `<2vi> Her performance was truly impressive.`, convencion propia de la familia MADLAD-400.

## Capacidades

- Traduccion automatica multilingue seq2seq (heredada del modelo base MADLAD-400).
- Traduccion de frases cortas con etiqueta de idioma destino en el prefijo (`<2xx>`).
- Ejecucion en CPU gracias a la cuantizacion int8 y al runtime CTranslate2.
- Uso offline en aplicaciones de escritorio (caso documentado: ingles a vietnamita).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No se documentan capacidades de generacion de texto abierta, codigo o matematicas; el pipeline declarado es exclusivamente `translation`.

## Casos de uso

- Traduccion offline en aplicaciones de escritorio: el repositorio se creo precisamente para que una app de escritorio traduzca frases cortas de ingles a vietnamita sin conexion, usando CTranslate2 int8 sobre CPU y con los SHA-256 de cada fichero fijados por la aplicacion que los descarga.
- Traduccion en equipos sin GPU: al estar cuantizado a int8 y ejecutarse con CTranslate2, es adecuado para portatiles, mini-PC o servidores sin acelerador dedicado donde no se quiere desplegar un modelo de 3B en precision completa.
- Traduccion de cadenas de interfaz y microcopy: frases cortas de menus, notificaciones o mensajes de error pueden traducirse por lotes en local, con latencia baja y sin coste por peticion.
- Pipelines de localizacion en CI: la traduccion de ficheros de recursos (JSON, `.po`, YAML) puede integrarse en un paso de build que invoque CTranslate2 en CPU, evitando dependencias de APIs externas.
- Preprocesado o postprocesado en flujos de datos: traduccion de campos de texto cortos (titulos, etiquetas, comentarios) antes de indexarlos o analizarlos, en entornos con requisitos de privacidad que impiden enviar datos a servicios en la nube.
- Prototipado de sistemas multilingues: sirve como linea base de traduccion para evaluar arquitecturas de aplicaciones antes de invertir en modelos mayores o en GPUs, dado su coste de despliegue reducido.
- Traduccion en entornos aislados o air-gapped: al no requerir descarga en tiempo de ejecucion ni llamadas a red, encaja en instalaciones con restricciones de conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye metricas (BLEU, chrF, MMLU ni similares) y se limita a describir la conversion y el uso previsto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser una conversion int8 de un modelo de 3B, el peso de los parametros ronda los 3 GB en disco (tamano del repo: 3,0 GB), y la ejecucion documentada es en CPU.
- GPU recomendadas: no disponible en la informacion proporcionada. El caso de uso declarado es CPU; CTranslate2 puede ejecutarse tambien en GPU, pero el autor no documenta configuracion ni requisitos.
- Cabe en GPU consumer: no disponible; el repositorio no documenta pruebas en GPU consumer.
- Opciones de despliegue: CTranslate2 (libreria declarada, version de conversion 4.8.2). No se documentan vLLM, llama.cpp, Ollama ni TGI, que en general no son el runtime natural para un encoder-decoder CTranslate2.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Truongwinner/amao-madlad400-ct2 | 3B | no disponible | CTranslate2 int8 | Apache 2.0 | Conversion no oficial de MADLAD-400 3B-MT; caso de uso documentado: EN a VI en CPU |
| google/madlad400-3b-mt | 3B | no disponible en esta ficha | Pesos originales (transformers) | Apache 2.0 | Modelo base oficial de Google; multilingue, entrenado sobre MADLAD-400 |
| google/madlad400-7b-mt | 7B | no disponible en esta ficha | Pesos originales (transformers) | Apache 2.0 | Variante mayor de la misma familia; mayor coste de inferencia |
| NLLB-200 (variantes de Meta) | 0,6B a 54B | no disponible en esta ficha | Pesos originales / CTranslate2 en algunas conversiones comunitarias | CC-BY-NC 4.0 en varias variantes | Alternativa multilingue de traduccion, con restricciones de uso comercial segun variante |

La comparativa se limita a la familia MADLAD-400 y a NLLB-200 por ser las alternativas multilingues mas directamente comparables; no se dispone de datos de rendimiento en la informacion proporcionada para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Conversion no oficial: el autor indica explicitamente que no es un lanzamiento de Google y que todo el credito del modelo corresponde a los autores de MADLAD-400.
- Sin datos de evaluacion: no hay benchmarks publicados en el repositorio, por lo que no se puede verificar la calidad de la traduccion tras la cuantizacion int8 frente al modelo base.
- Idiomas: la model card no enumera los idiomas soportados; el caso de uso documentado es ingles a vietnamita, y no hay garantia de calidad en otros pares sin evaluacion propia.
- Frases cortas: el uso previsto se describe para frases cortas; no se documenta comportamiento en documentos largos ni en traduccion a nivel de documento.
- Contexto: la longitud de contexto no esta disponible en la informacion proporcionada, lo que impide planificar entradas largas.
- Riesgo de alucinacion y sesgos: no se documentan sesgos conocidos ni tasas de alucinacion; en traduccion automatica conviene validar terminologia especializada y nombres propios.
- Reconvertir puede cambiar el artefacto: el autor advierte de que una reconversion con versiones mas recientes de transformers o CTranslate2 puede generar un `model.bin` ligeramente distinto, por lo que recomienda usar los ficheros publicados y verificar los SHA-256.
- Licencia: Apache 2.0, igual que el modelo original, lo que permite uso comercial siempre que se respeten las condiciones de la licencia y las atribuciones correspondientes.
- Adopcion nula: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Truongwinner/amao-madlad400-ct2
- Modelo base: https://huggingface.co/google/madlad400-3b-mt
- CTranslate2 (repositorio): https://github.com/OpenNMT/CTranslate2
- Paper de MADLAD-400 (Kudugunta et al., 2023): no disponible como enlace en la informacion proporcionada
