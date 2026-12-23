# SixOpen/HARE

## Resumen

HARE (Hybrid Attention Recurrence Embeddings) es una familia de modelos de embeddings de texto y multimodalidad con estado, desarrollada por SixOpen. Se construye sobre el backbone `Alibaba-NLP/gte-modernbert-base` y anade, en paralelo a cada una de las 22 capas de atencion (14 de ventana deslizante y 8 globales), una rama recurrente de regla delta con compuerta generalizada de Householder. El objetivo es resolver un problema estructural de los modelos de embeddings convencionales: al ser sin estado, anadir contenido nuevo a un flujo activo obliga a recodificar todo el contexto previo.

La innovacion clave es que cada flujo activo mantiene un estado recurrente de tamano fijo (1,48 MB en BF16 serializado y 2,92 MB en FP32 en tiempo de ejecucion para Text HARE; 1,60 MB y 3,17 MB respectivamente para HARE-Omni), lo que permite codificacion incremental en pasadas secuenciales de chunk en orden O(N). Ese estado se puede guardar, transferir, bifurcar entre continuaciones candidatas o fusionar entre historias en un fichero `.hare` portable.

El modelo tiene 192,7 millones de parametros en su variante de texto, con proyeccion Matryoshka de 128 dimensiones y un `SaliencePooler` opcional para puntuacion de un solo vector a nivel de chunk. Es relevante ahora porque habilita busqueda semantica incremental sobre texto en streaming, sesiones de programacion, video y audio antes de que terminen las descargas, y memoria persistente para agentes de uso de ordenador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid Attention Recurrence: backbone ModernBERT (14 capas de atencion de ventana deslizante + 8 globales) con rama paralela de regla delta con compuerta generalizada de Householder en las 22 capas |
| Parametros totales | 192,7 millones (Text HARE) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; evaluado en bloques de streaming de 256 tokens con separaciones de entidad de hasta 4096 tokens y late chunking sobre documento completo |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible de forma explicita; repo de transformers de 1,6 GB con `custom_code` |

## Arquitectura y entrenamiento

HARE conserva todas las capas de atencion local de ventana deslizante y global del backbone `Alibaba-NLP/gte-modernbert-base` y anade junto a cada una una rama paralela de recurrencia de regla delta con compuerta generalizada de Householder. La rama tiene 8 cabezas de 64 dimensiones con inicializacion de cabeza de decaimiento lento. Dentro de cada chunk, el estado saliente se actualiza con los valores de los tokens actuales, mientras que el residual que se suma al transformer lee unicamente del estado entrante de los chunks previos (fijando los valores actuales a `v = 0` durante la lectura). Cuando `past_state=None`, esa lectura es cero pero el estado saliente se sigue cacheando, lo que preserva el comportamiento del backbone preentrenado en entradas aisladas y condiciona los chunks de continuacion a lo largo de flujos largos.

El modelo incorpora ademas una proyeccion Matryoshka de 128 dimensiones para interaccion tardia compacta y un `SaliencePooler` opcional para puntuacion de un solo vector a nivel de chunk. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La model card menciona tambien una variante HARE-Omni de caracter multimodal, pero no detalla su arquitectura ni su proceso de entrenamiento.

## Capacidades

- Generacion de embeddings de texto para recuperacion y busqueda semantica.
- Codificacion incremental con estado recurrente de tamano fijo por flujo activo, sin recodificar el prefijo.
- Persistencia del estado en ficheros `.hare` portables: guardar, transferir, bifurcar entre continuaciones candidatas, fusionar entre historias y suprimir selectivamente.
- Recuperacion causal en streaming sobre documentos largos evaluada con nDCG@10.
- Late chunking offline sobre documento completo.
- Capacidades multimodales en la variante HARE-Omni: indexacion de video H.264 + AAC en fMP4 y flujos de audio, con transferencia cross-modal de descripciones de texto a video silencioso.
- Indexacion progresiva de texto y video en paquetes conforme llegan, permitiendo detener la descarga en cuanto se encuentra una coincidencia.
- Proyeccion Matryoshka de 128 dimensiones para representaciones compactas.
- Puntuacion de un solo vector por chunk mediante `SaliencePooler`.
- Deteccion de cambios en embeddings para saltar llamadas redundantes a VLM en fotogramas inactivos (caso de uso de agentes de uso de ordenador).
- No se documenta soporte de tool calling, function calling ni modo de razonamiento.

