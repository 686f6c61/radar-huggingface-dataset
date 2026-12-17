# tonzowonzo/TVAC

## Resumen

TVAC (Thermal Video Animal Classifier) v8.3 es un sistema de clasificación de vídeo térmico desarrollado por Tim Iles (`tonzowonzo`) para identificar fauna salvaje de Nueva Zelanda en clips de cámaras LWIR (FLIR Lepton 3 y 3.5, 160×120 px, ~9 fps) capturados en el marco del proyecto Cacophony, orientado al programa Predator Free 2050. El modelo resuelve el problema de clasificar automáticamente tracks térmicos de animales en entornos de conservación, distinguiendo entre 18 clases de producción (más una clase `insect` que se pliega en `false-positive` al puntuar con 18 clases).

El paquete no es un único modelo, sino una suite de clasificadores con el mismo preprocesado: un teacher V-JEPA 2.1 ViT-L de 304M parámetros (FP16, 612 MB), tres students ConvNeXt 2.5D (tiny 16,05M, nano 9,23M y atto 2,19M, este último pensado para Raspberry Pi), un transformador causal de visitas de 72K parámetros (`CausalVisitTransformer`, que aporta contexto de 5 minutos sin lookahead) y un detector. Todos comparten una entrada de 48×48 en 3 canales radiométricos más 76 características cinemáticas y de física térmica independientes de la ubicación, omitiendo priors GPS para generalizar a cámaras no vistas.

La relevancia actual radica en su despliegue en hardware muy restringido: el student atto en formato ONNX INT8 ocupa 2,4 MB y corre en 9,5 ms sobre CPU, lo que permite inferencia en borde en estaciones de campo alimentadas por batería o panel solar, con 93,5% de accuracy global en el split oficial de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Teacher: V-JEPA 2.1 ViT-L; Students: ConvNeXt 2.5D (tiny, nano, atto); agregador: CausalVisitTransformer; detector dedicado |
| Parametros totales | Teacher 304M; students 16,05M / 9,23M / 2,19M; visit transformer 72K |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana causal de 5 minutos sobre tracks de visita (α = 0,60, sin lookahead) |
| Tipos de cuantizacion | FP16 (teacher safetensors), ONNX FP32 y ONNX INT8 (students) |
| Idiomas soportados | No aplica (modelo de visión); no disponible en la model card |
| Licencia | CC-BY-SA 4.0 (código en MIT) |
| Formato de pesos | safetensors, ONNX, ONNX INT8 |
| Entrada | Track tubes radiométricos 48×48×3 + 76 características cinemáticas/térmicas |
| Espacio de salida | 19 clases (`V8_CLASSES`: 18 de producción + `insect`, plegada a `false-positive` en scoring de 18 clases) |
| Tamano del repositorio | 1,7 GB |

## Arquitectura y entrenamiento

TVAC v8.3 combina un teacher basado en V-JEPA 2.1 ViT-L (304M parámetros, checkpoint `ft3`) con tres students ConvNeXt 2.5D que procesan secuencias de T=32 fotogramas (tiny y nano) o T=16 (atto). El pipeline de inferencia por defecto añade un `CausalVisitTransformer` de 72K parámetros que agrega predicciones track a track usando únicamente contexto pasado de hasta 5 minutos (parámetro α = 0,60, sin lookahead), lo que permite refinar clasificaciones ambiguas a medida que se acumula evidencia dentro de una visita. El repositorio incluye además un detector (`detector_v8_3`).

El preprocesado es común a toda la suite: tracks térmicos radiométricos de 48×48 en 3 canales más 76 características de cinemática y física térmica. La decisión de diseño clave es la omisión explícita de priors GPS y geográficos, de modo que las predicciones generalicen a cámaras no vistas y a posibles incursiones de bioseguridad. La evaluación se realizó sobre 38.308 tracks de test oficiales en 140 unidades de cámara con split clip-disjoint (`test-tracks.json`), reportándose un 95,0% de accuracy en los 17 sitios estrictamente no vistos. La model card indica que no hubo ajuste sobre el conjunto de test y que se empleó un prior de Bayes sin ajustar (τ = 1,0).

## Capacidades

