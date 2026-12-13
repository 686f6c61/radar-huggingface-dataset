# Secnd-AI/ren

## Resumen

Ren es un modelo de clasificación selectiva (selective classification) desarrollado por Secnd-AI, diseñado para decidir entre un conjunto de opciones a partir de un mensaje y del historial de decisiones previas de una persona. La versión publicada en este repositorio, ren-oss v1.1.0, es una versión archivada: ya no se desarrolla ni se sirve. El modelo actual de la empresa es ren-1.1.2, accesible únicamente a través de su API y con pesos restringidos.

El modelo se apoya en un encoder Ettin de 400M parámetros (jhu-clsp/ettin-encoder-400m) como lector, junto con un encoder MiniLM de 22,7M parámetros para generar vectores de recuperación y una cabeza clasificadora por negocio. La innovación principal es el enfoque de "entrenar una vez": en lugar de reentrenar por cliente, cada nuevo negocio aporta su historial de decisiones y el modelo puntúa las opciones candidatas. Un umbral de confianza y una cota inferior de Clopper-Pearson determinan si la respuesta puede ser automática o debe derivarse a una persona.

El modelo es relevante para quienes investigan sistemas de clasificación con human-in-the-loop y calibración estadística rigurosa, aunque su alcance es limitado: solo inglés, tareas de decisión tipadas y un rendimiento que no supera a alternativas más simples en varios escenarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (Ettin 400M como lector; MiniLM como encoder de recuperación; cabeza clasificadora por negocio) |
| Parametros totales | 22.713.216 (cifra del repositorio raíz, correspondiente al encoder MiniLM); el lector Ettin de 400M se distribuye en el subdirectorio `reader/` |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés únicamente |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El sistema combina dos componentes: un lector basado en el encoder Ettin de 400M parámetros (`ic-ettin-400m-s6000-near-wide-fine-seed1`), que elige entre hasta 128 opciones a partir del historial de una persona, y un encoder MiniLM de 22,7M parámetros que genera vectores de recuperación y alimenta una cabeza clasificadora por negocio. La recuperación de los k vecinos más cercanos (8 o 32) se usa para aportar contexto al lector.

El entrenamiento parte de los pesos base de Ettin (licencia MIT) y se afina sobre un conjunto de datos compuesto por TOPv2, CLINC150, MASSIVE (inglés), Snips, GoEmotions, Bitext customer support, DBpedia-14, Civil Comments, PAWS, SMS Spam, SQuAD y WANLI. Las filas de tareas de aplicación escritas y 23 taxonomías fueron generadas y etiquetadas por un modelo profesor, lo que introduce el estilo de ese modelo en los datos. Se excluyeron explícitamente todos los textos de MTOP y BANKING77, las filas de calibración y test, texto real de clientes, ATIS y un espejo de FEVER. La calibración se realiza sobre filas retenidas para fijar la temperatura, el umbral de confianza y el suelo de soporte; una cota inferior de Clopper-Pearson decide si una respuesta puede ser automática.

## Capacidades

- Clasificación selectiva entre hasta 128 opciones a partir de un mensaje y del historial de decisiones previas de una persona.
- Puntuación de opciones candidatas con recuperación de los k vecinos más cercanos (8 o 32) del historial.
- Decisión automática o derivación a una persona según un umbral de confianza calibrado y una cota inferior estadística.
- Clasificación de decisiones tipadas (anuncios, bandeja de entrada, cuentas) mediante el componente `tuned/`.
- Generación de vectores de recuperación y clasificación por negocio mediante el encoder MiniLM.
- Capacidades multilingües: no disponibles (solo inglés).
- Soporte de tool calling, agentes, visión o audio: no disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo puntúa las categorías candidatas a partir del mensaje y del historial de decisiones previas del equipo, derivando a una persona los casos que no superan el umbral de confianza.
- Clasificación de correo entrante en una bandeja compartida: el componente `tuned/` asigna decisiones tipadas de bandeja de entrada, con derivación humana cuando la cota de Clopper-Pearson no certifica la respuesta automática.
- Moderación de comentarios: uso del encoder MiniLM y la cabeza por negocio para clasificar comentarios según taxonomías predefinidas, con revisión humana en los casos ambiguos.
- Triaje de decisiones publicitarias: el componente `tuned/` clasifica decisiones de anuncios, aunque es el área más débil según la model card (70,3% de acuerdo con un panel de tres modelos).
- Sistemas de human-in-the-loop en producción: el modelo está diseñado para certificar cobertura automática solo cuando la evidencia estadística lo permite, lo que lo hace adecuado para flujos donde los errores tienen coste.
- Investigación en calibración y clasificación selectiva: el modelo y sus resultados publicados sirven como referencia reproducible para estudiar cotas de confianza y derivación humana.
- Clasificación de intenciones en asistentes conversacionales: con historial de etiquetas, el lector alcanza el 92,45% en MTOP con todas las etiquetas, adecuado para dominios con historial abundante.

## Benchmarks y rendimiento

Resultados de ren-oss v1.1.0 sobre conjuntos de test oficiales fijos, medidos con los pesos exactos de este repositorio:

