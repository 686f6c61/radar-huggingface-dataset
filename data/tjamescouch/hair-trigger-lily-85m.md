# tjamescouch/hair-trigger-lily-85m

## Resumen

Hair Trigger Lily 85M es un transformer a nivel de bytes con BPE de 85,2 millones de parámetros (11 capas, anchura 768, 12 cabezas de atención, contexto de 512 tokens) desarrollado por tjamescouch y publicado bajo el identificador `tjamescouch/hair-trigger-lily-85m`. No es un modelo de propósito general: se trata de un ajuste fino supervisado sobre el checkpoint base Gen-3 Lily 85M (`zigzag little 85M`) especializado en jugar al juego de estrategia por turnos Hair Trigger, leyendo una descripción textual del tablero y respondiendo con una frase de razonamiento seguida de una orden del tipo `[ACTION: build_reactor]`.

Su relevancia es acotada pero distintiva: el modelo se entrena, ejecuta y despliega dentro del ecosistema propio del autor (librería `kindera`, lenguaje SEL y compilador `sel2metal` sobre CUDA y Apple Metal), y sirve como demostración de un pipeline completo de generación de datos sintéticos por simulación, etiquetado con un jugador de referencia escrito a mano y ajuste fino puramente supervisado. El modelo se distribuye en formato `.npz` en float32 (sin cuantizaciones publicadas) y está pensado para ejecutarse en el navegador mediante WebGPU con un tamaño de repositorio de 1,0 GB.

La versión actual (v4, commit `b54091a`, sha256 `5c7429587ac71631...`) se ajustó durante 1.500 pasos de Adam sobre 16 fragmentos de partidas posteriores al PR #108, con reglas que incluyen facciones Swarm/Heavy, energía, reactores, viento, silos, salvas y colocación libre validada por terreno.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con tokenización byte-level BPE; 11 capas, dimensión 768, 12 cabezas de atención |
| Parametros totales | 85,2 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en float32; sin GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | `.npz` en float32 con tensores `p::name`; incluye `bpe.json`, `config.json` y `eval_heldout_144.json` |

## Arquitectura y entrenamiento

El modelo es un transformer de 11 capas y anchura 768 con 12 cabezas de atención y un contexto máximo de 512 tokens, tokenizado con BPE a nivel de bytes. El base es el checkpoint Gen-3 85M Lily, un modelo de inglés general. Sobre él se aplica un ajuste fino supervisado de 1.500 pasos de Adam con batch 16 y tasa de aprendizaje 3e-5, ejecutado con el programa SEL propio del proyecto (`emergent_game_bpe.sel`), compilado y lanzado con `sel2metal` sobre Tensor Cores CUDA y Apple M3 Ultra en modo `metal-f32`. La pérdida se calcula únicamente sobre los tokens de la razón y de la orden, no sobre el prompt del tablero.

Los datos proceden de partidas simuladas con el reglamento del juego, mezclando jugadores escritos a mano, aleatorios y de disparo constante para que el modelo vea también posiciones desfavorables. La etiqueta de cada tablero es la orden que daría el jugador de referencia escrito a mano (`selectStateAwareHairTriggerAction`), acompañada de una razón breve que cita cifras concretas del estado. La v3 se entrenó con 38.395 ejemplos cubriendo ambas facciones y ambos asientos; la v4 mantiene el mismo esquema con datos posteriores al PR #108. No hay RLHF, DPO ni aprendizaje por refuerzo sobre resultados de partida: el autor lo señala explícitamente como trabajo futuro.

## Capacidades

