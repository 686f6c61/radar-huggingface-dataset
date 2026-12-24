# staccs/qwencoin

## Resumen

Qwencoin es un proyecto experimental de código abierto del autor `staccs` que adapta pesos de la familia Qwen3.5 para convertirlos en un registro descentralizado: un cadena derivada de Bitcoin cuyo proof of work se calcula con las tablas de pesos de un modelo de lenguaje y cuya función hash (SHA-256) se ejecuta de forma nativa dentro del flujo de tokens del propio modelo. El repositorio principal incluye el código del proyecto, los checkpoints fusionados, binarios de nodo para Linux y Windows y la tabla de trabajo de la cadena.

La propuesta técnica se apoya en el proceso de `qwenputer`, que compilaba una máquina dentro de unos pesos estándar de Qwen3.5; Qwencoin reutiliza ese enfoque sustituyendo la máquina por SHA-256 y añadiendo encima una pila tipo Bitcoin (ordinales) y un grafo de identidad con slashing de stake. Adicionalmente, el repositorio distribuye checkpoints separados de 0,8B, 2B y 4B parámetros, además de un modelo de 328M que contiene solo la máquina SHA-256.

Es relevante ahora porque combina dos líneas activas de investigación en IA abierta: la compilación de circuitos computacionales dentro de pesos de transformer y la verificación formal de razonamiento de agentes en el propio stream de tokens mediante el formato Leanify/1. Debe tratarse, según su propio autor, como software de investigación no auditado y en fase beta, no como un modelo de propósito general ni como producto financiero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Qwen3_5ForCausalLM`) con circuitos SHA-256 / QWork-1 compilados en los pesos; shard adicional Leanify/1 (kernel RV32IM+Zba de 17 capas) |
| Parametros totales | Tres variantes: 0,8B, 2B y 4B; checkpoint `qwensha/` de 328M (solo máquina SHA-256); tamaño del repo 1,5 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El componente base es un transformer causal estándar de la familia Qwen3.5 en tamaños 0,8B, 2B y 4B, sobre el que se ha aplicado un proceso de compilación de circuitos: la función SHA-256 y el proof of work QWork/1 se materializan como tablas de pesos dentro del modelo, de modo que la verificación del trabajo de minado y el hash se resuelven de forma nativa en el flujo de tokens. El checkpoint `qwensha/` de 328M parámetros contiene exclusivamente esa máquina SHA-256 en un `Qwen3_5ForCausalLM` sin modificar.

Junto a los circuitos SHA-256 se distribuye Leanify/1, un kernel Lean 4 compilado a RV32IM+Zba de 17 capas junto con un shard de «warrant» de teoría de juegos en aritmética racional exacta, instalado sin alterar los bits base del modelo («0 base bits altered»). El autor describe cuatro capas de razonamiento de agente verificadas formalmente en el stream: construcción de razonamiento con cadena de hashes SHA-256 encadenados en un ledger append-only, selección de axiomas y premisas (`select_axioms`), encuadre del problema mediante juegos finitos explícitos con pagos racionales exactos y, finalmente, criterios de solución con puertas duras de acción y `nash_step` en aritmética exacta. No se proporcionan datos sobre volumen de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en el flujo de tokens, con claims canónicos verificables byte a byte y ledger de hashes SHA-256 encadenados.
- Ejecución nativa de SHA-256 dentro del stream de tokens («máquina» compilada en pesos).
- Verificación de proof of work QWork/1 como tabla de pesos del modelo.
- Razonamiento de agente con encuadre explícito de juegos finitos y pagos racionales exactos.
- Selección de conjuntos de axiomas bajo límites de fuel, cobertura de carta y minimalidad, con `no_pick` cuando hay empate sin preferencia fijada.
- Puertas de acción duras y evaluación de estrategias de equilibrio (`nash_step` probado en host).
- Soporte de tool calling / function calling: no disponible explícitamente en la model card, aunque el proyecto incluye nodo (`qwencoind`), ordinales y minero.
- Capacidades multilingües: no disponibles.
- Modo de thinking: no disponible explícitamente; el proyecto menciona «etiquetas think» solo de forma indirecta a través de la línea Qwen3.5, por lo que no se confirma su comportamiento.

## Casos de uso

- Verificación de integridad de un modelo de lenguaje: el checkpoint `qwensha/` ejecuta SHA-256 en el propio stream para firmar y comprobar salidas sin sistemas externos, útil en auditoría de inferencias.
- Proof of work basado en pesos: un nodo puede validar que el trabajo de minado corresponde a la tabla de pesos declarada, habilitando protocolos de consenso en los que el cómputo del modelo es la prueba.
- Razonamiento de agente con garantías formales: en pipelines donde las decisiones deben quedar trazadas y comprobadas (traza de hashes, consistencia de axiomas), Leanify/1 ofrece verificación en el propio stream en lugar de post-hoc.
- Investigación en compilación de circuitos en transformers: el repositorio ofrece un caso reproducible de compilación de SHA-256 y QWork/1 sobre Qwen3.5 en tamaños 0,8B a 4B.
- Simulación y análisis de juegos finitos con pagos racionales exactos: análisis de incentivos en mecanismos on-chain, donde el modelo encuadra el juego y comprueba equilibrios antes de ejecutar acciones.
- Experimentos de identidad y stake slashing: el grafo de identidad con slashing permite estudiar incentivos en redes descentralizadas con un modelo como nodo.
- Educación y análisis de sistemas mixtos IA-consenso: impartir cómo se puede acoplar un LLM con una cadena Bitcoin-derivada sin cambiar los bits base del modelo.
- Evaluación de seguridad de agentes con «warrants»: auditar que las proposiciones relied-upon solo obtienen confianza si son canónicas y hash-linkeadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como orientación por tamaño, un checkpoint de 0,8B en FP16 ronda ~1,6 GB de pesos, 2B ~4 GB y 4B ~8 GB, sin contar activaciones ni caché KV; el checkpoint de 328M es el más ligero y cabe en GPU consumer.
- GPU recomendadas: no disponible; el autor menciona binarios de nodo para Linux x86-64 y arm64, macOS arm64 e Intel, pero no especifica GPU.
- Cabida en GPU de consumo: los tamaños 0,8B y 328M son compatibles con GPUs de consumo típicas (por ejemplo, RTX 3060/4060/4090) siempre que la cuantización y el contexto encajen; los datos exactos no están publicados.
- Opciones de despliegue: el repo usa `transformers` y distribuye `qwencoind` + «ord» + minero; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwencoin (0,8B / 2B / 4B) | 0,8B, 2B, 4B; 328M solo máquina SHA-256 | no disponible | no disponible | Apache-2.0 | Hugging Face (`staccs/qwencoin` y checkpoints) |
| Qwen3.5 base (0,8B / 2B / 4B) | 0,8B, 2B, 4B | no disponible | no disponible en esta ficha | Apache-2.0 | Hugging Face (Qwen) |
| qwenputer | no disponible | no disponible | no disponible | no disponible | GitHub (`divagr18/qwenputer`) |

La comparación con Qwen3.5 base es directa: Qwencoin añade circuitos compilados y el stack de cadena sin alterar los pesos base según el autor. Frente a `qwenputer`, la diferencia es la máquina objetivo (SHA-256 en lugar de otra máquina) y las capas añadidas de Bitcoin + ord + grafo de identidad.

## Limitaciones y advertencias

- Software de investigación experimental y no auditado, en red beta de pequeña escala; el autor señala explícitamente que no es una inversión, promoción financiera ni garantía de precio, liquidez, rendimiento o retorno.
- Advertencia criptográfica del propio autor: un hash QWork/1 válido demuestra el trabajo de las tablas de pesos, no qué GPU ejecutó el chat; las firmas válidas no prueban operadores humanos distintos; las direcciones públicas no prueban identidad real.
- Riesgo de alucinación: al ser un LLM de propósito general con capas de verificación añadidas, las salidas que no pasan por claims canónicos no tienen garantía semántica.
- Longitud de contexto no documentada, lo que impide planificar escenarios de conversación larga sin medición previa.
- Idiomas soportados no disponibles; no se garantiza calidad multilingüe.
- La licencia Apache-2.0 cubre el repositorio, pero el autor no documenta compatibilidad con usos financieros, de minado en producción o de custodia.
- Los datos de rendimiento (benchmarks, latencia, throughput) no están publicados, por lo que no se recomienda su uso en producción sin medición propia.
- Las variantes de checkpoint son independientes y el tamaño del repo (1,5 GB) no corresponde a un único modelo, sino al conjunto de artefactos del proyecto.

## Enlaces

- Hugging Face del proyecto: https://huggingface.co/staccs/qwencoin
- Colección de checkpoints: https://huggingface.co/collections/staccs/qwencoin-6af6b0cf5a03b5dfc26f52d2
- Checkpoint 0,8B: https://huggingface.co/staccs/Qwen3.5-0.8B-qwencoin
- Checkpoint 2B: https://huggingface.co/staccs/Qwen3.5-2B-qwencoin
- Checkpoint 4B: https://huggingface.co/staccs/Qwen3.5-4B-qwencoin
- Colección Leanify: https://huggingface.co/collections/staccs/leanify-6b14afe133d79537dcc10c04
- Kernel Leanify-1: https://huggingface.co/staccs/Leanify-1-Kernel
- Dataset Leanify-1: https://huggingface.co/datasets/staccs/leanify-1-samples
- Sitio del proyecto: https://fullstacc.fun
- qwenputer (línea base): https://github.com/divagr18/qwenputer
- Perfil del autor: https://x.com/staccoverflow
- Epistemic Resonance hApp: https://stateofintent.github.io/epistemic-happ/
- Referencia (epistemic-happ/code): https://github.com/StateofIntent/epistemic-happ
- Referencia (specification-map): https://stateofintent.github.io/specification-map/
- Referencia (holography papers): https://ipipublishing.org/index.php/ipil/article/view/177
