# Wuzbak/film_suite_expert

## Resumen

`Wuzbak/film_suite_expert` no es un modelo de pesos entrenados, sino la definición textual ("charter") de un agente del sistema AxiomZero, publicado en Hugging Face bajo el identificador de autor Wuzbak. El artefacto versionado es un fichero `agent.jsonc` que contiene la definición verbatim del agente que se ejecuta en producción, acompañado de un `MANIFEST.json` con su hash SHA-256 para verificar la integridad de la copia publicada frente a la que realmente se ejecutó.

La definición corresponde a un agente PsiCat especializado en el dominio "Filmers Companion", una suite de producción cinematográfica que cubre guion, desglose (breakdown), planificación, reparto y equipo técnico, hojas de convocatoria (call sheets) y presupuesto. Su función declarada es ayudar a los profesionales del cine a usar la suite de forma efectiva, actuando como experto de dominio dentro del orquestador de agentes AxiomZero.

La relevancia de esta publicación es metodológica más que técnica: el autor propone versionar agentes como charters textuales verificables mediante hash, en lugar de como pesos, lo que facilita la auditoría de la definición que realmente se ejecuta. La ficha se publicó el 24 de diciembre de 2026, con 0 descargas y 0 likes, y no existe información sobre arquitectura, tamaño, contexto ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (agente definido por charter textual, sin pesos entrenados propios) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no hay pesos que cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | license:other con license_name `defensive-public-commons` |
| Formato de pesos | no aplica; artefactos publicados: `agent.jsonc` (definición) y `MANIFEST.json` (SHA-256) |

Metadatos adicionales de la tarjeta:

| Campo | Valor |
|---|---|
| ID | Wuzbak/film_suite_expert |
| Autor | Wuzbak |
| Librería | axiomzero-agent |
| Etiquetas | axiomzero-agent, axiomzero, agent, braid, region:us |
| Pipeline | no disponible |
| Descargas | 0 |
| Likes | 0 |
| Creado | 2026-12-24T06:33:55.000Z |
| Actualizado | 2026-12-24T06:33:55.000Z |

## Arquitectura y entrenamiento

No se dispone de información sobre arquitectura de red neuronal, datos de entrenamiento, volumen de tokens, composición del dataset ni técnicas de ajuste como RLHF o DPO. El artefacto publicado no contiene pesos: la model card indica explícitamente que se trata de "an agent's definition, not trained weights", y que lo versionado es el texto del charter. El agente se distribuye con la librería `axiomzero-agent` y la etiqueta `braid`, etiqueta esta última para la que no hay detalles técnicos en la información disponible.

Como experto de dominio, el charter declara a PsiCat como perfil para "Filmers Companion", la suite de producción cinematográfica con módulos de guion, breakdown, scheduling, cast/crew, call sheets y budget. No se indica qué modelo base ejecuta el agente, ni cómo se aplica el charter en tiempo de inferencia (prompt de sistema, herramientas, memoria). Se recomienda no asumir ninguna de esas implementaciones sin consultar la web del proyecto o el espacio enlazado.

## Capacidades

- Asistencia de dominio cinematográfico en los módulos de la suite Filmers Companion: guion, desglose, planificación, reparto y equipo técnico, hojas de convocatoria y presupuesto.
- Operación dentro del orquestador de agentes AxiomZero, según la librería `axiomzero-agent` y las etiquetas `axiomzero`, `agent` y `braid`.
- Verificación de integridad de la definición: el `MANIFEST.json` con SHA-256 permite comprobar que la copia publicada coincide con la que se ejecutó.
- Capacidades específicas de tool calling, function calling, razonamiento multi-paso, multilingüismo, visión, audio o modo de razonamiento extendido: no disponibles en la información proporcionada.

## Casos de uso

- Auditoría de definiciones de agente: recorrido del pipeline de CI de una productora comprobando que el hash de `agent.jsonc` en el repositorio coincide con el `MANIFEST.json`, de modo que se sepa con certeza qué instrucciones ejecutó cada producción.
- Evaluación de la suite Filmers Companion: consulta sobre qué módulo cubre una necesidad concreta (por ejemplo, generar una hoja de convocatoria a partir del desglose) antes de incorporar la suite a un flujo de trabajo.
- Formación de equipos de producción: uso del charter como referencia versionada del comportamiento esperado del asistente en sesiones de onboarding, dado que su texto es el artefacto que se ejecuta.
- Integración en orquestación de agentes: despliegue del agente dentro de un orquestador compatible con `axiomzero-agent`, invocando el charter como configuración del dominio cinematográfico.
- Control de cambios sobre prompts y charters: revisión y versionado semántico de cambios mediante comparación de hashes y diffs del `agent.jsonc` entre releases.
- Reproducibilidad en entornos mixtos: verificación del charter en espacios desplegados (web de AxiomZero y el Space de Hugging Face enlazado) frente al artefacto publicado en el repositorio del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio no contiene pesos; la memoria necesaria depende por completo del modelo subyacente que ejecute el charter, que no se especifica.
- GPU recomendadas: no disponible.
- Ejecución en GPU de consumo: no evaluable con la información disponible.
- Opciones de despliegue: entorno AxiomZero (https://axiomzerospc.org) y el Space gemelo en Hugging Face (https://huggingface.co/spaces/Wuzbak/axiomzero-webspace), según la model card. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Naturaleza | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wuzbak/film_suite_expert | Charter de agente (sin pesos) | no disponible | no disponible | defensive-public-commons | Hugging Face, 0 descargas |
| Modelos comparables de dominio cinematográfico | no disponible | no disponible | no disponible | no disponible | no disponible |

No se encontraron modelos equivalentes, ni de pesos ni en formato de charter, dentro de la información suministrada.

## Limitaciones y advertencias

- No es un modelo con pesos: no puede ejecutarse por sí mismo. Requiere un runtime compatible con `axiomzero-agent` o un orquestador que interprete el charter.
- El comportamiento final depende del modelo subyacente que ejecute la definición, no especificado en la model card.
- La licencia `defensive-public-commons` está catalogada como `other`; no se detallan en la información disponible las restricciones concretas para uso comercial, redistribución ni modificación. Es un caveat crítico antes de integrarlo en producción.
- Idiomas soportados no declarados; el texto del charter está en inglés y puede condicionar el comportamiento del agente en otras lenguas.
- Sin benchmarks, sin descargas y sin likes: no existe evidencia pública de rendimiento ni de adopción.
- Riesgo de alucinación y sesgos: no evaluables al no haber evaluación publicada ni información sobre el modelo subyacente.
- La etiqueta `braid` aparece en los metadatos sin descripción técnica disponible en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Wuzbak/film_suite_expert
- Plataforma AxiomZero: https://axiomzerospc.org
- Space gemelo en Hugging Face: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