## Casos de uso

- Percepcion continua y memoria para agentes de uso de ordenador: HARE se coloca delante de modelos frontera abiertos o cerrados sobre flujos continuos de video de escritorio y voz, saltando llamadas redundantes a VLM en fotogramas inactivos mediante compuerta de cambio de embedding y recordando estado de UI fuera de pantalla de fases anteriores de la sesion sin recodificar historiales crecientes de capturas.
- Memoria de agentes de programacion multi-turno y bifurcacion especulativa: transporta el historial de depuracion entre turnos con una aceleracion de 41,8x en el turno final a 16K tokens frente a replay completo del prefijo en SWE-bench, y bifurca un unico estado de prefijo entre 50 parches candidatos con una aceleracion de 55,6x sin recodificar la conversacion compartida.
- Busqueda progresiva antes de que terminen las descargas: indexa piezas de texto secuenciales o fuera de orden y flujos de bytes parciales de video H.264 + AAC en fMP4 conforme llegan los paquetes, permitiendo al cliente dejar de descargar en cuanto encuentra una coincidencia sin almacenar ficheros completos.
- Ficheros de estado `.hare` portables: comprime el historial del flujo en un estado BF16 de tamano fijo que se transfiere sin el texto crudo del prefijo, se fusiona entre historias, se suprime selectivamente o se transporta de forma cross-modal desde descripciones de texto a flujos de video silencioso.
- Recuperacion causal en streaming sobre documentos largos: con `stream_carry` y pooling por media alcanza 85,98 de macro media y 79,68 en separacion D=4096, superando el late chunking offline completo sobre GTE-ModernBERT-base (80,72) sin recodificar chunks previos.
- Busqueda semantica sobre sesiones de codificacion: al mantener el estado recurrente de la sesion, permite consultar decisiones y contexto de turnos anteriores sin reindexar el historial completo en cada nueva interaccion.
- Indexacion de bibliotecas de audio y video locales: permite emparejar comandos de voz con medios locales y buscar en flujos de audio y video conforme se procesan.

## Benchmarks y rendimiento

Recuperacion causal en streaming (460 documentos largos, chunks de 256 tokens, nDCG@10):

| Metodo | Protocolo | Wiki Anaphora | SummScreenFD | GovReport | Qasper | Macro Avg | D=4096 Avg |
|---|---|---:|---:|---:|---:|---:|---:|
| GTE-ModernBERT-base (`overlap64`) | Online stream | 82,51 | 66,22 | 91,88 | 70,36 | 77,74 | -- |
| HARE (`reset`, sin estado) | Online stream | 84,85 | 69,47 | 93,09 | 65,55 | 78,24 | 70,59 |
| HARE (estado barajado) | Control de estado | 84,54 | 69,20 | 93,70 | 66,01 | 78,36 | 70,72 |
| HARE (`overlap64`) | Online stream | 86,72 | 72,21 | 94,14 | 70,43 | 80,88 | 73,46 |
| HARE (`stream_carry`, mean pool) | Online stream | 92,52 | 79,46 | 95,90 | 76,04 | 85,98 | 79,68 |
| HARE (`stream_carry`, salience pool) | Online stream | 92,15 | 78,48 | 95,54 | 74,41 | 85,15 | 79,23 |
| GTE-ModernBERT-base (late chunking offline) | Documento completo offline | 86,44 | 72,34 | 95,89 | 68,20 | 80,72 | -- |
| HARE (late chunking offline) | Documento completo offline | 94,00 | 96,80 | 98,82 | 90,58 | 95,05 | 93,85 |

