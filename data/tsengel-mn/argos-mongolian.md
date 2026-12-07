# Tsengel-mn/argos-mongolian

## Resumen

Argos Mongolian v2.0.0 es un paquete de traduccion automatica neuronal (NMT) para el par de idiomas ingles-mongol y mongol-ingles, empaquetado en formato `.argosmodel` para su uso con Argos Translate, la biblioteca de traduccion offline de codigo abierto. El modelo subyacente es una red OpenNMT convertida a CTranslate2 con pesos en FP16, lo que permite inferencia en CPU con una latencia declarada de aproximadamente 16 ms por direccion. Cada direccion ocupa unos 132 MB, y el repositorio completo pesa 0,7 GB.

El modelo lo publica el usuario Tsengel-mn y esta entrenado sobre un corpus paralelo denominado Sovereign Mongolian Parallel Pack v3, con 935.410 pares limpios normalizados a la ortografia mongola de 2018 y promediado sobre 8 checkpoints. La version 2.0.0 mejora de forma notable sobre la 1.1.0: la metrica ChrF2++ pasa de 41,59 a 60,33 en EN→MN y de 35,12 a 53,19 en MN→EN sobre un conjunto de evaluacion fijo de 66 pares.

Su relevancia radica en que ofrece traduccion ingles-mongol completamente offline, sin dependencia de API, con un tamano reducido y latencia baja en CPU, lo que lo hace adecuado para integraciones locales, sistemas con requisitos de privacidad o entornos sin conectividad. La licencia GPL-3.0 condiciona su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq OpenNMT convertido a CTranslate2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (pesos del paquete `.argosmodel`) |
| Idiomas soportados | ingles (en), mongol (mn) |
| Licencia | GPL-3.0 |
| Formato de pesos | `.argosmodel` (CTranslate2 + SentencePiece) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer encoder-decoder de OpenNMT, tokenizada con SentencePiece y exportada a CTranslate2 para inferencia optimizada en CPU. Los pesos se distribuyen en FP16 dentro de paquetes `.argosmodel` de aproximadamente 132 MB por direccion. No se detalla en la informacion disponible el numero de capas, dimensiones ocultas ni el numero de parametros del modelo.

El entrenamiento utiliza el corpus Sovereign Mongolian Parallel Pack v3, con 935.410 pares paralelos limpios normalizados a la ortografia mongola de 2018. El autor indica que los pesos finales resultan del promedio de 8 checkpoints. No se especifica en la informacion disponible si se aplicaron tecnicas de RLHF, DPO ni otras fases de alineacion, algo poco habitual en modelos de traduccion de este tipo.

## Capacidades

- Traduccion automatica bidireccional ingles-mongol y mongol-ingles.
- Inferencia completamente offline mediante Argos Translate y CTranslate2.
- Ejecucion en CPU con latencia declarada de aproximadamente 16 ms por direccion.
- Normalizacion a la ortografia mongola de 2018 en el corpus de entrenamiento.
- Empaquetado listo para su instalacion como paquete de Argos Translate.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Traduccion de documentacion tecnica offline: el paquete puede integrarse en un pipeline local que traduzca READMEs o manuales del ingles al mongol sin enviar contenido a servicios externos, gracias a su ejecucion en CPU y su tamano reducido.
- Atencion al cliente en entornos sin conectividad: desplegado en una maquina local, permite traducir mensajes de soporte entre ingles y mongol con latencia de milisegundos y sin coste por token.
- Procesamiento por lotes de corpus: con 935.410 pares de entrenamiento como referencia y una latencia baja, el modelo es adecuado para traducir grandes volumenes de texto en servidores sin GPU.
- Integracion en aplicaciones de escritorio: el formato `.argosmodel` facilita su inclusion en herramientas de escritorio que ya usan Argos Translate como motor de traduccion.
- Traduccion de contenido web en servidores de bajos recursos: al ejecutarse en CPU y ocupar 132 MB por direccion, puede convivir con otros servicios en una instancia modesta.
- Preservacion y publicacion de contenido en mongol: util para medios o instituciones que necesiten versiones bilingues de textos con una ortografia normalizada a 2018.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre un conjunto fijo de 66 pares (hold-out):

| Direccion | ChrF2++ v1.1.0 | ChrF2++ v2.0.0 | Delta | Token F1 v2.0.0 |
|---|---|---|---|---|
| EN → MN | 41,59 | 60,33 | +18,74 | 58,00 |
| MN → EN | 35,12 | 53,19 | +18,07 | 60,06 |
| Media | 38,36 | 56,76 | +18,40 | 59,03 |

No se han publicado resultados de benchmarks adicionales (BLEU, MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta disenado para inferencia en CPU.
- GPU recomendadas: no aplica para el flujo estandar de Argos Translate; no se documenta soporte GPU.
- Cabe en cualquier equipo consumer: el paquete ocupa 132 MB por direccion y el repositorio completo 0,7 GB.
- Opciones de despliegue: Argos Translate (formato `.argosmodel`), CTranslate2 como motor subyacente.
- Latencia: aproximadamente 16 ms por direccion en CPU segun el autor.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Idiomas | Tamano | Contexto | Licencia | Despliegue |
|---|---|---|---|---|---|
| Argos Mongolian v2.0.0 | en, mn | 132 MB por direccion | no disponible | GPL-3.0 | Argos Translate / CTranslate2 (CPU) |
| Modelos NLLB de Meta | multilingue (200 idiomas, incluido mn) | no disponible en esta ficha | no disponible | CC-BY-NC (variantes abiertas) | Hugging Face / CTranslate2 |
| Modelos MarianMT de Helsinki-NLP | pares especificos, incluido en-mn en algunos checkpoints | no disponible en esta ficha | no disponible | Apache-2.0 / MIT segun checkpoint | Transformers |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre el par ingles-mongol; no soporta otros idiomas.
- El conjunto de evaluacion es muy reducido (66 pares), por lo que las metricas pueden no reflejar el rendimiento en dominios reales.
- No se documentan sesgos especificos, pero un corpus de 935.410 pares puede arrastrar sesgos de dominio y de registro.
- Riesgo de alucinacion y de traducciones literales en terminologia tecnica o nombres propios no vistos en entrenamiento.
- La licencia GPL-3.0 impone obligaciones de copyleft que pueden impedir su integracion en productos propietarios sin liberar el codigo.
- No se especifican limitaciones de longitud de contexto ni de calidad por registro (formal, coloquial, juridico).
- El modelo esta pensado para CPU; no se documenta soporte GPU ni optimizaciones de throughput para produccion a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tsengel-mn/argos-mongolian
- Argos Translate (repositorio): https://github.com/argosopentech/argos-translate
- CTranslate2 (repositorio): https://github.com/OpenNMT/CTranslate2
- OpenNMT (repositorio): https://github.com/OpenNMT/OpenNMT
