# vla-robot-sorting/ash-panthera-seed42-smoke-v4

## Resumen

Ash es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado por Multiverse Computing a partir de π0.5, el modelo robótico abierto de Physical Intelligence, mediante la tecnología de compresión CompactifAI. El modelo original de 3.620 millones de parámetros se reduce hasta 1.510 millones (Ash-Droid) o 1.460 millones (Ash-Libero), lo que supone una reducción de aproximadamente el 58-60% en parámetros y de 7,47 GB a unos 3 GB en pesos en bf16. Existen dos variantes: una generalista entrenada con datos reales de robots (DROID) y otra especialista en manipulación de sobremesa simulada (LIBERO).

La relevancia de Ash radica en que, pese a la compresión, supera al modelo original en los benchmarks publicados por sus autores: 30,8% frente a 20,5% en MolmoSpaces y 41,8% frente a 30,6% en RoboLab para la variante generalista, y 58,1% frente a 53,7% en LIBERO-PRO para la especialista. Además, reduce la latencia entre un 40% y un 50% y permite ejecutar el modelo en hardware de borde como una Jetson Orin Nano Super de 8 GB (230 ms por decisión a 21 W) o una Raspberry Pi 5 con cuantización INT8 (7,1 s por decisión).

El repositorio concreto que nos ocupa, `ash-panthera-seed42-smoke-v4`, es una instantánea de 1.506.968.288 parámetros publicada por el usuario `vla-robot-sorting`, derivada de la familia Ash, con pesos en safetensors y licencia `ash-droid-license-terms`. La model card disponible es la genérica de la familia Ash y no documenta particularidades de esta instantánea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de π0.5 (basada en PaliGemma) |
| Parametros totales | 1.506.968.288 (según safetensors del repo); familia Ash-Droid: 1,51B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 con SmoothQuant (validado en Raspberry Pi 5); bf16 en pesos distribuidos |
| Idiomas soportados | en (inglés) |
| Licencia | ash-droid-license-terms (other); uso comercial permitido a organizaciones con ingresos anuales inferiores a 20 M USD |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Ash se construye comprimiendo π0.5, un modelo VLA que combina un backbone de visión-lenguaje basado en PaliGemma con un experto de acción para generar comandos motores. La compresión se realiza con CompactifAI de Multiverse Computing, que reduce el checkpoint de 3,62B a 1,51B parámetros (Ash-Droid) manteniendo la interfaz original: el código cliente escrito para `pi05_droid_jointpos` o `pi05_libero` funciona sin cambios. Los pesos distribuidos están en bf16 y el modelo admite cuantización INT8 con SmoothQuant para despliegue en hardware limitado.

Los datos de entrenamiento declarados por los autores incluyen, para Ash-Droid, el dataset real de robots DROID (licencia CC BY 4.0) y datos de simulación PolaRiS (`owhan/PolaRiS-datasets`, licencia MIT); para Ash-Libero, demostraciones LIBERO (CC BY 4.0), LIBERO-Plus (MIT) y demostraciones propias generadas por Multiverse Computing a partir de las tareas LIBERO. No se especifican en la información disponible el número total de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Control robótico visomotor: genera acciones a partir de observaciones visuales e instrucciones en lenguaje natural, con la interfaz de π0.5 (`pi05_droid_jointpos`, `pi05_libero`).
- Manipulación generalista en entornos reales (Ash-Droid) y manipulación de sobremesa en simulación (Ash-Libero).
- Percepción visual integrada: el backbone de visión-lenguaje procesa imágenes de cámara como entrada.
- Ejecución en hardware de borde: validado en Jetson Orin Nano Super de 8 GB y Raspberry Pi 5 con cuantización INT8.
- Compatibilidad con los ecosistemas openpi y LeRobot para despliegue.
- Capacidades multilingües: no disponibles; el modelo declara únicamente inglés.
- Tool calling, agentes multi-paso, modo thinking, audio: no disponibles en la información proporcionada.

## Casos de uso

- Clasificación y ordenación de objetos en cinta transportadora: la variante generalista Ash-Droid puede recibir imágenes de cámara e instrucciones de texto para generar trayectorias de recogida y colocación, con latencia de 17,1 ms en H200 con TensorRT.
- Robots de sobremesa educativos o de laboratorio: Ash-Libero, especialista en tareas LIBERO, permite reproducir experimentos de manipulación en simulación con 58,1% de éxito en LIBERO-PRO, útil para investigación en aprendizaje por imitación.
- Despliegue en drones o robots móviles de bajo consumo: con 230 ms por decisión en Jetson Orin Nano Super a 21 W, el modelo es viable en plataformas con presupuesto energético restringido.
- Prototipado en Raspberry Pi 5: con cuantización INT8 y SmoothQuant, Ash-Droid decide en 7,1 s, lo que permite validar pipelines de robot sorting en hardware de bajo coste antes de migrar a GPU.
- Investigación en compresión de modelos VLA: el repositorio sirve como referencia para estudiar el efecto de CompactifAI sobre políticas visomotoras, comparando con el π0.5 original.
- Integración en pipelines openpi o LeRobot: el mantenimiento de la interfaz original permite sustituir π0.5 por Ash en código existente sin reescribir el cliente, reduciendo memoria pico de 7,3 GB a 3,6 GB en H200.
- Evaluación comparativa de robustez: los benchmarks MolmoSpaces y RoboLab, sin entrenamiento específico en esos entornos, permiten medir generalización de políticas comprimidas.

