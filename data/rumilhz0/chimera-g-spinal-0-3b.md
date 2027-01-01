# Rumilhz0/Chimera-G-Spinal-0.3B

## Resumen

Chimera-G-Spinal-0.3B es un modelo derivado por ajuste fino de qihoo360/Zhinao-ChineseModernBert, publicado por el usuario Rumilhz0 dentro de la serie Chimera-G. Se trata de un modelo de clasificación de texto y enrutamiento multietiqueta pensado para actuar como juez de memoria local y pre-filtro de bajo coste en pipelines RAG de agentes: incorpora una cabeza de compuerta de omisión para conversación trivial (*chitchat skip-gate*), un enrutador suave de 7 dominios y un estimador de cruce de ámbitos.

Arquitectónicamente es un transformer encoder de la familia ModernBERT (con las optimizaciones de esta familia: atención con ventanas alternas, rotary positional embeddings y normalización pre-RMSNorm), con 227.018.496 parámetros de pesos completos según los metadatos del Hub. Está etiquetado con la interfaz `text-classification`, cubre chino e inglés y se distribuye bajo licencia Apache 2.0 en formato `safetensors` (repositorio de 0,5 GB).

Su relevancia práctica reside en su huella de memoria baja (0,45 GB en BF16) y su latencia de ~35 ms por turno en una GPU de portátil RTX 3060 de 6 GB, lo que permite integrarlo como etapa L0 de filtrado y enrutamiento por delante de modelos de reranking más grandes (por ejemplo, Chimera-G-0.6B) sin penalizar significativamente el coste por consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de la familia ModernBERT (base: qihoo360/Zhinao-ChineseModernBert) con cabezas múltiples de clasificación/enrutamiento |
| Parametros totales | 227.018.496 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (pesos distribuidos y footprint declarado); NF4 opcional vía bitsandbytes en el servidor `chimera_g` |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 0,5 GB) |

Otros datos declarados por el autor: consumo de VRAM en BF16 de 0,45 GB, latencia de ~35 ms por turno en RTX 3060 Laptop de 6 GB, tier de hardware recomendado "Companion L0 Pre-Filter".

## Arquitectura y entrenamiento

El modelo parte de Zhinao-ChineseModernBert de Qihoo 360 (licencia Apache 2.0) y se reentrena o ajusta fino como un router multicabezal autónomo: una compuerta binaria de omisión para descartar turnos de conversación trivial, un clasificador suave de 7 dominios y un estimador de cruce de ámbitos (cross-scope). El objetivo es decidir, antes de ejecutar un reranker o una búsqueda vectorial costosa, si un turno requiere recuperación de memoria y a qué dominio pertenece. Se distribuye únicamente con los pesos limpios en `safetensors` y los ficheros de configuración; la model card indica que no incluye registros privados de usuarios ni conjuntos de datos propietarios.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset de ajuste, ni sobre si se aplicaron técnicas de RLHF o DPO. Tampoco se documenta ninguna innovación técnica más allá de las propias de la arquitectura base ModernBERT.

## Capacidades

- Clasificación de texto y etiquetado multicabezal orientado a enrutamiento: compuerta de omisión (*skip-gate*) binaria, predicción suave de dominio (7 clases) y estimación de cruce de ámbitos.
- Reranking en modo listwise, según las etiquetas del repositorio (`reranker`, `listwise-reranking`).
- Filtrado y pre-selección de memoria de agente (*agent-memory*): determina qué turnos o entradas deben entrar en el pipeline RAG.
- Exposición como endpoints locales compatibles con `/v1/rerank` y `/v1/spinal` mediante el servidor `chimera_g`.
- Capacidades multilingües limitadas a chino e inglés.
- No es un modelo generador: no produce texto, no hace razonamiento en cadena ni soporta tool calling ni function calling por sí mismo.

## Casos de uso

- Filtrado L0 de conversación trivial en agentes conversacionales: el modelo evalúa cada turno con la compuerta de omisión y evita convocar al reranker o al retrieval cuando el mensaje no requiere memoria, lo que reduce coste y latencia del turno completo.
- Enrutamiento de consultas por dominio en pipelines RAG multitema: el enrutador suave de 7 dominios dirige la consulta a la colección vectorial o al índice más adecuado, con una tasa de fuga entre dominios declarada del 2,03%.
- Reranking listwise de candidatos recuperados en servidores locales: mediante el endpoint `/v1/rerank` del paquete `chimera_g`, ordena listas cortas de fragmentos antes de pasarlos a un modelo generador.
- Despliegue en equipos modestos: al consumir 0,45 GB en BF16 y correr en una RTX 3060 de 6 GB a ~35 ms/turno, es viable como componente de memoria de agentes en portátiles y estaciones sin GPU de gama alta.
- Gestión de memoria de largo plazo en asistentes multilingües (chino-inglés): clasifica y segrega entradas de memoria entre ámbitos para evitar contaminación entre contextos.
- Control de costes en entornos de producción: al actuar como pre-filtro antes de modelos mayores, permite dimensionar clústeres de inferencia con una etapa de clasificación barata y un reranker más caro solo cuando aporta valor.
- Evaluación comparativa de sistemas de memoria: su salida probabilística por dominio y la señal de omisión son útiles como componente de diagnóstico de pipelines de retrieval.

