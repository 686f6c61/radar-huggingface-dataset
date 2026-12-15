# SZLHOLDINGS/szl-receipt-dsse

## Resumen

SZLHOLDINGS/szl-receipt-dsse no es un modelo de IA: es un repositorio de Hugging Face que actua como puntero publico a un paquete de PyPI llamado `szl-receipt-dsse`, version 0.3.7 en el momento de redactar la model card. El propio autor declara explicitamente que el repositorio no contiene pesos, datasets ni evaluaciones, y que no debe interpretarse como un modelo entrenado.

El paquete referenciado es una libreria de recibos firmados para componentes de SZL Holdings: firma DSSE/ECDSA-P256-SHA256 sobre librerias mantenidas (compatible con cosign, con fallback honesto marcado como UNSIGNED), atestacion con forma in-toto/SLSA y mapeo de evidencia de cumplimiento para la EU AI Act y el NIST AI RMF. Requiere Python >=3.10 y se distribuye bajo licencia Apache-2.0.

Su relevancia es de trazabilidad y cadena de suministro de software, no de inferencia: sirve para localizar y verificar la procedencia de artefactos firmados en pipelines de cumplimiento normativo. Cualquier evaluacion como modelo de lenguaje, vision o razonamiento no aplica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; es un puntero a paquete PyPI) |
| Parametros totales | no disponible (sin pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (el repositorio no contiene pesos; el artefacto distribuible es un paquete Python en PyPI) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento asociado. El contenido del repositorio es una model card que documenta un puntero a un paquete de software. La funcionalidad descrita pertenece al paquete `szl-receipt-dsse`: firma de recibos compartidos mediante DSSE con ECDSA-P256-SHA256 sobre librerias mantenidas, con compatibilidad cosign y un modo de reserva explicitamente marcado como UNSIGNED cuando no hay firma valida. Ademas, el paquete genera atestaciones con estructura in-toto/SLSA y mapea evidencias de cumplimiento a requisitos de la EU AI Act y del NIST AI RMF.

No se ha publicado informacion sobre datos de entrenamiento, tokens, composicion de datasets ni tecnicas de ajuste (RLHF, DPO u otras), porque no existe un modelo entrenado detras de este identificador.

## Capacidades

- Firma y verificacion de recibos DSSE con ECDSA-P256-SHA256 (segun la descripcion del paquete en PyPI).
- Compatibilidad con cosign y modo de reserva UNSIGNED explicito cuando no hay firma.
- Generacion de atestaciones con forma in-toto/SLSA.
- Mapeo de evidencia de cumplimiento a la EU AI Act y al NIST AI RMF.
- Instalacion como paquete Python (`pip install szl-receipt-dsse==0.3.7`) con requisito de Python >=3.10.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues, al no ser un modelo.

## Casos de uso

- Trazabilidad de artefactos en cadena de suministro: usar el paquete para firmar recibos de componentes internos y verificar su procedencia antes de desplegarlos en produccion, aprovechando la compatibilidad con cosign.
- Evidencia de cumplimiento normativo: generar atestaciones in-toto/SLSA que alimenten un expediente de conformidad con la EU AI Act o el NIST AI RMF para sistemas desplegados.
- Integracion en pipelines de CI/CD: incorporar la firma de recibos como paso obligatorio tras la construccion de artefactos, con verificacion automatica en la etapa de despliegue.
- Auditoria de dependencias: registrar que versiones de librerias mantenidas se usaron en cada build y detectar artefactos sin firma valida gracias al modo UNSIGNED explicito.
- Verificacion en entornos regulados: usar los recibos firmados como prueba documental en revisiones de seguridad o auditorias externas.
- Descubrimiento de versiones: consultar este repositorio de Hugging Face como puntero para localizar la version publicada en PyPI, teniendo en cuenta que puede ir por detras de la ultima release.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que no se hace ninguna afirmacion de benchmark, descargas ni preparacion para produccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay pesos ni inferencia de modelo.
- GPU recomendadas: no aplica.
- Cabe en consumer GPU: no aplica.
- Opciones de despliegue: instalacion como paquete Python con `python -m pip install szl-receipt-dsse==0.3.7` sobre Python >=3.10; no requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el coste computacional corresponde a operaciones criptograficas de firma y verificacion, no a inferencia.

## Comparativa con modelos similares

No disponible. El artefacto no es un modelo y no se han proporcionado alternativas comparables en la informacion recibida. Como referencia de categoria, podria compararse con otras librerias de firma y atestacion (por ejemplo, cosign o herramientas in-toto), pero no se dispone de datos de comparacion en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, datasets ni evaluaciones, y no debe usarse como sustituto de un modelo de lenguaje o vision.
- El repositorio es un puntero de descubrimiento y puede quedar desfasado respecto a la ultima version publicada en PyPI; hay que verificar la version vigente antes de instalar.
- La funcionalidad descrita corresponde a la metadata publica de PyPI en la fecha de redaccion de la card (2026-12-15); no se ha verificado de forma independiente.
- El modo de reserva UNSIGNED esta pensado como comportamiento honesto ante ausencia de firma, pero en produccion conviene exigir firma valida para no aceptar artefactos sin verificar.
- La licencia Apache-2.0 permite uso comercial, pero no se ofrece ninguna garantia de preparacion para produccion ni de idoneidad para cumplimiento normativo.
- No se dispone de informacion sobre sesgos, alucinacion, limites de contexto o idioma porque no aplica a este artefacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-receipt-dsse
- Proyecto en PyPI: https://pypi.org/project/szl-receipt-dsse/
- Repositorio fuente indicado por PyPI: https://github.com/szl-holdings/szl-receipt
- Organizacion SZL Holdings en Hugging Face: https://huggingface.co/SZLHOLDINGS
