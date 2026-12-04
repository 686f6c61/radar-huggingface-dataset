# suimmy/few-demo-imitation-dinov3

## Resumen

`few-demo-imitation-dinov3` es un repositorio de artefactos de investigación publicado por el usuario suimmy que acompaña a un estudio sobre aprendizaje por imitación con pocas demostraciones. Contiene dos codificadores visuales ViT-S/16 derivados de DINOv3 de Meta y tres políticas ACT entrenadas sobre el simulador Meta-World, concretamente en la tarea `peg-insert-side-v3`. El objetivo del estudio es determinar si un preentrenamiento autosupervisado con imágenes del dominio específico de la tarea (imágenes del propio escenario robótico) mejora el aprendizaje de una política a partir de muy pocas demostraciones (10, 25 o 50) en comparación con un preentrenamiento sobre imágenes generales de ImageNet.

El modelo no es un modelo de lenguaje ni un asistente conversacional: es un componente de visión para robótica. Cada codificador mantiene la arquitectura exacta de DINOv3 ViT-S/16 (12 bloques, anchura 384, 6 cabezas de atención, parche de 16, 4 tokens de registro, 21.596.544 parámetros) y se ha continuado entrenando desde los pesos de `facebook/dinov3-vits16-pretrain-lvd1689m` con la pérdida LeJEPA durante 26.554 actualizaciones sobre una única NVIDIA A100. La política ACT lee únicamente los 196 tokens de parche de la salida del codificador congelado.

La relevancia del artefacto es metodológica: separa el efecto del dominio de preentrenamiento del resto del pipeline y publica los pesos intermedios y las políticas resultantes con sumas SHA-256 verificables. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su licencia es la DINOv3 License de Meta, no una licencia de código abierto estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-S/16 (DINOv3), 12 bloques, anchura 384, 6 cabezas, parche 16, 4 tokens de registro, RoPE |
| Parametros totales | 21.596.544 por codificador; las políticas ACT pesan 161.711.263 bytes cada una |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen fija de 224 x 224 píxeles, salida de 201 tokens |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch, sin versiones GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible (modelo visual, sin capacidades lingüísticas) |
| Licencia | DINOv3 License (Meta), etiquetada como `other` |
| Formato de pesos | `.pt` de PyTorch (diccionario con claves `spec`, `config` y `backbone`); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

Cada codificador parte de los pesos de DINOv3 ViT-S/16 de Meta (revisión `114c1379950215c8b35dfcd4e90a5c251dde0d32`) y se continúa entrenando con la pérdida LeJEPA: cada vista se atrae hacia la media de dos vistas objetivo, con el regularizador SIGReg de peso 0,05, sin predictor, sin stop-gradient y sin profesor. Se generan 8 vistas de la imagen completa con cambios de color, desenfoque y parches enmascarados, sin recorte, desplazamiento ni volteo, de modo que se preservan las posiciones espaciales. El optimizador es AdamW con weight decay 0,05 y lote de 128; la tasa de aprendizaje máxima del backbone es 5e-5, una décima de la de la cabeza de pérdida (5e-4), para conservar lo aprendido por DINOv3.

El codificador «In-domain» se entrena sobre 200.000 imágenes de 224 x 224 extraídas de 10.000 episodios del experto scriptado en el simulador (20 por episodio); el codificador «General» usa 200.000 imágenes del conjunto de entrenamiento de ImageNet-1k (200 por clase, lado corto redimensionado a 224 y recorte central). Ambos realizan 26.554 actualizaciones en una A100 (6,79 h y 6,49 h respectivamente), lo que equivale a 17 pasadas sobre las 200.000 imágenes (1.562 actualizaciones por pasada), el mayor número entero de pasadas que cabía en un presupuesto de 7 horas por ejecución. Se conservan los pesos de la última actualización. La cabeza de pérdida no se incluye en los ficheros publicados.

## Capacidades

- Extracción de características visuales: produce 201 tokens de anchura 384 (token CLS, 4 de registro y 196 de parche) tras la LayerNorm final.
- Representaciones espaciales preservadas: al no aplicar recorte ni volteo durante el preentrenamiento, los tokens de parche mantienen correspondencia posicional con la imagen de entrada.
- Aprendizaje por imitación con pocas demostraciones: las tres políticas ACT incluidas se entrenan con 10 demostraciones de la tarea `peg-insert-side-v3` de Meta-World y semillas 0, 1 y 2.
- Política de control robótico: cada fichero ACT contiene los pesos del modelo y la media y desviación típica de normalización de sus entradas.
- Codificador congelado: la política consume las características del codificador sin ajustarlo, lo que permite sustituir el codificador sin reentrenar el resto del pipeline.
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto ni capacidades multilingües.

## Casos de uso