## Benchmarks y rendimiento

El autor publica métricas propias sobre un benchmark ciego (*blind benchmark*):

| Metrica | Valor |
|---|---|
| Skip AUC | 0.9937 |
| SkipRec (recall de omisión) | 87.5 % |
| False-Skip Rate | 0.00 % |
| Macro-AUC en 7 dominios | 0.9234 |
| Cross-Domain Bleed | 2.03 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones cuantitativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: 0,45 GB en BF16 (según el autor); aproximadamente 0,6–0,7 GB de VRAM total en la práctica, incluyendo activaciones y contexto.
- GPU recomendadas: RTX 3060 Laptop de 6 GB (referencia declarada, ~35 ms por turno); cualquier GPU con 4 GB o más es suficiente.
- Cabe en GPU de consumo: sí, en cualquier tarjeta moderna con al menos 4 GB de VRAM; también es viable en CPU para cargas moderadas, aunque no se han publicado cifras de latencia en CPU.
- Opciones de despliegue: servidor propio `chimera_g` (pip installable, con endpoints `/v1/rerank` y `/v1/spinal`) y, al estar en `safetensors`, cualquier stack de transformers que cargue ModernBERT; el autor menciona NF4 opcional mediante `bitsandbytes>=0.45.0`.
- Latencia y throughput: ~35 ms por turno en RTX 3060 Laptop 6 GB; no se han publicado cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Paramatros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chimera-G-Spinal-0.3B | 227 M | No disponible | Skip AUC 0,9937; Macro-AUC 7 dominios 0,9234 (benchmark propio) | Apache 2.0 | Hugging Face |
| Chimera-G-0.6B | No disponible en esta ficha | No disponible | No disponible | No disponible (familia Chimera-G, presumiblemente Apache 2.0) | Hugging Face; se usa como reranker principal junto a este modelo |
| qihoo360/Zhinao-ChineseModernBert | No disponible en esta ficha | No disponible | No disponible | Apache 2.0 | Hugging Face (modelo base) |
| Rerankers BGE/Cross-Encoder de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento de terceros que permitan una comparación rigurosa en esta ficha.

## Limitaciones y advertencias

- Riesgo de alucinación: aunque es un modelo de clasificación y no genera texto, puede produce falsos positivos o negativos en la compuerta de omisión y en el enrutamiento. El autor reporta un *False-Skip Rate* de 0,00 % y un *SkipRec* de 87,5 %, lo que implica que aproximadamente un 12,5 % de los turnos que deberían omitirse no se detectan como tales en su benchmark.
- Sesgos: no se han publicado análisis de sesgos; dependen en gran medida del modelo base Zhinao-ChineseModernBert y del conjunto de ajuste no documentado.
- Idiomas: cobertura declarada de chino e inglés únicamente; el rendimiento en castellano no está evaluado ni garantizado.
- Contexto: la longitud máxima de contexto no está documentada, por lo que no debe asumirse un tamaño concreto sin verificar la `config.json` del repositorio.
- Licencia: Apache 2.0 permite uso comercial, pero conviene mantener el `NOTICE` y la atribución al modelo base de Qihoo 360. El autor indica explícitamente que no existe afiliación ni respaldo oficial por parte de Qihoo 360 Zhinao Team.
- Producción: las métricas publicadas son de un benchmark ciego propio y no han sido verificadas por terceros; además, el repositorio presenta 0 descargas y 0 likes en el momento de la consulta, sin historial de uso comunitario que avale su robustez.
- Dependencia de un servidor propietario: las instrucciones rápidas asumen el paquete `chimera_g` del autor; su mantenimiento y compatibilidad no están garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rumilhz0/Chimera-G-Spinal-0.3B
- Repositorio Chimera-G: https://github.com/rumilhz/chimera-g
- Repositorio Chimera Memory: https://github.com/rumilhz/chimera-memory
- Documentación de tiers de hardware: https://github.com/rumilhz/chimera-g#readme
- Modelo base: https://huggingface.co/qihoo360/Zhinao-ChineseModernBert