| Conjunto | Sin ejemplos | 8 vecinos | 32 vecinos |
|---|---:|---:|---:|
| MTOP | 75,99% | 92,38% | 93,59% |
| BANKING77 | 68,99% | 89,90% | 86,23% |

Lector frente a cabeza logística sobre los mismos vectores de recuperación:

| Historial | MTOP lector | MTOP cabeza | BANKING77 lector | BANKING77 cabeza |
|---|---:|---:|---:|---:|
| 200 etiquetas | 82,51% | 69,54% | 75,39% | 54,16% |
| 1.000 etiquetas | 88,12% | 80,46% | 82,60% | 85,32% |
| Todas las etiquetas | 92,45% | 93,00% | 89,87% | 92,50% |

Respuesta automática en las 4.386 filas de test de MTOP:

| Ejemplos | Respondidas solas | Aceptadas | Errores | Precisión | Límite inferior 95% |
|---:|---:|---:|---:|---:|---:|
| 0 | 0% | 0 | 0 | n/a | n/a |
| 8 | 21,04% | 923 | 1 | 99,89% | 99,40% |
| 32 | 14,46% | 634 | 1 | 99,84% | 99,12% |

El componente `tuned/` sobre 342 y 338 tareas escritas nuevas: 84,8% de acuerdo con un panel de tres modelos y 76,0% con un modelo profesor 1.3, frente a 44,4% y 49,7% de elegir siempre la respuesta más común. Las decisiones de anuncios son las más débiles (70,3% y 54,3%). Sobre el benchmark fijo de 2.000 decisiones tipadas, antes del ajuste de aplicación, el mismo lector obtiene 79,70%.

Rendimiento de servicio: una NVIDIA A10G por HTTP, 17,5 s de arranque en frío, 3,68 peticiones por segundo con cuatro clientes (unos 272 ms por petición), aproximadamente 0,08 USD de GPU por cada 1.000 decisiones saturado. Cuatro CPUs: 2,2 s de p95 por petición con 8 vecinos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el lector Ettin de 400M y el encoder MiniLM de 22,7M son modelos pequeños que caben holgadamente en GPU de consumo.
- GPU recomendadas: NVIDIA A10G según la medición publicada; cualquier GPU con al menos 8 GB de VRAM debería ser suficiente para el lector de 400M en precisión completa.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, aunque no se publican mediciones específicas.
- Opciones de despliegue: el repositorio usa sentence-transformers; la model card menciona compatibilidad con text-embeddings-inference y endpoints. No se documentan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: 272 ms por petición en A10G con cuatro clientes (3,68 req/s); 2,2 s de p95 en cuatro CPUs con 8 vecinos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Secnd-AI/ren (v1.1.0) | 22,7M + lector 400M | No disponible | Clasificación selectiva con calibración | CC BY-SA 4.0 | Archivado, pesos públicos |
| Secnd-AI/ren-1.1.2 | No disponible | No disponible | Versión actual del mismo sistema | No disponible | Repositorio restringido, solo API |
| Cabeza logística sobre vectores de recuperación | No aplica | No aplica | Clasificación supervisada simple | No aplica | Referencia interna de la model card |

La model card indica que, con miles de etiquetas, una cabeza logística sobre los vectores de recuperación supera al lector, y que en BANKING77 sin ejemplos un modelo de decisión tipada publicado obtiene mejores resultados. No se proporcionan datos de otros modelos comparables externos.

## Limitaciones y advertencias

- Una sola semilla: la cobertura certificada varió 19 puntos entre dos semillas de un pool anterior; con esta semilla, una segunda puntúa 0,55 puntos más en MTOP y 0,72 en BANKING77 con 8 vecinos. Debe reportarse un rango, nunca el mejor resultado aislado.
- La certificación de respuesta automática solo cubre el historial completo de MTOP; otro negocio debe ganarse su propia certificación con decisiones revisadas.
- Con la opción correcta ausente, el suelo de soporte no alcanzó el objetivo de como máximo 1 aceptación errónea por 500 (se registraron 2).
- BANKING77 certifica cero al nivel del 99%, incluso tras una auditoría de sus etiquetas de calibración.
- Sin ejemplos en BANKING77, el modelo no lidera frente a un modelo de decisión tipada publicado.
- Con miles de etiquetas, una cabeza logística sobre los vectores de recuperación supera al lector.
- Las filas de entrenamiento escritas provienen de un único modelo profesor y arrastran su estilo.
- Los números de benchmark no garantizan el comportamiento en un negocio nuevo o con tráfico futuro.
- Solo inglés; sin soporte multilingüe.
- Licencia CC BY-SA 4.0: permite uso comercial con atribución y compartir bajo la misma licencia.
- Versión archivada: no recibe desarrollo ni servicio; la versión actual (ren-1.1.2) no tiene pesos públicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Secnd-AI/ren
- Repositorio de la versión actual (restringido): https://huggingface.co/Secnd-AI/ren-1.1.2
- Código y configuración (archivado): https://github.com/Secnd-AI/ren-OSS
- Resultados de investigación actuales: https://secndai.com/research
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-400m
- Versión anterior v1.0.0: https://huggingface.co/Secnd-AI/ren/blob/v1.0.0/README.md
