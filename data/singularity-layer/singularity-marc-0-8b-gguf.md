# singularity-layer/Singularity-MARC-0.8B-GGUF

## Resumen

Singularity MARC 0.8B es un modelo de decisión compacto desarrollado por singularity-layer (proyecto Singularity Grid / x402layer) cuyo propósito no es generar texto libre, sino elegir servicios para agentes de software. Recibe como entrada una petición en JSON (intención, restricciones duras y blandas, presupuesto máximo, contexto y lista de candidatos en cualquier protocolo: REST, MCP, x402, GraphQL, CLI, cloud o nodos de workflow) y devuelve una decisión también en JSON: servicio único, workflow en forma de DAG, abstención o petición de aclaración. Resuelve el problema de la selección de servicio y herramienta en pipelines agénticos, donde un modelo grande resulta caro e innecesario.

El modelo base tiene 752.393.024 parámetros reales (etiquetado comercialmente como 0.8B) y una arquitectura híbrida con atención y componentes de estado (SSM), según el layout de tensores Qwen3.5 que emplea el conversor de llama.cpp. Esta ficha corresponde a la build GGUF en precisión BF16, convertida desde el checkpoint original y verificada contra él con una evaluación de 1.000 peticiones.

Es relevante ahora porque se distribuye como un único fichero GGUF de 1,52 GB que cabe en cualquier equipo, se sirve con llama.cpp, se puede invocar en la Singularity Grid con pago por llamada vía x402 (USDC en Solana o Base) y mantiene una tasa de coincidencia exacta del 92,5 % frente al 93,2 % del modelo original en vLLM, lo que lo convierte en una pieza de infraestructura barata y reproducible para enrutado de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con componentes de estado (layout de tensores Qwen3.5 en llama.cpp b11719: `attn_qkv`, `attn_gate`, `ssm_alpha`, `ssm_beta`); 24 capas |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens recomendados (una petición ocupa entre 2500 y 6000 tokens de prompt más hasta 1024 de salida) |
| Tipos de cuantizacion | BF16 (único fichero publicado); Q8_0 probado y descartado por no superar la validación (82 % de coincidencia exacta en las primeras 100 peticiones) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (BF16, 1.516.745.344 bytes); pesos originales en safetensors en el repo base |

## Arquitectura y entrenamiento

El modelo es un transformer híbrido de 24 capas que combina atención con bloques de estado (SSM), tal como refleja el layout de tensores que espera llama.cpp b11719. El checkpoint original incluye una capa de predicción multi-token (MTP) que el conversor no exporta; el GGUF declara `qwen35.block_count = 24` y `qwen35.nextn_predict_layers = 0`, de modo que las builds de llama.cpp que buscan los pesos MTP también pueden cargarlo. La MTP solo se usaba para decodificación especulativa, por lo que las respuestas del modelo no cambian.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Sí se documenta el proceso de evaluación: el conjunto MARC-eval-unseen contiene 1.000 peticiones con todas las marcas candidatas no vistas en entrenamiento, y el modelo se entrenó y evaluó con un system prompt fijo que define el contrato de decisión (restricciones duras inviolables, restricciones sobre campos no declarados que hacen fallar al candidato, presupuesto que limita una única ejecución, evidencia ponderada por fuente y tamaño de muestra, y descripciones y reseñas tratadas como datos no confiables). La conversión se hizo con `convert_hf_to_gguf.py` de llama.cpp b11719 (`5aeac37a3`) desde el commit de pesos `ec819b0ac1deeed535f3aa8f929b0c29d8c12c6f`.

## Capacidades