## Benchmarks y rendimiento

| Benchmark | π0.5 original | Ash-Droid | Ash-Libero |
|---|---|---|---|
| MolmoSpaces | 20,5% | 30,8% (+10,3; IC95% +9,1 a +11,4) | no aplica |
| RoboLab | 30,6% | 41,8% (+11,2; IC95% +7,6 a +15,1) | no aplica |
| LIBERO-PRO | 53,7% | no aplica | 58,1% (+4,4; IC95% +3,4 a +5,4) |
| Latencia H200, TensorRT | 30,2 ms (DROID) / 26,1 ms (LIBERO) | 17,1 ms | 15,6 ms |
| Latencia RTX 5080, TensorRT | 53,6 ms (DROID) / 50,7 ms (LIBERO) | 25,7 ms | 24,2 ms |
| Latencia Jetson Orin Nano Super 8 GB | no cabe en memoria | 230 ms | 221 ms |
| Latencia Raspberry Pi 5, INT8 | 16,9 s | 7,1 s | no disponible |
| Memoria pico H200 | 7,3 GB | 3,6 GB | 3,7 GB |
| Memoria pico RTX 5080 | 7,0 GB | 3,3 GB | 3,4 GB |

Los datos proceden de ejecuciones propias de los autores de Ash; no se han publicado resultados independientes en la información disponible.

## Requisitos de hardware

- VRAM estimada: 3,3-3,7 GB de memoria pico en bf16 con TensorRT en RTX 5080 y H200; el checkpoint pesa 3,02 GB (Ash-Droid) y 2,92 GB (Ash-Libero) en bf16.
- GPU recomendadas: NVIDIA H200 (17,1 ms por decisión), NVIDIA RTX 5080 (25,7 ms), NVIDIA Jetson Orin Nano Super de 8 GB (230 ms a 21 W).
- Cabe en GPU de consumo: sí, en RTX 5080 y en placas de borde de 8 GB; el π0.5 original no cabía en Jetson Orin Nano Super con PyTorch y TensorRT de serie en JetPack 6.2.1.
- Opciones de despliegue: openpi, LeRobot, TensorRT; cuantización INT8 con SmoothQuant para Raspberry Pi 5.
- Latencia y throughput: 15,6-17,1 ms por decisión en H200, 24,2-25,7 ms en RTX 5080, 221-230 ms en Jetson Orin Nano Super y 7,1 s en Raspberry Pi 5 con INT8. No se especifica throughput en decisiones por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ash-Droid (este repo, familia) | 1,51B | no disponible | MolmoSpaces 30,8%; RoboLab 41,8% | ash-droid-license-terms (comercial bajo 20 M USD de ingresos) | Hugging Face |
| π0.5 DROID (original) | 3,62B | no disponible | MolmoSpaces 20,5%; RoboLab 30,6% | Apache 2.0 (con términos Gemma) | Hugging Face (Physical Intelligence) |
| Ash-Libero | 1,46B | no disponible | LIBERO-PRO 58,1% | ash-libero-license-terms (comercial bajo 20 M USD) | Hugging Face |
| π0.5 LIBERO (original) | 3,62B | no disponible | LIBERO-PRO 53,7% | Apache 2.0 (con términos Gemma) | Hugging Face (Physical Intelligence) |

## Limitaciones y advertencias

- El repositorio `ash-panthera-seed42-smoke-v4` es una instantánea de pruebas publicada por un tercero (`vla-robot-sorting`); la model card no documenta diferencias respecto a la familia Ash oficial, por lo que su comportamiento puede no coincidir con el de los checkpoints de Multiverse Computing.
- Licencia restrictiva: organizaciones con ingresos anuales iguales o superiores a 20 M USD solo pueden usar el modelo con fines no comerciales y evaluarlo internamente durante un máximo de 90 días; cualquier otro uso requiere licencia comercial.
- El modelo declara únicamente inglés; no hay soporte multilingüe documentado.
- No se documentan sesgos conocidos ni tasas de alucinación específicas; al tratarse de un modelo de acción, los errores se manifiestan como trayectorias incorrectas en lugar de texto.
- Los benchmarks publicados son ejecuciones de los propios autores, sin validación independiente disponible.
- El modelo hereda las restricciones de los términos de Gemma y de la licencia Apache 2.0 de π0.5, incluidas las atribuciones del archivo NOTICE.
- No se dispone de información sobre longitud de contexto, composición del dataset ni etapas de alineación, lo que limita la evaluación de riesgos en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vla-robot-sorting/ash-panthera-seed42-smoke-v4
- Ash-Droid (oficial): https://huggingface.co/MultiverseComputingCAI/Ash-DROID
- Ash-Libero (oficial): https://huggingface.co/MultiverseComputingCAI/Ash-LIBERO
- Artículo de presentación: https://huggingface.co/blog/MultiverseComputingCAI/ash-a-compact-robot-model
- Dataset PolaRiS: https://huggingface.co/datasets/owhan/PolaRiS-datasets
- Paper DROID: https://arxiv.org/abs/2403.12945
- Términos de uso de Gemma: https://gemma.ai/resources/terms
- Política de uso prohibido de Gemma: https://gemma.ai/resources/prohibited-use/
- Referencias adicionales citadas en los tags (arxiv:2504.16054, arxiv:2602.11337, arxiv:2604.09860, arxiv:2510.03827, arxiv:2306.03310): no se dispone de título ni contenido en la información proporcionada.
