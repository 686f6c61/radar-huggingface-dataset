# PHANES-AI/TouchAnything-v2

## Resumen

TouchAnything v2 es un modelo de vision por computador orientado a robotica que predice contacto tactil y su intensidad relativa a partir de video, sobre la superficie palmar de la malla MANO de 778 vertices. Lo desarrolla PHANES-AI y se publica como pesos preentrenados (epoch 17) en formato safetensors, acompanado del repositorio de codigo TouchAnything_v2 y del proyecto complementario TouchWAM. No es un modelo de lenguaje: es un cabezal de percepcion fisica para manos roboticas y avatares, y su relevancia actual esta en la creciente demanda de senales de contacto para manipulacion, retargeting y simulacion tactil.

Tecnicamente combina un backbone visual DINOv3 ViT-B/16 con un decodificador de superficie de dos capas sobre la malla MANO, y una ventana temporal de 8 frames con atencion completa. La salida se restringe a 404 vertices palmares (278 de dedos y 126 de palma), excluyendo el dorso y el borde de la muneca, y entrega dos senales: probabilidad binaria de contacto con umbral 0,5 e intensidad relativa adimensional en el rango [0, 1].

El modelo es relevante porque aborda un problema poco cubierto: estimar contacto fisico denso desde video sin sensores tactiles dedicados, lo que habilita pipelines de aprendizaje por imitacion y evaluacion de agarres usando solo camaras. Su alcance es limitado y especializado, con rendimiento notablemente mejor en dominio que fuera de distribucion, y con una licencia derivada de DINOv3 que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone DINOv3 ViT-B/16 (bloques 10-11 entrenados) + decodificador de superficie MANO de 2 capas (d_model=128, 4 cabezas, self-attention geodesica de 5 buckets) |
| Parametros totales | no disponible (pesos de 334 MB en FP32, 278 tensores) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana temporal fija T=8 frames con atencion completa |
| Tipos de cuantizacion | no disponible (publicado en FP32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | dinov3-license (derivada de DINOv3 de Meta); requiere cumplir ademas la licencia MANO |
| Formato de pesos | safetensors (weights-only, sin buffers de malla MANO) |

## Arquitectura y entrenamiento

El modelo procesa frames de 224x224 con DINOv3 ViT-B/16, que produce 196 tokens de parche de dimension 768. Solo se entrenan los bloques 10 y 11 del backbone, lo que sugiere un ajuste fino parcial sobre caracteristicas visuales preentrenadas. Sobre esas caracteristicas actua un decodificador de superficie de dos capas que opera sobre la malla MANO de 778 vertices con d_model=128 y 4 cabezas de atencion, usando self-attention geodesica agrupada en 5 buckets para respetar la topologia de la mano.

La componente temporal emplea una ventana de T=8 frames con atencion completa; en inferencia se usa stride=2 con pesos de solapamiento triangular [1,2,3,4,4,3,2,1] para suavizar las predicciones entre ventanas. La salida se limita a 404 vertices palmares. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset (se mencionan 7 fuentes en dominio y 2 fuentes OOD de evaluacion: H2O y OakInk2) ni si hubo RLHF o DPO, algo por otra parte ajeno a este tipo de modelo. Tampoco se detalla la funcion de perdida mas alla de las dos cabezas de salida (contacto binario e intensidad relativa).

## Capacidades

- Prediccion de contacto tactil binario por vertice palmar de MANO con umbral configurable (por defecto 0,5).
- Estimacion de intensidad relativa de contacto en el rango [0, 1], adimensional, no calibrada en kPa.
- Procesamiento de video con contexto temporal de 8 frames y agregacion por solapamiento triangular.
- Salida restringida a la superficie palmar (404 vertices: 278 de dedos y 126 de palma); no cubre dorso ni borde de muneca.
- Integracion con el ecosistema MANO: requiere el fichero MANO_RIGHT.pkl y MANO_RIGHT_lbs.npz aportados por el usuario.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo perceptivo de regresion densa.
- No incluye vision generativa, audio ni modo de razonamiento explicito.

## Casos de uso

- Aprendizaje por imitacion en robotica: usar las predicciones de contacto como senal de recompensa o supervision auxiliar en politicas de manipulacion entrenadas con video de demostraciones, aprovechando la ventana temporal de 8 frames.
- Evaluacion de agarres en simulacion: comparar el mapa de contacto predicho sobre los 404 vertices palmares con el contacto fisico esperado para puntuar la calidad de un agarre antes de ejecutarlo en hardware real.
- Retargeting de manos humanas a manos roboticas: transferir el patron de contacto estimado desde video de una mano humana a la malla MANO y de ahi a la cinematica de una mano robotica con menos grados de libertad.
- Anotacion automatica de datasets tactiles: preetiquetar secuencias de video con mapas de contacto e intensidad relativa para reducir el coste de anotacion manual, con revision humana posterior.
- Percepcion complementaria en robots con sensores tactiles escasos: usar la prediccion visual como estimacion previa o respaldo cuando la cobertura de sensores fisicos es limitada.
- Analisis de interaccion mano-objeto en video: detectar que regiones de la palma contactan con un objeto a lo largo del tiempo para estudios de ergonomia, animacion o captura de movimiento.
- Preentrenamiento de cabezales especificos: reutilizar los pesos como inicializacion para tareas derivadas (fuerza, deslizamiento, clasificacion de tipo de agarre) gracias a que se distribuyen como weights-only.

## Benchmarks y rendimiento

Resultados publicados en la model card (FP32, umbral 0,5):

| Split de evaluacion | Contact F1 (%) | Binned AP (%) |
|---|---:|---:|
| 7-Source in-domain VAL (macro) | 59,45 | 60,62 |
| 7-Source in-domain TEST (macro) | 58,93 | 60,68 |
| Unseen OOD - H2O TEST | 29,70 | 23,87 |
| Unseen OOD - OakInk2 TEST | 46,18 | 38,41 |
| All 9-Source TEST (macro) | 54,26 | 54,11 |

La caida de rendimiento en H2O (F1 29,70) frente al dominio propio (58,93) indica una generalizacion limitada a distribuciones no vistas. No se han publicado en la informacion disponible comparaciones con otros modelos de estimacion de contacto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Por el tamano del checkpoint (334 MB en FP32) y un backbone ViT-B/16, la inferencia en FP32 deberia caber holgadamente en GPUs de consumo, aunque el consumo real depende del codigo de inferencia y del tamano de lote.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos unos pocos GB de VRAM; una RTX 3060 o superior es suficiente para lotes pequenos segun el tamano de los pesos. Para evaluacion a gran escala, A100 o H100 reducen el tiempo por frame.
- Cabe en GPU de consumo: si, con alta probabilidad, dado el tamano del checkpoint; no se documenta un minimo oficial.
- Opciones de despliegue: PyTorch nativo (libreria declarada), con el codigo del repositorio TouchAnything_v2. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia cualitativa, el modelo se situa en la categoria de estimacion de contacto mano-objeto desde video sobre malla MANO, junto a trabajos academicos de reconstruccion de mano y prediccion de contacto, pero no se aportan cifras que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto temporal | Licencia | Disponibilidad |
|---|---|---|---|---|
| TouchAnything v2 | no disponible | T=8 frames | dinov3-license + MANO | Hugging Face (PHANES-AI) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Generalizacion limitada fuera de distribucion: F1 de 29,70 en H2O y 46,18 en OakInk2 frente a 58,93 en dominio. No debe asumirse un rendimiento estable en escenarios nuevos sin validacion.
- Cobertura parcial: solo 404 vertices palmares; no predice contacto en dorso ni borde de muneca, lo que puede infraestimar contactos reales.
- Intensidad relativa adimensional: los valores en [0, 1] no estan calibrados en unidades fisicas (kPa) y no deben usarse como medida de fuerza.
- Dependencia de MANO: el checkpoint no incluye buffers de malla; el usuario debe obtener MANO_RIGHT.pkl desde mano.is.tue.mpg.de y cumplir la licencia MANO, que restringe el uso comercial.
- Licencia DINOv3: el uso comercial esta condicionado por la DINOv3 License de Meta; es necesario revisar sus terminos antes de desplegar en produccion.
- Riesgo de error en oclusiones y manos fuera de cuadro: al depender de un backbone visual, el rendimiento cae cuando la palma no es visible o hay oclusiones severas, algo no cuantificado en la informacion disponible.
- Estado del arte reciente y sin adopcion: 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente conocida.
- Sin datos de sesgo: no se documentan analisis de sesgo por tono de piel, iluminacion o tipo de objeto, un riesgo relevante en vision aplicada a robotica.
- No apto para tareas de lenguaje, agentes o tool calling: su ambito es exclusivamente perceptivo y de regresion densa sobre malla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PHANES-AI/TouchAnything-v2
- Coleccion TouchAnything v2: https://huggingface.co/collections/PHANES-AI/touchanything-v2-6b17ed130cc3ba9e202b8e1a
- Codigo: https://github.com/PhanesAI/TouchAnything_v2
- Proyecto complementario TouchWAM: https://github.com/PhanesAI/TouchWAM
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
- MANO (registro y licencia): https://mano.is.tue.mpg.de/
