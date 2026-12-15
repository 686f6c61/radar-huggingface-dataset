# SZLHOLDINGS/szl-receipts

## Resumen

SZLHOLDINGS/szl-receipts no es un modelo de inteligencia artificial, sino un repositorio de Hugging Face que actua como puntero publico a un paquete de PyPI. El paquete, denominado szl-receipts, se describe como un nucleo criptografico de recibos (receipts) para el "estate" de SZL Holdings, con soporte para RFC 8785 JCS, DSSE/Ed25519, sentencias in-toto y recibos GovernedAction encadenados por hash.

El repositorio no contiene pesos, datasets ni evaluaciones. Su funcion es exclusivamente de descubribilidad: redirige a la instalacion del paquete mediante `pip` y a los enlaces del proyecto en PyPI y GitHub. La version publicada que se verifica en la model card es la 14.0.3, con requisito de Python >=3.11.

Es relevante unicamente en el contexto de la infraestructura de trazabilidad y auditoria de SZL Holdings, no como modelo generativo ni como componente de inferencia. Cualquier uso como modelo de lenguaje seria un error de clasificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es un puntero a un paquete de PyPI) |
| Parametros totales | no disponible (sin pesos) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal ni proceso de entrenamiento asociado. El contenido del repositorio es una model card que documenta un paquete de software publicado en PyPI bajo el nombre `szl-receipts`, version 14.0.3, con requisito de Python `>=3.11`.

El paquete implementa, segun su propia descripcion en PyPI, primitivas criptograficas para generacion y verificacion de recibos: canonicalizacion JSON conforme a RFC 8785 (JCS), firmas DSSE con Ed25519, sentencias in-toto y cadenas de hashes para recibos de tipo GovernedAction. No se documenta ningun proceso de entrenamiento, dataset ni innovacion en el sentido de modelos de machine learning.

## Capacidades

- No es un modelo de lenguaje: no genera texto, codigo, matematicas ni razonamiento.
- No soporta tool calling ni function calling en el sentido de un LLM.
- No soporta agentes ni razonamiento multi-paso como modelo.
- No tiene capacidades multilingues asociadas a un modelo.
- Como paquete de software, ofrece (segun la descripcion de PyPI): canonicalizacion RFC 8785 JCS, firmas DSSE/Ed25519, sentencias in-toto y recibos GovernedAction encadenados por hash.
- Instalacion mediante `python -m pip install szl-receipts==14.0.3`.

## Casos de uso

- Auditoria de acciones gobernadas: el paquete permite emitir recibos GovernedAction encadenados por hash, utiles para registrar de forma verificable decisiones o acciones ejecutadas por sistemas automatizados.
- Firma de artefactos y atestaciones: mediante DSSE/Ed25519 e in-toto, se pueden firmar y verificar artefactos de build o despliegue en pipelines de CI/CD.
- Canonicalizacion determinista de JSON: RFC 8785 JCS permite obtener representaciones canonicas de documentos JSON, requisito habitual antes de firmar o hashear payloads.
- Trazabilidad en cadenas de suministro de software: las sentencias in-toto encajan en flujos de procedencia (provenance) de artefactos.
- Integracion con gateways de LLM: el repositorio de origen enlazado se denomina `szl-evidence-litellm`, lo que sugiere uso como capa de evidencias en proxies o gateways de LLM.
- Verificacion de integridad de registros: la cadena de hashes permite detectar manipulaciones en secuencias de recibos almacenadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El propio autor indica explicitamente en la model card que no se realiza ninguna afirmacion de benchmark, recuento de descargas ni preparacion para produccion.

## Requisitos de hardware

- No requiere GPU: es un paquete de Python, no un modelo de inferencia.
- Requisito de entorno: Python >=3.11.
- Instalacion: `python -m pip install szl-receipts==14.0.3`.
- No aplica despliegue con vLLM, llama.cpp, Ollama ni TGI, al no existir pesos.
- Latencia y throughput: no disponibles; dependen de la carga criptografica concreta (Ed25519, hashing, canonicalizacion JSON) y no se documentan mediciones.

## Comparativa con modelos similares

No disponible. No existe categoria de "modelo" comparable, ya que el artefacto es un puntero a un paquete de PyPI sin pesos ni capacidades de inferencia. Como referencia de la categoria de software, podria compararse con librerias de firmas y atestaciones (por ejemplo, implementaciones de DSSE o in-toto), pero no se dispone de datos de rendimiento ni de comparativas publicadas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de IA: no debe utilizarse como LLM ni como componente de generacion.
- El repositorio no contiene pesos, datasets ni evaluaciones; su unico contenido es la model card y metadatos.
- La model card advierte de que la pagina es un puntero de descubribilidad y puede quedar desactualizada respecto a versiones posteriores en PyPI; debe verificarse la version vigente en PyPI.
- No se realiza ninguna afirmacion de preparacion para produccion ni de benchmark.
- La licencia Apache-2.0 aplica al paquete y al repositorio; no hay restricciones adicionales documentadas en la informacion disponible.
- El requisito Python >=3.11 puede limitar su uso en entornos con versiones anteriores del interprete.
- Al tratarse de criptografia (Ed25519, DSSE, cadenas de hashes), la correccion de la implementacion y la gestion de claves son responsabilidad del usuario; no se documentan auditorias de seguridad en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-receipts
- Proyecto en PyPI: https://pypi.org/project/szl-receipts/
- Repositorio fuente indicado por PyPI: https://github.com/szl-holdings/szl-evidence-litellm
- Organizacion SZL Holdings en Hugging Face: https://huggingface.co/SZLHOLDINGS
