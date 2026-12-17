# vishnuck666/pawfolio

## Resumen

Pawfolio es una aplicación web de código abierto orientada a rescatistas de mascotas, presentada para el hackathon de Kaggle "PetFinder.my - AI Fur Good". No es un modelo de lenguaje generativo, sino un conjunto de modelos de visión y tabulares empaquetados en formato ONNX que se ejecutan íntegramente en el navegador del usuario mediante ONNX Runtime Web. El autor es vishnuck666 y la licencia del código es MIT.

El proyecto combina tres componentes: un modelo MobileNetV3 entrenado sobre los datos de Pawpularity que puntúa fotos de mascotas y ofrece consejos de mejora; un clasificador de comprobación de mascotas que descarta imágenes sin perro o gato; y un modelo LightGBM entrenado sobre los datos de Adoption Prediction que estima el riesgo de estancia prolongada (más de 100 días) en el refugio. Todo ello se integra en una aplicación estática sin paso de compilación que incluye una página de recaudación de fondos con pagos simulados.

Su relevancia radica en el enfoque de privacidad y despliegue: al ejecutar la inferencia localmente en el navegador, las fotos nunca se suben a un servidor. Es un ejemplo práctico de modelos ligeros de visión y tabulares aplicados a un caso social concreto, con resultados de validación cruzada publicados y un repositorio reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3 (modelo de visión para puntuación de fotos) y LightGBM (modelo tabular para riesgo de estancia prolongada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | FP16 (exportación ONNX con sufijo `_fp16`) |
| Idiomas soportados | no disponible |
| Licencia | MIT (código); CC BY 4.0 (documentación escrita) |
| Formato de pesos | ONNX (`photo_fp16.onnx`, `petcheck_fp16.onnx`) y JSON (`longstay.json`, `config.json`) |

## Arquitectura y entrenamiento

El componente de visión emplea MobileNetV3, una red convolucional ligera diseñada para inferencia en dispositivos con recursos limitados, entrenada sobre el conjunto de datos Pawpularity para predecir una puntuación de popularidad de fotos de mascotas. El componente tabular es un modelo LightGBM entrenado sobre los datos de Adoption Prediction para estimar el riesgo de estancia prolongada, agrupado por rescatista en la validación. El entrenamiento completo, las líneas base, la comprobación cruzada entre conjuntos de datos, la exportación a ONNX y el modelo de estancia prolongada se documentan en un cuaderno de Kaggle enlazado por el autor.

No se dispone de información sobre el número de tokens, composición del dataset ni técnicas de ajuste como RLHF o DPO, dado que no se trata de un modelo de lenguaje. La innovación técnica destacable es la exportación a ONNX en FP16 y su ejecución en el navegador con ONNX Runtime Web (WASM con SIMD multihilo), lo que permite inferencia local sin subir imágenes a ningún servidor.

## Capacidades

- Puntuación de fotos de mascotas: el modelo MobileNetV3 asigna una puntuación de popularidad y genera consejos de mejora para el rescatista.
- Comprobación de mascotas: un clasificador descarta fotos que no contienen perro o gato.
- Comparación de fotos: el modelo elige la mejor entre dos imágenes cuando existe una diferencia de 10 puntos o más (66% de acierto en validación).
- Predicción de riesgo de estancia prolongada: el modelo LightGBM estima la probabilidad de que una mascota supere los 100 días en el refugio.
- Ejecución en el navegador: toda la inferencia se realiza localmente con ONNX Runtime Web, sin envío de datos.
- Página de recaudación: necesidades con coste (por ejemplo, RM 80 para una vacuna) compartibles mediante un enlace de WhatsApp.
- Fondo de estancia prolongada: los donativos agrupados se asignan a las tres mascotas verificadas con mayor riesgo.
- Pagos simulados en modo de prueba y mascotas de demostración sintéticas.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling ni agentes.

## Casos de uso

- Puntuación de fotos para rescatistas: el rescatista sube las fotos de una mascota y el modelo MobileNetV3 las ordena por puntuación de popularidad y sugiere mejoras concretas, lo que ayuda a aumentar las adopciones sin necesidad de conocimientos de fotografía.
- Filtrado automático de imágenes: antes de puntuar, el clasificador de comprobación descarta fotos sin perro o gato, evitando que se publiquen imágenes irrelevantes en la ficha de la mascota.
- Priorización de mascotas en riesgo: el modelo LightGBM asigna una insignia de riesgo de estancia prolongada a cada mascota, permitiendo al refugio centrar sus esfuerzos de difusión en los animales con mayor probabilidad de superar los 100 días.
- Recaudación de fondos por WhatsApp: el rescatista crea una página con necesidades costeadas (vacunas, esterilizaciones) y la comparte con un único enlace de WhatsApp, facilitando la recogida de donativos entre su red de contactos.
- Asignación del fondo común: los donativos agrupados se distribuyen automáticamente entre las tres mascotas verificadas con mayor riesgo de estancia prolongada, reduciendo la carga de gestión del rescatista.
- Despliegue sin servidor: al ser una aplicación estática con inferencia en el navegador, puede alojarse en cualquier hosting estático (la demo usa Cloudflare Pages) sin costes de backend ni preocupaciones de privacidad de datos.
- Validación de privacidad: organizaciones que no pueden subir fotos de animales a servicios en la nube pueden usar el modelo localmente, ya que las imágenes nunca salen del dispositivo.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| RMSE del modelo de fotos (CV 5 pliegues) | 20,12 (línea base de media: 20,59) |
| Spearman del modelo de fotos (CV 5 pliegues) | 0,35 (línea base de media: 0,00) |
| Elección de la mejor entre dos fotos (diferencia de 10+ puntos) | 66% |
| Tasa de estancia prolongada, peor vs mejor quinto de fotos (14.652 anuncios no vistos) | 37,4% vs 17,1% |
| AUC del modelo de estancia prolongada (agrupado por rescatista) | 0,742 ± 0,006 |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica de forma directa; los modelos se ejecutan en el navegador mediante ONNX Runtime Web (WASM), por lo que el requisito es CPU y memoria del dispositivo del usuario, no VRAM de GPU.
- GPU recomendadas: no disponible; no se requiere GPU.
- Cabe en cualquier dispositivo con navegador moderno compatible con WebAssembly SIMD y multihilo.
- Opciones de despliegue: hosting estático (Cloudflare Pages en la demo), servidor local con `python -m http.server 8000`, o cualquier servidor de ficheros estáticos. La inferencia usa ONNX Runtime Web con los ficheros `ort.wasm.min.js`, `ort-wasm-simd-threaded.mjs` y `ort-wasm-simd-threaded.wasm`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (puntuación de fotos de mascotas y predicción de estancia prolongada en refugios ejecutados en el navegador).

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el autor no documenta sesgos específicos.
- Riesgo de alucinación: no aplica de forma directa al no ser un modelo generativo, aunque las puntuaciones y predicciones del modelo tabular pueden ser imprecisas (AUC de 0,742).
- Limitaciones de contexto o idioma: no disponible; no es un modelo de lenguaje.
- Restricciones de licencia: el código es MIT y la documentación CC BY 4.0, lo que permite uso comercial con atribución. No se incluyen datos de competición ni fotos en el repositorio.
- Caveats para producción: los pagos están simulados en modo de prueba y todas las mascotas de demostración son sintéticas. El repositorio no incluye los modelos entrenados; es necesario ejecutar el cuaderno de Kaggle con los datos `petfinder-ai-fur-good` adjuntos y copiar las salidas (`photo_fp16.onnx`, `petcheck_fp16.onnx`, `longstay.json`, `config.json`, `flags.json`) a `web/models/`. El rendimiento del modelo de fotos es modesto (Spearman 0,35), por lo que sus recomendaciones deben tratarse como orientativas.

## Enlaces

- Hugging Face: https://huggingface.co/vishnuck666/pawfolio
- Demo en vivo: https://pawfolio-8yt.pages.dev
- Vídeo: https://youtu.be/5AFzaQRX5EA
- Cuaderno de Kaggle: https://www.kaggle.com/code/vishnuck666/pawfolio-ai-fur-good
