# queelius/borrowed-stars-npc-qwen3.5-0.8b-32k-GGUF

## Resumen

borrowed-stars-npc-qwen3.5-0.8b-32k-GGUF es un modelo derivado de Qwen/Qwen3.5-0.8B, publicado por el usuario queelius, especializado en la generación de diálogo y llamadas a herramientas para NPC (personajes no jugadores) de un motor de rol offline llamado Borrowed Stars (Anima RPG Engine, v2.1). El modelo no es un asistente general: está afinado para emitir un único objeto JSON con tres campos (`mood`, `line`, `calls`) que contiene una línea de diálogo en personaje y entre cero y dos llamadas a herramientas validadas contra un contrato de 23 herramientas.

La relevancia del modelo está en su orientación a despliegue en CPU sin GPU: el autor lo presenta como un modelo que corre íntegramente en CPU dentro de un juego offline, con un tamaño de GGUF de 327,9 MB en cuantización Q4_K_M y una velocidad medida de 66-68 tokens/s en decodificación en un Ryzen 5 7430U. Esto lo sitúa en la categoría de modelos pequeños para inferencia local en hardware modesto.

El modelo base es Qwen3.5-0.8B, del que hereda la licencia Apache 2.0. El autor indica que el vocabulario se ha podado de 248K a 32K tokens (inglés más el vocabulario específico de Aethermoor), reduciendo los parámetros de 752,4M a 531,7M. La información disponible no detalla el proceso de afinado más allá de los resultados de evaluación publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B); detalles de atención no disponibles |
| Parametros totales | 531.667.776 (tras poda de vocabulario desde 752,4M) |
| Parametros activos | no disponible (no es MoE según la informacion) |
| Longitud de contexto | 32K (según el nombre del modelo y la model card) |
| Tipos de cuantizacion | Q4_K_M (única cuantización publicada en el repo) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 (heredada de Qwen/Qwen3.5-0.8B) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que deriva de Qwen3.5-0.8B y de que el vocabulario se ha podado de 248K a 32K tokens (inglés más el vocabulario del mundo ficticio Aethermoor), lo que reduce el recuento de parámetros de 752,4M a 531,7M. No se especifican el número de capas, dimensiones ocultas ni el mecanismo de atención.

El entrenamiento se orienta a una tarea muy concreta: dado un estado de juego compacto (cabeceras `[LOC]`, `[NPC]`, `[VOICE]`, `[NPC_INV]`, `[PLAYER]`, `[QUESTS]`, `[FACTS]`, `[ALLOWED_TOOLS]`, `[HIST]`, `[SAY]`), producir un JSON único con diálogo en personaje y hasta dos llamadas a herramientas del contrato v2.1 de 23 herramientas. El autor reporta una pérdida de validación `val_bpb` de 0,4908 sobre un conjunto retenido. No se indica el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO. La innovación destacable es la combinación de un formato de prompt compacto con una gramática GBNF (`npc_grammar_v2.gbnf`) que restringe la decodificación para garantizar el esquema JSON y los identificadores de objeto válidos.

## Capacidades

- Generación de diálogo en personaje (NPC) en inglés, con tono controlado por el campo `mood`.
- Emisión de JSON estructurado de forma fiable: 91,7% de cumplimiento de esquema sin gramática, 100% con GBNF según el autor.
- Llamadas a herramientas (tool calling) restringidas a un contrato de 23 herramientas, con 0 a 2 llamadas por turno.
- Disciplina de conversación: 97,7% de turnos de charla sin llamadas a herramientas (`calls: []`).
- Capacidad de rechazo ante intentos de explotación: 96,7% (29/30) en seis clases de rechazo.
- Control de nombres retirados y fugas fuera de personaje (OOC): 0,00% (0/120) en la evaluación congelada.
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni razonamiento multi-paso general; el modelo está especializado en una tarea acotada.
- Multilingüe: no; solo inglés.

## Casos de uso

- NPC de videojuego offline: el modelo recibe el estado del mundo y del jugador y devuelve diálogo más acciones de juego (entregar objetos, ajustar confianza, emotes) en una sola pasada, lo que encaja en un bucle de juego que necesita respuestas de 1,5-1,7 s por turno en CPU.
- Narrativa interactiva con herramientas: el motor puede permitir que el NPC modifique inventarios o active nodos de diálogo mediante las llamadas validadas, manteniendo coherencia con el estado del juego gracias al encabezado `[ALLOWED_TOOLS]`.
- Despliegue en portátiles sin GPU: con 327,9 MB en Q4_K_M y 66-68 tokens/s de decodificación en un Ryzen 5 7430U, es adecuado para juegos que deben funcionar en hardware de consumo sin competir por la GPU.
- Prototipado de sistemas de agentes con gramáticas: sirve como banco de pruebas para decodificación restringida con GBNF y contratos de herramientas, dado que el autor publica la gramática y los resultados de validación.
- Filtrado y moderación en personaje: la tasa de rechazo del 96,7% en seis clases de rechazo permite usar el modelo para mantener a los NPC dentro de los límites del guion y evitar fugas de información fuera de personaje.
- Servicio local compatible con OpenAI: al ejecutarse con `llama-server` y exponer `/v1/*`, puede integrarse en herramientas existentes que hablen la API de OpenAI, con la precaución de usar `--no-jinja` o los endpoints de completion.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluación congelada de 120 filas, contrato de 23 herramientas v2.1, y prueba en CPU de portátil):

