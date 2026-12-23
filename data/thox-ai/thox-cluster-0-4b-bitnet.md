# Thox-ai/thox-cluster-0.4b-bitnet

## Resumen

ThoxCluster-0.4B es un modelo de lenguaje decoder-only de 387 millones de parámetros con pesos ternarios ({-1, 0, +1}, también etiquetados como 1.58-bit) desarrollado por Thox-ai. Se construye sobre la arquitectura propietaria THOX-ARCH v1.0 (`thoxmicro-mesh`) y se inicializa y destila a partir de Thox-ai/ThoxEdge-0.5B, el modelo de borde de la propia organización. Su rasgo diferencial es que está diseñado para ejecutarse de forma distribuida en un ThoxCluster: un nodo maestro más seis nodos de cómputo, cada uno con cuatro capas transformer, comunicados mediante un protocolo de activaciones independiente del transporte.

El interés técnico reside en que todas las proyecciones se ejecutan con kernels GEMV de enteros puros, sin multiplicaciones en coma flotante en los nodos de cómputo, y en que el checkpoint publicado es un modelo entrenado con QAT ternario, no un simple post-entrenamiento de cuantización. La model card reporta una perplejidad de 21.82 sobre wikitext-103 en los numéricos desplegados, frente a 202.045 de una cuantización ternaria sin QAT. Ahora bien, el propio autor advierte de que se entrenó con solo 15 millones de tokens, muy por debajo de los 1-10 mil millones habituales para recuperar un modelo de clase 0.5B tras QAT ternario, y de que no existe validación en hardware físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (THOX-ARCH v1.0, `thoxmicro-mesh`), pesos ternarios 1.58-bit |
| Parametros totales | 386.542.464 (387M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria {-1, 0, +1} con QAT; activaciones INT8; embeddings atados en INT4; escalas ternarias fp16 por grupo; KV cache INT8 con escalas por posición |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1.0 GB); contenedor propio `tq1` para el firmware del cluster, kernel `ttq` |

## Arquitectura y entrenamiento

El modelo sigue un plan de tensores propio de Thox-ai (THOX-ARCH v1.0) con pesos ternarios en todas las proyecciones y activaciones cuantizadas a INT8. La ejecución se reparte en siete etapas (un maestro y seis nodos de cómputo, cuatro capas transformer por nodo) que intercambian estados ocultos mediante un protocolo de activaciones llamado `tap`, con formato de trama `shard`. El kernel de ejecución, `ttq`, realiza GEMV en enteros sin multiplicaciones en coma flotante en los nodos de cómputo.

El entrenamiento parte de Thox-ai/ThoxEdge-0.5B como inicialización y profesor de destilación, e incorpora un corpus de planificación propio llamado `thox-mesh-cognition`, generado por oráculo, orientado a razonamiento sobre una lista de nodos THOX. El autor indica que se usaron 15 millones de tokens con QAT ternario, una cifra muy inferior a la habitual (1-10B) para recuperar un modelo de 0.5B tras cuantización ternaria. No se documenta en la información disponible si hubo RLHF, DPO u otras fases de alineamiento.

La model card incluye un análisis de sensibilidad a la cuantización: los cuantizadores desplegados en conjunto cuestan 0.038 nats de entropía cruzada, mientras que tres errores de metadatos en el export (un campo `attention_bias: false` junto a pesos con sesgos, una convención RoPE incorrecta y un frame de escalas permutado) costaron 10.3, 1.56 y un 14.3% de dígitos q/k invertidos respectivamente. El autor concluye que el riesgo real en un modelo cuantizado es un contenedor cuyos metadatos describen un artefacto distinto del payload.

## Capacidades

- Generación de texto autoregresiva en continuaciones cortas, que la propia model card identifica como su punto fuerte.
- Plantilla de chat funcional, aunque el seguimiento de instrucciones es superficial según el autor.
- Razonamiento sobre listas de nodos THOX, enseñado mediante el corpus `thox-mesh-cognition`.
- Ejecución distribuida en clúster mediante el protocolo de activaciones `tap`/`shard`.
- Inferencia con aritmética entera en los nodos de cómputo (kernels GEMV ternarios).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en cuantización ternaria con QAT: el checkpoint sirve como referencia reproducible para estudiar la recuperación de calidad tras cuantizar a {-1, 0, +1}, con métricas de perplejidad y deltas de cuantizador publicadas.
- Prototipado de inferencia distribuida en malla: permite validar el protocolo `tap`/`shard` y el reparto en siete etapas antes de portar la pila a hardware físico, ya que el firmware compila y el simulador ejecuta las fuentes reales sobre el formato de trama real.
- Evaluación de contenedores y metadatos de pesos: el análisis de errores de export del propio autor lo convierte en un caso de estudio para diseñar verificaciones cruzadas entre declaraciones de configuración y pesos.
- Experimentos de destilación desde un modelo de borde: al estar inicializado desde ThoxEdge-0.5B, sirve para medir cuánto conocimiento del profesor sobrevive a 15M tokens de QAT ternario.
- Docencia y divulgación sobre cuantización de 1.58 bits: el modelo es ejecutable y de tamaño reducido (387M), lo que facilita demostraciones de kernels enteros y efectos de escalas por grupo.
- Pruebas de despliegue con text-generation-inference: el repositorio está marcado como compatible con endpoints y con la librería transformers, por lo que puede integrarse en pipelines de servicio estándar para pruebas de humo.

