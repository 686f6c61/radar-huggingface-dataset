# satsigner/satsigner-bitcoin-models

## Resumen

Satsigner Bitcoin Models es una colección de modelos de lenguaje especializados en Bitcoin, publicados por el proyecto satsigner y derivados mediante ajuste fino y cuantización de la familia Qwen2.5-Instruct de Alibaba. El repositorio distribuye pesos en formato GGUF pensados para inferencia 100 % local y sin conexión mediante `llama.cpp` o `llama.rn`, lo que permite ejecutar el modelo en dispositivos móviles y equipos de escritorio sin depender de servicios en la nube.

El objetivo declarado es funcionar como un copiloto de Bitcoin con un modelo de seguridad estricto: se define como un asistente "no confiable" de solo lectura y borrador, que habla el protocolo Bitcoin Agent Protocol v1.0.0 (`@satsigner/bitcoin-agent`) y que nunca debe acceder a frases semilla, xprvs, claves privadas ni PINs. La colección incluye dos variantes cuantizadas en Q4_K_M: una de 1,5 B parámetros (940 MB) y otra de 3 B parámetros (1,80 GB), ambas bajo licencia Apache 2.0.

La relevancia actual reside en su enfoque de privacidad: al ejecutarse íntegramente en el dispositivo, evita enviar datos sensibles de monedero a servidores externos, un requisito habitual en aplicaciones de autocustodia. El modelo base Qwen2.5-1.5B-Instruct tiene 1.543.714.304 parámetros según los metadatos del Hub, y el repositorio completo ocupa 2,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-Instruct) |
| Parametros totales | 1.543.714.304 (variante 1.5B); variante 3B no disponible en metadatos |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp / llama.rn) |

## Arquitectura y entrenamiento

Los modelos se basan en Qwen2.5-1.5B-Instruct y Qwen2.5-3B-Instruct, arquitecturas transformer decoder-only densas de Alibaba, y se han adaptado al dominio Bitcoin mediante ajuste fino y posterior cuantización a Q4_K_M en formato GGUF. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset de ajuste ni si se emplearon técnicas de RLHF o DPO adicionales sobre el modelo base.

La innovación principal no es arquitectónica sino de despliegue y seguridad: los pesos están empaquetados para ejecución offline en móvil y escritorio, con verificación obligatoria de SHA-256 fijado por parte del cliente antes de cargar el modelo. El protocolo Bitcoin Agent Protocol v1.0.0 define el contrato de interacción y restringe el rol del modelo a lectura y borrador de acciones, sin acceso a material criptográfico sensible.

## Capacidades

- Generación de texto conversacional orientada al dominio Bitcoin (conversacional, según los tags del Hub).
- Comprensión y borrador de operaciones relacionadas con monederos Bitcoin dentro del protocolo Bitcoin Agent Protocol v1.0.0.
- Ejecución 100 % local y offline mediante `llama.cpp` / `llama.rn`, sin llamadas a red.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidad multilingüe: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible de forma explícita; el protocolo de agente sugiere integración estructurada, pero no se detalla.
- Modo de razonamiento extendido, visión o audio: no disponible.

## Casos de uso

- Copiloto de monedero en aplicación móvil: el modelo de 1,5 B en Q4_K_M (940 MB) puede cargarse en un teléfono y responder consultas sobre transacciones, comisiones o estados de cuenta sin salir del dispositivo, preservando la privacidad del usuario.
- Asistente de borrador de transacciones: gracias al protocolo Bitcoin Agent Protocol v1.0.0, el modelo puede preparar borradores de operaciones que el cliente valida antes de firmar, manteniendo las claves fuera del alcance del modelo.
- Educación y soporte sobre Bitcoin: respuestas en lenguaje natural sobre conceptos, formatos de dirección o funcionamiento de la red, ejecutables en entornos sin conectividad.
- Integración en escritorio con llama.cpp: la variante de 3 B (1,80 GB) permite mayor calidad de respuesta en equipos de escritorio con GPU modesta o CPU, para herramientas de análisis de monedero.
- Verificación de integridad en pipelines de distribución: el requisito de comprobar el SHA-256 fijado antes de cargar los pesos encaja en procesos de despliegue que validan artefactos de modelos.
- Entornos air-gapped: al no requerir red, el modelo es adecuado para estaciones de trabajo aisladas donde se gestionan monederos de autocustodia.
- Prototipado de agentes Bitcoin: el protocolo `@satsigner/bitcoin-agent` sirve como base para construir flujos de agente de solo lectura sobre datos de cadena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 940 MB para la variante 1,5 B Q4_K_M y 1,80 GB para la variante 3 B Q4_K_M, más overhead de contexto KV.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer con 2-4 GB de VRAM libre es suficiente.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060 o superiores, y también en ejecución CPU.
- Opciones de despliegue: `llama.cpp`, `llama.rn` (móvil), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Satsigner Bitcoin 1.5B (Q4_K_M) | 1,54 B | No disponible | Sin benchmarks publicados | Apache 2.0 | GGUF en Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,54 B | No disponible en esta ficha | Benchmarks públicos del modelo base | Apache 2.0 | Hugging Face |
| Satsigner Bitcoin 3B (Q4_K_M) | No disponible | No disponible | Sin benchmarks publicados | Apache 2.0 | GGUF en Hugging Face |
| Qwen2.5-3B-Instruct | No disponible en esta ficha | No disponible en esta ficha | Benchmarks públicos del modelo base | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos base declarados, ya que no se han proporcionado datos de benchmarks ni de otros modelos especializados en Bitcoin comparables.

## Limitaciones y advertencias

- El propio autor lo define como un copiloto "no confiable": no debe tratarse como fuente autoritativa para decisiones financieras.
- Riesgo de alucinación inherente a modelos de 1,5 B y 3 B parámetros, especialmente en detalles técnicos de Bitcoin.
- Restricción de seguridad explícita: nunca debe acceder a frases semilla, xprvs, claves privadas ni PINs; cualquier integración debe garantizar que esos datos no llegan al modelo.
- Verificación obligatoria del SHA-256 fijado antes de cargar los pesos; ignorarla compromete la integridad del despliegue.
- Longitud de contexto e idiomas soportados no disponibles, lo que impide evaluar su idoneidad para conversaciones largas o multilingües.
- Sin resultados de benchmarks publicados, por lo que el rendimiento real en tareas de dominio es desconocido.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5 también es Apache 2.0; conviene revisar los términos del proyecto satsigner para el protocolo de agente.

## Enlaces

- Hugging Face: https://huggingface.co/satsigner/satsigner-bitcoin-models
- Modelo base 1: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo base 2: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
