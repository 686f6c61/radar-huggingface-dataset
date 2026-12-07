# Yifei2vec/dino-idm

## Resumen

DINO IDM (identificador `Yifei2vec/dino-idm`) es un modelo de dinámica inversa para robótica de manipulación. Dado un vídeo de la cámara de muñeca del brazo robótico y el estado del efector final en el primer fotograma, predice la trayectoria del efector final en el marco de la base del robot (posición, rotación y apertura de pinza) que el vídeo muestra. La salida es propiocepción, no control de bajo nivel: el robot la ejecuta a través de su propio URDF e IK.

El modelo parte del backbone DINOv3 ViT-L/16 (LVD-1689M) de Meta, afinado por completo, y añade capas de atención cruzada entre fotogramas de estilo DA3 junto con una rama de propiocepción basada en mezcla de transformers. Cuenta con 506,9 millones de parámetros en total (303,2 M visuales, 202,6 M en la rama de propiocepción y 1,1 M en entrada/salida de propiocepción) y se distribuye en dos checkpoints con horizontes de 1 s (32 pasos) y 4 s (128 pasos) a 30 Hz.

Es relevante porque aborda una tarea poco cubierta: extraer acciones de robot a partir de vídeo de muñeca sin necesidad de teleoperación ni de etiquetas de acción explícitas, lo que facilita el aprendizaje a partir de vídeos de manipulación. El repositorio contiene únicamente los pesos, no la implementación, y no es cargable con `transformers` ni `torch.hub`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv3 ViT-L/16 con capas cross-frame estilo DA3 y rama de propiocepción mixture-of-transformers |
| Parametros totales | 506,9 M (303,2 M visuales + 202,6 M rama propiocepción + 1,1 M E/S propiocepción) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 pasos temporales (4 s a 30 Hz); variante de 32 pasos (1 s) |
| Tipos de cuantizacion | no disponible (pesos en fp32; inferencia bajo autocast bf16) |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ficheros `.pt` (pickle de PyTorch con diccionario `format`, `model`, `config`, `step`, `weights`, `dtype`) |

## Arquitectura y entrenamiento

El modelo es un transformer de visión con atención selectiva entre fotogramas. Las capas 0 a 7 aplican atención solo dentro de cada fotograma. Las capas 8 a 16, 18, 20 y 22 mantienen los parches dentro de su fotograma, pero permiten que los tokens de resumen y los de propiocepción atiendan entre fotogramas. Las capas 17, 19, 21 y 23 realizan una atención conjunta sobre todos los tokens de todos los fotogramas y los tokens de propiocepción. Cada fotograma aporta los tokens de parche de DINOv3 más 5 tokens de resumen (cls y 4 de almacenamiento); hay un token de estado conocido en t = 0 y un token de consulta por cada paso predicho. La rama de propiocepción, desde la capa 8, dispone de QKV, proyección, normas y MLP propios, y comparte una única softmax con los tokens visuales. La codificación temporal es una rotación 1-D por token con periodos de 2 a 1000 pasos. La lectura predice la posición como desplazamiento respecto a t = 0, la rotación como rotación aplicada a la de t = 0 y la pinza como apertura absoluta.

El entrenamiento parte de DINOv3 ViT-L/16 (LVD-1689M) y usa episodios de manipulación robótica multi-fuente con cámaras de muñeca, con etiquetas de estados futuros del efector final en el marco del robot. La pérdida es smooth L1 sobre acciones delta normalizadas de la cámara de muñeca (modelo de 1 s) y sobre incrementos de 8 pasos (modelo de 4 s). El optimizador es GMuon sobre pesos 2-D por bloques y AdamW para el resto, con weight decay 1e-3, recorte de gradiente 1.0 y EMA 0.995. El modelo de 1 s se entrena 40 000 pasos con batch global 2048 y el de 4 s parte de los pesos del de 1 s y se entrena 20 000 pasos con batch global 1024.

## Capacidades

