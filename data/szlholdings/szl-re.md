# SZLHOLDINGS/szl-re

## Resumen

SZLHOLDINGS/szl-re no es un modelo de inteligencia artificial, sino un repositorio de Hugging Face que actúa como puntero público a un paquete de PyPI llamado `szl-re`. El paquete se describe, segun su propia metadata, como "SZL Real Estate — public-records underwriting. Not an MLS", es decir, una herramienta de analisis de registros publicos para suscripcion de riesgos inmobiliarios, no un sistema MLS (Multiple Listing Service).

El repositorio no contiene pesos, datasets ni evaluaciones. Su unico proposito es la descubribilidad del paquete, que se instala con `pip install szl-re==0.1.0` y requiere Python 3.11 o superior. La licencia declarada es Apache-2.0.

Para desarrolladores e investigadores que buscan un modelo de lenguaje, este repositorio no es relevante: no hay arquitectura, parametros, contexto ni capacidades de inferencia que evaluar. La ficha se completa a continuacion con los datos disponibles y se marca explicitamente como "no disponible" todo lo que la model card no proporciona.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; es un puntero a paquete PyPI) |
| Parametros totales | no disponible (sin pesos) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

No disponible. El repositorio no contiene un modelo entrenado, no declara arquitectura (transformer, MoE, SSM ni hibrida) y no documenta datos de entrenamiento, tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO. La model card indica explicitamente: "It is not a trained model, and it does not contain weights, datasets, or an evaluation."

El unico artefacto tecnico asociado es el paquete Python `szl-re` version 0.1.0, publicado en PyPI, con requisito de Python `>=3.11`. El codigo fuente se referencia en el repositorio de GitHub `szl-holdings/szl-real-estate`.

## Capacidades

- No hay capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision, porque no existe un modelo de lenguaje en el repositorio.
- No hay soporte de tool calling ni function calling documentado.
- No hay soporte de agentes ni de razonamiento multi-paso.
- No hay capacidades multilingues declaradas.
- La unica funcionalidad descrita es la del paquete PyPI: analisis de registros publicos para suscripcion de riesgos inmobiliarios ("public-records underwriting"), explicitamente no un MLS.

## Casos de uso

- Evaluacion de riesgos inmobiliarios con registros publicos: el paquete `szl-re` se instalaria via `pip install szl-re==0.1.0` y se usaria como libreria Python en un pipeline de analisis de datos catastrales o registrales, siempre que el usuario verifique en PyPI que la version y la API cumplen sus requisitos.
- Integracion en herramientas internas de suscripcion: un equipo de analisis de credito hipotecario podria incorporar el paquete como dependencia para consultar o procesar registros publicos, dado que se distribuye como paquete Python estandar con licencia Apache-2.0.
- Prototipado de flujos de underwriting: al ser un paquete ligero sin pesos ni GPU, puede instalarse en entornos de desarrollo con Python 3.11+ para validar la logica de negocio antes de integrarla en produccion.
- Auditoria de dependencias: el repositorio sirve como punto de descubrimiento para localizar el paquete en PyPI y su codigo fuente en GitHub, util en revisiones de cadena de suministro de software.
- Documentacion de trazabilidad: la model card enlaza PyPI, GitHub y el perfil de SZLHOLDINGS en Hugging Face, lo que permite verificar la procedencia del paquete en un proceso de compliance.
- No se recomienda su uso como modelo de IA en ningun escenario: no hay pesos, no hay inferencia y no hay benchmarks que respalden un rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explicitamente que no se realiza ninguna afirmacion de benchmark, recuento de descargas ni preparacion para produccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el repositorio no contiene pesos ni modelo.
- GPU recomendadas: no aplica.
- Cabe en consumer GPU: no aplica.
- Opciones de despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI. El unico despliegue posible es instalar el paquete Python con `pip install szl-re==0.1.0` en un entorno con Python `>=3.11`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No existe una categoria de "modelos" comparable porque el artefacto no es un modelo de lenguaje. Como referencia estructural, se compara con otros repositorios de Hugging Face que actuan como punteros a paquetes:

| Aspecto | SZLHOLDINGS/szl-re | Repositorio de modelo tipico | Repositorio puntero a paquete tipico |
|---|---|---|---|
| Contiene pesos | No | Si | No |
| Arquitectura declarada | No disponible | Transformer/MoE/SSM | No aplica |
| Licencia | Apache-2.0 | Variable | Variable |
| Proposito | Puntero a PyPI | Inferencia | Puntero a PyPI |
| Benchmarks | Ninguno | Habitual | Ninguno |

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, datasets ni evaluacion; no puede usarse para inferencia.
- La model card advierte de que la pagina es un puntero de descubribilidad y puede quedar desactualizada respecto a una release posterior en PyPI; hay que verificar la version actual en PyPI.
- La descripcion del paquete ("public-records underwriting. Not an MLS") procede de la metadata publicada en PyPI y no constituye una medicion ni una validacion independiente.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios; no hay restricciones adicionales declaradas.
- No se declaran sesgos, riesgos de alucinacion ni limitaciones de contexto o idioma porque no hay modelo; cualquier evaluacion de sesgo o alucinacion del paquete `szl-re` requeriria auditar su codigo fuente en GitHub.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 2026-12-15; no hay evidencia de adopcion ni de mantenimiento continuado.
- Para produccion, la ausencia de benchmarks, de tests publicados y de versionado estable en la model card obliga a validar el paquete de forma independiente antes de integrarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-re
- Proyecto en PyPI: https://pypi.org/project/szl-re/
- Codigo fuente en GitHub: https://github.com/szl-holdings/szl-real-estate
- Perfil de SZLHOLDINGS en Hugging Face: https://huggingface.co/SZLHOLDINGS
