# rohitbisht02/FaceSense-AI-ResNet50

## Resumen
FaceSense AI – ResNet50 es un clasificador de expresiones faciales desarrollado por rohitbisht02 como proyecto educativo y de portfolio. Se basa en una red convolucional ResNet50 preentrenada en ImageNet y ajustada mediante transferencia de aprendizaje sobre el conjunto FER-2013 para predecir siete categorias de emocion (angry, disgust, fear, happy, neutral, sad y surprise).

El modelo procesa imagenes faciales de 224 × 224 pixeles y 3 canales, y forma parte de la aplicacion web FaceSense AI, que combina el clasificador con deteccion facial YuNet, procesado de imagen con OpenCV y un backend FastAPI. El repositorio pesa 0,3 GB y contiene unicamente los pesos entrenados.

Su relevancia es limitada pero util como referencia docente: documenta de forma transparente el pipeline de transfer learning, la seleccion por Macro F1 y la evaluacion por clase sobre un split agrupado, con una accuracy de test de 64,89 % sobre 3.398 imagenes. No esta pensado para uso en produccion ni para decisiones de alto riesgo.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | ResNet50 (red neuronal convolucional) |
| Parametros totales | no disponible (ResNet50 estandar ronda los 25,5 M, dato no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 224 × 224 × 3) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (etiquetas en ingles) |
| Licencia | MIT |
| Formato de pesos | checkpoint de PyTorch (libreria pytorch) |

## Arquitectura y entrenamiento
Se trata de una ResNet50 inicializada con pesos preentrenados de ImageNet V2 y adaptada a clasificacion de 7 clases mediante una cabeza clasificadora. El entrenamiento usa imagenes de 224 × 224 pixeles, batch size 16, optimizador AdamW con learning rate de 0,00001 para el backbone y 0,0001 para el clasificador, weight decay de 0,0001 y semilla aleatoria 42. La seleccion del mejor checkpoint se realiza por Macro F1 de validacion.

El conjunto de datos es FER-2013, compuesto por imagenes faciales en escala de grises etiquetadas en siete emociones; las imagenes se han reescalado y convertido a 3 canales para alimentar el backbone. La evaluacion se realizo sobre un conjunto de test retenido de 3.398 imagenes con un split agrupado (group-aware), lo que reduce la fuga de informacion entre particiones. No se documenta el numero de tokens ni el uso de RLHF o DPO, al no tratarse de un modelo de lenguaje.

## Capacidades
- Clasificacion de imagenes faciales en siete categorias de emocion: angry, disgust, fear, happy, neutral, sad y surprise.
- Prediccion de etiqueta unica por imagen con probabilidades por clase.
- Integracion con deteccion facial mediante YuNet y preprocesado con OpenCV en el pipeline de la aplicacion.
- Inferencia servida via FastAPI en el proyecto FaceSense AI.
- No dispone de tool calling, generacion de texto, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso
- Demostraciones educativas de transfer learning: el modelo sirve como ejemplo reproducible de ajuste fino de ResNet50 sobre un dataset de vision clasico, con hiperparametros y metrica de seleccion documentados.
- Prototipos de interfaz web de analisis facial: la aplicacion FaceSense AI integra el modelo con YuNet y FastAPI para mostrar predicciones en tiempo real sobre imagenes subidas por el usuario.
- Experimentacion en investigacion de vision por computador: util como linea base (accuracy 64,89 %, Macro F1 59,71 %) para comparar tecnicas de aumento de datos, regularizacion o cambios de backbone sobre FER-2013.
- Evaluacion de tecnicas de particion de datos: el uso de un split group-aware permite estudiar como afecta la fuga de identidad a las metricas reportadas en tareas de reconocimiento de expresiones.
- Docencia en etica de la IA: el modelo ilustra de forma explicita las limitaciones de inferir estados emocionales internos a partir de expresiones faciales visibles.
- Analisis offline de imagenes en entornos controlados: puede procesarse un conjunto de imagenes con el pipeline de OpenCV y el checkpoint para obtener una distribucion de etiquetas por clase, sin uso en tiempo real ni en decisiones sensibles.

## Benchmarks y rendimiento
| Metrica | Resultado |
|---|---:|
| Test accuracy | 64,89 % |
| Macro F1 | 59,71 % |
| Weighted F1 | 64,41 % |

| Clase | F1-score |
|---|---:|
| Angry | 58,45 % |
| Disgust | 41,10 % |
| Fear | 45,40 % |
| Happy | 85,39 % |
| Neutral | 61,31 % |
| Sad | 54,67 % |
| Surprise | 71,64 % |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 para una ResNet50 estandar (aproximadamente 100 MB de pesos), aunque la model card no lo especifica.
- GPU recomendadas: cualquier GPU comercial moderna es suficiente; el modelo no requiere A100, H100 ni similar. Una RTX 4090 o una RTX 3060 ejecutan la inferencia sin problemas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con al menos 2 GB de VRAM; tambien es viable en CPU.
- Opciones de despliegue: inferencia nativa con PyTorch; el proyecto usa FastAPI como backend. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Arquitectura | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FaceSense AI – ResNet50 | ResNet50 | no disponible | imagen 224 × 224 × 3 | 64,89 % accuracy / 59,71 % Macro F1 en FER-2013 | MIT | Hugging Face (0 descargas, 0 likes) |
| Alternativas de reconocimiento de emociones en FER-2013 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos concretos de la misma categoria.

## Limitaciones y advertencias
- Clasificar expresiones faciales no equivale a identificar el estado emocional real de una persona; las predicciones deben tratarse como estimaciones del patron visible.
- Riesgo de alucinacion conceptual: el modelo puede asignar una emocion con alta confianza a expresiones ambiguas o mixtas.
- Rendimiento desigual entre clases: Disgust (41,10 % F1) y Fear (45,40 % F1) rinden mucho peor que Happy (85,39 % F1).
- Sensibilidad a calidad de imagen, iluminacion, posicion del rostro y oclusiones.
- FER-2013 es un benchmark con posibles sesgos de poblacion y condiciones; no representa todos los contextos reales.
- La model card advierte explicitamente de que no debe usarse para diagnostico psicologico, decisiones laborales, vigilancia ni decisiones de alto riesgo.
- La aplicacion web muestra seis categorias (excluye Disgust) y normaliza las probabilidades sobre esas seis clases, por lo que las confianzas mostradas no coinciden con las probabilidades originales del modelo de siete clases.
- Licencia MIT: permite uso comercial, pero el autor restringe el uso etico y de alto riesgo en la documentacion.
- El checkpoint debe cargarse con la arquitectura y el pipeline de preprocesado del proyecto FaceSense AI; no se documenta un formato GGUF ni cuantizaciones listas para usar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/rohitbisht02/FaceSense-AI-ResNet50
- Repositorio del proyecto en GitHub: https://github.com/rohitbisht02/FaceSense-AI
- Dataset FER-2013 en Kaggle: https://www.kaggle.com/datasets/msambare/fer2013