- Generación de texto restringida al dominio del juego: razón de una frase más una orden en el formato `[ACTION: nombre]`.
- Producción de órdenes válidas del conjunto fijado por el reglamento (el 100 % de las salidas del conjunto de evaluación parsean a una orden legal).
- Razonamiento numérico de corto alcance basado en las cifras del prompt (energía, mineral, agua, reactores, silos).
- Sensibilidad a los datos del tablero: las órdenes cambian en el 83,3 % de los casos al permutar las cifras del estado.
- Instrucciones en inglés únicamente; sin capacidades multilingües.
- Tool calling, function calling y uso como agente: no soportados ni documentados.
- Capacidades de conversación general: no evaluadas tras el ajuste fino y probablemente degradadas.
- Visión: el juego renderiza una imagen de 96x96 por comandante que se agrupa en un vector de 384 números proyectado mediante un adaptador `vision0.Wv` (384 x d_model), pero el adaptador no está entrenado y el autor documenta una ablución de «ojo en blanco» sin efecto apreciable (KL medio de logits entre 0,0001 y 0,005 nats, 0 de 4 cambios de top-1). Existe además un error conocido en el motor del navegador: el vector ocular se calcula y almacena pero nunca se suma a la entrada del modelo.
- No hay modo de pensamiento (thinking mode), ni audio, ni decodificación especulativa documentada.

## Casos de uso

- Agente de IA para el juego Hair Trigger en el navegador: el modelo consume el prompt textual del tablero que genera el juego y devuelve una orden legal en el 100 % de los casos evaluados, lo que permite enchufarlo directamente en el motor mediante el menú de ajustes o cargando `hair_trigger_lily_85m.npz`.
- Generación de datos de entrenamiento para estrategias: al imitar a un jugador de referencia con un 85,4 % de acuerdo, puede usarse como política etiquetadora barata para preanotar posiciones de tablero antes de un ajuste con refuerzo.
- Banco de pruebas para pipelines de juego por WebGPU: con 85,2 M de parámetros y pesos en float32, es un caso de estudio de inferencia en navegador sin dependencias de servidor.
- Evaluación reproducible de imitación: el repositorio incluye `eval_heldout_144.json`, de modo que un investigador puede reproducir la métrica de acuerdo con la política de referencia y medir la sensibilidad al permutado de cifras.
- Prototipado de agentes de texto con vocabulario cerrado de acciones: el formato `[ACTION: ...]` sirve como plantilla para tareas de decisión discreta donde la salida debe ser parseable por un motor externo.
- Investigación sobre entrenamiento unimodal residual: al haberse entrenado únicamente en texto y mantener un adaptador de visión sin entrenar, es útil para estudiar el impacto real de entradas multimodales mal inicializadas en transformers pequeños.
- Referencia para el ecosistema SEL/`sel2metal`: el código de entrenamiento en `src/training/` del repositorio del juego documenta un flujo completo de definición de red, pérdida y optimizador fuera de frameworks convencionales.

## Benchmarks y rendimiento

Evaluación sobre 144 estados de tablero de semillas no vistas, con el modelo generando razón y orden dentro del motor del juego con el contexto completo de 512 tokens:

| Metrica | v3 (actual) | v2 (reglas anteriores) |
|---|---|---|
| Orden valida (parsea a una orden del juego) | 100 % | 100 % |
| Misma orden que el jugador de referencia | 85,4 % (123/144) | 88,9 % |
| La orden cambia al permutar las cifras del tablero | 83,3 % | 76,4 % |

Los fallos más frecuentes de la v3 son `build_silo` donde la referencia elige `build_reactor` (8 de 21 errores), seguidos de `salvo` o `pump_water` en lugar de `abm_defense`. El autor advierte de que los conjuntos de prueba de v2 y v3 son distintos (reglas distintas), por lo que la comparación entre columnas no es estricta. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de ningún benchmark generalista para este modelo, ni tasas de victoria frente a oponentes.

## Requisitos de hardware

