# the-makery/taperoom-iq-v1

## Resumen

`the-makery/taperoom-iq-v1` es un repositorio de Hugging Face publicado por el usuario the-makery el 28 de diciembre de 2026 cuyo contenido no es un modelo de aprendizaje automatico, sino un artefacto de aplicacion Android. La model card lo describe explicitamente como "Android app by the Maker", con el paquete `com.themakery.taperoomiq`, version 1.0.2 (versionCode 3) y un fichero APK de 113.500 bytes.

El repositorio aloja el binario `taperoom-iq-v1.0.2.apk` junto con las versiones anteriores 1.0.0 y 1.0.1, y un fichero `version.json` que describe la release actual. La unica novedad declarada en la version 1.0.2 es la correccion del solapamiento entre la barra de estado y el recorte de camara en pantallas edge-to-edge.

Para un desarrollador o investigador que evalue modelos, la relevancia de esta ficha es fundamentalmente negativa: no hay pesos, ni arquitectura, ni tokenizador, ni informacion de entrenamiento. El tamano del repositorio es de 0.0 GB y el pipeline no esta definido, lo que confirma que no se trata de un modelo desplegable con las herramientas habituales del ecosistema (transformers, vLLM, llama.cpp). La ficha se redacta con la estructura completa y con "no disponible" en todos los campos tecnicos no documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene una aplicacion Android, no un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (artefacto distribuido: APK; tamano 113.500 bytes) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre arquitectura, datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO. El contenido del repositorio es un paquete Android con nombre de paquete `com.themakery.taperoomiq`, version 1.0.2 (versionCode 3), firmado con el certificado CN=the Maker, O=The Makery, C=US mediante APK Signature Scheme v2 y v3, el mismo certificado empleado en las versiones 1.0.0 y 1.0.1.

La model card incluye metadatos de integridad del artefacto: SHA-256 `a016095ca891e1d1b4e661be7a29dbdbe751d56cdfb807bbc4b8eee866505cbe` y una auditoria de precision marcada como AUDIT_PASS con firma de ledger `f66050952e0876d86a0946cd804536c6c985c249207667c8ce5f7bbd0727c01f`. La verificacion de release figura como pendiente. Estos datos son trazabilidad de una build de aplicacion, no resultados de evaluacion de un modelo.

## Capacidades

- Distribucion de una aplicacion Android empaquetada como APK (version 1.0.2).
- Correccion de la superposicion entre barra de estado y recorte de camara en pantallas edge-to-edge.
- Conservacion de las releases anteriores 1.0.0 y 1.0.1 en el mismo repositorio.
- Descripcion de la release actual mediante el fichero `version.json`.
- Capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes o multilingue: no disponibles; no hay evidencia de que el repositorio contenga un modelo.
- Etiquetas think: no mencionadas en la model card.

## Casos de uso

- Instalacion en dispositivos Android para probar la aplicacion TapeRoom IQ: el APK de 113.500 bytes se instala directamente con el certificado de firma indicado, lo que permite verificar la build 1.0.2 en pantallas edge-to-edge.
- Verificacion de integridad de artefactos: el SHA-256 publicado permite comprobar que el binario descargado coincide con el distribuido por el autor antes de instalarlo.
- Auditoria de cadena de firmas: la coincidencia del certificado CN=the Maker con las versiones 1.0.0 y 1.0.1 permite confirmar que las tres builds proceden del mismo firmante.
- Gestion de versiones de una app pequena: el uso de `version.json` y la conservacion de APK historicos en el mismo repositorio facilita el rollback a 1.0.0 o 1.0.1.
- Control de releases pendientes de verificacion: el estado "Release verification: pending" es un punto de seguimiento para un proceso de QA antes de dar la build por aprobada.
- Evaluacion de modelos: no es un caso de uso viable con este repositorio, ya que no contiene pesos ni configuracion de inferencia; quien busque un modelo debe descartarlo en la fase de seleccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no aplica; no hay pesos de modelo en el repositorio.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI. El unico despliegue documentado es la instalacion del APK en un dispositivo Android.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: el repositorio no contiene un modelo, por lo que no existe una categoria de modelos comparables. Frente a repositorios de modelos habituales, las diferencias son estructurales: aqui no hay ficheros safetensors ni GGUF, el tamano total es de 0.0 GB y el pipeline no esta definido.

| Aspecto | taperoom-iq-v1 | Modelo de referencia equivalente |
|---|---|---|
| Tipo de artefacto | APK de aplicacion Android | Pesos de modelo |
| Parametros | no disponible | no disponible |
| Contexto | no disponible | no disponible |
| Licencia | no disponible | no disponible |
| Despliegue | Instalacion en Android | vLLM, llama.cpp, TGI, Ollama |

## Limitaciones y advertencias

- El repositorio se publica en Hugging Face con la nomenclatura de un modelo (`-iq-v1`), pero su contenido es una aplicacion Android; puede inducir a error en busquedas y en pipelines automatizados de descubrimiento de modelos.
- No se declara licencia, por lo que no puede asumirse permiso de uso comercial, redistribucion ni modificacion.
- No se declaran idiomas soportados ni pipeline.
- La verificacion de release figura como pendiente ("Release verification: pending"), lo que deja la build sin validacion final declarada por el autor.
- El APK procede de un firmante no verificado por una autoridad de certificacion publica (CN=the Maker, O=The Makery, C=US); la instalacion requiere habilitar origenes desconocidos y aceptar el riesgo asociado.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto porque no hay modelo subyacente documentado.
- Los campos "Accuracy audit: AUDIT_PASS" y la firma de ledger no equivalen a una evaluacion de rendimiento reproducible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/the-makery/taperoom-iq-v1
- No se han encontrado otros enlaces (papers, blogs, repositorios de codigo o demos) en la informacion disponible.
