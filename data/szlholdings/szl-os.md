# SZLHOLDINGS/szl-os

## Resumen

SZLHOLDINGS/szl-os no es un modelo de inteligencia artificial, sino un repositorio de Hugging Face que actúa como puntero público a un paquete de PyPI denominado `szl-os`. El autor, SZLHOLDINGS, lo describe como un "puntero a paquete PyPI" y declara explícitamente en la model card que no contiene pesos, datasets ni evaluaciones. La versión publicada que se comprobó en el momento de redactar la card es la 0.1.0, que requiere Python 3.11 o superior.

El paquete se presenta en PyPI como "SZL Sovereign OS — fail-closed operator kernel", es decir, un kernel de operador con filosofía fail-closed. No hay información pública sobre arquitectura de red neuronal, parámetros, contexto, entrenamiento ni rendimiento, porque el artefacto no es un modelo entrenado. Su relevancia es limitada para desarrolladores e investigadores de IA: sirve únicamente como punto de descubrimiento de una librería de software, no como modelo para inferencia.

Dado que la ficha solicitada se orienta a modelos de IA, la mayoría de los apartados técnicos se completan con "no disponible" o con la aclaración de que el artefacto no es un modelo. Se documenta lo que sí consta: licencia Apache-2.0, metadatos de PyPI y enlaces al repositorio fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el artefacto no es un modelo entrenado) |
| Parametros totales | no disponible (sin pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

No se ha publicado información sobre arquitectura de red neuronal, datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO. La model card indica de forma explícita que el repositorio no contiene pesos, datasets ni evaluación, y que no se realiza ninguna afirmación de rendimiento ni de preparación para producción.

El único contenido técnico verificable es que se trata de un puntero a un paquete de PyPI llamado `szl-os`, versión 0.1.0, con requisito de Python `>=3.11`, descrito por su autor como un "kernel de operador fail-closed". No hay innovaciones técnicas de IA documentadas (decodificación especulativa, atención lineal, mezcla de expertos, etc.).

## Capacidades

- No es un modelo de lenguaje: no genera texto, no razona, no escribe código ni resuelve problemas matemáticos.
- No dispone de soporte de tool calling ni de function calling.
- No dispone de capacidades de agentes ni de razonamiento multi-paso.
- No dispone de capacidades multilingües.
- No dispone de modo de pensamiento, visión, audio ni ninguna otra capacidad de inferencia.
- La única funcionalidad documentada es la instalación del paquete mediante `python -m pip install szl-os==0.1.0`.

## Casos de uso

- Descubrimiento de la librería `szl-os`: un desarrollador que encuentre este repositorio en Hugging Face puede localizar el paquete en PyPI y el repositorio fuente en GitHub para evaluar si le resulta útil.
- Instalación de un kernel de operador fail-closed: si el proyecto `szl-sovereign-os` encaja con los requisitos de un sistema que deba fallar de forma segura ante errores, el paquete puede instalarse con pip en entornos Python 3.11 o superiores.
- Trazabilidad de versiones: la model card sirve como referencia de que la versión 0.1.0 estaba publicada en PyPI en la fecha indicada (2026-12-15), útil para auditorías de dependencias.
- Punto de entrada a la organización SZLHOLDINGS: el repositorio enlaza a la página de la organización en Hugging Face, lo que permite revisar si existen otros artefactos publicados.
- Verificación de licencia: al declararse Apache-2.0, un equipo legal puede consultar este repositorio como fuente de la licencia del paquete antes de integrarlo.
- Documentación de dependencias en pipelines: el enlace a PyPI y al repositorio fuente permite incluir referencias verificables en ficheros de requisitos o en documentación interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La propia model card declara que no se realiza ninguna afirmación de benchmark, de conteo de descargas ni de preparación para producción.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, el artefacto no contiene pesos ni requiere GPU.
- GPU recomendadas: no aplica.
- Cabe en GPU consumer: no aplica.
- Opciones de despliegue: instalación mediante `pip install szl-os==0.1.0` en un entorno con Python 3.11 o superior. No se documentan opciones de despliegue como vLLM, llama.cpp, Ollama o TGI porque no hay modelo que servir.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El artefacto no es un modelo de IA, por lo que no existe una categoría de modelos comparables. La única comparación posible sería con otros punteros a paquetes de PyPI publicados en Hugging Face, para los que no se dispone de datos.

## Limitaciones y advertencias

- El repositorio no contiene pesos, datasets ni evaluaciones; no debe tratarse como un modelo.
- La model card advierte de que la página es un puntero de descubrimiento y puede quedar desactualizada respecto a versiones posteriores del paquete en PyPI; conviene verificar la versión actual en PyPI antes de instalar.
- No se realizan afirmaciones de preparación para producción ni de rendimiento.
- La licencia Apache-2.0 permite uso comercial, pero se aplica al paquete y a este repositorio, no a un modelo inexistente.
- No hay información sobre sesgos, alucinación o limitaciones de idioma porque no hay modelo de lenguaje implicado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-os
- Proyecto en PyPI: https://pypi.org/project/szl-os/
- Repositorio fuente en GitHub: https://github.com/szl-holdings/szl-sovereign-os
- Organización SZLHOLDINGS en Hugging Face: https://huggingface.co/SZLHOLDINGS
