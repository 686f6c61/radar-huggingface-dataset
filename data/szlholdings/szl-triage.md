# SZLHOLDINGS/szl-triage

## Resumen

`SZLHOLDINGS/szl-triage` no es un modelo de inteligencia artificial entrenado, sino un repositorio de Hugging Face que actua como puntero publico a un paquete de PyPI llamado `szl-triage`, en su version 0.6.0. El repositorio no contiene pesos, datasets ni evaluaciones: es una ficha de descubrimiento creada por SZL Holdings para que el paquete sea localizable desde el ecosistema de Hugging Face.

El paquete se describe en PyPI como una herramienta de triaje gobernado y vinculado a evidencia, con la premisa de que un modelo de lenguaje puede ampliar el alcance de una decision pero nunca ostentar autoridad sobre ella. Requiere Python 3.10 o superior y se distribuye bajo licencia Apache-2.0.

Su relevancia es limitada desde el punto de vista tecnico: no hay arquitectura, parametros, contexto ni pesos que evaluar. Esta ficha documenta lo que el repositorio declara y advierte explicitamente de que no debe tratarse como un modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo) |
| Parametros totales | no disponible (sin pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (el repositorio declara explicitamente "Weights: none") |

## Arquitectura y entrenamiento

No hay arquitectura que describir. La model card indica de forma literal que el repositorio es un puntero publico a un paquete de PyPI y que no es un modelo entrenado, no contiene pesos, datasets ni evaluacion. No se declara ningun proceso de entrenamiento, dataset, numero de tokens, tecnica de alineacion (RLHF, DPO) ni innovacion tecnica asociada.

El unico artefacto real es el paquete Python `szl-triage==0.6.0`, instalable mediante `python -m pip install szl-triage==0.6.0`, con requisito de Python `>=3.10`. El codigo fuente se referencia en el repositorio de GitHub `szl-holdings/szl-typesafe-triage`.

## Capacidades

- No se declara ninguna capacidad de generacion de texto, razonamiento, codigo, matematicas ni vision, porque no existe un modelo subyacente en el repositorio.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso.
- No se declaran capacidades multilingues.
- La unica funcionalidad atribuida al paquete es el "triaje gobernado y vinculado a evidencia" segun la descripcion publicada en PyPI, sin detalle tecnico adicional en la informacion disponible.

## Casos de uso

- Localizacion del paquete `szl-triage`: un desarrollador que busca la libreria en Hugging Face puede seguir el enlace a PyPI y al repositorio de GitHub para instalarla con `pip`.
- Evaluacion de procedencia: el repositorio sirve para verificar que existe una version publicada (0.6.0) y que la licencia declarada es Apache-2.0.
- Integracion en pipelines de triaje: si el paquete cumple lo que declara en PyPI, podria usarse como componente Python de triaje con trazabilidad de evidencia, aunque no se aporta documentacion tecnica en esta ficha.
- Auditoria de licencias: al ser Apache-2.0, el paquete puede incorporarse a proyectos con requisitos de licencia permisiva, sujeto a verificacion del codigo fuente.
- Referencia de versionado: el repositorio permite comprobar que la version enlazada es 0.6.0 y que la model card puede quedar desactualizada respecto a versiones posteriores en PyPI.
- Descarte rapido en evaluaciones: un equipo que filtre modelos por repositorio de Hugging Face puede identificar este repositorio como no desplegable y evitar incluirlo en pruebas de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card declara que no se realiza ninguna afirmacion de benchmark, conteo de descargas ni preparacion para produccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, el repositorio no contiene pesos ni modelo.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: no aplica para inferencia de modelo; el unico despliegue posible es instalar el paquete Python `szl-triage==0.6.0` con `pip` en un entorno con Python 3.10 o superior.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo y no se han identificado alternativas comparables en la informacion proporcionada.

| Criterio | SZLHOLDINGS/szl-triage | Alternativas |
|---|---|---|
| Tipo de artefacto | Puntero a paquete PyPI | no disponible |
| Parametros | no disponible (sin pesos) | no disponible |
| Contexto | no disponible | no disponible |
| Licencia | Apache-2.0 | no disponible |
| Disponibilidad | Repositorio HF + PyPI 0.6.0 | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos ni modelo entrenado; no puede usarse para inferencia.
- No se declara arquitectura, tamano, contexto ni idiomas, por lo que no es evaluable como modelo.
- La model card advierte de que la pagina es un puntero de descubrimiento y puede quedar desactualizada respecto a versiones posteriores en PyPI.
- No se aportan benchmarks, conteo de descargas ni afirmaciones de preparacion para produccion.
- La licencia Apache-2.0 es permisiva para uso comercial, pero debe verificarse en el codigo fuente del paquete antes de adoptarlo.
- No hay informacion sobre sesgos, alucinacion ni limitaciones de contexto porque no existe un modelo subyacente descrito.
- Cualquier uso en produccion requeriria auditar el paquete `szl-triage` en PyPI y su repositorio de GitHub, fuera del alcance de esta ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-triage
- Proyecto en PyPI: https://pypi.org/project/szl-triage/
- Repositorio fuente en GitHub: https://github.com/szl-holdings/szl-typesafe-triage
- Organizacion SZL Holdings en Hugging Face: https://huggingface.co/SZLHOLDINGS
