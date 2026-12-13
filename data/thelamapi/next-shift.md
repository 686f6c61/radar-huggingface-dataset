# thelamapi/Next-Shift

## Resumen

Next Shift es un modelo de clasificación de imágenes de dominio específico publicado por el usuario thelamapi en Hugging Face. No se trata de un modelo de lenguaje ni de un transformer generativo, sino de una pequeña red convolucional (CNN) entrenada para reconocer dígitos en escaneos limpios y adaptada mediante técnicas de few-shot domain adaptation a un nuevo entorno visual sintético (gris, bajo contraste, texturizado, rotado y desenfocado). El modelo resuelve el problema clásico de domain shift: un clasificador que funciona bien en el dominio fuente pierde precisión al aplicarse a capturas con características visuales distintas.

La innovación principal reside en el método de adaptación: primero reestima las estadísticas de BatchNorm sobre imágenes objetivo sin etiquetar (AdaBN) y después ajusta únicamente el MLP superior con un puñado de etiquetas. El modelo se distribuye con pesos en safetensors y una implementación de inferencia en NumPy, además de un port a JavaScript (`nlrt.js`) que permite ejecutar la adaptación en el navegador. El repositorio tiene 0 GB de tamaño declarado y 0 descargas en el momento de la consulta, lo que indica un proyecto de investigación incipiente más que un modelo listo para producción.