- VRAM estimada para inferencia: 340 MB aproximados en float32 para los 85,2 M de parámetros, más las activaciones del contexto de 512 tokens y la caché KV de 11 capas y 12 cabezas; el autor no publica cifras exactas de pico de memoria.
- GPU recomendadas: Apple M3 Ultra (configuración usada por el autor para el entrenamiento en `metal-f32`), GPUs NVIDIA con Tensor Cores CUDA para el flujo de herramienta `sel2metal`. No hay binarios publicados para otros backends.
- GPU de consumo: el tamaño de parámetros cabe holgadamente en cualquier GPU de consumo (RTX 4090, RTX 3060, incluso GPUs integradas), pero la disponibilidad real de kernels depende del runtime `kindera` y de WebGPU, no de servidores de inferencia estándar.
- Opciones de despliegue: motor WebGPU del juego Hair Trigger en el navegador (cargando `hair_trigger_lily_85m.npz` o seleccionándolo en el menú de ajustes) y el servidor Python del proyecto, que es el único donde la ruta de visión queda activa sin el bug del motor web. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no publicarse pesos en safetensors ni GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tjamescouch/hair-trigger-lily-85m` | 85,2 M | 512 tokens | 100 % órdenes válidas, 85,4 % de acuerdo con la referencia en 144 estados | CC-BY-SA-4.0 | Hugging Face (.npz, float32) |
| `tjamescouch/kindera-lily-84m` | ~84 M (Gen-1/Gen-2) | No disponible | Orientado a conversación general; no comparable en la tarea del juego | No disponible | Hugging Face |
| Checkpoint base Gen-3 85M Lily (`zigzag little 85M`) | 85,2 M | No disponible | Inglés general; sin ajuste al juego | No disponible | Referenciado como base del ajuste |

No se dispone de modelos comparables de terceros en el mismo nicho (agente textual para un juego de estrategia por turnos de código abierto), por lo que la comparación relevante es interna al propio proyecto `kindera`.

## Limitaciones y advertencias

- Imita al jugador de referencia, no lo supera: el 85,4 % de acuerdo es un techo del método de ajuste supervisado, no una tasa de victoria. No se ha medido la tasa de victoria frente a ningún oponente.
- La evaluación de 144 estados USA la misma política escrita a mano que etiqueta el entrenamiento, por lo que mide imitación, no calidad estratégica.
- Acoplamiento fuerte a la versión de reglas: el formato del prompt y la lista de órdenes están fijados por el reglamento; cualquier cambio de reglas obliga a regenerar datos y reentrenar.
- Ya no es un modelo de conversación: la capacidad de diálogo general no se evaluó tras el ajuste fino y probablemente haya empeorado; el autor remite a `tjamescouch/kindera-lily-84m` para uso conversacional.
- Visión no entrenada y sin efecto demostrado; en el motor del navegador el vector ocular nunca se incorpora a la entrada del modelo y la actualización del adaptador corre sobre una copia del motor en el hilo principal en lugar del worker con los pesos vivos.
- Idioma único: inglés; cualquier prompt fuera de ese idioma y del formato del juego degrada la salida.
- Riesgo de alucinación acotado por la lista cerrada de órdenes (el 100 % de las salidas parsean), pero la razón puede citar cifras incorrectas del estado al entrenarse solo con supervisión de la orden y la frase.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero obliga a atribución y a compartir derivados bajo la misma licencia, lo que puede ser incompatible con productos propietarios cerrados.
- Sesgos del dataset de simulación: la mezcla de jugadores escritos a mano, aleatorios y de disparo constante condiciona la distribución de posiciones vistas; la etiqueta única de referencia introduce el sesgo de esa política concreta.
- El repositorio pesa 1,0 GB para un modelo de 85 M en float32, de modo que el artefacto de descarga es desproporcionado si solo se quiere el checkpoint final.

## Enlaces

- Hugging Face: https://huggingface.co/tjamescouch/hair-trigger-lily-85m
- Juego Hair Trigger (demostración en navegador): https://tjamescouch.github.io/hair-trigger/
- Modelo hermano conversacional: https://huggingface.co/tjamescouch/kindera-lily-84m
- Repositorio del juego y del pipeline de entrenamiento: `src/training/` del repositorio de Hair Trigger del autor (referenciado en la model card; no se proporciona URL directa)
- Datos de evaluación: `eval_heldout_144.json` incluido en el repositorio de Hugging Face
- Commit de la versión actual: `b54091a` (v4, `sft_85m_a`)
