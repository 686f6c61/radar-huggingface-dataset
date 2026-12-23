# zev-walker/astrovision-advanced

## Resumen

AstroVision Advanced es un clasificador de morfología galáctica obtenido mediante fine-tuning del encoder ConvNeXT Nano de Zoobot (`mwalmsley/zoobot-encoder-convnext_nano`) sobre el conjunto de datos Galaxy10 DECals. Lo publica el usuario zev-walker en Hugging Face bajo licencia Apache 2.0 y está pensado para la clasificación automática de imágenes astronómicas en cinco categorías morfológicas: galaxia espiral, elíptica, disco visto de canto, irregular y fusión.

El modelo resuelve una tarea clásica de astronomía observacional: sustituir o asistir la inspección visual humana (como la de Galaxy Zoo) en la catalogación de galaxias procedentes de rastreos como DECals. Con 17.736 imágenes de entrenamiento y 10 épocas, alcanza un 92,9 % de accuracy de validación sobre 3.547 imágenes reservadas, con un F1 macro de 0,884.

Su relevancia actual es práctica: es un modelo pequeño (repo de 0,2 GB), con arquitectura convolutional moderna y licencia permisiva, lo que permite desplegarlo en GPU de consumo o incluso en CPU para pipelines de reducción de datos astronómicos. No es un modelo de lenguaje: no genera texto ni tiene ventana de contexto en el sentido habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXT Nano (encoder) + LinearHead (clasificador) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, clasificación de imagen) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en precisión original; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | inglés (etiqueta de idioma declarada; la tarea es de visión, no lingüística) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (librería `pytorch`, framework de entrenamiento PyTorch Lightning); tamaño del repo 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un clasificador de imágenes puramente convolutional. Parte del encoder ConvNeXT Nano de Zoobot, un backbone preentrenado específicamente para morfología galáctica, y le añade una cabeza lineal (`LinearHead`) de 5 clases. El entrenamiento se realizó con PyTorch Lightning durante 10 épocas sobre Galaxy10 DECals (17.736 imágenes), remapeando las 10 clases originales del dataset a 5 categorías agregadas: las tres variantes de espiral (barrada, no barrada compacta y no barrada laxa) se unifican en "Spiral Galaxy"; las tres de elíptica suave (redonda, intermedia y cigarro) en "Elliptical Galaxy"; las dos de disco de canto (con y sin bulbo) en "Edge-on Disk"; "Disturbed Galaxies" pasa a "Irregular Galaxy"; y "Merging Galaxies" a "Merger".

No se documenta en la información disponible el número de tokens ni el detalle de aumentos de datos, ni si hubo técnicas de regularización específicas más allá del fine-tuning estándar. La innovación técnica relevante es el uso de un encoder preentrenado en dominio astronómico (Zoobot), que aporta representaciones ajustadas a morfología galáctica en lugar de partir de un backbone genérico de ImageNet.

## Capacidades

- Clasificación de imágenes astronómicas en 5 clases morfológicas: Spiral Galaxy, Elliptical Galaxy, Edge-on Disk, Irregular Galaxy y Merger.
- Salida de probabilidades por clase mediante cabeza lineal, apta para umbralización y análisis de confianza.
- Inferencia sobre recortes de galaxias procedentes de rastreos tipo DECals.
- Integración en pipelines de PyTorch y PyTorch Lightning.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento (thinking mode), visión general, audio ni otras modalidades.

## Casos de uso

- Catalogación automática de galaxias en rastreos: el modelo clasifica recortes de DECals en las 5 categorías con un 92,9 % de accuracy global, lo que permite preetiquetar catálogos antes de la revisión humana.
- Priorización de candidatas a fusión: la clase Merger obtiene F1 de 0,930, por lo que el modelo sirve para filtrar sistemáticamente galaxias en interacción para estudios de evolución y tasas de fusión.
- Control de calidad en pipelines de reducción de datos: al ser un modelo de 0,2 GB, puede ejecutarse en el propio nodo de procesamiento para descartar o marcar recortes anómalos sin enviar imágenes a un servicio externo.
- Etiquetado asistido para proyectos de ciencia ciudadana: se usa como primera pasada que propone una clase y una confianza, y los voluntarios revisan solo los casos de baja confianza, reduciendo el esfuerzo de anotación.
- Selección de muestras para seguimiento con telescopios: las clases Edge-on Disk (F1 0,969) y Elliptical (F1 0,940) son lo bastante fiables para construir muestras estratificadas con fines de observación.
- Educación y demostraciones interactivas: la demo pública en Streamlit permite subir una imagen y ver la predicción, útil para talleres de astronomía y divulgación.
- Análisis de morfología a escala en estudios de población: combinado con metadatos de redshift y brillo, permite estudiar fracciones de tipos morfológicos por entorno.