| Metrica | Valor |
|---|---|
| Tamano GGUF (Q4_K_M) | 327,9 MB |
| Parametros | 531,7M (32K inglés + Aethermoor, podado desde 752,4M / 248K vocab) |
| `val_bpb` en retenido | 0,4908 |
| Esquema JSON sin restriccion (antes de GBNF) | 91,7% |
| F1 en 23 herramientas (antes de GBNF) | 0,747 (P=0,84 / R=0,67) |
| Tasa de rechazo anti-exploit (6 clases) | 96,7% (29/30) |
| Disciplina de charla pura (`calls: []`) | 97,7% |
| Nombres retirados / fugas OOC | 0,00% (0/120) |
| Velocidad en CPU de portátil | 66-68 tok/s decodificación, 378 t/s prefill, ~1,5-1,7 s por turno (Ryzen 5 7430U, 6 hilos) |
| Prueba en vivo con llama.cpp + `npc_grammar_v2.gbnf` | 4/4 válidos (`give_item`, `steer_dialogue_node`, rechazo, charla) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para el despliegue previsto; el modelo está pensado para CPU. En GPU, el GGUF de 327,9 MB en Q4_K_M cabría en cualquier GPU con más de ~0,5 GB de memoria libre.
- GPU recomendadas: no disponibles en la información; cualquier GPU de consumo moderna podría alojarlo por tamaño, pero el autor no documenta rendimiento en GPU.
- CPU: el autor reporta 66-68 tok/s de decodificación y 378 t/s de prefill en un Ryzen 5 7430U con 6 hilos.
- Despliegue: `llama-server` (llama.cpp) con gramática GBNF y endpoints `/v1/*`; también `muse pull hf://...@q4_k_m`. El autor advierte de usar `--no-jinja` o `/completion` / `/v1/completions` para evitar que la plantilla de pensamiento de Qwen3.5 anteponga etiquetas think antes de la raíz JSON.
- Latencia: ~1,5-1,7 s por turno completo en el hardware de referencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables de otros modelos en la información proporcionada. A continuación se comparan características estructurales con alternativas de la misma categoría (modelos pequeños para NPC y tool calling local), marcando como "no disponible" lo que no se puede verificar:

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| borrowed-stars-npc-qwen3.5-0.8b-32k-GGUF | 531,7M | 32K | GGUF Q4_K_M | Apache 2.0 | NPC de rol, JSON + 23 herramientas, CPU |
| Qwen3.5-0.8B (base) | 752,4M (según el autor) | no disponible | safetensors/GGUF | Apache 2.0 | Modelo generalista |
| Alternativas generalistas de ~0,5-1B | no disponible | no disponible | varios | varias | Uso general, sin contrato de herramientas específico |

La comparación de rendimiento frente a esas alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: fuera del formato de prompt y del contrato de 23 herramientas de Borrowed Stars, su utilidad como asistente general no está documentada.
- Solo inglés; no hay soporte multilingüe declarado.
- Riesgo de alucinación en el diálogo y en la selección de herramientas: el F1 de 0,747 antes de GBNF indica que sin gramática hay errores de precisión y recall en las llamadas.
- Dependencia de la gramática: el 100% de cumplimiento de esquema se logra con GBNF; sin ella el cumplimiento baja al 91,7%.
- La plantilla de pensamiento de Qwen3.5 puede interferir con la salida JSON si no se usa `--no-jinja` o los endpoints de completion; es un caveat operativo importante en producción.
- Los benchmarks publicados son del propio autor, sobre un conjunto congelado de 120 filas; no hay validación independiente.
- Licencia Apache 2.0, que permite uso comercial, pero el modelo está afinado para un juego concreto y su vocabulario podado puede limitar la cobertura léxica fuera de ese dominio.
- No se documentan sesgos específicos; al ser un modelo de diálogo de ficción, puede reproducir estereotipos de personajes si el prompt los induce.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/queelius/borrowed-stars-npc-qwen3.5-0.8b-32k-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
