# tarruck/underwater-vision-ai

## Resumen

Underwater Vision AI es un proyecto publicado en Hugging Face por el usuario tarruck que describe un sistema de visión por computador orientado a escenas submarinas. La model card propone dos componentes: un clasificador de especies marinas basado en EfficientNet-B4, con más de 150 especies y una precisión declarada del 91,3 % top-1 y 97,8 % top-5, y un estimador de profundidad relativa derivado de MiDaS y adaptado a escenas subacuáticas. El sistema se presenta como capaz de procesar imágenes y fotogramas de vídeo de hasta 1920x1080 y devolver anotaciones, cajas delimitadoras, métricas de calidad del agua y sugerencias de navegación.

El punto crítico es que el repositorio no contiene pesos ni implementación: la propia model card indica explícitamente que solo existe la tarjeta y que la URL de la API mostrada es un marcador de posición. Por tanto, no es un modelo desplegable hoy, sino una especificación de diseño o un proyecto en fase preliminar. Su relevancia actual es limitada para producción, aunque resulta útil como referencia de arquitectura para tareas de visión submarina en robótica, drones acuáticos y monitorización de ecosistemas.

No se dispone de información sobre el número de parámetros, la longitud de contexto (no aplica, al ser un modelo de visión), los formatos de pesos ni los idiomas soportados. La licencia declarada en la model card es Apache 2.0, aunque el campo de licencia del repositorio en Hugging Face figura como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B4 (clasificación de especies) + MiDaS adaptado (estimación de profundidad relativa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 segun la model card; campo de licencia del repositorio no disponible |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

La model card describe una arquitectura compuesta por dos redes: EfficientNet-B4 para clasificación de más de 150 especies marinas comunes y una variante de MiDaS adaptada a escenas submarinas para estimar mapas de profundidad relativa. La entrada admite imágenes individuales en JPG y PNG y fotogramas de vídeo, con resolución de hasta 1920x1080. La salida incluye una imagen anotada con cajas delimitadoras y un JSON con objetos detectados, puntuaciones de confianza, identificación de especies, mapa de profundidad, métricas de calidad del agua y sugerencias de navegación.

Según la tarjeta, el entrenamiento se realizó con más de 50 000 imágenes subacuáticas anotadas procedentes de múltiples entornos (arrecifes de coral, océano abierto, pecios), con diversas condiciones de agua y profundidades, y aumentadas con datos sintéticos. No se especifican detalles sobre el procedimiento de anotación, la composición exacta del dataset, el uso de técnicas de ajuste fino, ni si hubo validación con expertos en biología marina más allá de la mención en los agradecimientos. Tampoco se documenta ninguna innovación técnica más allá del ajuste de MiDaS al dominio subacuático.

## Capacidades

- Clasificación de especies marinas: más de 150 especies comunes, con precisión declarada de 91,3 % top-1 y 97,8 % top-5.
- Detección de objetos con cajas delimitadoras y puntuaciones de confianza.
- Estimación de profundidad relativa mediante un MiDaS adaptado a escenas submarinas.
- Cálculo de métricas de calidad del agua (sin detallar qué métricas concretas).
- Generación de sugerencias de navegación a partir del análisis de la escena.
- Procesamiento de imágenes individuales (JPG, PNG) y fotogramas de vídeo hasta 1920x1080.
- Salida estructurada en JSON con todos los resultados del análisis.
- Capacidad declarada de funcionamiento en tiempo real a 720p y optimización para despliegue en drones.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no aplica a un modelo de visión).

## Casos de uso