La variante online `HARE (stream_carry)` lidera todas las lineas base de streaming en los cuatro benchmarks: +7,74 de macro media y +9,09 a D=4096 sobre `reset` sin estado, y +5,10 de macro media sobre `overlap64`. Supera ademas el late chunking offline completo sobre GTE-ModernBERT-base (85,98 frente a 80,72) sin recodificar chunks previos. La model card menciona una evaluacion adicional sobre TimeQA-Stream (N=120 pares de entidades retenidas) con indexacion de un solo vector independiente de la consulta, intercambio contrafactual de actualizaciones y 240 (dato truncado en la informacion disponible); no se dispone de la tabla completa de resultados de esa evaluacion.

## Requisitos de hardware

- El modelo tiene 192,7 millones de parametros y el repo ocupa 1,6 GB, por lo que cabe con holgura en GPUs de consumo.
- VRAM estimada para inferencia: no disponible de forma explicita; por tamano de parametros, la inferencia en BF16 requiere aproximadamente 0,4 GB de pesos, mas el estado recurrente de 2,92 MB en FP32 por flujo activo.
- GPUs recomendadas: no se especifican en la informacion disponible; por tamano, cualquier GPU consumer con al menos 4-8 GB de VRAM deberia ser suficiente.
- Estado recurrente por flujo activo: 1,48 MB serializado en BF16 y 2,92 MB en FP32 para Text HARE; 1,60 MB en BF16 y 3,17 MB en FP32 para HARE-Omni.
- Opciones de despliegue: libreria `transformers` con `custom_code`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma absoluta; la model card reporta aceleraciones relativas de 41,8x en el turno final a 16K tokens frente a replay completo del prefijo en SWE-bench y 55,6x al bifurcar un prefijo entre 50 parches candidatos.
- Complejidad de codificacion incremental: O(N) en pasadas secuenciales de chunk.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HARE (Text) | 192,7 M | No disponible; evaluado hasta 4096 tokens de separacion | Embeddings con estado recurrente sobre ModernBERT | Apache 2.0 | Hugging Face (`SixOpen/HARE`) |
| GTE-ModernBERT-base | No disponible en la informacion | No disponible | Embeddings sin estado con atencion de ventana deslizante y global | No disponible en la informacion | Hugging Face (`Alibaba-NLP/gte-modernbert-base`) |
| HARE-Omni | No disponible | No disponible | Variante multimodal de HARE | Apache 2.0 | Hugging Face (`SixOpen/HARE-Omni`) |

Frente a GTE-ModernBERT-base, del que HARE hereda el backbone, la diferencia medible esta en la recuperacion en streaming: 85,98 de macro media frente a 77,74 con `overlap64`, y 95,05 frente a 80,72 en late chunking offline. No se dispone de comparativas con otros modelos de embeddings de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no hay soporte multilingue documentado.
- La evaluacion de recuperacion en streaming se realiza con chunks de 256 tokens y separaciones de hasta 4096 tokens; el comportamiento mas alla de ese rango no esta documentado.
- La rama recurrente anade estado que debe gestionarse con cuidado: la model card incluye un control con estado barajado (78,36 de macro media) que muestra que un estado incorrecto degrada el rendimiento respecto a `stream_carry` (85,98), aunque sigue por encima de `reset` (78,24).
- Los ficheros `.hare` comprimen el historial del flujo en un estado de tamano fijo; la perdida de informacion asociada a esa compresion no esta cuantificada en la informacion disponible.
- El modelo usa `custom_code`, lo que implica ejecutar codigo remoto al cargarlo con `transformers` y complica su integracion en frameworks de despliegue estandar.
- No se documentan sesgos conocidos, tasas de alucinacion ni restricciones adicionales de licencia; la licencia Apache 2.0 permite uso comercial.
- La variante HARE-Omni no tiene especificaciones tecnicas detalladas en la informacion disponible.
- El modelo es de extraccion de caracteristicas (embeddings), no de generacion de texto; no debe usarse como modelo conversacional.

## Enlaces

- Hugging Face: https://huggingface.co/SixOpen/HARE
- Demo en Spaces: https://huggingface.co/spaces/SixOpen/HARE
- Demo HARE-Omni en Spaces: https://huggingface.co/spaces/SixOpen/HARE-Omni
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-modernbert-base
- Video de presentacion: https://huggingface.co/SixOpen/HARE/resolve/main/assets/hare_showcase.mp4
