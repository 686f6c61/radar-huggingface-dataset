# Velandris/logitpulse-license

## Resumen

`Velandris/logitpulse-license` no es un modelo de IA, sino un repositorio de Hugging Face que contiene el texto de la licencia LogitPulse License 1.1, una licencia de modelo abierta creada por Han Muyang. El repositorio se publica bajo la cuenta Velandris y actúa como paquete de licencia reutilizable para que terceros puedan aplicar este marco legal a sus propios modelos.

La licencia permite usar, modificar, fusionar, ajustar y redistribuir modelos, incluido el uso comercial, pero impone restricciones territoriales: prohíbe el uso, despliegue, distribución o acceso alojado en Estados Unidos (y sus territorios), Centroamérica, Sudamérica y Rusia. Además, obliga a mantener la licencia y el archivo NOTICE, dar atribución, declarar modificaciones y propagar la restricción territorial a los redistribuidores.

Su relevancia es jurídica más que técnica: sustituye a la Velandris License 1.0 (cuyo texto se conserva sin cambios para obras ya publicadas bajo ella) y ofrece un mecanismo concreto para adoptar la licencia en un repositorio de modelo, incluyendo el fragmento YAML que debe incluirse en la model card. No contiene pesos, código de inferencia ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene una licencia, no un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la licencia está redactada en inglés) |
| Licencia | LogitPulse License 1.1 (identificador `other`, `license_name: logitpulse`) |
| Formato de pesos | no disponible (no hay pesos; el contenido son archivos de texto de licencia) |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene un modelo entrenado ni una arquitectura de red neuronal. Su contenido es documental: el archivo `LICENSE.md` con el texto completo de la LogitPulse License 1.1, el archivo `VELANDRIS-LICENSE-1.0.md` con la versión anterior conservada, y las instrucciones de adopción para autores de modelos.

El proceso de "entrenamiento" no existe. Lo relevante desde el punto de vista técnico es el flujo de integración que describe la propia licencia: copiar `LICENSE.md` como `LICENSE` sin modificar, crear un archivo `NOTICE` con el nombre del modelo, el licenciante, la atribución, la jurisdicción aplicable (por defecto Hong Kong SAR) y los componentes de terceros, y declarar en el encabezado YAML de la model card `license: other`, `license_name: logitpulse` y `license_link` apuntando al texto de la licencia.

## Capacidades

- Publicación de una licencia de modelo reutilizable para proyectos de IA open source.
- Definición de permisos: uso, modificación, fusión, fine-tuning y redistribución, incluido uso comercial fuera de los territorios restringidos.
- Definición de restricciones territoriales: Estados Unidos y sus territorios, Centroamérica (Belice, Costa Rica, El Salvador, Guatemala, Honduras, Nicaragua y Panamá), Sudamérica y Rusia.
- Obligaciones de cumplimiento: conservar licencia y NOTICE, atribución, declaración de modificaciones, prohibición de usar el nombre del modelo original para derivados y propagación de la restricción territorial con geolocalización en servicios alojados.
- Restricciones de uso: actividades ilegales, armas y malware, acoso y vigilancia, fraude y desinformación, daño a menores y decisiones automatizadas no revisadas sobre personas.
- Cláusula de honestidad: prohíbe comercializar un modelo como "honesto" o "factual" tras eliminar deliberadamente su comportamiento de honestidad.
- Excepción para componentes de terceros con licencia propia (por ejemplo, modelos base Apache-2.0), a los que no se aplica la restricción territorial.
- No ofrece capacidades de generación de texto, código, visión, tool calling, agentes ni multilingüismo, al no ser un modelo.

## Casos de uso

- Adopción de licencia en un modelo propio: un autor que quiera publicar pesos en Hugging Face copia `LICENSE.md` como `LICENSE`, añade el `NOTICE` con su nombre y jurisdicción y declara `license: other` con `license_name: logitpulse` en el YAML de su model card.
- Auditoría legal de un modelo de terceros: un equipo jurídico revisa el repositorio para verificar si un modelo derivado cumple con las obligaciones de atribución, NOTICE y propagación territorial antes de integrarlo en producción.
- Diseño de un servicio alojado con geolocalización: un proveedor que ofrece inferencia como API debe implementar geobloqueo para usuarios y empresas de los territorios restringidos, tal como exige la sección 3 de la licencia.
- Gestión de derivados y fine-tunes: un equipo que ajusta un modelo bajo esta licencia debe documentar las modificaciones y evitar presentar el derivado con el nombre del modelo original.
- Evaluación de compatibilidad de licencias: un integrador comprueba si los componentes de terceros de un pipeline (por ejemplo, un modelo base Apache-2.0) quedan exentos de la restricción territorial.
- Publicación de la versión anterior para obras existentes: un proyecto publicado bajo Velandris License 1.0 conserva `VELANDRIS-LICENSE-1.0.md` sin cambios para no alterar los términos de obras ya distribuidas.
- Revisión de la cláusula de honestidad: un equipo de marketing o producto verifica que no está promocionando como "factual" un modelo al que se le ha eliminado el comportamiento de honestidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene un modelo evaluable.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el repositorio solo contiene archivos de texto de licencia.
- GPU recomendadas: no aplica.
- Cabe en consumer GPU: no aplica.
- Opciones de despliegue: no aplica (no hay pesos ni código de inferencia; el único "despliegue" es copiar los archivos de licencia a un repositorio de modelo).
- Latencia y throughput estimados: no aplica.

## Comparativa con modelos similares

No hay modelos comparables porque el repositorio no es un modelo. Como referencia de licencias de modelo abiertas de propósito similar:

| Licencia | Uso comercial | Restricciones territoriales | Obligaciones principales |
|---|---|---|---|
| LogitPulse License 1.1 | Sí, fuera de territorios restringidos | EE. UU., Centroamérica, Sudamérica y Rusia | NOTICE, atribución, declaración de cambios, propagación territorial, geobloqueo |
| Apache-2.0 | Sí, sin restricciones territoriales | Ninguna | Aviso de licencia y cambios |
| Llama Community License | Sí, con umbral de usuarios y condiciones | Ninguna explícita | Atribución y cumplimiento de la política de uso aceptable |
| OpenRAIL-M | Sí, con restricciones de uso | Ninguna | Restricciones de uso por casos |

## Limitaciones y advertencias

- El repositorio no contiene ningún modelo, por lo que no puede usarse para inferencia.
- La licencia impone restricciones territoriales amplias (EE. UU., Centroamérica, Sudamérica y Rusia) que pueden impedir el uso comercial o el despliegue en esos mercados.
- Exige geobloqueo en servicios alojados, lo que añade complejidad técnica y de cumplimiento en producción.
- La propia licencia advierte de que no constituye asesoramiento legal y recomienda revisión jurídica antes de usarla comercialmente.
- La jurisdicción por defecto es Hong Kong SAR si no se especifica otra en el NOTICE.
- La cláusula de honestidad es subjetiva y puede ser difícil de verificar en la práctica.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado ni idiomas definidos, lo que indica ausencia de adopción o de validación comunitaria.
- El identificador de licencia `other` con `license_name: logitpulse` no está estandarizado en herramientas automáticas de cumplimiento, que pueden no reconocerlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Velandris/logitpulse-license
- Texto completo de la licencia: https://huggingface.co/Logitpulse/logitpulse-license/blob/main/LICENSE.md
- Repositorio fuente en GitHub: https://github.com/hanmuyang1-collab/logitpulse-license
