# Verifierlab/grammar-engine-v9.7.2

## Resumen

Grammar Engine v9.7.2 es un artefacto de investigacion de correccion gramatical del ingles, publicado por VerifierLab (iniciativa personal de investigacion) como espejo de un commit concreto del proyecto Grammar Engine en GitHub. No es un modelo Transformer al uso: combina una cascada determinista de reglas gramaticales con un etiquetador neuronal de secuencias basado en GRU bidireccional, empaquetado para ejecucion offline en JavaScript.

El componente neuronal es un tagger de edicion de 1,54 millones de parametros con un vocabulario de 2.284 etiquetas de edicion, exportado con cuantizacion simetrica int8. En la configuracion documentada por el autor, el tagger neuronal esta inactivo (umbral 1.0) porque no mejoro los resultados de la cascada de reglas; es decir, el sistema entregado funciona esencialmente como motor de reglas.

Su relevancia es acotada y de nicho: sirve como referencia reproducible para investigacion en correccion gramatical offline, no como modelo listo para produccion. El repositorio de Hugging Face no es compatible con Transformers, no incluye datasets de entrenamiento y no aporta nuevos resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascada determinista de reglas gramaticales + tagger neuronal GRU bidireccional |
| Parametros totales | 1,54 millones (tagger neuronal) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 simetrica (pesos exportados en base64) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch checkpoint (.pt), JSON de metadatos, pesos int8 en base64 (engine94_weights.b64), runtime JavaScript (engine94.js) |

## Arquitectura y entrenamiento

El sistema se compone de dos capas: una cascada de reglas gramaticales determinista orientada a precision, y un etiquetador neuronal de secuencias GRU bidireccional que produce etiquetas de edicion sobre un vocabulario de 2.284 tags. El checkpoint original es `gru3_best.pt` (serializacion PyTorch), acompanado de metadatos JSON y de los pesos cuantizados en int8 que consume el runtime JavaScript `engine94.js` junto con `engine94_rules.json` y `engine94_data.json`.

Segun la model card original, el corpus de entrenamiento incluyo ejemplos escritos por el autor y ejemplos generados con GLM. No se especifica el numero de tokens ni la composicion detallada del dataset, y los datasets no se incluyen en este espejo. El propio autor reporta puntuaciones bajas de generalizacion externa en builds posteriores y advierte de que los ejemplos desarrollados internamente no deben tratarse como validacion no vista. En la configuracion entregada, el tagger neuronal esta dormido con umbral 1.0 al no mejorar la cascada de reglas.

## Capacidades

- Correccion de errores gramaticales en ingles mediante reglas deterministas y etiquetado de ediciones.
- Clasificacion de tokens (pipeline `token-classification`) para identificar posiciones y tipos de edicion.
- Ejecucion completamente offline en JavaScript, sin dependencias de servidor.
- Pesos cuantizados en int8 para reducir el tamano del artefacto.
- Soporte multilingue: no disponible (solo ingles).
- Tool calling / function calling: no disponible.
- Modo de razonamiento o agentes multi-paso: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Correccion gramatical en el navegador: el runtime `engine94.js` puede integrarse en un editor HTML offline para revisar texto en ingles sin enviar datos a un servidor, lo que encaja con el tag `offline` del proyecto.
- Investigacion reproducible sobre edicion gramatical: el espejo fija un commit concreto (`fd8ae81...`) y checksums SHA-256, lo que permite replicar experimentos sobre la cascada de reglas y el tagger GRU.
- Comparacion de enfoques basados en reglas frente a modelos neuronales: el sistema documenta explicitamente que el tagger neuronal no aporto mejora sobre las reglas, lo que lo convierte en un caso de estudio util para analizar cuando un componente neuronal no justifica su coste.
- Filtrado previo en pipelines de texto en ingles: la cascada determinista puede usarse como primera pasada de bajo coste para detectar errores frecuentes antes de un modelo mayor.
- Prototipado de editores de texto locales: el paquete JavaScript y los JSON de reglas permiten montar demos sin infraestructura de inferencia.
- Evaluacion de cuantizacion int8 en modelos pequenos: los pesos cuantizados en base64 permiten estudiar el impacto de la cuantizacion en un tagger de 1,54 M de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card original menciona puntuaciones bajas de generalizacion externa en builds posteriores, pero no aporta cifras concretas, y este espejo no reclama ningun resultado nuevo de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: minima; el tagger tiene 1,54 M de parametros y los pesos exportados estan cuantizados en int8, por lo que el artefacto cabe en cualquier equipo.
- GPU recomendadas: no aplica; el sistema esta pensado para ejecucion offline en JavaScript, sin GPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: runtime JavaScript propio (`engine94.js`) con `engine94_rules.json` y `engine94_data.json`; el checkpoint PyTorch `gru3_best.pt` puede cargarse en un entorno aislado y de confianza. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Grammar Engine v9.7.2 | 1,54 M (tagger) | no disponible | Reglas + GRU bidireccional, offline en JS | MIT | Hugging Face + GitHub |
| LanguageTool | no disponible | no disponible | Reglas linguisticas | LGPL (versiones comunitarias) | Servidor y librerias |
| GECToR | no disponible en la informacion | no disponible | Tagger de ediciones basado en Transformer | MIT (segun proyecto original) | GitHub |
| Modelos GEC tipo T5/BART | cientos de millones | 512-1024 tokens tipicos | Seq2seq Transformer | variable | Hugging Face |

No se dispone de datos verificados en la informacion proporcionada para comparar rendimiento entre estas alternativas; la comparativa es estructural.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- El tagger neuronal esta dormido en la configuracion entregada (umbral 1.0), por lo que el comportamiento real depende de la cascada de reglas.
- El autor reporta baja generalizacion externa en builds posteriores y advierte de que los ejemplos internos no son validacion no vista.
- No es compatible con Transformers ni con runners estandar; requiere el runtime JavaScript propio o cargar el checkpoint PyTorch manualmente.
- El checkpoint usa serializacion PyTorch: debe cargarse solo en entornos aislados y de confianza con ajustes de carga segura.
- Los datasets de entrenamiento no se incluyen en el espejo, lo que limita la reproducibilidad del entrenamiento.
- Riesgo de alucinacion: no aplica en el sentido habitual (no es un modelo generativo), pero las reglas pueden producir correcciones incorrectas en construcciones no cubiertas.
- Licencia MIT para codigo, reglas, lexicos y pesos liberados; consultar la model card original para licencias especificas por componente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; proyecto de investigacion personal sin soporte comunitario demostrado.

## Enlaces

- Hugging Face: https://huggingface.co/Verifierlab/grammar-engine-v9.7.2
- Repositorio GitHub: https://github.com/KalonixReal/grammar-engine
- Commit de origen: https://github.com/KalonixReal/grammar-engine/tree/fd8ae815314c2d5b5d0d442250cee44371692066/grammar-engine-v9.7.2/model
- Cuaderno de investigacion: https://kalonixreal.github.io/grammar-engine/
