# omkar334/solar-filament-segmentation

## Resumen

Solar filament segmentation es un conjunto de pesos publicado por el usuario omkar334 que implementa la solución completa al Solar Filament Segmentation Challenge 2026, una competición centrada en la detección y segmentación de filamentos solares sobre imágenes H-alpha de la red GONG (Global Oscillation Network Group) y del instrumento MAGFiLO. No se trata de un modelo único, sino de un pipeline de doce archivos de pesos que combina dos detectores YOLO11s-seg, tres refinadores de recorte sembrados por caja, una U-Net densa, un selector LightGBM y cinco U-Nets de segunda etapa.

El sistema resuelve un problema de segmentación de instancias en un dominio científico muy específico: los filamentos solares son estructuras alargadas y de bajo contraste que requieren detección precisa y separación entre instancias solapadas. La aproximación es eminentemente práctica y de ingeniería aplicada, orientada a maximizar la métrica Panoptic Quality (PQ) del desafío, con un resultado de 0,4626 en validación cruzada out-of-fold sobre las 707 imágenes de entrenamiento y 0,41 en el leaderboard público.

La relevancia del artefacto es acotada pero clara: sirve como referencia reproducible para investigación en física solar y como ejemplo de pipeline híbrido que encadena detectores, refinadores y clasificadores clásicos. No es un modelo de lenguaje ni un modelo fundacional; es un sistema de visión por computador especializado, con licencia Apache 2.0 sobre los pesos pero con una dependencia crítica de Ultralytics YOLO11, cuyo código está bajo AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline hibrido: 2x YOLO11s-seg (deteccion/segmentacion de instancias), 3 refinadores de recorte sembrados por caja, 1 U-Net densa, 1 selector LightGBM, 5 U-Nets de etapa 2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 en los pesos; los detectores derivan de Ultralytics YOLO11 (AGPL-3.0) |
| Formato de pesos | archivos `.pt` de PyTorch (12 archivos, repo de 1,5 GB) |

## Arquitectura y entrenamiento

El pipeline es una cascada de etapas heterogeneas. En primer lugar, dos detectores YOLO11s-seg afinados desde los pesos preentrenados de Ultralytics operan a dos resoluciones de entrada (1024 y 1536 píxeles), generando cajas y mascaras candidatas. A continuacion, tres refinadores de recorte sembrados por caja reprocesan cada region propuesta para mejorar los limites de las instancias. Una U-Net densa aporta una segmentacion semantica de apoyo, y un selector LightGBM decide que combinacion de candidatos conservar. Finalmente, cinco U-Nets de segunda etapa refinan las mascaras seleccionadas.

El entrenamiento se realizo sobre las 707 imagenes del conjunto de entrenamiento del desafio, con validacion cruzada para reportar la metrica out-of-fold. No se especifican en la informacion disponible el numero de epocas, la composicion exacta del dataset, ni si hubo aumentos de datos o tecnicas de regularizacion concretas. La innovacion principal es el diseno de ensamblado en cascada con un selector aprendido (LightGBM) que integra senales de multiples modelos, en lugar de depender de un unico segmentador.

## Capacidades

- Deteccion y segmentacion de instancias de filamentos solares en imagenes H-alpha.
- Segmentacion panoptica (clasificacion semantica mas separacion de instancias) evaluada con Panoptic Quality.
- Procesamiento a dos resoluciones (1024 y 1536 píxeles) mediante detectores independientes.
- Refinamiento iterativo de mascaras en dos etapas con U-Nets.
- Seleccion aprendida de candidatos mediante LightGBM.
- Inferencia de aproximadamente 1 segundo por imagen en una GPU.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Investigacion en fisica solar: el pipeline permite segmentar filamentos en series temporales de imagenes GONG H-alpha para estudiar su evolucion, latitud de aparicion y relacion con erupciones. La resolucion dual y el refinamiento en cascada son adecuados para estructuras alargadas de bajo contraste.
- Reproduccion de resultados del desafio: sirve como linea base reproducible para el Solar Filament Segmentation Challenge 2026, con notebook y script de descarga de pesos que permiten replicar el PQ de 0,4626 en validacion.
- Generacion de catalogos de filamentos: integrado en un pipeline de procesamiento por lotes, puede producir catalogos de instancias segmentadas a partir de archivos FITS o PNG, con ~1 s por imagen en GPU, lo que permite procesar miles de imagenes en horas.
- Benchmarking de segmentadores: el ensamblado YOLO + U-Net + LightGBM puede usarse como referencia para comparar nuevas arquitecturas de segmentacion de instancias en dominios cientificos.
- Prototipado de sistemas de alerta solar: aunque no es un sistema de prediccion, las mascaras generadas pueden alimentar modelos posteriores de clasificacion de actividad solar.
- Docencia y divulgacion: el codigo y el informe tecnico asociados sirven como ejemplo didactico de pipeline de vision por computador con multiples etapas y metricas panopticas.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Panoptic Quality (out-of-fold) | 0,4626 | 707 imagenes de entrenamiento |
| Panoptic Quality (leaderboard publico) | 0,41 | Leaderboard del desafio |
| Tiempo de inferencia | ~1 s por imagen | Una GPU (modelo no especificado) |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 1,5 GB, por lo que los pesos caben holgadamente en GPUs de 8 GB o mas, aunque el pico de memoria durante la inferencia a 1536 píxeles puede ser mayor.
- GPU recomendadas: no especificadas por el autor; por el tamano del pipeline, una RTX 3090, RTX 4090, A100 o H100 son opciones razonables.
- Cabe en GPU de consumo: probablemente si, en tarjetas con 8-16 GB de VRAM, aunque no confirmado por el autor.
- Opciones de despliegue: inferencia via PyTorch y el paquete `ultralytics`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a vision).
- Latencia y throughput: aproximadamente 1 segundo por imagen en una GPU, segun la model card.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de segmentacion de filamentos solares ni con segmentadores genericos de instancias.

## Limitaciones y advertencias

- El pipeline esta especializado exclusivamente en imagenes solares H-alpha de GONG/MAGFiLO; no generaliza a otros dominios de imagen sin reentrenamiento.
- El rendimiento en el leaderboard publico (PQ 0,41) es inferior al de validacion out-of-fold (0,4626), lo que sugiere cierta brecha de generalizacion.
- Los detectores derivan de Ultralytics YOLO11, licenciado bajo AGPL-3.0; el uso en productos de codigo cerrado requiere revisar los terminos de esa licencia, aunque los pesos se distribuyan como Apache 2.0.
- El codigo de inferencia importa el paquete `ultralytics`, por lo que la dependencia de AGPL-3.0 se extiende al software de ejecucion.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto o idioma, al no ser un modelo de lenguaje.
- No se especifican los datos exactos de entrenamiento, epocas ni estrategia de aumento, lo que dificulta evaluar la robustez ante condiciones de imagen distintas.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/omkar334/solar-filament-segmentation
- Repositorio GitHub (codigo, notebook, informe tecnico y registro de experimentos): https://github.com/omkar-334/solar-filament-segmentation
- Manifiesto de archivos con nombres, tamanos y hashes SHA-256: `MANIFEST.json` dentro del repositorio de Hugging Face.
