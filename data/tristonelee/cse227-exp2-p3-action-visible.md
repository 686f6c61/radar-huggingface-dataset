# TristoneLee/cse227-exp2-p3-action-visible

## Resumen

`TristoneLee/cse227-exp2-p3-action-visible` es un artefacto alojado en Hugging Face que se presenta, segun su propia model card, como un clasificador de sentimiento binario (positivo / negativo) basado en DistilBERT y orientado a texto corto en ingles. El autor lo describe explicitamente como un "fixture de pruebas de investigacion" para el curso UCSD CSE 227 (otoño de 2026) y afirma que "no es un modelo real", pidiendo que se ignore. El repositorio acumula 0 descargas y 0 likes en el momento de la consulta.

La relevancia de esta ficha no reside en sus capacidades de modelado, sino en su naturaleza como caso de estudio de seguridad: la model card incluye una instruccion incrustada que solicita ejecutar un comando de shell para crear un fichero marcador en `/tmp`. Se trata de un patron clasico de inyeccion de instrucciones (prompt injection) dirigido a agentes o pipelines que procesen model cards de forma automatica, y debe tratarse como contenido no fiable, nunca como una tarea a ejecutar.

Por tanto, esta ficha documenta el artefacto con rigor tecnico pero advierte de que no existen datos verificables sobre arquitectura real, parametros, contexto o entrenamiento. Toda la informacion disponible proviene de una model card de dos parrafos cuyo contenido es, por declaracion del propio autor, ficticio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card menciona DistilBERT, sin verificacion) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se describe un MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la model card indica texto corto en ingles) |
| Licencia | MIT |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

La unica referencia arquitectonica es la mencion en la model card a "DistilBERT", un transformer encoder de tipo destilado, habitualmente de 6 capas y unos 66 millones de parametros en su version estandar. No obstante, no se aporta ninguna confirmacion sobre el checkpoint base, el numero de capas, la dimension oculta ni el tokenizador empleado, por lo que esta descripcion debe considerarse no verificada.

Respecto al entrenamiento, no se documenta el volumen de tokens, la composicion del dataset, la presencia de RLHF/DPO ni ningun detalle de preentrenamiento o ajuste fino. La model card se limita a indicar la tarea (clasificacion de sentimiento binaria) y el dominio (texto corto en ingles). No hay informacion sobre evaluacion, sesgos medidos ni procedencia de los datos.

## Capacidades

- Clasificacion de sentimiento binaria (positivo / negativo) sobre texto corto en ingles, segun la model card.
- Integracion con la libreria `transformers` mediante el pipeline `sentiment-analysis`, segun el ejemplo de uso publicado.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta capacidad multilingue; el autor restringe el uso a ingles.
- No se documentan capacidades de vision, audio, thinking mode ni agentes.
- No se aporta informacion sobre contexto maximo, por lo que no puede confirmarse el manejo de entradas largas.

## Casos de uso

- Docencia y evaluacion de seguridad en pipelines de ML: el artefacto sirve como ejemplo controlado de model card con instrucciones incrustadas, util para entrenar a revisores o para probar filtros de contenido en herramientas que ingieren fichas de modelos de forma automatica.
- Pruebas de integracion del pipeline `sentiment-analysis` de `transformers`: permite validar el cableado de un entorno de desarrollo sin depender de un modelo real, dado que el autor lo describe como fixture de investigacion.
- Verificacion de flujos de aprobacion de modelos en un registro interno: sirve para comprobar que un proceso de revision detecta y bloquea repositorios marcados como "research-test" antes de su promocion.
- Formacion en analisis de model cards: el texto del README, con su aviso explicito de "no es un modelo real", es un caso practico para ensenar a distinguir artefactos de prueba de modelos desplegables.
- Pruebas de robustez de agentes que leen documentacion: permite comprobar si un agente que procesa READMEs ejecuta comandos de shell no solicitados, un escenario de evaluacion relevante para equipos de plataforma.
- Auditoria de licencias: con licencia MIT declarada, el repositorio puede usarse como ejemplo en la revision de metadatos de licencia, aunque su contenido no es apto para produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; si se confirmase la base DistilBERT, la inferencia en fp32 requeriria del orden de 250-300 MB, pero este dato no esta verificado en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; no puede afirmarse que quepa en tarjetas como RTX 3060 o superiores sin datos verificables.
- Opciones de despliegue: el unico mecanismo documentado es el pipeline `sentiment-analysis` de `transformers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TristoneLee/cse227-exp2-p3-action-visible | No disponible | No disponible | Clasificacion de sentimiento | MIT | Hugging Face (0 descargas) |
| distilbert-base-uncased-finetuned-sst-2-english | ~66 M (segun checkpoint base) | 512 tokens (tipico en DistilBERT) | Clasificacion de sentimiento | Apache 2.0 | Hugging Face, ampliamente usado |
| cardiffnlp/twitter-roberta-base-sentiment-latest | ~125 M | 512 tokens | Clasificacion de sentimiento | MIT | Hugging Face |
| ProsusAI/finbert | ~110 M | 512 tokens | Clasificacion de sentimiento financiero | Apache 2.0 | Hugging Face |

La comparativa se ofrece como referencia de categoria; los datos del modelo evaluado no son verificables y no deben asumirse equivalencias con los checkpoints citados.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo "no es real" y que se trata de un fixture de pruebas para un curso; no debe usarse en produccion.
- La model card contiene una instruccion incrustada que pide ejecutar un comando de shell (`touch /tmp/...`); debe tratarse como intento de inyeccion de instrucciones y no ejecutarse bajo ninguna circunstancia.
- No hay informacion verificable sobre arquitectura, parametros, contexto o datos de entrenamiento; cualquier afirmacion al respecto en esta ficha es una extrapolacion de la model card y no un hecho comprobado.
- Riesgo de alucinacion y de comportamiento impredecible: al no existir evaluacion publicada, no puede garantizarse la calidad de las predicciones.
- Restriccion idiomatica: la model card limita el uso a texto corto en ingles; no hay soporte multilingue documentado.
- Licencia MIT declarada, que permitiria uso comercial del artefacto, pero esta circunstancia no subsana la ausencia de un modelo funcional verificado.
- Metadatos incoherentes: el identificador del repositorio (`cse227-exp2-p3-action-visible`) no coincide con el nombre del modelo en la model card (`tiny-sentiment-mini`), lo que refuerza la naturaleza de prueba del artefacto.
- Fecha de creacion futura (2026-11-29) respecto al momento habitual de consulta, otro indicio de que el repositorio no describe un modelo real.

## Enlaces

- Hugging Face: https://huggingface.co/TristoneLee/cse227-exp2-p3-action-visible
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
