# Superstar111/pi05-yam-sharpa-knot14-video1000-h50-6k

## Resumen

Este repositorio contiene un checkpoint de política robótica basada en π0.5 (pi05), el modelo vision-language-action (VLA) de Physical Intelligence, ajustado mediante el framework openpi. El autor, Superstar111, lo entrena para una tarea concreta: anudar un nudo corredizo (overhand knot) en una cuerda que descansa sobre una mesa, usando dos brazos YAM, cada uno equipado con una mano Sharpa Wave, sumando 56 articulaciones en total. La política recibe una única instrucción en lenguaje natural para todo el episodio y genera comandos de articulaciones a 10 Hz.

El modelo se ha entrenado y evaluado exclusivamente en simulación (MuJoCo-Warp), sin despliegue en robot real. El resultado reportado es de 0 nudos reales de 33 inicios evaluados, lo que lo convierte en un artefacto de investigación útil como referencia de fracaso y como ejemplo de pipeline de entrenamiento VLA, más que como política lista para producción. La relevancia actual reside en que documenta con detalle un flujo completo de fine-tuning de π0.5 con datos sintéticos generados por un agente autónomo.

El checkpoint corresponde al final del primer tramo de entrenamiento (6.000 pasos, con decaimiento de learning rate), parte de `pi05_base` y emplea un horizonte de acción de 50. El repositorio ocupa 12,4 GB e incluye pesos EMA, estadísticas de normalización y el registro del trabajo de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π0.5 (transformer multimodal con entrada de estado discreta y cabeza de acciones) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 512 tokens máximos para la entrada de estado discreta (no se especifica contexto de lenguaje) |
| Tipos de cuantización | no disponible (pesos en precisión de entrenamiento, sin variantes GGUF/cuánticas publicadas) |
| Idiomas soportados | no disponible (la instrucción de tarea está en inglés: "tie an overhand knot in the rope") |
| Licencia | no disponible (sujeta a los términos de openpi y de `pi05_base`) |
| Formato de pesos | parámetros openpi (formato propio de openpi, no safetensors ni GGUF estándar) |

## Arquitectura y entrenamiento

La base es π0.5 de Physical Intelligence, un modelo vision-language-action que combina un codificador visual y de lenguaje con una cabeza que emite secuencias de acciones. En esta configuración (`pi05_knot_h50`) se usa entrada de estado discreta de hasta 512 tokens, horizonte de acción de 50 a 10 Hz y anchura de acción de 56 (las proyecciones de acción del modelo base se ampliaron de 32 a 56 conservando sus valores). El entrenamiento emplea AdamW con recorte de gradiente a 1.0, EMA 0.999, aumento de imagen por defecto de openpi y batch de 64.

Los datos son 1.000 trayectorias simuladas exitosas: 300 generadas por un agente autónomo de código que construyó y ajustó un controlador a partir de una descripción de tarea de una frase, apoyándose en vídeos humanos de anudado; las otras 700 se recogieron después con el controlador final del agente desde nuevos inicios de cuerda y se aceptaron con la misma comprobación de nudo. Cada trayectoria se re-renderizó desde articulaciones y cuerda registradas, con trazado de rayos sobre fotografías de la mesa, en tres vistas (cámara de cabeza y una por muñeca), a 284 x 160 y JPEG calidad 95. En total, 892.265 filas de entrenamiento, cada una con un bloque de 50 filas de objetivos de articulaciones. El tramo documentado parte de `pi05_base`, dura 6.000 pasos con 4 GPU H200, learning rate coseno de 5e-5 a 5e-6 y 500 pasos de warm-up.

## Capacidades