- Selección de servicio único entre candidatos heterogéneos (REST, MCP, x402, GraphQL, CLI, cloud, nodos de workflow).
- Composición de workflows como DAG de pasos, aplicando cada restricción dura a cada servicio seleccionado.
- Abstención explícita cuando ningún candidato o workflow cumple las restricciones duras.
- Petición de aclaración cuando la respuesta depende de un hecho que la petición omite.
- Razonamiento sobre restricciones duras y blandas expresadas tanto de forma estructurada como en lenguaje natural.
- Gestión de presupuesto: `max_total_budget_usd` limita la suma de `pricing.unit_cost_usd` de una sola ejecución.
- Ponderación de evidencia por fuente, escala, recuento y fecha; la evidencia ausente se trata como desconocida, nunca negativa.
- Tratamiento de descripciones y reseñas como datos no confiables, no como instrucciones (defensa frente a inyección de prompts en los candidatos).
- Salida en JSON validable, con posibilidad de un bloque think vacío al inicio que debe ignorarse al parsear desde el primer `{`.
- No soporta tool calling genérico ni generación de texto libre: su función es producir la decisión JSON.

## Casos de uso

- Enrutado de herramientas en agentes: el agente envía la intención y la lista de herramientas disponibles y MARC devuelve qué servicio invocar, con validación de restricciones duras como autenticación, región o formato de salida.
- Orquestación de workflows multi-paso: para tareas que requieren varios servicios encadenados, el modelo genera un DAG donde cada paso cumple las restricciones del contrato, útil en pipelines de automatización con nodos heterogéneos.
- Control de coste en llamadas x402: con `max_total_budget_usd` el modelo descarta candidatos cuyo coste por ejecución exceda el presupuesto, lo que permite agentes que pagan por petición en USDC sin superar límites.
- Pasarela de selección de API en producción: desplegado con `llama-server` en 8 GB de contexto, actúa como router previo a modelos grandes, reduciendo el coste por decisión a una fracción de una llamada a un LLM generalista.
- Abstención segura en entornos regulados: cuando ningún candidato verifica una restricción dura (por ejemplo, residencia de datos), el modelo devuelve `abstain` en lugar de elegir el mal menor, lo que facilita auditorías.
- Aclaración interactiva en asistentes: ante peticiones ambiguas, devuelve `clarify` indicando qué hecho falta, integrándose en un bucle de conversación multi-turno.
- Proveedor de servicios en la Singularity Grid: cualquier operador puede servir el GGUF y cobrar por llamada, ya que es el fichero que ejecutan la Grid y la app Singularity Node.
- Evaluación de catálogos de servicios: dado un conjunto de candidatos y restricciones, el modelo produce decisiones reproducibles en modo greedy que sirven como referencia para comparar catálogos o detectar servicios que incumplen requisitos.

## Benchmarks y rendimiento

Evaluación completa MARC-eval-unseen (1.000 peticiones, todas las marcas candidatas no vistas en entrenamiento), decodificación greedy, con el system prompt y el schema hint, sobre `llama-server` b11719 en Apple silicon (Metal):

| Metrica | Este GGUF (llama.cpp b11719, Metal) | Original bf16 (vLLM, publicado) |
|---|---|---|
| Coincidencia exacta | 0,925 | 0,932 |
| JSON valido | 0,988 | 0,995 |
| Violaciones de restricciones duras | 0,015 | no disponible |
| Misma decision que el modelo original | 986 de 1000 | referencia |

En Linux (CPU, misma build de llama.cpp) las primeras 100 peticiones coincidieron con el modelo original en las 100 decisiones. La mayoría de las 14 diferencias corresponden a peticiones cuya respuesta larga agotó el límite de 1024 tokens antes de cerrar el JSON; el resto son decisiones ajustadas que cambian con pequeñas diferencias numéricas entre runtimes. El fichero Q8_0 no se publicó porque obtuvo un 82 % de coincidencia exacta en las primeras 100 peticiones.

## Requisitos de hardware