## Benchmarks y rendimiento

Evaluación sobre el mismo slice retenido (16 × 512 tokens de validación de wikitext-103) con los numéricos desplegados: pesos ternarios, activaciones INT8 y embedding atado en INT4.

| Modelo | CE (nats) | PPL |
|---|---:|---:|
| Cuantización ternaria post-entrenamiento (sin QAT) | 12.22 | 202.045 |
| ThoxCluster-0.4B (este checkpoint) | 3.0830 | 21.82 |
| Profesor FP (cota superior) | 3.13 | 22.9 |
| Línea base uniforme, ln(32000) | 10.37 | 32.000 |

Medición por la ruta de firmware (seis instancias de etapa reales sobre el formato de trama real, leyendo los blobs empaquetados): CE 3.0836, PPL 22.

Coste de cada cuantizador desplegado, medido sobre el checkpoint intermedio de entrenamiento (leer los deltas, no los niveles):

| Configuración host | CE | Delta |
|---|---:|---:|
| Pesos ternarios + activaciones INT8, KV/cabezas/escalas en fp32 | 3.8379 | — |
| + KV cache INT8 (escalas por posición) | 3.8712 | +0.0333 |
| + LM head fiel a dispositivo (entrada INT8, escala de fila fp16) | 3.8725 | +0.0013 |
| + escalas ternarias fp16 por grupo (como las almacena TQ1) | 3.8763 | +0.0038 |

Defectos de exportación que resultaron más costosos que todos los cuantizadores combinados (0.038 nats):

| Defecto | Coste |
|---|---:|
| Config con `attention_bias: false` junto a pesos con sesgos | 10.3 nats |
| Campo de convención RoPE que describe otro artefacto | 1.56 nats |
| Frame de fila de escalas ternarias sin declarar, permutado dos veces | 14.3% de dígitos q/k invertidos |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1.0 GB en safetensors; con pesos ternarios empaquetados y activaciones INT8 el peso efectivo de los 387M parámetros es de aproximadamente 0.1-0.2 GB, más overhead de KV cache y escalas. No se publican cifras oficiales de VRAM.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, el modelo cabe holgadamente en cualquier GPU de consumo con más de 2 GB de VRAM.
- Cabe en GPU de consumo: sí, por el tamaño del checkpoint (1.0 GB en disco) y el número de parámetros.
- Opciones de despliegue: `transformers` (librería declarada), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), y la pila propia de Thox-ai: kernel `ttq`, contenedor `tq1` y firmware de clúster con seis nodos de cómputo. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles. El autor señala explícitamente que no hay validación en hardware físico; todas las cifras provienen del host o del simulador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxCluster-0.4B (este) | 387M | No disponible | Apache 2.0 | Público en HF | Ternario 1.58-bit con QAT, distribuido en 7 etapas |
| Thox-ai/ThoxEdge-0.5B | ~0.5B | No disponible | No disponible | Base de este modelo | Profesor FP y punto de partida |
| Cuantización ternaria post-entrenamiento (fila de la tabla de evaluación) | 387M | No disponible | No disponible | No es un modelo publicado | CE 12.22, PPL 202.045 |

No se dispone de datos de benchmarks de terceros ni de otros modelos ternarios comparables en la información proporcionada, por lo que la comparativa se limita a las alternativas internas documentadas por el autor.

## Limitaciones y advertencias

- Entrenado con solo 15M tokens, frente a los 1-10B habituales para recuperar un modelo de clase 0.5B tras QAT ternario: el autor espera un modelo claramente más débil que el profesor FP, con recuerdo factual degradado.
- Continuaciones cortas como punto fuerte; las cadenas de razonamiento largas no lo son.
- La plantilla de chat funciona, pero el seguimiento de instrucciones es superficial.
- Sin validación en hardware físico: todas las cifras provienen del host o del simulador; el firmware compila y el simulador ejecuta las fuentes reales, pero el checkpoint no ha corrido en placas reales.
- Riesgo de alucinación alto y evidente en los ejemplos publicados: ante "The capital of France is" genera "the capital of the United Kingdom" y repite la frase; ante "Water boils at" produce "1000 K".
- Los deltas de cuantización medidos son específicos de este modelo, esta escala y el punto intermedio de entrenamiento; el autor advierte de que no deben generalizarse.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; no hay evidencia de capacidades multilingües.
- Licencia Apache 2.0, permisiva para uso comercial, pero el modelo es v0.1 y no apto para producción sin evaluación propia.
- La model card incluye una nota de visibilidad (2026-12-23) que aclara que el texto que describe el repositorio como privado o interno refleja el estado en el momento de escribirla; los límites de uso y la licencia siguen aplicando.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/thox-cluster-0.4b-bitnet
- Modelo base: https://huggingface.co/Thox-ai/ThoxEdge-0.5B
- Listado de fine-tunes de ThoxEdge-0.5B: https://huggingface.co/models?other=base_model%3Afinetune%3AThox-ai%2FThoxEdge-0.5B
- Paper, blog, repositorio de código y demos: no disponibles en la información proporcionada.
