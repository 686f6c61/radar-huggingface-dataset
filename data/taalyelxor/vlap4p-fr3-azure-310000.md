# taalyelxor/vlap4p-fr3-azure-310000

## Resumen

VLAP4P FR3 Azure es una política visión-lenguaje-acción (VLA) obtenida por ajuste fino de OpenVLA-7B-OFT sobre un brazo robótico Franka FR3, para nueve tareas de pick-and-place sobre mesa. La desarrolla el autor de Hugging Face `taalyelxor` en el marco del proyecto de fin de carrera Part IV #40 de la Universidad de Auckland (2026), y su código vive en el repositorio VLAP4P. El modelo resuelve el problema de mapear directamente una instrucción en lenguaje natural más las imágenes de cámara a comandos de acción continua de 7 dimensiones en el espacio cartesiano del robot, sin planificación explícita.

Técnicamente es un transformer de 7.000 millones de parámetros (base Llama 2) adaptado con LoRA de rango 32 y una cabeza de acción, siguiendo la receta OpenVLA-OFT. La variante que nos ocupa se distingue de la política de referencia del proyecto únicamente en la cámara de hombro: se re-renderizaron las mismas 621 trayectorias (125 demostraciones humanas y 496 de Isaac Lab Mimic, 115.604 pasos) con una cámara Azure Kinect cenital colocada para imitar dos fotografías de la celda real. El checkpoint corresponde al paso 310.000 (10.000 pasos FR3 sobre los 300.000 del checkpoint LIBERO upstream).

Es relevante ahora porque ejemplifica el flujo actual de transferencia sim-a-real en robótica con modelos fundacionales: reutilizar un VLA preentrenado, adaptarlo con pocos datos y publicar el artefacto completo con manifiestos de integridad, preprocesado documentado y tests dorados. No obstante, la evaluación es todavía solo en simulación y la propia model card advierte de que la pose de cámara está ajustada por fotografías, no calibrada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer visión-lenguaje-acción (OpenVLA-OFT sobre Llama 2 7B + codificador visual + cabeza de acción) |
| Parámetros totales | 7.000 millones (aproximado, heredado de OpenVLA-7B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; se requiere aproximadamente 16 GB de VRAM libre, lo que sugiere uso en fp16/bf16) |
| Idiomas soportados | no disponible (las instrucciones de las tareas están en inglés según el proyecto upstream) |
| Licencia | Llama 2 Community License |
| Formato de pesos | safetensors (pesos fusionados, adaptador LoRA, cabeza de acción y proyector de propiocepción) |

## Arquitectura y entrenamiento

El modelo parte de `moojink/openvla-7b-oft-finetuned-libero-spatial-object-goal-10`, un OpenVLA-7B afinado con la receta OFT (optimized fine-tuning) sobre LIBERO. Sobre esa base se aplica un ajuste fino con LoRA de rango 32, batch de 8, learning rate 5e-5, aumento de imagen y 10.000 pasos adicionales sobre el conjunto de datos FR3, lo que da el paso total 310.000. La entrada combina una vista cenital (Azure Kinect) y una vista de muñeca (640×480), junto con propiocepción e instrucción textual; la salida es una acción continua de 7 dimensiones.

El conjunto de entrenamiento consta de 621 trayectorias y 115.604 pasos: 125 demostraciones humanas y 496 demostraciones aceptadas generadas con Isaac Lab Mimic. Respecto a la política de referencia, solo cambia la cámara cenital: las acciones, la propiocepción, las instrucciones y la vista de muñeca son idénticas, y las trayectorias se re-renderizaron desde estados guardados del simulador con una cámara colocada para coincidir con dos fotografías de la celda real. El preprocesado de la imagen cenital es parte del contrato del modelo: recorte cuadrado central de 720×720 sobre el fotograma 1280×720, rotación de 180°, redimensionado bilineal a 256×256 y, después, el recorte central al 90% y redimensionado a 224×224 propio de OpenVLA-OFT. El artefacto `policy_artifact.json` registra este pipeline y el runtime rechaza artefactos con preprocesados no implementados. No se documenta uso de RLHF ni DPO.

## Capacidades

- Control robótico de pick-and-place: genera acciones continuas de 7 dimensiones para un Franka FR3 en nueve tareas de mesa.
- Seguimiento de instrucciones en lenguaje natural para especificar la tarea.
- Fusión de dos vistas (cenital y de muñeca) más propiocepción en una única política.
- Generalización dentro de la distribución de las nueve tareas entrenadas; no se documenta generalización a objetos o posiciones fuera del conjunto.
- No se documenta soporte de tool calling ni function calling.
- No se documenta razonamiento multi-paso ni modo thinking.
- Capacidades multilingües: no disponibles.
- Capacidades de visión general (VQA, OCR, descripción): no disponibles; la visión está especializada en el entorno de la celda.

## Casos de uso

