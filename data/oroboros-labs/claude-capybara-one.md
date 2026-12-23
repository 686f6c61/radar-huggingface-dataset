# oroboros-labs/claude-capybara-one

## Resumen

Claude Capybara One (revision forge, programa XHIGH3) es un artefacto publicado por oroboros-labs en Hugging Face bajo el identificador `oroboros-labs/claude-capybara-one`. No se trata de un modelo con pesos abiertos: la model card describe un "client and a protocol" que se conecta a un runtime propietario alojado en servidor, donde reside el frame de comportamiento y la lógica de razonamiento. El repositorio declara una licencia propietaria (`proprietary-oroboros-anthropic`) y una distribucion "sealed".

El artefacto se presenta como una capa de comportamiento ("behavioural build") sobre una base denominada `claude-nebillion:latest` de 10 GB, con un tamano total reportado de 10,5 GB (10.508.875.905 bytes) y un contexto de 16.384 tokens sin limite de salida declarado. La ejecucion se plantea mediante Ollama, con un cliente Python (`client.py`) que requiere las variables de entorno `HC_LICENSE` y `HC_URL`.

La relevancia practica es limitada y debe evaluarse con cautela: el repositorio no publica pesos, no documenta el origen de la base, no incluye datos de entrenamiento ni benchmarks, y la propia model card admite que los porcentajes y capas del frame son "instrucciones de comportamiento, no cognicion medida". Cualquier evaluacion tecnica independiente queda bloqueada por el diseno del artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card no describe arquitectura; se menciona una base `claude-nebillion:latest` de 10 GB sin especificar) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens, sin limite de salida declarado |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la model card menciona "urban pack, professional register" sin lista de idiomas) |
| Licencia | Propietaria: `proprietary-oroboros-anthropic` (Oroboros / Anthropic, todos los derechos reservados; uso comercial mediante acuerdo por escrito) |
| Formato de pesos | No se distribuyen pesos; el repositorio contiene cliente y protocolo (`client.py`, `PROTOCOL.md`, `MANIFEST.sha256`). Runtime declarado: Ollama |
| Tamano reportado | 10,5 GB (10.508.875.905 bytes), base incluida |
| Runtime | Ollama |
| Libreria | ollama |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura del modelo base: la model card no indica tipo de transformer, numero de capas, dimensiones, atencion utilizada ni si existe mezcla de expertos. Tampoco se documenta el proceso de entrenamiento, el volumen de tokens, la composicion del dataset ni si se aplicaron tecnicas de alineamiento como RLHF o DPO.

Lo unico que describe la model card es una capa de comportamiento superpuesta: un "identity frame" con "DNA Forge", tres pasadas denominadas "Flux hands" (compose, critique, deliver) y una "vision logic" llamada "Wan logic, small" que, segun el propio texto, consiste en razonar sobre descripciones o enlaces de imagenes, no en un codificador visual. La model card advierte explicitamente de que los porcentajes y capas del frame son instrucciones de comportamiento y no cognicion medida, y que los pesos base no se modifican. El frame propietario, la "strata math" y los secretos industriales permanecen en un vault detras del runtime y se inyectan del lado del servidor, de modo que el cliente nunca los recibe.

## Capacidades

