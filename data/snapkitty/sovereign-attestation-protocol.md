# Snapkitty/sovereign-attestation-protocol

## Resumen

Snapkitty/sovereign-attestation-protocol no es un modelo de lenguaje: es un repositorio de codigo publicado en Hugging Face que implementa un protocolo de atestacion de hardware (hardware root of trust). Su objetivo declarado es medir, firmar y sellar en modo WORM (write once, read many) el estado de integridad de un nodo en el arranque, empleando raices de confianza de hardware como TPM 2.0, Intel SGX y ARM TrustZone, y emitiendo como salida un certificado de atestacion Ed25519 verificable por un auditor independiente.

El proyecto esta etiquetado con los lenguajes Python y C, y con el dominio de criptografia. No declara pipeline, idiomas ni pesos de ningun tipo, lo que confirma que no se trata de un artefacto de inferencia sino de una libreria o conjunto de utilidades de seguridad. Su relevancia potencial esta en el ambito de la infraestructura verificable: permitiria a terceros comprobar que un nodo concreto ejecuta el software esperado sin depender de la confianza en el operador.

La ficha se redacta, por tanto, describiendo el artefacto tal como aparece publicado, y se marcan como no disponibles todos los parametros propios de un modelo de IA (arquitectura, tamano, contexto, cuantizaciones, benchmarks) que la informacion proporcionada no incluye.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; implementa un protocolo de atestacion de hardware) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | sovereign-source-license (Sovereign Source License v1.0, © 2026 Ahmad Ali Parr) |
| Formato de pesos | no disponible (repositorio de codigo en Python y C; sin pesos) |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: el repositorio no contiene un modelo entrenado ni datos de entrenamiento. La arquitectura tecnica descrita en la model card es un protocolo de cadena de confianza con tres posibles raices de hardware (TPM 2.0, Intel SGX y ARM TrustZone). En el arranque, el nodo mide su estado, lo firma y lo sella en almacenamiento WORM, y exporta un certificado Ed25519 acompanado de un sello denominado Bifrost (con la secuencia de simbolos indicada por el autor). La verificacion se plantea como una operacion que cualquier auditor independiente puede realizar sin confiar en SnapKitty.

No se publican detalles sobre el numero de lineas de codigo, dependencias, versiones de las APIs de TPM o SGX utilizadas, ni sobre el proceso de auditoria del propio codigo. Tampoco se indica si existe soporte para atestacion remota estandarizada (por ejemplo, formato EAT o RATS del IETF) o si el formato del certificado es propietario.

## Capacidades

- Generacion de certificados de atestacion Ed25519 a partir de mediciones de hardware.
- Integracion con raices de confianza TPM 2.0, Intel SGX y ARM TrustZone.
- Sellado WORM del estado medido, segun la descripcion del autor.
- Verificacion independiente por parte de terceros sin confiar en el emisor.
- Implementacion en Python y C, lo que sugiere componentes de bajo nivel y enlaces de alto nivel.
- No ofrece generacion de texto, razonamiento, codigo generativo, vision, audio, tool calling ni capacidades de agente, al no ser un modelo de lenguaje.

## Casos de uso

- Verificacion de integridad de nodos en produccion: un operador podria medir y firmar el estado de cada servidor en el arranque y exponer el certificado para que un sistema de monitorizacion compruebe que no ha habido manipulacion. Es adecuado porque la atestacion se ancla en hardware y no solo en software.
- Cumplimiento y auditoria de infraestructura: un auditor externo podria validar los certificados Ed25519 sin acceso privilegiado al nodo, lo que simplifica evidencias para auditorias regulatorias.
- Cadena de suministro de software: antes de desplegar un artefacto, el pipeline de CI/CD podria exigir que el nodo de destino presente una atestacion valida del entorno de ejecucion esperado.
- Computacion confidencial: en escenarios con Intel SGX o ARM TrustZone, el protocolo permitiria demostrar que el codigo se ejecuta dentro de un enclave o entorno de confianza medido.
- Deteccion de arranque no autorizado: el sellado WORM permitiria conservar un registro inmutable de estados de arranque y detectar desviaciones respecto a la linea base.
- Federacion de nodos de confianza: un conjunto de operadores podria intercambiar certificados de atestacion para decidir si acepta trafico o tareas de un nodo concreto.
- No es adecuado para tareas de IA generativa, procesamiento de lenguaje natural ni inferencia, al carecer de pesos y de pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No existen datos de latencia, throughput, coste de medicion ni sobrecarga de arranque asociada al protocolo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el repositorio no contiene un modelo de IA.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Hardware requerido: TPM 2.0, Intel SGX o ARM TrustZone, segun la model card, para disponer de una raiz de confianza por hardware.
- Opciones de despliegue: no disponibles; no se documentan contenedores, paquetes ni instrucciones de instalacion en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos o proyectos comparables de la misma categoria, ni se dispone de datos de parametros, contexto o rendimiento para establecer una comparacion.

## Limitaciones y advertencias

- El repositorio no es un modelo de lenguaje: no puede usarse para generacion de texto, codigo ni ninguna tarea de IA. Cualquier expectativa en ese sentido es erronea.
- La licencia Sovereign Source License v1.0 es una licencia propia del autor; no se ha verificado en la informacion disponible si permite uso comercial, modificacion o redistribucion. Es imprescindible revisar el texto completo antes de cualquier uso en produccion.
- El proyecto presenta cero descargas y cero likes en Hugging Face en el momento de la consulta, lo que indica ausencia de adopcion o validacion por parte de la comunidad.
- No se documentan auditorias de seguridad independientes del codigo criptografico, un aspecto critico en cualquier implementacion de atestacion.
- La dependencia de TPM 2.0, SGX o TrustZone limita su aplicabilidad a plataformas que expongan esas tecnologias; no se detalla el comportamiento en entornos sin raiz de confianza por hardware.
- No se especifican los formatos de certificado ni su interoperabilidad con estandares de atestacion remota, lo que puede dificultar la integracion con infraestructura existente.
- La model card incluye elementos graficos y una URL de canary analytics externa; conviene tratar el contenido como material de referencia y no como instrucciones operativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Snapkitty/sovereign-attestation-protocol
- Codigo fuente en GitHub: https://github.com/SNAPKITTYWEST/sovereign-attestation-protocol
- Texto de la licencia: https://huggingface.co/Snapkitty/sovereign-attestation-protocol/blob/main/LICENSE
- Endpoint de canary analytics citado en la model card: https://sovereign-analytics.snapkittywest.workers.dev/canary/sovereign-attestation-protocol
