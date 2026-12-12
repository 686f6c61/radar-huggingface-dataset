# Velandris/logitpulse-license

## Resumen

LogitPulse License 1.1 es una licencia de modelo abierta creada por Han Muyang, publicada en Hugging Face bajo el identificador Velandris/logitpulse-license. No se trata de un modelo de IA, sino de un documento legal reutilizable que cualquier desarrollador puede aplicar a sus propios modelos. Sucesora de la Velandris License 1.0, cuya versión original se conserva sin cambios para obras ya publicadas bajo ella, esta licencia busca ofrecer un marco permisivo para uso, modificación, fusión, ajuste fino y redistribución, incluido el uso comercial, pero con restricciones territoriales explícitas.

La relevancia de esta ficha radica en que la licencia impone limitaciones geográficas poco habituales en el ecosistema open source: prohíbe el uso, despliegue, distribución o acceso alojado en Estados Unidos (incluidos sus territorios), Centroamérica, Sudamérica y Rusia. Esto condiciona directamente la viabilidad de proyectos que quieran operar en esas regiones o servir a usuarios y empresas allí radicados, y obliga a implementar georrestricción en cualquier servicio alojado.

El repositorio no contiene pesos, arquitectura ni datos de entrenamiento: es un artefacto legal con 0 descargas y 0 likes en el momento de la consulta. Por tanto, las secciones técnicas de esta ficha se limitan a describir el contenido disponible (texto de licencia, instrucciones de aplicación y cláusulas) y se marcan como "no disponible" los parámetros propios de un modelo de lenguaje.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es una licencia) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (el texto de la licencia está en inglés) |
| Licencia | logitpulse (LogitPulse License 1.1) |
| Formato de pesos | no disponible (el repositorio contiene LICENSE.md, VELANDRIS-LICENSE-1.0.md y README) |

## Arquitectura y entrenamiento

No aplica: el artefacto no es un modelo entrenado, sino un documento de licencia. Su "arquitectura" es jurídica y se estructura en secciones numeradas, entre las que destacan la Sección 3 (Restricted Territories), las obligaciones de atribución y conservación del NOTICE, la cláusula de honestidad y las restricciones de uso (usos ilegales, armas y malware, acoso y vigilancia, fraude y desinformación, daño a menores y decisiones automatizadas sobre personas sin revisión).

El proceso de aplicación descrito en la model card consiste en copiar LICENSE.md sin modificar al repositorio del modelo, añadir un archivo NOTICE con el nombre del modelo, el licenciante, la atribución, la ley aplicable (por defecto Hong Kong SAR) y los componentes de terceros, y declarar en el YAML de la model card los campos license: other, license_name: logitpulse y license_link. La restricción territorial no se aplica a componentes de terceros que tengan su propia licencia, como modelos base Apache-2.0.

## Capacidades

- Reutilización permisiva: permite usar, modificar, fusionar, ajustar fino y redistribuir el modelo, incluido el uso comercial, fuera de los territorios restringidos.
- Aplicación a modelos propios: cualquier autor puede adoptarla copiando el texto y añadiendo su NOTICE.
- Compatibilidad con componentes de terceros: los componentes con licencias propias (por ejemplo, Apache-2.0) no quedan sujetos a la restricción territorial.
- Herencia de restricciones: obliga a transmitir la restricción territorial a los destinatarios de la distribución y a georrestriccionar cualquier servicio alojado.
- Cláusula de honestidad: impide comercializar un modelo como "honesto" o "factual" tras eliminar deliberadamente su comportamiento de honestidad.
- Sucesión versionada: mantiene la Velandris License 1.0 intacta para obras ya publicadas bajo ella.
- No disponible: capacidades de generación de texto, razonamiento, código, visión, tool calling, agentes o multilingüismo, al no ser un modelo.

## Casos de uso

- Publicación de un modelo open source con restricciones geográficas: un autor que quiera liberar pesos con uso comercial permitido pero excluir ciertos mercados puede adoptar LogitPulse 1.1 copiando LICENSE.md y declarando los campos YAML indicados.
- Modelos derivados de bases Apache-2.0: un fine-tune sobre un modelo base permisivo puede usar esta licencia para el modelo resultante, manteniendo la base bajo su licencia original y aplicando la restricción territorial solo al derivado.
- Distribución con georrestricción: empresas que desplieguen el modelo como servicio alojado deben implementar bloqueo por IP o verificación de jurisdicción para cumplir la Sección 3.
- Auditoría de cumplimiento en pipelines de MLOps: integrar la comprobación de LICENSE y NOTICE en el proceso de empaquetado para garantizar que la atribución y la cláusula de honestidad se conservan en cada release.
- Proyectos de investigación con revisión legal: equipos que necesiten un marco permisivo pero con salvaguardas éticas (prohibición de vigilancia, fraude o decisiones automatizadas sin revisión) pueden usar esta licencia como plantilla sujeta a revisión jurídica.
- Reemplazo de la Velandris License 1.0: autores que publicaron bajo 1.0 y quieran migrar nuevas versiones a 1.1 pueden hacerlo conservando el texto antiguo para las obras ya liberadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El artefacto no es un modelo evaluable.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: no aplica (no hay pesos que servir con vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Licencia | Uso comercial | Restricciones territoriales | Atribución | Cláusula de honestidad | Aplicabilidad a modelos propios |
|---|---|---|---|---|---|
| LogitPulse 1.1 | Sí, fuera de territorios restringidos | Sí (EE. UU., Centroamérica, Sudamérica, Rusia) | Obligatoria | Sí | Sí |
| Apache-2.0 | Sí | No | Obligatoria (NOTICE) | No | Sí |
| Llama 3 Community License | Sí, con límite de 700 M usuarios/mes | No | Obligatoria | No | Limitada |
| MIT | Sí | No | Obligatoria | No | Sí |

La comparación se establece con licencias, no con modelos, dado que el artefacto es un documento legal. Frente a Apache-2.0 y MIT, LogitPulse 1.1 añade restricciones territoriales y una cláusula de honestidad, lo que la aleja de las licencias aprobadas por la OSI. Frente a la Llama 3 Community License, sustituye el umbral de usuarios por límites geográficos.

## Limitaciones y advertencias

- No es una licencia de código abierto según los criterios de la OSI: la restricción territorial limita el uso por personas y regiones, lo que impide considerarla open source en sentido estricto.
- Riesgo legal para proyectos globales: cualquier servicio alojado debe georrestriccionar el acceso, lo que añade complejidad técnica y posibles falsos positivos en la verificación de jurisdicción.
- Ley aplicable por defecto: Hong Kong SAR, salvo que el licenciante especifique otra jurisdicción en el NOTICE.
- Obligación de transmitir la restricción: los redistribuidores deben imponer la misma limitación a sus destinatarios, lo que puede entrar en conflicto con licencias de componentes de terceros.
- Cláusula de honestidad: introduce una restricción de marketing poco habitual y de interpretación potencialmente ambigua.
- Sin revisión legal incluida: la propia model card advierte de que la licencia no constituye asesoramiento jurídico y recomienda revisión antes de usarla comercialmente.
- Sin datos de adopción: 0 descargas y 0 likes en el momento de la consulta, lo que dificulta evaluar su aceptación en el ecosistema.
- Sin soporte de idiomas declarado ni documentación traducida: el texto está en inglés.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Velandris/logitpulse-license
- Texto completo de la licencia: https://huggingface.co/Velandris/logitpulse-license/blob/main/LICENSE.md
- Repositorio fuente en GitHub: https://github.com/hanmuyang1-collab/logitpulse-license