Es relevante ahora porque ejemplifica una tendencia práctica: adaptación eficiente en el borde (edge) con muy pocas etiquetas y sin reentrenar el encoder completo. Sin embargo, su alcance es muy limitado: clasificación de dígitos de 16x16 píxeles, sin capacidades de lenguaje, visión general ni tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN: 2 bloques convolucionales (16 y 32 canales, BatchNorm, ReLU, max-pool) → 512 características → fc 64 → 10 clases |
| Parametros totales | no disponible (red muy pequeña; el repo ocupa 0.0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de 16x16 píxeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (`source_model.safetensors`), con inferencia en NumPy y port a JavaScript |

## Arquitectura y entrenamiento

La arquitectura es una CNN compacta con dos bloques convolucionales (16 y 32 canales, cada uno con BatchNorm, ReLU y max-pool) que producen 512 características, seguidas de una capa fully connected de 64 dimensiones y una capa de salida de 10 clases (dígitos 0-9). El encoder se preentrenó sobre 900 imágenes fuente limpias del conjunto UCI Digits, alcanzando una precisión del 0,973 en la validación del dominio fuente.

El procedimiento de adaptación (Next Shift) consta de dos fases: primero se ejecuta AdaBN sobre un pool de 350 imágenes objetivo sin etiquetar para reestimar las estadísticas de normalización por lotes; después se ajusta únicamente el MLP superior con 50 pasos de descenso de gradiente por lotes completo (lr 0,05) sobre las etiquetas disponibles. El modelo card documenta ablaciones con representación congelada más cabeza lineal (200 pasos, lr 0,1), inicialización aleatoria con Adam (100 pasos, lr 0,001) y una variante sin AdaBN. El dominio objetivo es una transformación sintética de los dígitos UCI reales. El entrenamiento se realizó en una NVIDIA L4.

## Capacidades

- Clasificación de imágenes de dígitos (10 clases) en formato 16x16 píxeles en escala [0,1].
- Adaptación few-shot a un nuevo dominio visual con muy pocas etiquetas (k=1, 5, 10 por clase).
- Reestimación de estadísticas BatchNorm sobre imágenes objetivo sin etiquetar (AdaBN).
- Inferencia y ajuste fino del MLP superior en el navegador mediante `nlrt.js`.
- No soporta generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.
- No dispone de modo thinking, audio ni funcionalidades multimodales más allá de la clasificación de imágenes.

## Casos de uso

- Adaptación de un reconocedor de dígitos a cámaras o escáneres con condiciones de iluminación distintas: se reestiman las estadísticas BatchNorm con imágenes del nuevo dispositivo y se ajusta el MLP superior con unas pocas etiquetas, sin reentrenar el encoder.
- Prototipado de domain adaptation en el navegador: el Space asociado permite etiquetar unas pocas imágenes objetivo y ver cómo se actualizan las predicciones en tiempo real, útil para docencia o demos de few-shot learning.
- Reconocimiento de dígitos en capturas de baja resolución y bajo contraste (por ejemplo, fotos de formularios o matrículas simplificadas) tras una fase de adaptación con muestras del entorno real.
- Investigación en métodos de adaptación eficiente: el modelo sirve como baseline reproducible para comparar AdaBN, fine-tuning parcial y cabezas lineales sobre representaciones congeladas.
- Despliegue en dispositivos con recursos muy limitados: la red es minúscula y la inferencia puede ejecutarse en CPU o incluso en JavaScript, lo que facilita integraciones en el borde.
- Validación de pipelines de clasificación de dígitos antes de invertir en modelos mayores: permite estimar rápidamente si el domain shift es manejable con pocas etiquetas.

## Benchmarks y rendimiento

Precisión en el conjunto de test objetivo (297 imágenes, 5 semillas, media ± desviación típica):

| Metodo | k=0 | k=1 | k=5 | k=10 |
|---|---:|---:|---:|---:|
| Next Shift (AdaBN + fine-tune top) | 0,394 ± 0,000 | 0,489 ± 0,033 | 0,588 ± 0,021 | 0,661 ± 0,010 |
| Ablación: fine-tune top sin AdaBN | 0,401 ± 0,000 | 0,459 ± 0,042 | 0,589 ± 0,014 | 0,673 ± 0,009 |
| Características fuente congeladas + cabeza lineal | 0,401 ± 0,000 | 0,358 ± 0,031 | 0,558 ± 0,019 | 0,613 ± 0,022 |
| Inicialización aleatoria, mismas etiquetas y pasos | 0,099 ± 0,023 | 0,211 ± 0,022 | 0,467 ± 0,026 | 0,636 ± 0,050 |

Precisión solo en fuente: 0,973 en validación fuente y 0,401 en test objetivo. Los pasos y learning rates se eligieron por método en un split de desarrollo objetivo de 100 imágenes (semillas 100-102), nunca en test.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; la red es una CNN de dos bloques convolucionales y cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requieren GPU dedicadas; el autor entrenó en una NVIDIA L4, pero la inferencia puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) y también en entornos sin GPU.
- Opciones de despliegue: inferencia en NumPy (`inference.py`), port a JavaScript (`nlrt.js`) para navegador, y pesos PyTorch en safetensors. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño de la red se espera latencia muy baja en CPU y navegador.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia interna, el propio model card incluye ablaciones del mismo método (fine-tune sin AdaBN, cabeza lineal sobre características congeladas e inicialización aleatoria), pero no se comparan con otros modelos públicos de domain adaptation o clasificación de dígitos.

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Next Shift | no disponible | 16x16 píxeles | 0,661 a k=10 en test objetivo | CC-BY-4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El domain shift es sintético y las imágenes son diminutas (16x16); los cambios reales (sensores, iluminación, poblaciones) pueden ser más difíciles de abordar.
- AdaBN requiere un lote de imágenes objetivo sin etiquetar; el `conv_target` liberado se estimó sobre el pool objetivo, lo que puede introducir dependencia del conjunto de adaptación.
- A k=10 (semilla 0), 96 de las 297 imágenes de test objetivo siguen clasificándose incorrectamente; la precisión es modesta (0,661).
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar los términos exactos y la procedencia de los datos UCI Digits.
- Riesgo de sobreajuste al dominio sintético y de generalización limitada a otros tipos de shift no contemplados.
- Proyecto con 0 descargas y tamaño de repo de 0.0 GB declarado; madurez y mantenimiento inciertos.
- No se documentan sesgos demográficos ni de otro tipo, pero al tratarse de dígitos escritos a mano podrían existir sesgos derivados de la distribución de los datos UCI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thelamapi/Next-Shift
- Space de demostración: https://huggingface.co/spaces/thelamapi/Next-Shift
- Imagen de portada: https://cdn-uploads.huggingface.co/production/uploads/67d46bc5fe6ad6f6511d6f44/HJchr60Q9AcTZb_zL9p3S.png
- Conjunto de datos UCI Digits (referenciado en la model card): no disponible como enlace directo en la información proporcionada.
