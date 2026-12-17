# zhenqis123/TactoHand

## Resumen

TactoHand es un modelo de visión por computador para vídeo que estima interacción mano-objeto a partir de vídeo RGB: predice contacto, proximidad, fuerza normalizada y visibilidad para ambas manos. Lo publica el usuario zhenqis123 (repositorio asociado BeingBeyond/Tactohand) y se distribuye como checkpoint de investigación en Hugging Face, con 11,5 GB de tamaño de repositorio y cero descargas en el momento de la consulta.

El modelo parte de un backbone DINOv3 ViT-L (`timm/vit_large_patch16_dinov3.lvd1689m`) afinado sobre el dataset propio TactoHand. Trabaja con entradas de 256 píxeles y ventanas de 32 fotogramas muestreadas a 10 Hz, lo que equivale a 3,2 segundos de contexto temporal por inferencia. La inferencia es solo RGB: no requiere assets MANO ni datasets preprocesados, lo que reduce la barrera de despliegue frente a pipelines de reconstrucción de mano tradicionales.

Su relevancia radica en que aborda una tarea poco cubierta (estimar contacto y fuerza aparente en interacción mano-objeto desde vídeo monoculo) con un backbone de última generación y una licencia permisiva para el código y los pesos propios, aunque con la restricción heredada de la licencia DINOv3 en el backbone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv3 ViT-L, patch 16) con procesamiento temporal de ventanas de vídeo |
| Parametros totales | no disponible (backbone ViT-L; el conteo exacto del checkpoint no se indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32 fotogramas a 10 Hz (ventana temporal de 3,2 s); resolución de entrada 256 px |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (etiquetas del repositorio; la tarea es de visión, no de texto) |
| Licencia | MIT para contribuciones propias; pesos del backbone sujetos a DINOv3 License |
| Formato de pesos | checkpoint `tactohand.ckpt` acompañado de configuración `tactohand.yaml` |

Otros datos del repositorio: checkpoint publicado en epoch 235 (entrenamiento epoch 236), global step 66080, pérdida de validación 0.12714 (`epoch/objective/val/total`). Modelo base: `timm/vit_large_patch16_dinov3.lvd1689m`. Tamaño del repo: 11,5 GB.

## Arquitectura y entrenamiento

TactoHand se construye sobre un Vision Transformer grande de DINOv3 (ViT-L, patch 16), inicializado desde los pesos de `timm/vit_large_patch16_dinov3.lvd1689m` y afinado para una tarea de regresión densa sobre vídeo. La entrada son ventanas de 32 fotogramas a 10 Hz con resolución de 256 píxeles, de modo que el modelo combina información espacial por fotograma con agregación temporal a lo largo de la ventana. El checkpoint conserva estado de entrenamiento además de los pesos de inferencia, y la configuración `tactohand.yaml` actúa como fichero portable de inferencia.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de alineación como RLHF o DPO (poco habituales en tareas de visión de regresión). El dataset asociado es `zhenqis123/TactoHand`, publicado como repositorio de datos y recursos preprocesados. Las salidas del modelo son predicciones normalizadas de fuerza, no fuerzas físicas en newtons, lo que implica que la calibración a unidades reales queda fuera del alcance del checkpoint.

## Capacidades

- Predicción de contacto mano-objeto a partir de vídeo RGB.
- Estimación de proximidad entre mano y objeto.
- Predicción de fuerza normalizada (no en newtons) para ambas manos.
- Estimación de visibilidad de cada mano en la escena.
- Procesamiento de vídeo con ventanas temporales de 32 fotogramas a 10 Hz.
- Inferencia solo RGB, sin necesidad de assets MANO ni datasets preprocesados.
- Soporte bilingüe en la documentación (inglés y chino); la tarea en sí es visual y no depende del idioma.
- No se documentan capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso ni visión genérica más allá de la tarea específica de interacción mano-objeto.

## Casos de uso

- Análisis de manipulación en robótica: el modelo puede estimar contacto y fuerza normalizada en vídeos de demostraciones humanas para etiquetar episodios de agarre y alimentar políticas de imitación, gracias a su ventana de 32 fotogramas que captura la dinámica del agarre.
- Evaluación ergonómica y de seguridad laboral: a partir de vídeo de operarios manipulando herramientas, se pueden detectar contactos prolongados y picos de fuerza normalizada para señalar tareas de riesgo.
- Rehabilitación y seguimiento clínico: el modelo permite cuantificar la interacción de la mano con objetos en vídeos de ejercicios, sin requerir marcadores ni guantes instrumentados, al trabajar solo con RGB.
- Interacción persona-ordenador sin dispositivos: en aplicaciones de realidad aumentada o interfaces gestuales, la predicción de contacto y visibilidad permite discriminar cuándo la mano toca un objeto virtual y cuándo solo se aproxima.
- Anotación automática de datasets de vídeo: el modelo puede preetiquetar contacto y proximidad en grandes colecciones de vídeo para acelerar la curación de datos de interacción mano-objeto.
- Investigación en percepción de affordances: las salidas de contacto y proximidad sirven como señal auxiliar para estudiar qué regiones de un objeto son agarrables en vídeos no controlados.
- Control de calidad en líneas de montaje: con cámaras RGB fijas, el modelo puede verificar que un operario realiza el contacto esperado con la pieza y detectar agarres anómalos mediante la fuerza normalizada estimada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato cuantitativo reportado en la model card es la pérdida de validación del checkpoint (0.12714 en `epoch/objective/val/total`), que no es comparable directamente con métricas estándar de benchmarks públicos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con un backbone ViT-L (del orden de cientos de millones de parámetros) y entradas de 256 px en ventanas de 32 fotogramas, se espera un consumo moderado en GPU de gama alta, pero el dato exacto no está publicado.
- GPU recomendadas: no disponible. Por el tamaño del backbone y el procesamiento temporal, se recomienda una GPU con al menos 16 GB de VRAM para inferencia en precisión completa; no hay validación publicada.
- ¿Cabe en GPU de consumo? No disponible. El tamaño del repositorio (11,5 GB) incluye estado de entrenamiento, por lo que el checkpoint de inferencia puede ser sustancialmente menor que el total del repo.
- Opciones de despliegue: el repositorio de código (BeingBeyond/Tactohand) y la configuración `tactohand.yaml` sugieren un pipeline de inferencia propio basado en PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no aplican a un modelo de visión de este tipo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia estructural, el modelo se apoya en el backbone DINOv3 ViT-L de `timm`, pero no se ofrecen métricas frente a alternativas de estimación de contacto mano-objeto.

| Modelo | Parametros | Contexto temporal | Licencia | Disponibilidad |
|---|---|---|---|---|
| TactoHand | no disponible (backbone ViT-L) | 32 fotogramas a 10 Hz | MIT + DINOv3 License | Hugging Face |
| Alternativas de estimación de contacto mano-objeto | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las salidas de fuerza son predicciones normalizadas, no fuerzas físicas en newtons; no deben usarse como medida calibrada sin un proceso de calibración adicional.
- El modelo está entrenado para vídeo RGB a 10 Hz y ventanas de 32 fotogramas; el rendimiento fuera de ese régimen de muestreo o con ventanas más cortas no está documentado.
- La licencia MIT cubre las contribuciones propias, pero los pesos del backbone DINOv3 están sujetos a la DINOv3 License, que puede imponer restricciones adicionales para uso comercial; es necesario revisar `LICENSE-DINOv3.md` antes de desplegar en producción.
- No se documentan sesgos conocidos ni evaluaciones de robustez ante dominios distintos (iluminación, oclusiones, cámaras no vistas).
- El repositorio tiene cero descargas y un solo like en el momento de la consulta, lo que indica que es un release de investigación sin validación comunitaria extensa.
- No se especifican métricas de error (por ejemplo, error de contacto o de fuerza) que permitan juzgar la fiabilidad en producción.
- El checkpoint incluye estado de entrenamiento además de los pesos de inferencia, lo que incrementa el tamaño de descarga y requiere usar la configuración `tactohand.yaml` para una inferencia portable.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/zhenqis123/TactoHand
- Hugging Face (dataset): https://huggingface.co/datasets/zhenqis123/TactoHand
- Repositorio de código: https://github.com/BeingBeyond/Tactohand
- Paper: https://arxiv.org/abs/2610.39585
- Sitio del proyecto: https://zhenqis123.github.io/tactohand-site/
- Backbone base: https://huggingface.co/timm/vit_large_patch16_dinov3.lvd1689m