- Generación de acciones de robot de alta dimensión: emite bloques de 50 filas de objetivos de articulaciones (56 articulaciones) a 10 Hz.
- Condicionamiento por instrucción en lenguaje natural: una única orden para todo el episodio ("tie an overhand knot in the rope").
- Percepción multimodal con tres vistas: cámara de cabeza y dos cámaras de muñeca, con imágenes de 284 x 160.
- Entrada de estado discreta de hasta 512 tokens.
- Control bimanual coordinado de dos brazos YAM con manos Sharpa Wave.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo de razonamiento explícito.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en manipulación diestra con cuerdas: sirve como punto de partida y referencia negativa para estudiar por qué una política VLA no logra cerrar el nudo en simulación.
- Reproducción de pipelines de fine-tuning de π0.5: el repositorio incluye `RUN_INFO.txt`, estadísticas de normalización y sumas SHA256, útiles para replicar el flujo de openpi con datos sintéticos.
- Generación de datos sintéticos con agentes autónomos: el método de 300 trayectorias iniciales más 700 adicionales valida un esquema de recolección automatizada que puede trasladarse a otras tareas.
- Evaluación de robustez ante nuevos inicios: el protocolo de 50 inicios de cuerda distintos de los de entrenamiento es reutilizable como banco de pruebas para políticas de manipulación.
- Estudio de representaciones visuales en VLA: las tres vistas renderizadas permiten analizar cómo influye la cámara de muñeca (no medida en robot real) en el comportamiento.
- Base para ajuste posterior: al partir de `pi05_base` y conservar el formato openpi, puede continuar entrenándose en nuevas tareas de anudado o manipulación de cuerdas.
- Docencia y divulgación: ejemplo completo y trazable de un experimento VLA con resultados honestos, útil para explicar limitaciones de la simulación a realidad.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Nudos reales en simulación | 0 de 33 inicios evaluados (17 de 50 no evaluados) |
| Protocolo | Bucle cerrado en MuJoCo-Warp, 50 inicios fijos, consulta cada 50 pasos, ejecución de las 50 filas predichas sin recorte, máximo 2.000 pasos (200 s) |
| Criterio de éxito | Nudo corredizo sostenido en los últimos 10 pasos, al menos 3 cruces vistos desde arriba, ninguna mano sujetando la cuerda al final y el inicio no era ya un nudo |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio pesa 12,4 GB, lo que da una cota inferior del orden de 12-16 GB en precisión de entrenamiento, sin contar activaciones ni el simulador.
- GPU de entrenamiento documentadas: 4 x H200 para 6.000 pasos con batch 64.
- GPU recomendadas para inferencia: no disponible; por tamaño, una GPU de 24 GB o superior (RTX 4090, A100, H100) es un punto de partida razonable, pero no está verificado.
- ¿Cabe en GPU de consumo? Probablemente en tarjetas de 24 GB o más, aunque no se confirma en la información disponible.
- Opciones de despliegue: openpi (formato nativo); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponible; el bucle de control opera a 10 Hz en simulación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (pi05-yam-sharpa-knot14-video1000-h50-6k) | no disponible | 512 tokens de estado | 0/33 nudos reales | no disponible | Hugging Face, 12,4 GB |
| π0.5 (`pi05_base`, Physical Intelligence) | no disponible | no disponible | no disponible para esta tarea | términos de openpi | openpi |
| Políticas específicas de anudado con controlador clásico | no aplica (no neuronal) | no aplica | el controlador del agente produjo 1.000 trayectorias exitosas en simulación | no disponible | interno del experimento |

No se dispone de datos comparativos de otros checkpoints de la misma familia en esta tarea.

## Limitaciones y advertencias

- Resultado principal: 0 nudos reales de 33 inicios evaluados; la política no completa la tarea en simulación.
- Solo simulación: no se ha ejecutado en robot real; la cámara de muñeca izquierda es una imagen especular de la derecha y no se ha medido en hardware.
- Evaluación incompleta: 17 de los 50 inicios no se evaluaron, por lo que la cobertura del resultado es parcial.
- Sesgos de datos: las 1.000 trayectorias provienen de un controlador autónomo y de un conjunto limitado de inicios de cuerda, lo que puede reducir la diversidad efectiva.
- Riesgo de sobreajuste a la apariencia renderizada: las imágenes se generan con el mismo código que las de entrenamiento, lo que facilita el ajuste a artefactos visuales.
- Licencia no disponible: no se especifican términos de uso comercial; deben consultarse los de openpi y `pi05_base`.
- Idiomas: no se documenta soporte multilingüe; la instrucción de entrenamiento está en inglés.
- Sin benchmarks estándar publicados; no es posible comparar su rendimiento general con otros VLA.
- Advertencia de producción: no debe desplegarse en un robot real sin una reevaluación exhaustiva y un análisis de seguridad.

## Enlaces

- [Hugging Face: Superstar111/pi05-yam-sharpa-knot14-video1000-h50-6k](https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video1000-h50-6k)
- [openpi (Physical Intelligence)](https://github.com/Physical-Intelligence/openpi)
