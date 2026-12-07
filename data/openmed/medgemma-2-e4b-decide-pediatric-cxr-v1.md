# OpenMed/MedGemma-2-E4B-Decide-Pediatric-CXR-v1

## Resumen

MedGemma-2-E4B-Decide-Pediatric-CXR-v1 es un clasificador de investigación para radiografías de tórax pediátricas frontales, desarrollado por OpenMed sobre el modelo base MedGemma 2 E4B de Google. El modelo recibe una única imagen y devuelve una decisión entre NORMAL, PNEUMONIA o REVIEW (cuando la confianza cae por debajo de un umbral calibrado). No es un modelo generativo de propósito general, sino un cabezal de decisión lineal montado sobre un checkpoint congelado de MedGemma 2 E4B.

El checkpoint de partida es un fine-tune previo de OpenMed (no publicado) que aplicó actualizaciones de bajo rango sobre algunas proyecciones de atención del modelo base, entrenado durante una época con preguntas y respuestas sobre 360 imágenes de patología pública. Sobre ese checkpoint congelado se entrena aquí un cabezal lineal de 5.120 características (la última embedding del token de prompt y la embedding media de los tokens de imagen), ajustado con 640 radiografías y calibrado con 160 adicionales.

La relevancia del modelo es doble: por un lado, demuestra una metodología de clasificación médica que cuantifica explícitamente el efecto de controles triviales (ancho y alto de la imagen, o un clasificador lineal sobre píxeles de 16×16), y por otro, publica pesos abiertos bajo los términos HAI-DEF de Google. Está pensado exclusivamente para investigación y no constituye un dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 / MedGemma 2 E4B) con cabezal de decisión lineal añadido |
| Parametros totales | 7.996.156.490 (aproximadamente 8,0 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor indica bf16 para inferencia) |
| Idiomas soportados | no disponible |
| Licencia | Health AI Developer Foundations (HAI-DEF) Terms of Use |
| Formato de pesos | safetensors (librería transformers, requiere transformers 5.24.0) |

## Arquitectura y entrenamiento

El modelo parte de MedGemma 2 E4B, un transformer multimodal de Google para texto e imagen con aproximadamente 8.000 millones de parámetros. Sobre ese sustrato, OpenMed aplicó primero un fine-tune de bajo rango sobre algunas proyecciones de atención del bloque de lenguaje, entrenado durante una época con preguntas y respuestas sobre 360 imágenes de patología pública, y fusionó las actualizaciones en los pesos. Ese checkpoint intermedio no se ha publicado.

La etapa entrenada en este repositorio es un cabezal de decisión lineal sobre el checkpoint congelado. El vector de entrada tiene 5.120 características: la última embedding del token de prompt y la embedding media de los tokens de imagen. El cabezal se ajustó con 640 radiografías, y la regularización, la calibración de puntuaciones y el umbral de REVIEW se fijaron con otras 160 imágenes. La pregunta de entrada es fija y está definida en `decision.py`, sin campos de gráfico, leyendas ni nombres de fichero. La salida incluye decisión, etiqueta superior, probabilidad de neumonía y confianza; por debajo de 0,9944 la decisión pasa a REVIEW.

## Capacidades

- Clasificación binaria de una radiografía de tórax pediátrica frontal en NORMAL o PNEUMONIA.
- Abstención explícita: devuelve REVIEW cuando la confianza calibrada es inferior al umbral de 0,9944.
- Salida de probabilidad calibrada sobre un conjunto de ajuste balanceado (mitad neumonía), no interpretable como probabilidad clínica real.
- Procesamiento de una única imagen por inferencia, con pregunta de prompt fija.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- Capacidades multilingües: no disponibles; la tarea es de clasificación de imagen, no de generación de texto libre.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales más allá de la clasificación descrita.

## Casos de uso

