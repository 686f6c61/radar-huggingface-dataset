# nexiloopofficial/nexi-s1

## Resumen

NEXI-S1 es un modelo de decisión de muy pequeño tamaño (1,14 millones de parámetros) desarrollado por nexiloopofficial, diseñado específicamente como capa de decisión para agentes de uso de ordenador y navegador (computer-use / browser-use). Recibe un objetivo, el historial de pasos y los candidatos tipados de interfaz de una página (botones, campos de entrada, enlaces con sus acciones asociadas) y devuelve o bien el candidato correcto o bien una abstención explícita.

Su propuesta es sustituir las llamadas a LLM completas que habitualmente se usan como capa de decisión en pilas de agentes (que cuestan segundos y requieren red) por un scorer local de atención sobre opciones que se ejecuta en CPU en aproximadamente 300 ms por decisión con unos 200 MB de RAM. La propiedad diferencial es la abstención condicionada a los candidatos: la cabeza de abstención ve tanto el objetivo como el conjunto de candidatos, de modo que puede declarar que nada en la página sirve al objetivo, algo crítico para el control autónomo de interfaz.

El repositorio incluye los pesos (`s1_v1.pt`), la arquitectura (`model.py`), el generador de datos de entrenamiento (`data.py`) y el entrenador (`train.py`). Se publica bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Scorer de atención sobre opciones (option-attention scorer) con codificador sin posiciones (positionless encoder) |
| Parámetros totales | 1,14 millones (1.14M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en `s1_v1.pt`; no se documentan formatos cuantizados) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`s1_v1.pt`) |

## Arquitectura y entrenamiento

El modelo es un scorer de atención sobre opciones de 1,14M de parámetros. Dado un objetivo, un historial de pasos y una lista de candidatos de interfaz tipados (botones, inputs, enlaces con sus acciones), puntúa cada candidato y decide entre seleccionar uno o abstenerse. La cabeza de abstención está condicionada tanto al objetivo como a los candidatos, lo que permite la abstención consciente del contexto de la página. El codificador es sin posiciones: empareja por contenido de tokens, no por orden de palabras, lo que constituye una limitación explícita reconocida por el autor.

El entrenamiento se realizó sobre datos de episodios sintéticos generados por `data.py`, con el entrenador incluido en `train.py`. No se documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. No se mencionan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Selección de candidatos de interfaz: elige el elemento correcto (botón, campo, enlace) entre los candidatos tipados de una página dado un objetivo y el historial de pasos.
- Abstención condicionada a candidatos: puede declarar que ningún candidato de la página sirve al objetivo, propiedad de seguridad para control autónomo de UI.
- Decisión local de baja latencia: aproximadamente 300 ms por decisión en CPU, con unos 200 MB de RAM.
- Integración en bucles de agente: pensado como capa de decisión dentro de un driver de agente de navegador (NEXI-CUA).
- No se documentan capacidades de generación de texto libre, razonamiento general, código, matemáticas, visión, audio, tool calling genérico, agentes multi-paso autónomos ni multilingüismo más allá de su función de scoring.

## Casos de uso

- Automatización de formularios web: el modelo recibe el objetivo (por ejemplo, rellenar origen y destino de un vuelo) y los campos tipados de la página, y selecciona secuencialmente cada campo correcto; su latencia de ~300 ms en CPU permite bucles de decisión rápidos sin coste de red.
- Control de interfaz con puerta de seguridad: en flujos con pasos sensibles (pago, datos de tarjeta), la cabeza de abstención puede vetar el avance cuando ningún candidato sirve al objetivo, como se documenta en la prueba de reserva de vuelo Melbourne-Delhi donde el agente se detuvo en el paso de tarjeta sin escribir nada.
- Agentes de navegador en local sin GPU: al ejecutarse en CPU con ~200 MB de RAM, es adecuado para entornos de escritorio o contenedores sin acelerador, reduciendo el coste frente a llamadas a LLM por cada decisión.
- Capa de decisión en pilas multi-agente: el driver NEXI-CUA lo integra como capa de decisión dentro de un controlador de navegador multi-agente con puertas de seguridad.
- Evaluación de políticas de abstención: su métrica de calibración (ECE 0.023 en su distribución sintética) lo hace útil para estudiar cuándo un agente debe detenerse en lugar de actuar.
- Prototipado de agentes computer-use: al incluir arquitectura, generador de datos y entrenador en el repositorio, permite reproducir y adaptar el pipeline de entrenamiento a dominios propios.
- Filtrado de candidatos en pipelines de automatización de pruebas: puede puntuar elementos de UI para seleccionar el control objetivo en scripts de prueba de interfaz.