- Predicción de trayectoria del efector final (posición en metros y rotación 6D) en el marco de la base del robot a partir de vídeo de muñeca.
- Predicción de apertura de pinza en el rango aproximado [0, 1].
- Horizontes de 1 s (32 pasos) y 4 s (128 pasos) a 30 Hz.
- Entrada de estado inicial del efector final de 10 dimensiones (posición, rotación 6D y apertura de pinza).
- Manejo de tiempos de fotograma no enteros tras el redondeo, mediante el tensor de tiempos por fotograma.
- No realiza control de bajo nivel; la salida es propiocepción para ejecución vía URDF/IK.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Aprendizaje a partir de vídeo de manipulación: convertir demostraciones grabadas con cámara de muñeca en trayectorias ejecutables por el robot, sin teleoperación ni etiquetas de acción.
- Etiquetado automático de datasets robóticos: generar estados del efector final a 30 Hz para episodios existentes y entrenar políticas downstream con supervisión densa.
- Evaluación de políticas: comparar la trayectoria predicha por el modelo con la ejecutada por una política para detectar desviaciones en el espacio de tareas.
- Reconstrucción de propiocepción perdida: estimar la trayectoria del efector final cuando los registros de estado del robot son incompletos o ruidosos.
- Segmentación y análisis de episodios: usar los incrementos de 8 pasos del modelo de 4 s para detectar cambios locales de movimiento con alta sensibilidad.
- Generación de datos sintéticos de acción: producir pares vídeo-acción para aumentar datasets de imitación en dominios con pocas demostraciones.
- Planificación de alto nivel asistida: proporcionar al planificador una referencia de trayectoria de 4 s que luego se resuelve con IK en el robot real.

## Benchmarks y rendimiento

Evaluación sobre 1019 ventanas retenidas de 4 s de episodios de validación de 12 fuentes de datos. El error de posición es la distancia entre la posición predicha y la real del efector final en el paso t.

| Modelo | Error medio de posición en 128 pasos | t = 32 | t = 64 | t = 128 | Error de rotación en t = 128 |
|---|---|---|---|---|---|
| Modelo de 4 s, una pasada | 6,0 mm | 4,1 mm | 6,2 mm | 10,3 mm | 1,26° |
| Modelo de 1 s, encadenado 4 veces | 6,2 mm | 4,2 mm | 6,7 mm | 10,5 mm | 1,29° |

El modelo de 4 s es claramente mejor en movimiento local (678 frente a 341 ventanas en incrementos de 8 pasos, test de signos p = 2e-26), mientras que en trayectoria absoluta ambos están próximos (537 frente a 482 ventanas, p = 0,09). El error del modelo de 4 s crece de forma aproximadamente lineal con t; la mediana se mantiene en torno al 5 % del movimiento real, cuya mediana es de 105 mm en t = 128.

## Requisitos de hardware

- VRAM estimada: cada checkpoint pesa unos 2 GB en fp32; con autocast bf16 la inferencia requiere aproximadamente 3-4 GB de VRAM, sin contar el código del modelo.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para una sola muestra; A100 o H100 para lotes grandes o evaluación por lotes.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares.
- Opciones de despliegue: no hay soporte en vLLM, llama.cpp, Ollama ni TGI; requiere cargar el pickle con `torch.load(path, weights_only=False)` y disponer de la implementación `DinoDA3MoT`, que no se incluye en el repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto temporal | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DINO IDM (este modelo) | 506,9 M | 128 pasos (4 s) y 32 pasos (1 s) | Dinámica inversa desde vídeo de muñeca | Apache 2.0 | Pesos en HF, sin código |
| DINOv3 ViT-L/16 | 303,2 M | no aplica (visión por fotograma) | Backbone visual general | no disponible | Pesos en HF |
| Alternativas de dinámica inversa robótica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables de dinámica inversa en la información proporcionada.

## Limitaciones y advertencias

- El repositorio contiene solo los pesos; la implementación `DinoDA3MoT` no está incluida y los ficheros no se cargan con `transformers` ni `torch.hub`.
- Los ficheros son pickles de PyTorch y requieren `torch.load(..., weights_only=False)`; deben cargarse solo desde fuentes de confianza.
- El modelo no realiza control de bajo nivel: la salida debe ejecutarse mediante URDF e IK del robot concreto.
- La entrada debe respetar el preprocesado de entrenamiento: recorte de relación de aspecto a [1/2, 2], redimensionado bicúbico a unos 256² píxeles con lados múltiplos de 16, normalización ImageNet interna y tiempos de fotograma calculados con `round(anchor + t * fps / 30)`.
- El error de posición crece de forma aproximadamente lineal con el horizonte; en t = 128 alcanza 10,3 mm de media.
- El modelo se ha entrenado con cámaras de muñeca y estados en el marco de la base del robot; no se documenta su comportamiento con otras cámaras, morfologías o marcos de referencia.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas por tratarse de un modelo no lingüístico.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales sobre los datos de entrenamiento.
- No se han publicado resultados de latencia ni de throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yifei2vec/dino-idm
- Modelo base DINOv3 ViT-L/16: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Paper de DINOv3: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
