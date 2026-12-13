# rao-studios/braid-commons-mamba3-444m

## Resumen

braid-commons-mamba3-444m es el "commons" pequeño del proyecto Braid de Rao Studios: un modelo de lenguaje de 444,2 millones de parámetros construido sobre los pesos de state-spaces/mamba3-mimo-444m, un Mamba-3 MIMO publicado por los autores de Mamba. Rao Studios no entrena ni modifica estos pesos: los reempaqueta en safetensors en F32 y los publica como base congelada sobre la que se montan los "Threads", deltas entrenados por terceros sobre corpus propios que se insertan delante de la cola del commons.

La propuesta es de procedencia: en cada token, una capa de sincronización pondera cada Thread según su ganancia reciente sobre el commons y mezcla las distribuciones, de modo que la probabilidad de cada token se reparte exactamente entre las hebras y la parte de cada Thread queda citada a su propio texto. El registro de sesión es el artefacto verificable: pesos, probabilidades y cuotas se recalculan a partir de él.

Es relevante ahora porque ofrece una alternativa a los transformers con atención para flujos con trazabilidad estricta: sin atención ni caché KV, con contexto de entrenamiento de 2.048 tokens y pensado para Macs donde el hermano de 1,5B no encaja. No es un modelo de chat ni está ajustado a instrucciones; su utilidad aparece al integrarlo con el runtime Braid.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba-3 MIMO (SSM puro, sin atención), 24 capas de anchura 1.024 |
| Parametros totales | 444.195.328 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en F32) |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0-and-llama3.1 (other) |
| Formato de pesos | safetensors (nombres `mamba_ssm` del checkpoint original) |

## Arquitectura y entrenamiento

Cada una de las 24 capas combina un mezclador Mamba-3 MIMO (32 cabezas de 64, estado 128, un grupo, rango 4, 32 ángulos rotatorios) con un MLP con compuerta de 1.792, ambos con RMSNorm. No hay atención ni caché KV, y los embeddings están atados: la matriz de embedding lee los tokens y también los puntúa a la salida. El vocabulario es de 128.256 tokens con el tokenizador de Llama 3.1 y cada flujo abre con BOS 128000. La activación de A es de cola pesada (`braid_a_activation` en `config.json`), elegida por Rao Studios tras una lectura sobre 4.755 tokens de 24 documentos que dio 3,8746 nats por token frente a 3,9325 con softplus, con la variante de cola pesada mejor en 23 de los 24 documentos.

El entrenamiento es el del checkpoint upstream: 100.000 millones de tokens de FineWeb-Edu con contexto de 2.048. Rao Studios no entrenó el commons; solo lo reempaquetó (BF16 ensanchado exactamente a F32) y fijó la partición en el corte 12. La cabeza de un Thread (bloques 0..<12) suma 156,4M de parámetros y la cola del commons (bloques 12..<24, embedding de 131,3M y norma final) suma 287,8M. El paquete se identifica con hashes SHA-256 de NAME, SEAM (en el corte 12) y VOCABULARY, consultables con `braid pack show`.

## Capacidades

- Generación de texto autorregresiva en inglés sobre la base Mamba-3, sin atención.
- Modelo base sin ajuste a instrucciones: no responde preguntas por sí solo ni mantiene formato de chat.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa; la orquestación corresponde al runtime Braid y a los Threads.
- Capacidades multilingües: limitadas al inglés; no se declaran otros idiomas.
- Capacidad especial de procedencia: mezcla ponderada de hebras con reparto exacto de la probabilidad por token y citación al corpus de cada Thread.
- Sin modo thinking, visión ni audio.
- Inferencia sin caché KV, lo que simplifica el estado en flujos largos de generación.

## Casos de uso