- Automatización de pick-and-place en laboratorio: la política ejecuta las nueve tareas de mesa para las que fue entrenada, recibiendo la instrucción textual y las dos vistas de cámara, lo que permite montar una celda FR3 con cámara cenital Azure Kinect y un PC con GPU de 16 GB.
- Investigación en transferencia sim-a-real: sirve como punto de partida para estudiar cómo afecta el cambio de pose de cámara al rendimiento, ya que el proyecto publica tanto la política de referencia como la de cámara Azure con el mismo número de paso.
- Reproducción de experimentos: los manifiestos de ejecución y finalización, los SHA256 del checkpoint y los fixtures de test dorado permiten verificar en otra máquina que las salidas coinciden bit a bit con las del autor.
- Docencia y proyectos de fin de carrera: el flujo `scripts/bootstrap.sh --role fr3` y la consola `fr3_console.py` permiten a un estudiante arrancar el entorno, cargar la política y ejecutar pruebas de humo sin montar el pipeline desde cero.
- Evaluación comparativa de cámaras: al compartir datos y receta, la comparación entre la política Azure y la de cámara de referencia aísla el efecto de la cámara sobre la tasa de éxito en simulación.
- Base para ajuste fino con datos reales: el proyecto ya usó una política derivada (`fr3_real_bowl_oft`) inicializada desde el paso 305.000 de la variante de cámara medida y entrenada con ocho demostraciones reales, lo que demuestra el uso de estos checkpoints como inicialización para adaptación con pocos datos.

## Benchmarks y rendimiento

Los únicos datos publicados son una comprobación rápida en simulación sobre la tarea "bowl on plate" (16 episodios, semillas 0-15, éxito estricto) con la cámara ajustada por fotografías:

| Checkpoint | Éxitos / 16 episodios |
|---|---|
| 302500 | 8 |
| 305000 | 13 |
| 307500 | 11 |
| 310000 | 13 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni la evaluación completa de las nueve tareas en la información disponible; la model card indica que esa evaluación y los brazos supervisados se ejecutaron en la noche del 4 al 5 de octubre y que los resultados irán en `docs/AZURE_CAMERA_POLICY.md`. La evaluación en robot real está pendiente.

## Requisitos de hardware

- VRAM estimada: aproximadamente 16 GB libres en GPU, según la model card; el repositorio ocupa 15,9 GB, coherente con pesos en precisión de 16 bits.
- GPU recomendadas: no se especifican modelos concretos; por memoria encajan A100, H100, L40S o RTX 4090 (24 GB). Una RTX 3090 (24 GB) también debería ser suficiente.
- GPU de consumo: sí, en tarjetas con al menos 16 GB libres (RTX 4090, RTX 3090, RTX 4080 Super de 16 GB al límite).
- Despliegue: el proyecto usa su propio runtime (`scripts/fr3_console.py`) con `transformers` 4.40.1; otras versiones funcionan pero alteran las acciones. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VLAP4P FR3 Azure (este) | ~7B | no disponible | VLA para FR3, 9 tareas de mesa | Llama 2 Community | Pública, sin aprobación |
| VLAP4P FR3 referencia (`taalyelxor/vlap4p-fr3-310000`) | ~7B | no disponible | VLA para FR3, misma receta, cámara de referencia | Llama 2 Community | Pública |
| OpenVLA-7B-OFT LIBERO (`moojink/openvla-7b-oft-finetuned-libero-spatial-object-goal-10`) | ~7B | no disponible | VLA generalista afinado en LIBERO | MIT (código) con backbone Llama 2 | Pública |
| OpenVLA-7B original | ~7B | no disponible | VLA generalista | MIT (código) con backbone Llama 2 | Pública |

La comparación de rendimiento entre estas variantes no está disponible más allá de los datos de simulación de la sección anterior.

## Limitaciones y advertencias

- La pose de cámara está ajustada por fotografías, no por calibración medida; antes de usar la política en un robot hay que ejecutar la comprobación de cámara de la consola FR3 (`scripts/fr3_console.py`, `docs/FR3_REAL_BRINGUP.md`).
- El preprocesado de la imagen cenital es obligatorio: sin el recorte, rotación y redimensionado documentados, la política falla en silencio.
- Evaluación solo en simulación; la evaluación en robot real está pendiente en la información disponible.
- Dos políticas comparten el paso 310000 (Azure y cámara de referencia) con poses de cámara distintas; intercambiarlas invalida los resultados. Hay que nombrarlas por ejecución y rig de cámara.
- La evaluación en hardware real documentada usó otra política (`fr3_real_bowl_oft/20261005T130437Z-real-bowl--310000` en `taalyelxor/real-fine-tuned`), no esta; cualquier texto anterior que identificara la política Azure como la de hardware queda superado.
- Restricciones de licencia: hereda la Llama 2 Community License, con política de uso aceptable de Meta; conviene revisarla antes de uso comercial.
- Datos de entrenamiento simulados (Isaac Lab), sin imágenes reales ni personas; el sesgo hacia el entorno simulado puede degradar el rendimiento en condiciones reales de iluminación, oclusión o fondo.
- Riesgo de alucinación de acciones: al ser una política de control, una instrucción fuera de distribución puede producir movimientos no deseados; se recomienda supervisión y límites de seguridad en el robot.
- Idiomas soportados no documentados; las instrucciones de entrenamiento provienen del proyecto upstream en inglés.
- Requiere `transformers` 4.40.1 exacto para reproducir las acciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/taalyelxor/vlap4p-fr3-azure-310000
- Modelo base: https://huggingface.co/moojink/openvla-7b-oft-finetuned-libero-spatial-object-goal-10
- Política de referencia del proyecto: https://huggingface.co/taalyelxor/vlap4p-fr3-310000
- Política usada en el experimento de hardware: https://huggingface.co/taalyelxor/real-fine-tuned
- Repositorio de código VLAP4P: no disponible como URL en la información proporcionada (la model card lo referencia como "the VLAP4P repository")
- Licencia Llama 2: https://ai.meta.com/llama/license/
- Política de uso aceptable de Llama 2: https://ai.meta.com/llama/use-policy
