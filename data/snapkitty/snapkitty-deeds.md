# Snapkitty/snapkitty-deeds

## Resumen

Snapkitty Deeds es un repositorio publicado en Hugging Face por el colectivo SnapKitty que no contiene pesos de un modelo de lenguaje, sino un sistema de gobernanza y auditoría para agentes de IA. El artefacto principal es el "Trust Deed": un registro firmado con Ed25519 y encadenado por hash SHA-256 que documenta cada acción ejecutada por un agente, el veredicto de un motor de constituciones y la reducción lógica de seis vectores de restricciones geométricas mediante el operador de reducción de APL. El objetivo declarado es proporcionar "prueba criptográfica de que tu IA se comportó correctamente", es decir, trazabilidad verificable y a prueba de manipulación de las decisiones de un agente.

El sistema combina tres piezas: una API de agente (REST/WebSocket), un motor de constituciones que evalúa reglas sobre una base de conocimiento Prolog y un reductor APL, y un forjador de deeds que firma y sella cada veredicto en un ledger WORM (write once, read many) con encadenamiento de hashes. El repositorio se etiqueta con `community`, `apl` y `python`, y se distribuye bajo licencia CC0-1.0, lo que lo sitúa en el ámbito del software de infraestructura para agentes más que en el de los modelos generativos.

La relevancia actual del proyecto es acotada: no se han publicado parámetros, contexto, dataset ni benchmarks, y el repositorio no registra descargas ni interacciones. Debe evaluarse como una propuesta de infraestructura de auditoría criptográfica, no como un modelo de IA, y cualquier adopción en producción requiere revisar el código fuente en GitHub, que es el artefacto real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de IA; sistema de gobernanza y auditoría de agentes (API REST/WS, motor Prolog, reductor APL, ledger WORM) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | CC0-1.0 |
| Formato de pesos | no disponible (no hay pesos; el repositorio aloja código y documentación) |

## Arquitectura y entrenamiento

No hay entrenamiento ni arquitectura de red neuronal. La arquitectura descrita en la model card es un pipeline de gobernanza: el agente propone una acción a través de una API REST o WebSocket; el motor de constituciones evalúa la acción contra una base de conocimiento Prolog y aplica un reductor APL sobre seis vectores de restricciones (hexagonal, rómbico, triangular, circular, rectangular y estrellado); cada vector registra el resultado de tres capas de verificación (confianza, dominio y resonancia) como bits. La reducción universal `∧/` exige que todos los bits combinados sean 1 para aprobar la acción; cualquier 0 implica denegación.

El forjador de deeds toma el veredicto, calcula el hash de la acción, lo firma con Ed25519 usando la clave del agente y lo añade a un ledger append-only donde cada entrada incorpora el hash de la anterior (SHA-256), de modo que cualquier alteración retroactiva rompe la cadena. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF o DPO, porque no existen: el sistema no aprende ni infiere lenguaje.

## Capacidades

- Registro firmado de acciones de agentes con firmas Ed25519 y verificación de integridad mediante SHA-256.
- Evaluación de políticas declarativas sobre una base de conocimiento Prolog antes de permitir una acción.
- Reducción lógica booleana de restricciones mediante el operador APL `∧/`, con resultado binario permitido/denegado.
- Verificación de seis primitivas geométricas como capas de control independientes.
- Ledger WORM con encadenamiento de hashes para detección de manipulación.
- API REST y WebSocket para integración con agentes externos.
- No incluye generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades multilingües; esas funciones corresponden al agente que se audita, no a este repositorio.

## Casos de uso

- Auditoría de agentes autónomos en producción: cada acción sensible (por ejemplo, un voto de gobernanza o una transferencia) se registra como deed firmado, lo que permite reconstruir la secuencia exacta de decisiones y detectar alteraciones posteriores comparando la cadena de hashes.
- Cumplimiento normativo en entornos regulados: el ledger WORM sirve como evidencia de que una política concreta se evaluó antes de ejecutar una acción, con marca temporal y firma del agente emisor.
- Control de acceso basado en políticas: el motor Prolog permite codificar reglas de negocio (dominios permitidos, umbrales de confianza) y denegar acciones que no las satisfagan antes de que lleguen al sistema final.
- Verificación de integridad de registros históricos: cualquier auditor puede recalcular `SHA256(prev_head + deed)` y comprobar que la cadena no se ha reescrito, útil en investigaciones post-incidente.
- Orquestación multiagente con responsabilidad trazable: en un sistema con varios agentes, cada deed identifica al agente firmante, lo que facilita atribuir decisiones y resolver disputas entre componentes.
- Prototipado de gobernanza de IA: equipos que investigan mecanismos de rendición de cuentas pueden usar el repositorio como base para experimentar con reducción de restricciones y sellado criptográfico antes de construir su propia infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica VRAM de inferencia: el sistema no ejecuta un modelo de lenguaje.
- Requisitos determinados por el runtime de Python, el motor Prolog y el almacenamiento del ledger WORM; no se especifican en la información disponible.
- No cabe plantear GPU recomendadas (A100, H100, RTX 4090) porque no hay cargas de inferencia neuronal.
- Opciones de despliegue: no documentadas; el código fuente está en GitHub y la demo en GitHub Pages.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Sistema | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Snapkitty Deeds | Gobernanza y auditoría de agentes | no aplica | no aplica | CC0-1.0 | Hugging Face y GitHub |
| Guardrails AI | Validación y control de salidas de LLM | no aplica | no aplica | Apache 2.0 | Código abierto |
| NeMo Guardrails (NVIDIA) | Políticas conversacionales para LLM | no aplica | no aplica | Apache 2.0 | Código abierto |

La comparación es aproximada: los tres abordan el control de comportamiento de sistemas de IA, pero Snapkitty Deeds se centra en el sellado criptográfico y la trazabilidad WORM, mientras que las alternativas se centran en la validación en tiempo de ejecución de salidas generativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no puede sustituir a un LLM en ninguna tarea cognitiva.
- El repositorio no registra descargas ni likes, y la documentación disponible es principalmente la model card; no hay evidencia pública de uso en producción.
- La solidez del sistema depende de la implementación real del motor Prolog, del reductor APL y de la gestión de claves Ed25519; la model card no detalla el código ni los tests.
- La licencia CC0-1.0 renuncia a garantías; el uso comercial es posible, pero sin soporte ni responsabilidad del autor.
- El ledger WORM y las firmas protegen la integridad de los registros, no la corrección de las políticas: una política mal definida producirá deeds válidos criptográficamente pero con veredictos incorrectos.
- No se documentan sesgos, idiomas ni límites de contexto porque no aplican; cualquier evaluación de sesgo debe hacerse sobre el agente auditado, no sobre este sistema.
- Riesgo de sobredimensionar la garantía: un deed válido prueba que se ejecutó una reducción y se firmó, no que la acción fuera ética o legal.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/snapkitty-deeds
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/snapkitty-deeds
- Demo: https://snapkittywest.github.io/snapkitty-deeds/