- Clasificación de vídeo térmico en 18 clases de fauna de Nueva Zelanda (19 incluyendo `insect`).
- Identificación de tracks individuales de animales sobre clips LWIR de baja resolución (160×120 px, ~9 fps).
- Agregación causal de evidencia a lo largo de visitas de hasta 5 minutos mediante el `CausalVisitTransformer`, sin lookahead.
- Detección de tracks (`detector_v8_3`) como componente previo a la clasificación.
- Inferencia en borde: los students en ONNX INT8 están dimensionados para Raspberry Pi y CPU de 4 hilos.
- Generalización a cámaras y sitios no vistos gracias a la omisión de priors geográficos.
- Demo 100% WebAssembly ejecutable en navegador.
- No dispone de generación de texto, tool calling, capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Monitorización de trampas y estaciones de campo en Predator Free 2050: el student atto (2,19M parámetros, ONNX INT8 de 2,4 MB, 9,5 ms en CPU) puede ejecutarse localmente en una Raspberry Pi junto a la cámara térmica, clasificando tracks en tiempo real sin necesidad de subir vídeo a la nube.
- Triaje automático de grabaciones de Cacophony: el teacher V-JEPA 2.1 ViT-L (304M) procesa lotes de clips en servidor o GPU para etiquetar grandes volúmenes de tracks con 84,7 de macro F1 en 18 clases, reduciendo el trabajo manual de revisión.
- Detección temprana de incursiones de predadores en zonas de bioseguridad: la combinación de características sin priors geográficos y el agregador causal de 5 minutos permite clasificar visitas en cámaras nuevas con 92,8 de macro F1 en las clases PF2050 de predadores.
- Validación de modelos ligeros en pipelines de CI: los students tiny (16,05M) y nano (9,23M) en ONNX permiten ejecutar tests de regresión de clasificación en CPU (52-56 ms por inferencia) dentro de flujos automáticos de integración.
- Investigación en conservación y ecología: el repositorio publica el split oficial clip-disjoint de 38.308 tracks y 140 cámaras, lo que permite comparar métodos de clasificación térmica bajo una referencia común.
- Despliegue en navegador para demostración o formación: la demo WebAssembly permite a gestores de proyectos y voluntarios probar la clasificación sin instalar dependencias.
- Filtrado previo en sistemas de audio-trampa combinados: la clase `insect` y el tratamiento de `false-positive` permiten descartar detecciones no relevantes antes de disparar acciones o notificaciones.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`). Evaluación sobre Cacophony 2026 Official Test: 38.308 tracks, 140 cámaras, split clip-disjoint. Configuración por defecto: Causal 5-min Visit Transformer con α = 0,60 y τ = 1,0; entre paréntesis, resultados por track puro.

| Modelo | Parametros | 18-cls Macro F1 | 16-cls Macro F1 | PF2050 Macro F1 | Accuracy global | Latencia (CPU 4 hilos / MPS) |
|---|---:|---:|---:|---:|---:|---|
| V-JEPA 2.1 ViT-L (`teacher_v8_L`) | 304M | 84,7 (79,6) | 86,5 | 92,8 (89,0) | 94,8% (92,4%) | Cloud / GPU |
| ConvNeXt-Tiny 2.5D (`student_tiny`) | 16,05M | 82,5 (79,0) | no disponible | 91,7 (87,9) | 94,4% (92,2%) | 55,6 ms / 3,4 ms |
| ConvNeXt-Nano 2.5D (`student_nano`) | 9,23M | 82,2 (78,1) | no disponible | 92,0 (87,3) | 94,3% (92,0%) | 52,8 ms / 2,2 ms |
| ConvNeXt-Atto 2.5D (`student_atto_pi`) | 2,19M | 78,8 (75,4) | no disponible | 90,3 (85,2) | 93,5% (90,7%) | 9,5 ms / 0,42 ms |
| `CausalVisitTransformer` | 72K | Agregador causal (α = 0,60) | no disponible | no disponible | no disponible | < 0,1 ms |

Notas adicionales de la model card: 95,0% de accuracy en los 17 sitios estrictamente no vistos; sin ajuste sobre el conjunto de test; prior de Bayes sin ajustar (τ = 1,0).

## Requisitos de hardware

- Teacher V-JEPA 2.1 ViT-L: 304M parámetros en FP16 (612 MB de pesos); requiere GPU o instancia cloud para inferencia práctica. No se especifica VRAM mínima, pero el peso en FP16 más activaciones de vídeo 48×48×3 con secuencias largas sugiere un mínimo del orden de varios GB.
- Students ConvNeXt: tiny (64 MB ONNX FP32, 18 MB INT8), nano (36 MB / 10 MB) y atto (8,6 MB / 2,4 MB). Cualquiera de ellos cabe holgadamente en GPUs de consumo (RTX 4090, RTX 3090, etc.) y en CPU de 4 hilos.
- Student atto: diseñado explícitamente para Raspberry Pi; 9,5 ms por inferencia en CPU (modelo de 4 hilos) y 0,42 ms en MPS.
- Agregador `CausalVisitTransformer`: 72K parámetros, 284 KB en safetensors, < 0,1 ms en CPU; puede ejecutarse junto a los students sin coste apreciable.
- Opciones de despliegue: ONNX Runtime (modelos `.onnx` e `model_int8.onnx`), inferencia en PyTorch con safetensors, script específico `pi_infer.py` para Raspberry Pi y demo WebAssembly en navegador. La model card no menciona vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de visión).
- Throughput estimado: no disponible de forma explícita; con 9,5 ms por track en CPU para el atto se infiere del orden de 100 tracks/s en un solo hilo de 4, pero no se publica una medida agregada de throughput.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la información disponible. Los propios componentes de la suite sirven como referencia interna:

| Modelo | Parametros | Contexto | 18-cls F1 | PF2050 F1 | Accuracy | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---:|---|---|
| TVAC teacher ViT-L | 304M | Visita causal 5 min | 84,7 | 92,8 | 94,8% | CC-BY-SA 4.0 | Hugging Face, safetensors FP16 |
| TVAC student tiny | 16,05M | Visita causal 5 min | 82,5 | 91,7 | 94,4% | CC-BY-SA 4.0 | Hugging Face, ONNX + safetensors |
| TVAC student nano | 9,23M | Visita causal 5 min | 82,2 | 92,0 | 94,3% | CC-BY-SA 4.0 | Hugging Face, ONNX + safetensors |
| TVAC student atto | 2,19M | Visita causal 5 min | 78,8 | 90,3 | 93,5% | CC-BY-SA 4.0 | Hugging Face, ONNX + safetensors + script Pi |

Alternativas externas de clasificación térmica de fauna: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y marcados como `verified: false`; no han sido reproducidos de forma independiente.
- El modelo está especializado en fauna de Nueva Zelanda y en el dominio de cámaras FLIR Lepton 3/3.5 (160×120 px, ~9 fps); su rendimiento fuera de ese dominio no está documentado.
- La resolución de entrada es muy baja (tracks de 48×48), lo que limita la discriminación entre especies visualmente similares; el 18-cls F1 del student atto cae a 78,8 frente a 84,7 del teacher.
- Las etiquetas dependen de la taxonomía de Cacophony (18 clases de producción más `insect`); cambios en el esquema de clases requieren reentrenamiento o remapeo.
- La agregación causal de 5 minutos introduce latencia en la decisión final: las predicciones por track puro son entre 3 y 5 puntos de F1 inferiores a las de la visita completa.
- Licencia CC-BY-SA 4.0: permite uso comercial pero exige atribución y compartir obras derivadas bajo la misma licencia; el código asociado es MIT, con condiciones distintas.
- No se documentan sesgos específicos, tasas de alucinación (no aplica a un clasificador) ni comportamiento en condiciones térmicas extremas (lluvia, niebla, fondos con fuentes de calor).
- El repositorio ocupa 1,7 GB, lo que puede ser relevante en entornos con cuota de almacenamiento ajustada.
- La model card no especifica el número de tokens ni la composición detallada del dataset de entrenamiento más allá del conjunto de evaluación Cacophony 2026.

## Enlaces

- Hugging Face: https://huggingface.co/tonzowonzo/TVAC
- Código (MIT): https://github.com/tonzowonzo/TVAC
- Página del proyecto: https://tonzowonzo.github.io/TVAC/
- Demo WebAssembly: https://tonzowonzo.github.io/TVAC/demo.html
- Hugging Face Space: https://huggingface.co/spaces/tonzowonzo/TVAC
- Proyecto Cacophony: https://cacophony.org.nz
