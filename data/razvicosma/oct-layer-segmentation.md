# razvicosma/OCT-Layer-Segmentation

## Resumen
OCT-Layer-Segmentation es un modelo de segmentacion semantica de capas de la retina en imagenes de tomografia de coherencia optica (OCT), desarrollado por Răzvan Claudiu Cosma (usuario `razvicosma`). Combina un backbone DINOv3 ViT-S/16 con un decodificador convolucional que etiqueta cada corte de retina en seis clases: ILM/RNFL, GCL+IPL, INL/OPL, ONL/IS-OS, RPE y coroide/fondo.

El modelo resuelve la delineacion automatica de capas retinianas, una tarea clave para cuantificar drusas y seguir su evolucion en enfermedades como la degeneracion macular asociada a la edad. Es relevante en el contexto de investigacion de imagen medica porque integra un backbone Transformer preentrenado de gran calidad (DINOv3) con un decodificador ligero, y reporta mejoras en Dice, IoU y error de borde frente a un U-Net clasico sobre el conjunto de test OCT5k.

Se distribuye como pesos PyTorch (`.pth`) en un repositorio de 0,1 GB, orientado a investigacion y reproducible junto con un pipeline de reconstruccion 3D de volumen OCT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv3 ViT-S/16 como backbone con decodificador convolucional |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision por imagen) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en precision original) |
| Idiomas soportados | no disponible (modelo de imagen, sin entrada ni salida de texto) |
| Licencia | no disponible |
| Formato de pesos | `.pth` (PyTorch), fichero `oct_layer_segmentation.pth` |

## Arquitectura y entrenamiento
El modelo emplea un encoder de vision Transformer ViT-S/16 preentrenado con DINOv3 sobre el que se anade un decodificador convolucional que produce la segmentacion densa por pixeles. La salida se organiza en seis clases correspondientes a capas anatomicas de la retina: ILM/RNFL, GCL+IPL, INL/OPL, ONL/IS-OS, RPE y coroide/fondo.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de ajuste fino como RLHF o DPO (tampoco aplicarian a un modelo puramente visual). La evaluacion reportada se realiza sobre el conjunto de test OCT5k. Los pesos pesan aproximadamente 0,1 GB en el repositorio.

## Capacidades
- Segmentacion densa de imagenes OCT de retina en seis clases anatomicas.
- Delimitacion precisa de bordes entre capas, con un error medio de contorno de 1,27 px.
- Manejo de capas finas y dificiles, como la RPE, con Dice de 0,838.
- Integracion en un pipeline de reconstruccion 3D de volumen OCT.
- Compatible con el flujo de trabajo de segmentacion implementado en el repositorio de codigo del autor.
- No soporta tool calling ni agentes (es un modelo de imagen sin componentes de texto).
- No hay capacidades multilingues ni de generacion de texto.

## Casos de uso
- Segmentacion de capas retinianas en investigacion clinica: el modelo etiqueta cada corte OCT en seis clases, permitiendo medir espesores por capa en estudios de pacientes.
- Seguimiento de drusas en degeneracion macular: los mapas de segmentacion alimentan el pipeline de seguimiento 3D presente en el repositorio de codigo del autor.
- Reconstruccion 3D de volumen OCT: el modelo encaja con el modelo de reconstruccion `OCT-Volume-Reconstruction` para generar volumentes 3D etiquetados.
- Validacion de algoritmos clasicos: sirve como referencia frente a un U-Net (mejor Dice, IoU y error de borde en OCT5k).
- Analisis morfometrico de bordes: el error de contorno de 1,27 px hace viable el estudio de interfaces finas como IS-OS y RPE.
- Docencia y prototipado en imagen medica: bloques reutilizables con codigo abierto para construir experimentos de segmentacion.
- Integracion como componente visual en aplicaciones de apoyo al diagnostico (con las cautelas que se indican abajo).

## Benchmarks y rendimiento
Resultados reportados por el autor sobre el test set OCT5k:

| Metrica | U-Net | OCT-Layer-Segmentation |
|---|---|---|
| Mean Dice | 0,935 | 0,944 |
| Mean IoU | 0,883 | 0,898 |
| Error medio de contorno (menor es mejor) | 6,75 px | 1,27 px |

El autor indica que la capa RPE es la mas dificil, con un Dice de 0,838. No se reportan mas resultados cifrados en la informacion disponible.

## Requisitos de hardware
- Al tratarse de un ViT-S/16 con repositorio de 0,1 GB de pesos, la inferencia es ligera y cabe en GPU consumer, aunque la card no especifica requisitos exactos.
- VRAM estimada: no disponible; por el tamano del checkpoint (decenas de millones de parametros del backbone ViT-S), deberia ejecutarse holgadamente en GPUs con 8 GB o menos.
- GPU recomendadas concretas: no disponibles (no indicadas por el autor).
- Opciones de despliegue: al ser pesos `.pth` de PyTorch, la integracion es directa mediante el codigo de `OCT-3D-Drusen-Evolution-Tracking`; no se documentan exportaciones a ONNX, vLLM, llama.cpp ni Ollama (no aplicables a un modelo de vision de este formato).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Rendimiento en OCT5k | Licencia | Disp. |
|---|---|---|---|---|
| OCT-Layer-Segmentation | DINOv3 ViT-S/16 + decoder conv | Dice 0,944; IoU 0,898; borde 1,27 px | no disponible | Hugging Face `.pth` |
| U-Net (baseline del autor) | CNN simetrica | Dice 0,935; IoU 0,883; borde 6,75 px | no disponible | no disponible |
| Otros modelos de segmentacion OCT | no disponible | no disponible | no disponible | no disponible |

Solo se dispone en la informacion del baseline U-Net del propio autor; no se encontraron datos sobre alternativas publicas comparables.

## Limitaciones y advertencias
- El propio autor declara: "Research code, not a medical device". No debe utilizarse como dispositivo medico ni en diagnostico clinico sin validacion adicional.
- La licencia no consta en la informacion disponible; no se puede confirmar el uso comercial sin consultar al autor.
- No se especifican los idiomas (no aplica a un modelo de vision) ni datos de sesgo; no hay informacion sobre sesgos demograficos o de equipos OCT.
- El dataset de evaluacion se limita a OCT5k; el comportamiento en otros equipos, protocolos o poblaciones no esta verificado.
- Riesgo de degradacion en imagenes con artefactos (bajo contraste, sombras, desalineaciones) no cuantificado.
- La capa RPE obtiene Dice de 0,838, sensiblemente menor que la media; debe vigilarse en tareas que dependan de su medida.
- Las dependencias de entorno y versiones de las librerias no estan detalladas en la card.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/razvicosma/OCT-Layer-Segmentation
- Codigo: https://github.com/razvicosma/OCT-3D-Drusen-Evolution-Tracking
- Demo: https://huggingface.co/spaces/razvicosma/OCT-3D
- Modelo de reconstruccion: https://huggingface.co/razvicosma/OCT-Volume-Reconstruction
- Pagina del autor: https://razvicosma.github.io/
- Otros proyectos del autor: https://huggingface.co/spaces/razvicosma/about
- Paper (IEEE ICASC 2026): https://doi.org/10.1109/ICASC71360.2026.11815716
- Resumen del paper: https://razvicosma.github.io/research/sparse-is-all-you-need/