## Benchmarks y rendimiento

Resultados de validación sobre 3.547 imágenes reservadas del conjunto Galaxy10 DECals:

| Clase | Precision | Recall | F1 | Imágenes |
|---|---|---|---|---|
| Spiral Galaxy | 0,927 | 0,953 | 0,940 | 1300 |
| Elliptical Galaxy | 0,928 | 0,952 | 0,940 | 984 |
| Edge-on Disk | 0,962 | 0,975 | 0,969 | 648 |
| Irregular Galaxy | 0,755 | 0,556 | 0,640 | 205 |
| Merger | 0,952 | 0,910 | 0,930 | 410 |
| Macro average | 0,905 | 0,869 | 0,884 | 3547 |

Accuracy de validación global: 92,9 %. No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con un repo de 0,2 GB y un backbone ConvNeXT Nano, la inferencia cabe holgadamente en cualquier GPU de consumo; una estimación razonable es de menos de 1 GB en FP32 para lotes pequeños, aunque el dato exacto no está documentado.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA, incluidas RTX 3060, RTX 4090, A100 o H100; el modelo no requiere aceleradores de gama alta.
- Cabe en GPU de consumo: sí, y también es viable en CPU para inferencia por lotes moderados.
- Opciones de despliegue: PyTorch nativo y PyTorch Lightning; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes). La demo pública usa Streamlit.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Datos de entrenamiento | Rendimiento publicado | Licencia |
|---|---|---|---|---|---|
| AstroVision Advanced (zev-walker) | ConvNeXT Nano + LinearHead | 5 | Galaxy10 DECals (17.736 imágenes) | Accuracy 92,9 %; F1 macro 0,884 | Apache 2.0 |
| Zoobot encoder ConvNeXT Nano (`mwalmsley/zoobot-encoder-convnext_nano`) | Encoder preentrenado | no aplica (encoder) | Datos de Zoobot | no disponible en esta ficha | no disponible |
| Zoobot (mwalmsley/zoobot) | Framework y modelos de morfología | variable según cabeza | Datos de Galaxy Zoo y DECals | no disponible en esta ficha | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar métricas con otros clasificadores de morfología galáctica de forma rigurosa.

## Limitaciones y advertencias

- Desequilibrio de clases: Irregular Galaxy tiene 1.081 muestras frente a 6.500 de Spiral, y el modelo solo recupera aproximadamente el 56 % de las irregulares (recall 0,556, F1 0,640). Es la clase menos fiable.
- Las galaxias irregulares ambiguas se clasifican peor, según reconoce el propio autor.
- Riesgo de sobreajuste al dominio Galaxy10 DECals: no hay evidencia publicada de generalización a otros rastreos, instrumentos o niveles de ruido.
- No es un modelo generativo: no produce texto ni explicaciones, solo etiquetas y probabilidades; cualquier interpretación debe añadirse externamente.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero conviene conservar el aviso de licencia y citar el modelo base de Zoobot.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, por lo que no existe validación independiente por parte de la comunidad.
- No se documentan sesgos más allá del desequilibrio de clases, ni evaluación de calibración de probabilidades.
- Uso en producción: requiere validación propia sobre el dominio objetivo antes de confiar en las etiquetas, especialmente en la clase Irregular.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zev-walker/astrovision-advanced
- Modelo base: https://huggingface.co/mwalmsley/zoobot-encoder-convnext_nano
- Demo en Streamlit: https://astrovision-advanced.streamlit.app/
- Repositorio GitHub: https://github.com/zev-walker/Astrovision-Advanced
- Zoobot (GitHub): https://github.com/mwalmsley/zoobot
