# phasicapp/cbramod-base

## Resumen

CBraMod es un codificador fundacional (*foundation encoder*) para señales EEG, publicado originalmente por Wang et al. en ICLR 2025 y empaquetado en este repositorio por phasicapp como un bundle ONNX listo para usar dentro de la aplicación Phasic. Su objetivo es generar *embeddings* de EEG a 200 Hz independientemente del montaje de electrodos (*arbitrary-montage*), lo que permite reutilizar un mismo modelo con distintas configuraciones de canales sin reentrenar. En lugar de ser un modelo generativo de texto, es una pieza de infraestructura para pipelines de neurociencia computacional y aplicaciones BCI.

El repositorio tiene un tamaño declarado de 0,0 GB y cero descargas, lo que sugiere que los pesos aún no se han subido o que el bundle es meramente un manifiesto de instalación para el catálogo de Phasic. No se dispone de información sobre el número de parámetros, la longitud de contexto o los datos de entrenamiento en la información proporcionada.

La relevancia actual radica en el auge de los modelos fundacionales para señales biomédicas: un encoder genérico de EEG permite transfer learning con pocos datos etiquetados, algo crítico en dominios donde la anotación clínica es costosa. Este bundle facilita su integración en una aplicación de escritorio concreta (Phasic) mediante un formato portable (ONNX).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (codificador fundacional para EEG; detalles en el paper) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato ONNX) |
| Idiomas soportados | no aplica (modelo sobre senales EEG, no texto) |
| Licencia | MIT / BSD-3-Clause (declarada como `other` con nombre `mit-bsd-3-clause`) |
| Formato de pesos | ONNX |
| Frecuencia de muestreo | 200 Hz |
| Canales / montaje | arbitrario (*arbitrary-montage*) |
| Tamano del repo | 0,0 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna. La model card describe CBraMod como un *EEG foundation encoder* que opera sobre señales a 200 Hz con montajes arbitrarios de electrodos. El trabajo original de Wang et al. (ICLR 2025) está referenciado como fuente, por lo que los detalles de arquitectura, número de tokens de entrenamiento y composición del dataset deben consultarse en dicho paper, no incluido aquí.

El bundle de Phasic es una conversión a ONNX del modelo original de Braindecode (BSD-3-Clause), pensada para su instalación desde la pestaña *Models* de la aplicación. No se documentan en este repositorio innovaciones técnicas adicionales, procesos de RLHF/DPO ni detalles de preentrenamiento.

## Capacidades

- Extracción de *embeddings* de señales EEG a 200 Hz.
- Soporte de montajes arbitrarios de electrodos sin reentrenamiento.
- Uso como encoder congelado para transfer learning en tareas *downstream* (clasificación, detección, decodificación).
- Integración directa en la aplicación Phasic mediante catálogo de modelos.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio.
- Capacidades multilingües: no aplica.

## Casos de uso

- Clasificación de estados mentales o sueño: usar los *embeddings* del encoder como entrada a un clasificador ligero entrenado con pocos datos etiquetados, aprovechando el preentrenamiento del modelo sobre grandes corpus EEG.
- Detección de anomalías epilépticas: extraer representaciones de ventanas EEG y alimentar un detector de eventos, con la ventaja de que el montaje puede variar entre pacientes y dispositivos.
- Interfaces cerebro-computador (BCI): emplear el encoder como extractor de características en tiempo real dentro de un pipeline de decodificación de intención motora.
- Investigación en neurociencia computacional: comparar representaciones entre cohortes o condiciones sin necesidad de armonizar canales manualmente, gracias al soporte de montaje arbitrario.
- Prototipado en Phasic: instalar el bundle desde el catálogo y validar rápidamente un pipeline EEG en escritorio antes de invertir en infraestructura mayor.
- Baseline reproducible: usar el encoder como referencia fija en estudios comparativos de modelos EEG, dado que el formato ONNX facilita la reproducibilidad entre entornos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repo es 0,0 GB y no se declara el número de parámetros).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ONNX Runtime (formato nativo del bundle); integración en la aplicación Phasic vía catálogo de modelos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes (parámetros, contexto, rendimiento) para establecer una comparativa cuantitativa con alternativas como BENDR, EEGPT u otros encoders EEG fundacionales. Se indica "no disponible".

## Limitaciones y advertencias

- El repositorio declara 0,0 GB y cero descargas: es posible que los pesos no estén efectivamente publicados o que el bundle dependa de la aplicación Phasic para su descarga.
- La licencia se declara como `other` con nombre `mit-bsd-3-clause`, lo que exige revisar el archivo LICENSE para confirmar las condiciones exactas de uso comercial y atribución.
- No hay información sobre sesgos del modelo, dominios de EEG cubiertos ni poblaciones de entrenamiento; el riesgo de generalización deficiente a montajes, patologías o dispositivos no vistos es desconocido.
- Al ser un encoder y no un modelo generativo, no aplica el riesgo de alucinación textual, pero sí el de representaciones poco fiables en señales fuera de distribución.
- No se documentan limitaciones de contexto ni de idioma porque el modelo opera sobre señales, no sobre texto.
- Para producción, es imprescindible validar el rendimiento en el montaje y la población concretos antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/phasicapp/cbramod-base
- Repositorio Phasic: https://github.com/syien/Phasic
- Licencia BSD-3-Clause: https://opensource.org/license/bsd-3-clause
- Paper de referencia: CBraMod (Wang et al., ICLR 2025), referencia citada en la model card; enlace directo no disponible en la información proporcionada.
- Braindecode (BSD-3-Clause): referencia citada en la model card; enlace directo no disponible en la información proporcionada.
