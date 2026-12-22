# QuadCore-ERH/pi05-so101-quadcore

## Resumen

`QuadCore-ERH/pi05-so101-quadcore` es un ajuste fino con LoRA del modelo vision-language-action (VLA) π0.5 de Physical Intelligence (`lerobot/pi05_base`), desarrollado por el equipo Quad Core para el Intel Physical AI Challenge celebrado en Zúrich en diciembre de 2026. El modelo controla un brazo robótico SO-101 para la tarea concreta de recoger ladrillos Duplo de una mesa desordenada y depositarlos en uno de dos contenedores.

El ajuste emplea LoRA de rango 32 sobre 53 millones de los 4.200 millones de parámetros del modelo base, y se entrenó durante 3.000 pasos con 36 demostraciones de recuperación añadidas a un ajuste previo sobre 220 demostraciones. El repositorio incluye exportaciones a OpenVINO en INT8 (3,8 GB) y FP16 (6,5 GB), orientadas a ejecución en la GPU integrada de un Intel Core Ultra X9 388H, además del checkpoint de entrenamiento (10 GB).

Su relevancia radica en que demuestra un flujo completo de ajuste de un VLA de 4,2B parámetros para robótica de bajo coste con hardware de consumo, con latencias de planificación de 182-224 ms por plan y una salida de 50 objetivos articulares absolutos a 30 Hz.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (π0.5, base PaliGemma) con adaptadores LoRA |
| Parámetros totales | 4.200 millones (modelo base); LoRA de 53 millones |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 (NNCF), FP16 |
| Idiomas soportados | no disponible (instrucciones en inglés) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | OpenVINO (INT8 y FP16) y checkpoint de entrenamiento |
| Rango LoRA | 32 |
| Entrada | Cámara superior (`realsense_top`), cámara de muñeca (`robot_camera`), 6 posiciones articulares e instrucción textual |
| Salida | 50 objetivos articulares absolutos a 30 Hz (1,7 s) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base`, un VLA multimodal construido sobre PaliGemma que combina percepción visual, comprensión de instrucciones en lenguaje natural y generación de acciones motoras. El ajuste se realizó con LoRA de rango 32 (53M parámetros entrenables de 4,2B), lo que permite adaptar el modelo a una tarea robótica concreta sin reentrenar los pesos completos.

El entrenamiento partió de un ajuste previo sobre 220 demostraciones (recogidas, colocaciones y un movimiento de escaneo temprano) y continuó durante 3.000 pasos añadiendo 36 demostraciones de recuperación, cada una usada dos veces. Se empleó una tasa de aprendizaje de 5e-5 con decaimiento hasta 5e-6 y un tamaño de lote de 16. La validación se desactivó por error en esta ejecución, por lo que no existe pérdida de validación registrada. El checkpoint incluido corresponde al paso 3.000.

## Capacidades

- Generación de acciones motoras para manipulación robótica: 50 objetivos articulares absolutos por plan a 30 Hz.
- Percepción visual multimodal a partir de dos cámaras (superior y de muñeca).
- Comprensión de instrucciones textuales, aunque restringida a tres frases exactas: `Pick up a block`, `Place the block in the left bin` y `Place the block in the right bin`. Con otras formulaciones el modelo no recogió ningún ladrillo de 3.
- Ejecución de tareas de pick-and-place con dos contenedores de destino.
- Recuperación ante situaciones de error, gracias al conjunto de demostraciones de recuperación.
- Capacidades de razonamiento general, código o matemáticas: no disponibles en esta ficha (el ajuste está especializado exclusivamente en la tarea robótica).

## Casos de uso

- Clasificación automatizada de piezas en líneas de montaje o laboratorios: el modelo puede recoger ladrillos Duplo de una mesa desordenada y dirigirlos a uno de dos contenedores según la instrucción recibida, con planes de 1,7 s a 30 Hz.
- Prototipado de celdas robóticas de bajo coste: al ejecutarse en la GPU integrada de un Intel Core Ultra X9 388H con 182 ms por plan en INT8, permite validar flujos de manipulación sin GPU dedicada.
- Investigación en aprendizaje por imitación con pocas demostraciones: el ajuste LoRA sobre 220 + 36 demostraciones sirve como referencia reproducible para adaptar π0.5 a un brazo SO-101 propio.
- Desarrollo de políticas de recuperación: las demostraciones de recuperación incluidas permiten estudiar cómo un VLA corrige fallos de agarre o colocación en tareas de pick-and-place.
- Integración en pipelines de robótica con OpenVINO: las exportaciones INT8 y FP16 permiten desplegar el modelo en entornos Intel con el runtime `physicalai`, útil para aplicaciones de inspección o manipulación en el borde.
- Banco de pruebas para comparación de arquitecturas VLA: el repositorio hermano con ACT y SmolVLA sobre el mismo brazo SO-101 permite comparar políticas de distinta complejidad en la misma tarea.

## Benchmarks y rendimiento

Resultados medidos durante la clasificación en un Intel Core Ultra X9 388H con GPU integrada:

| Métrica | FP16 | INT8 |
|---|---|---|
| Ladrillos recogidos en 20 s sin ayuda | 14 de 26 | 12 de 22 |
| Tiempo por plan | 224 ms | 182 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,8 GB para la exportación INT8 y 6,5 GB para la FP16 (tamaños de los directorios de pesos).
- GPU recomendadas: GPU integrada de Intel Core Ultra X9 388H (medida de referencia del autor); no se han publicado pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, al menos en la GPU integrada del Core Ultra X9 388H con la exportación INT8; no hay datos para otras GPU de consumo.
- Opciones de despliegue: runtime `physicalai` de Intel con backend OpenVINO (`device="GPU"`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 182 ms por plan en INT8 y 224 ms en FP16; salida de 50 objetivos articulares a 30 Hz (1,7 s por plan).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π0.5 SO-101 QuadCore (este) | 4,2B (53M LoRA) | no disponible | 12/22 (INT8) y 14/26 (FP16) ladrillos en 20 s | Gemma Terms of Use | Hugging Face, OpenVINO |
| ACT SO-101 QuadCore | no disponible | no disponible | no disponible | no disponible | Hugging Face (`QuadCore-ERH/act-smolvla-so101-quadcore`) |
| SmolVLA SO-101 QuadCore | no disponible | no disponible | no disponible | no disponible | Hugging Face (`QuadCore-ERH/act-smolvla-so101-quadcore`) |

Los modelos ACT y SmolVLA del mismo equipo se entrenaron sobre el mismo brazo SO-101 y la misma tarea, pero la información disponible no incluye sus especificaciones ni resultados comparativos.

## Limitaciones y advertencias

- Entrenado para un único brazo, una única mesa y una única configuración de cámaras; se espera que requiera ajuste fino para otros montajes.
- Prueba pequeña y no controlada: las posiciones de los ladrillos variaron entre ejecuciones, y una versión anterior recogió 5 de 6 ladrillos, por lo que esta versión no ha demostrado ser mejor.
- El modelo rara vez abre la pinza por sí solo al llegar al contenedor; la celda del equipo la abrió en 36 de 41 colocaciones.
- Los ladrillos en ángulo y los colores claros sobre la mesa blanca fueron los casos más difíciles.
- Las instrucciones deben usarse con las frases exactas indicadas; con otras formulaciones el modelo no recogió ningún ladrillo de 3.
- La validación se desactivó por error durante el entrenamiento, por lo que no hay pérdida de validación.
- Licencia Gemma Terms of Use: es necesario revisar las restricciones de uso comercial antes de desplegar en producción.
- Riesgo de alucinación en la interpretación de instrucciones fuera del dominio entrenado y en la planificación de acciones ante configuraciones visuales no vistas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/QuadCore-ERH/pi05-so101-quadcore
- Artículo del autor: https://1clarkj.github.io/blog/2026/quadcore/
- Código: https://github.com/1clarkj/quadcore-vla
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Modelos ACT y SmolVLA: https://huggingface.co/QuadCore-ERH/act-smolvla-so101-quadcore
- Dataset de grabaciones: https://huggingface.co/datasets/QuadCore-ERH/raw-so101-quadcore
- Dataset de entrenamiento: https://huggingface.co/datasets/QuadCore-ERH/pick-place-so101-quadcore
- Dataset de recuperación: https://huggingface.co/datasets/QuadCore-ERH/recovery-so101-quadcore
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