- Triaje de investigación en conjuntos pediátricos: el modelo permite separar radiografías NORMAL y PNEUMONIA en cohortes de estudio, con la categoría REVIEW para derivar casos ambiguos a revisión manual.
- Validación de pipelines de imagen médica: sirve como referencia reproducible para comprobar que un preprocesado de imagen (recorte, normalización, redimensionado) no degrada la señal diagnóstica.
- Estudio de sesgos y atajos: al comparar su rendimiento con los controles publicados (ancho y alto de imagen al 83,75 %, clasificador lineal sobre 16×16 píxeles al 88,33 %), permite analizar cuánto aprende el modelo más allá de artefactos triviales.
- Docencia e investigación metodológica: ilustra cómo montar un cabezal lineal calibrado sobre un modelo multimodal congelado y cómo fijar un umbral de abstención con un conjunto de ajuste separado.
- Filtrado previo en anotación de datasets: etiquetar automáticamente radiografías con alta confianza y enviar a REVIEW las dudosas reduce el coste de anotación manual en proyectos de investigación.
- Reproducibilidad de resultados: al publicar pesos, código de decisión y particiones de evaluación, permite replicar el 97,08 % de balanced accuracy en las 240 radiografías de desarrollo retenidas.
- Evaluación comparativa de modelos médicos: sirve como línea base para contrastar futuros clasificadores pediátricos sobre el mismo conjunto público de un solo centro.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Balanced accuracy en 240 radiografías de desarrollo (120 por etiqueta) | 97,08 % |
| Precisión en las 190 imágenes no enviadas a REVIEW (79,17 % del total) | 0 errores |
| Control: ancho y alto de imagen solos | 83,75 % |
| Control: clasificador lineal sobre 16×16 píxeles | 88,33 % |
| Mejora frente al clasificador lineal | +8,75 puntos (intervalo de confianza pareado del 95 %: +4,58 a +12,92) |
| Prueba cualitativa en 10 radiografías (5 por etiqueta) | 8 correctas, 2 REVIEW, 0 erróneas |

## Requisitos de hardware

- VRAM estimada: aproximadamente 30 GB libres en GPU para inferencia en bf16, según indica el autor.
- GPU recomendadas: no se especifican modelos concretos; por el requisito de memoria encajan A100 40 GB, H100, L40S o RTX 6000 Ada.
- GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090, 3090) en bf16 sin cuantización; no se documentan opciones cuantizadas.
- Opciones de despliegue: transformers 5.24.0 con torch, torchvision, accelerate, pillow y numpy; el repositorio incluye `decision.py` con la clase `ChestXrayDecision`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma-2-E4B-Decide-Pediatric-CXR-v1 | ~8,0 mil millones | no disponible | Clasificación NORMAL/PNEUMONIA/REVIEW en radiografía pediátrica | HAI-DEF | Pesos abiertos en Hugging Face |
| MedGemma 2 E4B it (modelo base) | ~8,0 mil millones | no disponible | Multimodal médico generativo (imagen-texto) | HAI-DEF | Pesos abiertos en Hugging Face |
| Checkpoint intermedio de OpenMed | ~8,0 mil millones | no disponible | QA sobre imágenes de patología | HAI-DEF | No publicado |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada para una comparación cuantitativa.

## Limitaciones y advertencias

- No es un dispositivo médico: el propio autor lo etiqueta como clasificador de investigación.
- Todas las imágenes provienen de un único centro y de niños de 1 a 5 años; el rendimiento en otros hospitales es desconocido.
- La probabilidad `p_pneumonia` está calibrada sobre un conjunto balanceado (mitad neumonía), por lo que no representa la probabilidad real de que un niño tenga neumonía.
- El umbral de REVIEW (0,9944) es muy alto y provoca abstención en una fracción considerable de casos (20,83 % en el conjunto de desarrollo).
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de clasificación errónea en poblaciones o equipos de rayos X distintos a los de entrenamiento.
- Sesgos conocidos: no documentados; el conjunto de evaluación es pequeño (240 imágenes) y de una sola institución.
- Restricciones de licencia: los términos HAI-DEF de Google condicionan el uso comercial; es necesario revisar `LICENSE` y `NOTICE.txt` antes de cualquier despliegue.
- El checkpoint de partida no se publica, lo que limita la reproducibilidad completa del entrenamiento.
- No se documentan idiomas soportados ni comportamiento multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenMed/MedGemma-2-E4B-Decide-Pediatric-CXR-v1
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Organización OpenMed: https://huggingface.co/OpenMed
- SDK OpenMed en GitHub: https://github.com/maziyarpanahi/openmed
- Paquete OpenMed en PyPI: https://pypi.org/project/openmed/
- Paper de referencia: https://arxiv.org/abs/2508.01630
- OpenMed en X: https://x.com/OpenMed_AI
