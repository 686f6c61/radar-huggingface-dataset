# SZLHOLDINGS/szl-recall

## Resumen

`SZLHOLDINGS/szl-recall` no es un modelo de inteligencia artificial: es un repositorio de Hugging Face que actua como puntero publico a un paquete de PyPI llamado `szl-recall`, publicado por SZL Holdings. La model card del autor lo declara explicitamente: no contiene pesos, no contiene datasets y no contiene evaluaciones. El paquete se describe en PyPI como infraestructura de auditoria de agentes conforme al articulo 12 del Reglamento Europeo de IA (EU AI Act), con memoria persistente integrada.

El repositorio existe unicamente para dar visibilidad al paquete desde el ecosistema de Hugging Face. La version comprobada en el momento de redactar la card es la 0.4.0 y el requisito de Python indicado en PyPI es `>=3.11`. La licencia declarada es MIT.

Para un desarrollador o investigador que busque un modelo entrenado, este repositorio no aporta ningun artefacto utilizable como modelo: no hay arquitectura, no hay parametros, no hay contexto y no hay benchmarks. La ficha se redacta igualmente para dejar constancia de que la informacion disponible es minima y de que el contenido es un puntero a software, no a un modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; es un puntero a un paquete de PyPI) |
| Parametros totales | no disponible (el repositorio no contiene pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el autor declara explicitamente que no hay pesos en el repositorio) |

## Arquitectura y entrenamiento

No aplica. El autor indica en la model card que el repositorio no contiene un modelo entrenado, ni pesos, ni datasets, ni evaluacion. No se ha publicado informacion sobre arquitectura, datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de ajuste como RLHF o DPO.

El unico contenido tecnico descrito es el del paquete de PyPI al que apunta el repositorio: `szl-recall==0.4.0`, con requisito de Python `>=3.11`, descrito por su propio resumen en PyPI como infraestructura de auditoria de agentes conforme al articulo 12 del EU AI Act, con memoria persistente integrada. Esa descripcion procede del resumen del paquete y no constituye una medicion ni una certificacion de cumplimiento independiente.

## Capacidades

- No hay capacidades de modelo que listar: el repositorio no contiene pesos ni artefactos de inferencia.
- El paquete referenciado (`szl-recall`) se presenta en PyPI como infraestructura de auditoria de agentes y memoria persistente, pero la informacion disponible no detalla sus funciones concretas ni su API.
- No se documenta soporte de tool calling, razonamiento multi-paso, capacidades multilingues ni modos especiales de inferencia.
- El autor advierte que la pagina de Hugging Face es solo un puntero de descubrimiento y que puede quedar desactualizada respecto a una version posterior en PyPI.

## Casos de uso

- Trazabilidad de instalaciones: un equipo que quiera localizar la version publicada del paquete `szl-recall` puede usar este repositorio como punto de entrada hacia PyPI y verificar alli la version vigente antes de instalar.
- Evaluacion de proveedores: un responsable de cumplimiento que revise el catalogo de SZL Holdings en Hugging Face puede comprobar rapidamente que este repositorio no contiene un modelo y que, por tanto, no debe incluirse en inventarios de modelos desplegables.
- Auditoria de dependencias: un desarrollador puede contrastar el requisito de Python (`>=3.11`) y la licencia MIT declarados antes de incorporar el paquete a un entorno de produccion.
- Gestion de riesgo de la cadena de suministro: al no haber repositorio de codigo fuente enlazado en PyPI, un equipo de seguridad puede documentar esta ausencia como un riesgo a revisar antes de adoptar el paquete.
- Documentacion interna: la ficha sirve como registro de que el identificador `SZLHOLDINGS/szl-recall` corresponde a un puntero de software y no a un modelo, evitando confusiones en catalogos internos.
- Verificacion de licencia: el uso comercial del paquete queda sujeto a la licencia MIT declarada, y esta ficha permite dejar constancia de ese dato para revisiones legales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica expresamente que la model card no hace ninguna afirmacion sobre benchmarks, numero de descargas ni preparacion para produccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay modelo ni pesos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: el unico despliegue descrito es la instalacion del paquete mediante `python -m pip install szl-recall==0.4.0` con Python `>=3.11`. No se documentan backends de inferencia como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no contiene un modelo, por lo que no existe una categoria de modelos comparables. Como referencia del tipo de artefacto, podria compararse con otros repositorios de Hugging Face que actuan como punteros a paquetes de software, pero la informacion proporcionada no incluye ninguno concreto.

| Aspecto | SZLHOLDINGS/szl-recall | Alternativas comparables |
|---|---|---|
| Tipo de artefacto | Puntero a paquete de PyPI | no disponible |
| Parametros | no disponible | no disponible |
| Contexto | no disponible | no disponible |
| Licencia | MIT | no disponible |
| Pesos incluidos | No | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos ni modelo entrenado; no puede usarse para inferencia.
- No hay repositorio de codigo fuente enlazado en PyPI, lo que dificulta la revision del codigo del paquete.
- La model card advierte de que la pagina puede quedar desactualizada respecto a versiones posteriores en PyPI; debe verificarse la version vigente antes de instalar.
- La afirmacion de conformidad con el articulo 12 del EU AI Act procede del resumen del propio paquete en PyPI y no de una evaluacion independiente; no debe tratarse como una certificacion de cumplimiento.
- La licencia MIT permite uso comercial, pero no se documentan garantias, soporte ni mantenimiento del paquete.
- No se dispone de informacion sobre sesgos, alucinacion, idiomas ni limitaciones de contexto porque no hay modelo.
- El autor declara que no se hace ninguna afirmacion sobre preparacion para produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-recall
- Proyecto en PyPI: https://pypi.org/project/szl-recall/
- Organizacion SZL Holdings en Hugging Face: https://huggingface.co/SZLHOLDINGS