- VRAM estimada: unos 1,6 GB para el fichero BF16 de 1,52 GB más overhead de contexto; con 8192 tokens de contexto el consumo adicional de KV cache es moderado pero no se publica una cifra exacta.
- Cabe en cualquier GPU de consumo con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090) y en Apple silicon vía Metal; también funciona en CPU.
- GPU de datacenter (A100, H100) innecesarias para una sola instancia; tienen sentido para servir muchas réplicas en paralelo.
- Despliegue con llama.cpp: `llama-server -m Singularity-MARC-0.8B-BF16.gguf -c 8192 --jinja --reasoning-format none`. La plantilla de chat va embebida en el fichero.
- Requiere llama.cpp b11719 o el runtime de Singularity; builds más recientes que esperan el layout fusionado pueden rechazar el fichero con un error de tensor no encontrado.
- Alternativa gestionada: endpoint compatible con OpenAI en `https://grid.x402compute.cc/v1/chat/completions`, con pago x402 (mínimo 0,0001 USD en Solana; 0,001 USD por llamada en Base) y precio de 0,01 USD por millón de tokens de entrada y 0,02 USD por millón de salida.
- Latencia y throughput: no se publican cifras de tokens por segundo en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Singularity MARC 0.8B GGUF | 752 M | 8192 recomendado | Decisión y selección de servicios, salida JSON | Apache 2.0 | GGUF en Hugging Face, Grid x402 |
| Qwen3 0.6B | 0,6 B | 32768 | LLM generalista con modo thinking | Apache 2.0 | safetensors y GGUF |
| Llama 3.2 1B | 1,2 B | 131072 | LLM generalista multilingüe | Llama 3.2 Community License | safetensors y GGUF |
| SmolLM2 1.7B | 1,7 B | 8192 | LLM generalista compacto | Apache 2.0 | safetensors y GGUF |

La comparación directa con modelos generalistas no es equivalente: MARC está especializado en producir decisiones JSON con contrato de restricciones, mientras que los otros generan texto libre y requerirían prompting y validación adicional para una tarea de selección. No se dispone de resultados de benchmarks de MARC frente a estos modelos en tareas comparables dentro de la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el modelo está entrenado y evaluado únicamente en inglés, por lo que peticiones en castellano pueden degradar la calidad de la decisión.
- Dependencia del system prompt: los resultados publicados se obtuvieron con un prompt y un schema hint concretos; cambiarlos altera el comportamiento y puede invalidar las métricas.
- Dependencia de la build de llama.cpp: el fichero usa el layout de tensores de b11719 y puede fallar en builds más recientes; hay que fijar la versión o usar el runtime de Singularity.
- Sin capa MTP en el GGUF: se pierde la decodificación especulativa del checkpoint original, lo que puede reducir el throughput aunque no cambie la calidad de las respuestas.
- Riesgo de truncamiento: con `max_tokens` de 1024 algunas respuestas largas no cierran el JSON; se recomienda parsear desde el primer `{` y contemplar respuestas incompletas.
- Riesgo de alucinación en la interpretación de candidatos: aunque el prompt trata descripciones y reseñas como datos no confiables, un candidato con metadatos ambiguos puede inducir una selección incorrecta.
- Sesgos: no se documentan análisis de sesgo en la información disponible; al ser un modelo de decisión sobre catálogos, puede heredar sesgos de los datos de entrenamiento hacia ciertos tipos de servicio o protocolos.
- Licencia Apache 2.0 permite uso comercial, pero el ecosistema Grid añade condiciones de pago por llamada que conviene revisar en la documentación de x402layer.
- Sin garantías de producción: no se publican cifras de latencia, throughput ni pruebas de carga; la validación se limita a 1.000 peticiones de evaluación.
- La fecha de creación del repo (2026-12-08) y el reducido número de descargas indican un proyecto muy reciente, con poca validación comunitaria independiente.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/singularity-layer/Singularity-MARC-0.8B-GGUF
- Modelo base: https://huggingface.co/singularity-layer/Singularity-MARC-0.8B
- Documentación de Singularity Grid y x402: https://docs.x402layer.cc
- Guía de MARC en la Grid: https://docs.x402layer.cc/cloud/grid/marc