- Asistencia sobre corpus propios con trazabilidad: se crea un Thread con `braid thread create` sobre un dataset o directorio concreto y el commons sirve la generación; cada fragmento de la respuesta queda citado al texto del Thread que lo aportó, lo que permite auditar la fuente.
- Despliegue en equipos Apple Silicon: con 444M de parámetros y un repo de 1,8 GB, es la opción del proyecto para Macs donde el commons de 1,5B no cabe; el commons se carga una vez y atiende a todos los Threads.
- Documentación técnica interna: un Thread entrenado sobre manuales o RFC de la organización responde con citas verificables, y el registro de sesión permite reconstruir pesos, probabilidades y cuotas de cada token.
- Cumplimiento y auditoría: al repartirse la probabilidad exactamente entre hebras y quedar el log como artefacto recomputable, encaja en entornos donde hay que demostrar qué texto sustentó cada salida.
- Investigación en SSM y procedencia: sirve como banco de pruebas pequeño para estudiar mezclas de distribuciones, ganancia por Thread y dinámicas de attach/detach a mitad de respuesta.
- Prototipado de asistentes de dominio sin reentrenar el modelo completo: cada equipo entrena solo su delta de 156,4M sobre su corpus, en lugar de ajustar los 444M completos.
- Generación de texto en pipelines con recursos limitados: al no requerir caché KV, el estado de inferencia es acotado y predecible en memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo recoge la lectura de pérdida de la activación de A (3,8746 nats por token con cola pesada frente a 3,9325 con softplus sobre 4.755 tokens de 24 documentos), que no es un benchmark estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: en F32, unos 1,8 GB de pesos; en BF16, en torno a 0,9 GB; una cuantización a 8 bits rondaría los 0,45 GB, aunque no se publican pesos cuantizados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de memoria para F32; no se requieren A100 ni H100.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares, y en Macs con memoria unificada, que es el objetivo declarado del modelo.
- Opciones de despliegue: el runtime Braid (`braid import`, `braid init`, `braid thread create`, `braid`); fuera de Braid no existe clase de transformers para Mamba-3 y hay que usar el checkpoint upstream con `mamba_ssm`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| braid-commons-mamba3-444m | 444,2M | 2.048 | Mamba-3 MIMO | apache-2.0-and-llama3.1 | Base congelada con procedencia por Thread |
| braid-commons-mamba3-1.5b | no disponible | no disponible | Mamba-3 | no disponible | Hermano mayor del mismo proyecto; los Threads no son intercambiables entre ambos |
| state-spaces/mamba3-mimo-444m | 444,2M | no disponible | Mamba-3 MIMO | no disponible | Checkpoint upstream; mismos pesos sin reempaquetar ni partición |

No se dispone de datos de benchmarks para establecer comparaciones de rendimiento con alternativas.

## Limitaciones y advertencias

- No es un modelo de chat ni está ajustado a instrucciones; no responde preguntas sobre un corpus por sí solo, eso corresponde a los Threads.
- Solo inglés; no se declaran capacidades en otros idiomas.
- Contexto de entrenamiento de 2.048 tokens, corto para conversaciones o documentos extensos.
- Riesgo de alucinación inherente a un modelo base; la citación por Thread mitiga pero no elimina el problema.
- Sesgos conocidos: no documentados en la información disponible; cabe esperar los de FineWeb-Edu.
- Licencia compuesta apache-2.0-and-llama3.1: los archivos del tokenizador son de Meta Llama 3.1 y arrastran sus condiciones; conviene revisar `LICENSE` antes de uso comercial.
- Un Thread solo carga detrás del commons para el que fue entrenado; no hay compatibilidad entre el commons de 444M y el de 1,5B.
- Fuera de Braid no hay soporte en transformers para Mamba-3; la integración requiere `mamba_ssm` o el runtime propio.
- El pin de la activación de A se tomó con una diferencia inferior al margen de la lectura, según reconoce el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rao-studios/braid-commons-mamba3-444m
- Modelo base: https://huggingface.co/state-spaces/mamba3-mimo-444m
- Repositorio Braid: https://github.com/rao-studios/Braid
- Commons hermano de 1,5B: https://huggingface.co/rao-studios/braid-commons-mamba3-1.5b
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper referenciado (arXiv 2603.15569): https://arxiv.org/abs/2603.15569
- Paper referenciado (arXiv 2510.13999): https://arxiv.org/abs/2510.13999