- Monitorización de arrecifes de coral: el clasificador de especies podría procesar fotogramas capturados por cámaras fijas subacuáticas para inventariar fauna y detectar cambios en la composición de especies a lo largo del tiempo, aprovechando la ventana de más de 150 especies declarada.
- Inspección de pecios y estructuras sumergidas: combinando detección de objetos y mapas de profundidad relativos, el sistema podría generar anotaciones útiles para planificar rutas de inspección o documentar el estado de estructuras.
- Navegación asistida para drones acuáticos: las sugerencias de navegación y los mapas de profundidad relativos permitirían a un vehículo subacuático no tripulado evitar obstáculos y mantener una distancia de seguridad al fondo, con la latencia declarada de ~0,3 s por fotograma en una GPU T4.
- Investigación marina automatizada: el análisis en lote de miles de imágenes con salida JSON facilitaría estudios de biodiversidad y seguimiento de poblaciones, siempre que se dispusiera de los pesos del modelo.
- Control de calidad del agua en acuicultura: las métricas de calidad del agua derivadas de la imagen podrían servir como señal complementaria a sensores físicos para detectar turbidez o cambios anómalos en piscifactorías.
- Educación y divulgación: una aplicación web o móvil que identifique especies y muestre información asociada a partir de una fotografía tomada por un buceador, usando el clasificador top-5 para ofrecer candidatos.
- Procesamiento en el borde en plataformas embarcadas: la optimización declarada para drones y el rendimiento en tiempo real a 720p permitirían ejecutar la inferencia a bordo sin depender de conectividad.

## Benchmarks y rendimiento

La model card solo declara métricas internas de clasificación de especies. No se han publicado resultados de benchmarks estándar (ImageNet, COCO, etc.) ni comparaciones con modelos de referencia en la información disponible.

| Metrica | Valor declarado |
|---|---|
| Top-1 accuracy (clasificación de especies) | 91,3 % |
| Top-5 accuracy (clasificación de especies) | 97,8 % |
| Tiempo de procesamiento por fotograma | ~0,3 s en GPU T4 |
| Resolución de tiempo real | 720p |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al no haber pesos publicados, no se puede calcular; como referencia orientativa, EfficientNet-B4 y MiDaS son redes de tamaño moderado que en FP16 suelen requerir del orden de 1 a 3 GB de VRAM, pero es una estimación genérica, no un dato del proyecto.
- GPU recomendadas: la model card menciona una NVIDIA T4 como referencia de rendimiento (~0,3 s por fotograma). No se especifican otras GPU.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 4-8 GB de VRAM (por ejemplo, RTX 3060 o superiores), aunque no está confirmado por el autor.
- Opciones de despliegue: la model card propone un endpoint HTTP en un Hugging Face Space con una URL de marcador de posición; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput: ~0,3 s por fotograma en T4; capacidad de tiempo real a 720p; optimización declarada para despliegue en el borde en drones.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. Como referencia de categoría, el proyecto se basa en EfficientNet-B4 (clasificación de imágenes) y MiDaS (estimación de profundidad monocular), ambos modelos open source ampliamente conocidos, pero no se aportan datos comparativos propios frente a alternativas específicas de visión submarina.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Underwater Vision AI (tarruck) | no disponible | no aplica | 91,3 % top-1 declarado (sin verificar) | Apache 2.0 segun model card | Sin pesos ni implementación |
| EfficientNet-B4 (base) | ~19 M | no aplica | Referencia ImageNet en literatura | Apache 2.0 (implementaciones habituales) | Disponible en múltiples repositorios |
| MiDaS (base) | no disponible en la informacion | no aplica | Referencia de profundidad monocular | Licencia variable segun variante | Disponible en repositorios oficiales |

## Limitaciones y advertencias

- El repositorio no contiene pesos ni código: la model card lo declara explícitamente y la URL de la API es un marcador de posición. No es utilizable en producción tal como está.
- Las métricas declaradas (91,3 % top-1, 97,8 % top-5) no están respaldadas por un conjunto de evaluación público ni por resultados reproducibles.
- No se especifica la composición del dataset de entrenamiento ni el protocolo de anotación, lo que impide evaluar sesgos por dominio (profundidad, turbidez, tipo de hábitat).
- Riesgo de alucinación en la clasificación: con más de 150 especies, la confusión entre especies visualmente similares es esperable; no se documentan matrices de confusión.
- Las métricas de calidad del agua y las sugerencias de navegación se mencionan sin definir su método de cálculo ni su fiabilidad.
- La licencia Apache 2.0 aparece solo en la model card; el campo de licencia del repositorio figura como no disponible, lo que genera ambigüedad para uso comercial.
- No hay información sobre cuantización, formatos de pesos ni requisitos de hardware verificados.
- No se documenta ningún proceso de validación por expertos más allá de la mención en agradecimientos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tarruck/underwater-vision-ai
- No se han encontrado otros enlaces (paper, blog, repositorio de GitHub, demo) en la información disponible.