## Benchmarks y rendimiento

| Métrica | Resultado | Condición |
|---|---|---|
| Precisión de elección (held-out) | 100% | Sobre su propia distribución sintética |
| Precisión de abstención | 1.0 | Sobre su propia distribución sintética |
| Recall de abstención | 1.0 | Sobre su propia distribución sintética |
| ECE | 0.023 | Sobre su propia distribución sintética |
| NEXI-CUA bench (downstream) | 75% vs 67% baseline de solapamiento de cadenas | Comparativa downstream |
| Prueba de navegador en vivo v12 | FULL PASS | Cadena completa de reserva Melbourne-Delhi, con veto en el paso de tarjeta |

El autor advierte explícitamente de que las métricas de elección y abstención se midieron sobre su propia distribución sintética y que los DOM reales son más ruidosos.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: unos 200 MB de RAM en CPU; no requiere GPU.
- GPU recomendadas: no aplica; el modelo está diseñado para ejecutarse en CPU (medido en una máquina de 8 vCPU).
- Cabe en GPU consumer: sí, aunque su diseño objetivo es CPU; cualquier GPU consumer podría alojarlo por su tamaño de 1,14M de parámetros.
- Opciones de despliegue: ejecución directa con PyTorch usando `model.py` y `s1_v1.pt`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: aproximadamente 300 ms por decisión en CPU (8 vCPU).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El autor compara el modelo con un baseline de solapamiento de cadenas (string-overlap baseline) en el NEXI-CUA bench (75% frente a 67%), pero no con otros modelos publicados.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NEXI-S1 | 1,14M | No disponible | 75% en NEXI-CUA bench; 100% en distribución sintética | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenado sobre datos de episodios sintéticos: la generalización a sitios web reales es trabajo abierto según el propio autor, y los DOM reales son más ruidosos que la distribución de entrenamiento.
- Codificador sin posiciones: empareja por contenido de tokens, no por orden de palabras, lo que puede afectar a la interpretación de objetivos o historiales con dependencias de orden.
- Métricas de elección y abstención (100%, 1.0/1.0, ECE 0.023) medidas únicamente sobre su distribución sintética; no deben extrapolarse a producción sin validación propia.
- No es un LLM general: no genera texto libre ni razona fuera de la tarea de scoring de candidatos; su uso está restringido a capas de decisión sobre opciones tipadas.
- Longitud de contexto e idiomas soportados no documentados: no hay garantía de comportamiento con historiales largos ni con contenido en idiomas distintos de los usados en los datos sintéticos.
- Riesgo en control autónomo de UI: aunque la abstención condicionada a candidatos es una propiedad de seguridad, la precisión de esa abstención en dominios reales no está verificada más allá de las pruebas documentadas.
- Licencia Apache 2.0: permite uso comercial, pero el repositorio no documenta garantías ni soporte.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; tamaño del repo 0.0 GB según la ficha de Hugging Face, lo que puede indicar que los artefactos no están completamente subidos o que la métrica no se ha actualizado.

## Enlaces

- Hugging Face: https://huggingface.co/nexiloopofficial/nexi-s1
- Driver NEXI-CUA (GitHub): https://github.com/PupppyLoverr/NEXI-Models-Drivers/tree/main/nexi-cua
- BENCHMARKS.md del driver (referenciado en la model card): https://github.com/PupppyLoverr/NEXI-Models-Drivers/tree/main/nexi-cua (ruta BENCHMARKS.md dentro del repositorio)