- Estudio comparativo de preentrenamiento en dominio frente a preentrenamiento general: el par de codificadores permite aislar el efecto del dominio de las imágenes de preentrenamiento manteniendo idéntica arquitectura, receta y presupuesto de cómputo, lo que facilita réplicas controladas.
- Investigación en aprendizaje por imitación con pocas demostraciones: las tres políticas ACT con 10 demostraciones y semillas distintas sirven como línea base reproducible para comparar nuevas recetas de preentrenamiento o de política.
- Extracción de características para políticas robóticas: el codificador «In-domain» puede congelarse y alimentar un cabezal de acción distinto del ACT original en tareas de manipulación con cámara fija en el mismo tipo de escena.
- Destilación o inicialización de codificadores específicos de dominio: los pesos `dinov3_indomain/backbone.pt` sirven como punto de partida para ajuste fino en escenarios robóticos con pocos datos etiquetados.
- Auditoría de reproducibilidad: las sumas SHA-256 publicadas para codificadores y políticas permiten verificar la integridad de los artefactos en pipelines de evaluación automatizados.
- Evaluación de la sensibilidad a la semilla: las tres políticas con semillas 0, 1 y 2 permiten medir la varianza del entrenamiento con 10 demostraciones antes de extrapolar conclusiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el protocolo y los ficheros, pero no incluye tablas de tasas de éxito en `peg-insert-side-v3` ni comparaciones numéricas entre los codificadores «In-domain» y «General».

## Requisitos de hardware

- VRAM para el codificador: cada `backbone.pt` ocupa 86.466.621 bytes (unos 82,5 MiB); en punto flotante de 32 bits la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- VRAM para la política: cada fichero ACT ocupa 161.711.263 bytes (unos 154 MiB); junto con el codificador, el conjunto completo ronda los 250 MiB en FP32.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA A100; para inferencia basta una RTX 3060, RTX 4060 o superior, e incluso CPU para evaluaciones puntuales.
- Cabe en GPU consumer: sí, sin cuantización, dado el reducido tamaño de ambos componentes.
- Opciones de despliegue: PyTorch con `transformers` (clase `DINOv3ViTModel`, versiones usadas torch 2.11.0 y transformers 5.20.2); no se han publicado integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `suimmy/few-demo-imitation-dinov3` | 21,6 M por codificador | Imagen 224 x 224, salida 201 x 384 | Características visuales y políticas ACT para Meta-World | DINOv3 License | Hugging Face, 0 descargas |
| `facebook/dinov3-vits16-pretrain-lvd1689m` | 21,6 M | Imagen 224 x 224 | Características visuales generales | DINOv3 License | Hugging Face, modelo base |
| `suimmy/few-demo-imitation-scratch` | no disponible | Imagen 224 x 224 | Codificadores LeJEPA desde pesos aleatorios | no disponible | Hugging Face, referenciado en la model card |

## Limitaciones y advertencias

- El alcance es muy acotado: una única tarea de Meta-World (`peg-insert-side-v3`) y un único tipo de cámara; no hay evidencia de generalización a otras tareas, robots o escenas reales.
- Las políticas incluidas solo se entrenaron con 10 demostraciones (semillas 0, 1 y 2); no se publican en este repositorio las de 25 o 50 demostraciones.
- El codificador «In-domain» se preentrenó con imágenes del experto scriptado del simulador, lo que puede introducir sesgos hacia esa distribución y degradar el rendimiento fuera de ella.
- Riesgo de sobreajuste a la apariencia del simulador: cambios de iluminación, texturas o cámara en el mundo real no están cubiertos por el protocolo.
- La licencia DINOv3 License no es de código abierto estándar; el uso comercial requiere revisar los términos de Meta antes de cualquier despliegue en producción.
- El repositorio de código del estudio aparece como privado en la model card, por lo que la reproducibilidad completa depende de que se haga público.
- Los pesos están en `.pt` de PyTorch, formato que requiere `weights_only=True` al cargar; no hay versiones en safetensors ni cuantizadas.
- Sin datos de benchmarks publicados, no es posible afirmar que el preentrenamiento en dominio mejore al general en esta tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/suimmy/few-demo-imitation-dinov3
- Codificadores desde pesos aleatorios (LeJEPA): https://huggingface.co/suimmy/few-demo-imitation-scratch
- Modelo base DINOv3 ViT-S/16: https://huggingface.co/facebook/dinov3-vits16-pretrain-lvd1689m
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license
- Repositorio de código del estudio (privado según la model card): https://github.com/Suimmy/few-demo-imitation
- Paper LeJEPA (arXiv:2511.08544): https://arxiv.org/abs/2511.08544
- Paper DINOv3 (arXiv:2508.10104): https://arxiv.org/abs/2508.10104
- Paper ACT / ALOHA (arXiv:2304.13705): https://arxiv.org/abs/2304.13705
- Paper Meta-World (arXiv:1910.10897): https://arxiv.org/abs/1910.10897