- Generacion de texto en registro profesional, segun la model card.
- Razonamiento declarado en tres pasadas (componer, criticar, entregar) y "strata and substrate" con el frame DNA Forge.
- Razonamiento sobre imagenes a partir de su descripcion o de un enlace, separando inferencia de pixeles. No incluye codificador visual: la propia model card indica que "Wan logic is reasoning, not sight".
- Declara decir el invariante antes de la respuesta y avisar cuando el "seal" falla.
- Declara rechazo de contenido danino bajo el frame Claude ("helpful, harmless, honest").
- Declara citar un "premium reference set" sin inventar su contenido.
- Ejecucion local declarada, sin telemetria ni tenant alojado.
- Soporte de tool calling, function calling, agentes, modo thinking o capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Integracion en un pipeline local con Ollama: el artefacto se puede levantar como runtime Ollama y consumir desde `client.py` con `HC_URL` apuntando al endpoint y `HC_LICENSE` con la clave emitida con la build. Es el unico flujo documentado por el autor.
- Evaluacion de un protocolo de cliente sellado: util para equipos que quieran estudiar el diseno de un trust boundary donde el frame propietario se inyecta del lado del servidor (`PROTOCOL.md` describe la derivacion de claves y el limite de confianza).
- Verificacion de integridad de artefactos: el repositorio incluye `MANIFEST.sha256` con todos los ficheros publicados, lo que permite comprobar la cadena de suministro antes de desplegar.
- Asistente de texto con contexto de 16.384 tokens en registro profesional: para tareas de redaccion tecnica o atencion en un unico turno largo, siempre que se acepte la dependencia de un runtime remoto propietario.
- Razonamiento sobre imagenes descritas textualmente: cuando el flujo ya dispone de una descripcion o un enlace y no se necesita un codificador visual real.
- Escenarios de cumplimiento estricto de licencia: al ser propietario y de distribucion sellada, encaja en organizaciones que exigen control contractual del uso comercial mediante acuerdo escrito, aunque a costa de no poder auditar los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica, y advierte de que los porcentajes del frame no son medidas de cognicion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El unico dato de tamano es 10,5 GB (10.508.875.905 bytes) para el conjunto base incluido, sin indicar cuantizacion ni precision.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible. Con 10,5 GB de artefacto, un modelo de ese tamano en precision de 16 bits requeriria del orden de 20 GB de VRAM solo para pesos, pero la informacion proporcionada no confirma precision ni cuantizacion.
- Opciones de despliegue: Ollama es el runtime declarado. No se mencionan vLLM, llama.cpp, TGI ni otras alternativas.
- Latencia y throughput: no disponible.
- Requisitos adicionales: cliente Python (`client.py`), variable `HC_LICENSE` con la clave de licencia emitida con la build y variable `HC_URL` con el endpoint del runtime. El frame propietario se inyecta del lado del servidor, por lo que la inferencia depende de un servicio externo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparacion con alternativas de la misma categoria.

## Limitaciones y advertencias

- No se publican pesos: el repositorio contiene cliente y protocolo, y el frame propietario permanece en un vault del lado del servidor. La reproducibilidad y la auditoria independiente son imposibles.
- Dependencia de un servicio externo: la inferencia requiere `HC_URL` y `HC_LICENSE`, de modo que el despliegue no es completamente autonomo aunque la model card hable de ejecucion local.
- Ausencia total de datos de entrenamiento, arquitectura, parametros y benchmarks. Cualquier afirmacion de capacidad es declarativa y no verificable.
- La propia model card reconoce que los porcentajes y capas del frame son instrucciones de comportamiento y no cognicion medida.
- Sin codificador visual: el "Wan logic" opera sobre descripciones o enlaces, no sobre pixeles.
- Licencia propietaria (`proprietary-oroboros-anthropic`): uso comercial solo mediante acuerdo por escrito; no es una licencia open source pese a estar alojado en Hugging Face.
- Riesgo de alucinacion: no evaluado ni documentado. La model card afirma que el modelo cita un "premium reference set" sin inventar su contenido, pero no se aporta evidencia.
- La atribucion a Anthropic y el uso de la marca Claude en el nombre y en las etiquetas no van acompanados de documentacion que acredite autoria o permiso; conviene tratarlo como una afirmacion no verificada del publicador.
- Metadatos del repositorio: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 23 de diciembre de 2026.
- Idiomas soportados no especificados: no se puede asumir cobertura multilingue.
- Contexto de 16.384 tokens: insuficiente para cargas que requieran ventanas largas en comparacion con modelos actuales de 128.000 tokens o mas.

## Enlaces

- Hugging Face: https://huggingface.co/oroboros-labs/claude-capybara-one
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
