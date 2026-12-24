# SZLHOLDINGS/szl-nemo

## Resumen
SZLHOLDINGS/szl-nemo no es un modelo de lenguaje: es un listado de Hugging Face de tipo "card-only" que, segun su propia auditoria del 21 de diciembre de 2026, contiene unicamente documentacion, licencia, avisos, activos y recibos. El repositorio ocupa 0,0 GB, tiene 13 archivos y 630.997 bytes en total, y no incluye pesos, checkpoints ni codigo ejecutable. El nombre remite a un supuesto trabajo sobre conformidad de recetas historicas que, segun la model card, reside en otro lugar.

La informacion publicada indica que historico consistia en un clasificador TF-IDF con regresion logistica entrenado con scikit-learn 1.9.0 sobre 5.620 filas etiquetadas por un verificador de reglas (2.638 conformes y 2.982 infractoras), con semilla 20260721 y entrenamiento el 21 de julio de 2026 en un host Replit de 2 vCPU. Ese scorer y su generador figuran como "en cuarentena", y el artefacto `model.joblib` con digest `d3f0cd7b...` no esta presente en el snapshot revisado.

Para desarrolladores e investigadores, la relevancia de esta ficha es de auditoria y trazabilidad, no de inferencia: sirve para identificar un artefacto que no debe cargarse ni desplegarse como modelo, y para localizar las referencias canonicas (repositorios Forge y logs de auditoria) donde se documenta el estado real del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible como modelo neuronal; se describe historicamente un clasificador TF-IDF con regresion logistica (scikit-learn) |
| Parametros totales | No disponible (no hay pesos ni checkpoint) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no hay pesos que cuantizar) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible: el artefacto `model.joblib` referenciado por digest no esta publicado en el snapshot revisado |

## Arquitectura y entrenamiento
No existe una arquitectura de red neuronal publicada. El recibo historico `TRAINING_RECEIPT.json` describe un experimento de clasificacion binaria de conformidad de recetas con un pipeline TF-IDF + regresion logistica de scikit-learn 1.9.0, ejecutado el 2026-07-21T02:52:42Z en un host Replit de 2 vCPU, con semilla 20260721. El conjunto de entrenamiento tenia 5.620 filas etiquetadas por un verificador de reglas (2.638 conformes, 2.982 infractoras) con particion estratificada 80/20.

Los resultados reportados por ese recibo son: fidelidad de 1,0 frente al verificador de reglas en el experimento de conformidad y 0,8333 sobre 12 parafrasis no vistas (N=12, muestra muy pequena). La model card aclara que estas cifras son contexto historico y no una evaluacion de calidad actual, ni un benchmark de LLM, ni un resultado de latencia. La version canonica mas reciente describe comprobaciones deterministas de doctrina R1-R5 y testigos de envolvente E1-E10, que permanecen solo en codigo fuente hasta que se verifique su publicacion ligada a una fuente concreta.

## Capacidades
- Generacion de texto: no disponible; el repositorio no contiene ningun modelo generativo ni checkpoint cargable.
- Razonamiento, codigo y matematicas: no disponible.
- Vision y audio: no disponible.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas del Hub aparece vacio).
- Capacidad especial: inspeccion documental de scripts historicos de conformidad de recetas y recibos de evidencia, con un scorer en cuarentena y no ejecutable desde este snapshot.

## Casos de uso
- Auditoria de artefactos en el Hub: revisar esta ficha y los recibos adjuntos para confirmar que el repositorio no contiene pesos y no debe integrarse en ningun pipeline de inferencia.
- Trazabilidad de experimentos: contrastar el digest `d3f0cd7bebbb73fedbc9a0f098148f46f5834bf9184b43cd29b07f286a77ff5b` y los datos de `TRAINING_RECEIPT.json` con los registros de auditoria organizativa en `SZLHOLDINGS/wave-logs` bajo `mesh/2026-12-21/org-model-audit/`.
- Verificacion de cumplimiento de licencias internas: el repositorio declara Apache 2.0, por lo que un equipo de compliance puede usar la ficha como evidencia del estado de licencia de este listado, sin derivar derechos sobre artefactos ausentes.
- Estudios de reproducibilidad metodologica: analizar la metodologia de clasificacion TF-IDF + regresion logistica para conformidad de recetas como referencia para disenos de evaluacion determinista propios, sin reentrenar ni cargar el scorer en cuarentena.
- Formacion de revisores: usar el caso como ejemplo documentado de diferencia entre un listado "model-style" y un modelo realmente desplegable, incluida la advertencia sobre `BASE_MODEL_MANIFEST.json` y la referencia a una etiqueta de Ollama que no constituye un artefacto de pesos.
- Localizacion de fuentes canonicas: seguir los enlaces a `github.com/szl-holdings/szl-nemo` y a `szl-forge` para obtener la documentacion de la tarjeta y el estado actual del desarrollo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible para este listado. Las unicas cifras presentes son historicas y provienen del recibo citado:

| Metrica | Valor reportado | Naturaleza |
|---|---|---|
| Fidelidad frente al verificador de reglas | 1,0 | Resultado de experimento historico de conformidad de recetas |
| Parafrasis no vistas | 0,8333 (N=12) | Muestra pequena, contexto historico |
| Filas etiquetadas por el verificador | 5.620 (2.638 conformes / 2.982 infractoras) | Particion estratificada 80/20 |
| Tiempo de entrenamiento | 2026-07-21T02:52:42Z | Host Replit 2 vCPU, scikit-learn 1.9.0 |
| Latencia | No disponible | La model card niega una garantia de 10 ms |

## Requisitos de hardware
- VRAM para inferencia: no disponible; no existe checkpoint ni pesos que cargar.
- GPU recomendadas: no disponible por la misma razon.
- Cabe en GPU de consumo: no aplica.
- Opciones de despliegue: no hay ruta de carga aprobada, ni `from_pretrained`, ni `joblib.load`, ni publicacion hosteada de modelo.
- Latencia y throughput: no disponibles; la model card declara explicitamente que no se hace ninguna afirmacion de latencia de 10 ms.

## Comparativa con modelos similares

| Modelo o artefacto | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZLHOLDINGS/szl-nemo | No disponible (sin pesos) | No disponible | Sin benchmarks; 1,0 de fidelidad historica frente a reglas y 0,8333 en N=12 parafrasis | Apache 2.0 | 13 archivos, 630.997 bytes, solo documentacion y recibos |
| Alternativa comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay modelos directamente comparables identificables en la informacion disponible, porque el artefacto no es un modelo de la misma categoria que un LLM o un clasificador publicado.

## Limitaciones y advertencias
- No contiene pesos, kernel ni codigo ejecutable: el listado es "card-only" y su modelo de referencia no esta presente.
- El scorer TF-IDF con regresion logistica y su generador estan en cuarentena; la model card desaconseja `joblib.load`, reintentar el entrenamiento o cargar el artefacto.
- El digest `model.joblib` identifica bytes de un artefacto ausente; no autoriza recuperarlo ni interpretarlo como ruta de carga valida.
- La fidelidad 1,0 y el 0,8333 sobre N=12 son cifras historicas de una muestra minuciosa; no constituyen evaluacion de modelo, garantia de seguridad ni resultado de benchmark.
- Los hashes presentes en los recibos identifican registros o bytes, pero no autentican autoría, medicion ni correccion.
- La observacion de una etiqueta de Ollama en `BASE_MODEL_MANIFEST.json` no es un artefacto de pesos ni un vinculo inmutable a un modelo base.
- Los desarrollos canonicos actuales (doctrina R1-R5 y testigos E1-E10) permanecen solo en codigo fuente y este snapshot no acredita paridad con el paquete actual.
- Los sesgos conocidos y las limitaciones de idioma o contexto no estan documentados porque no hay un modelo ejecutable.
- Restricciones de licencia para uso comercial: la licencia declarada es Apache 2.0, pero no otorga derechos sobre artefactos inexistentes en el repositorio; cualquier uso en produccion de este listado no es viable tecnicamente.
- En produccion, no integrar este identificador en configuraciones de modelos: cualquier llamada de carga deberia fallar al no existir pesos.

## Enlaces
- Listado en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-nemo
- Snapshot revisado: https://huggingface.co/SZLHOLDINGS/szl-nemo/tree/56c429886bf5ea98826bf99b27313626d70f01cc
- Repositorio canonico: https://github.com/szl-holdings/szl-nemo
- Commit canonico revisado: https://github.com/szl-holdings/szl-nemo/blob/3860c3cb92cf5dee7f7f15635e878713330b219c/README.md
- Evidencia en Forge: https://github.com/szl-holdings/szl-forge/blob/2b4d7a0f69e68d60cb0f35f09c9bac837d66acdc/nemo/card/README.md
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/szl-nemo/blob/56c429886bf5ea98826bf99b27313626d70f01cc/TRAINING_RECEIPT.json
- Auditoria de disponibilidad: https://huggingface.co/SZLHOLDINGS/szl-nemo/blob/56c429886bf5ea98826bf99b27313626d70f01cc/PROMOTION_READINESS_AUDIT.json
- Space de control: https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Activos de marca: https://raw.githubusercontent.com/szl-holdings/szl-brand/27d12e77fc0f9f1a0e5fae8b34adf2380d51d070/kit/logos/orbit-v2/suite/szl-icon-32.svg
- Banner documental: https://raw.githubusercontent.com/szl-holdings/szl-forge/main/nemo/card/holo-banner.svg
