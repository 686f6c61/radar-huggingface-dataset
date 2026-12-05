# ramgathreya/nandini

## Resumen

Nandinī es un modelo de síntesis de voz (text-to-speech) especializado en la recitación cantada de sánscrito clásico (pārāyaṇa). Lo desarrolla Ram G Athreya como una voz femenina para Vāgdhenu, un sistema de conversión de ślokas a canto que tiene en cuenta el metro poético (vṛtta). El modelo parte de ai4bharat/IndicF5, un transformer de flow-matching tipo F5-TTS de aproximadamente 337 millones de parámetros, y lo afina sobre un corpus derivado del propio Vāgdhenu convertido a voz femenina mediante Indic-Speak. El resultado es un conjunto de pesos que se ejecuta sin cambios en el renderizador de Vāgdhenu.

La relevancia del modelo es doble. Por un lado, demuestra que es posible construir una voz de recitación sin grabar a una recitadora real, reutilizando un corpus existente y una receta de entrenamiento ya publicada. Por otro, ofrece una implementación práctica en ONNX (fp32 e int8) que permite ejecutar la síntesis sin PyTorch, además de un backend MLX para Apple Silicon. El modelo se distribuye con licencia Apache-2.0, aunque hereda restricciones de uso aceptable de la licencia del modelo de voz de origen.

El alcance es deliberadamente estrecho: síntesis de canto sánscrito para recitación, estudio y accesibilidad, sin svaras védicos y con prosodia derivada del clip de referencia, no diseñada libremente. No es un TTS multilingüe ni un modelo conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow-matching DiT (F5-TTS / IndicF5) + vocoder BigVGAN-v2 |
| Parametros totales | ~337 M (dim 1024, depth 22, heads 16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (ONNX completo), int8 (ONNX compacto, con AdaLN factorizado a rango 32) |
| Idiomas soportados | sánscrito (sa), enrutado a través del script kannada |
| Licencia | Apache-2.0 (con restricciones heredadas de la licencia de Indic-Speak) |
| Formato de pesos | PyTorch (.pt) y ONNX (.onnx) |

## Arquitectura y entrenamiento

La arquitectura es idéntica a la de Vāgdhenu: un transformer DiT de flow-matching con dimensión 1024, profundidad 22 y 16 cabezas de atención (unos 337 M de parámetros), seguido de un vocoder BigVGAN-v2. El texto sánscrito se enruta a través del script kannada, y la melodía y el ritmo provienen del clip de referencia del banco de referencias. El modelo se entrenó con la receta y los ajustes de Vāgdhenu, hasta 14.800 pasos, conservando únicamente los pesos EMA.

El corpus de entrenamiento (ramgathreya/nandini-data) se construyó convirtiendo el corpus de Vāgdhenu a voz femenina mediante Indic-Speak (Bodhan AI / AI4Bharat, hablante Bharati). El vocoder también se afinó adicionalmente sobre este corpus, porque el de Vāgdhenu añadía eco a esta voz y el vocos de IndicF5 producía inestabilidad en notas sostenidas. No se dispone de datos sobre el número exacto de tokens de entrenamiento ni sobre la composición detallada del dataset más allá de su origen.

## Capacidades

- Síntesis de voz de canto sánscrito (śloka a canto) con detección automática del metro poético (vṛtta), que puede sobrescribirse con el parámetro de meter.
- Control de melodía y tempo a partir del clip de referencia del banco, con una referencia por metro.
- Generación de audio en formato wav a partir de texto en sánscrito (enrutado por script kannada).
- Ejecución en tres backends: PyTorch (MPS/CPU), ONNX (CPU, versiones completa y compacta) y MLX (GPU de Apple Silicon).
- Semilla configurable (por defecto 60) para reproducibilidad de las renderizaciones.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo TTS.
- No dispone de modo thinking, visión ni audio de entrada.

## Casos de uso

- Recitación de ślokas para estudio: el modelo convierte un verso sánscrito en canto con el metro correcto, útil para estudiantes que necesitan escuchar la prosodia de textos clásicos sin depender de grabaciones.
- Accesibilidad para personas con discapacidad visual: permite escuchar textos sánscritos en formato de recitación cantada, con una voz femenina clara y un tempo controlado por el clip de referencia.
- Generación de material didáctico: un profesor puede renderizar versos concretos con distintos metros y usar el audio en clases o materiales de aprendizaje, ajustando el seed para variar la interpretación.
- Investigación en prosodia sánscrita: el sistema permite comparar renderizaciones con distintos clips de referencia y medir diferencias de tono, duración y pausas, como hace la evaluación del propio modelo.
- Producción de audiolibros de textos clásicos: con el backend ONNX compacto (344 MB) se puede integrar la síntesis en un pipeline sin PyTorch, por ejemplo en un servidor CPU, para generar capítulos completos.
- Prototipado en Apple Silicon: con el backend MLX, un MacBook Air M2 renderiza un verso de 10 segundos en aproximadamente un minuto, lo que facilita la experimentación local sin GPU dedicada.
- Evaluación comparativa de voces sintéticas: el banco de referencias y la reproducibilidad por semilla permiten comparar esta voz femenina con la de Vāgdhenu sobre los mismos versos, como se hizo en el artículo.

## Benchmarks y rendimiento

| Metrica | Nandinī | Vāgdhenu | Notas |
|---|---|---|---|
| CER (Su-śrotā), 60 versos no vistos | 3,81 % | 3,67 % | Diferencia de 0,14 puntos, IC 95 % de −0,38 a +0,64 |
| Duración relativa de las renderizaciones | ~4,5 % más larga | referencia | Sobre los mismos versos |
| Tono (pitch) | 6,64 semitonos por encima | referencia | El corpus se construyó con 6,66 semitonos |
| ONNX completo vs PyTorch | misma longitud y mismos errores | — | Sobre cinco versos de prueba con el mismo ruido |
| ONNX compacto vs completo | diferencia comparable a otro seed | — | Ofrecido como aproximación; no alcanzó los umbrales fijados de antemano |

En 8 pares ciegos, un único oyente juzgó la melodía igual a la de Vāgdhenu en 4 casos y mayoritariamente igual en 1; los otros 3 diferían solo en los lugares de pausa. No hay resultados de benchmarks estándar de TTS (MOS, WER sobre corpus externos) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el transformer ONNX completo ocupa 1.358 MB en fp32 y el vocoder 451 MB, más 54 MB de vocos, lo que sugiere un consumo moderado en GPU.
- GPU recomendadas: no se especifican modelos concretos; el modelo se ha probado en Apple Silicon (M2) con MLX y PyTorch sobre MPS, y en CPU con ONNX.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (~337 M de parámetros); no se detallan modelos concretos de NVIDIA.
- Opciones de despliegue: PyTorch (MPS/CPU), ONNX Runtime (CPU, versiones completa y compacta) y MLX (GPU de Apple Silicon), a través del renderizador de Vāgdhenu y del repositorio de Nandinī.
- Latencia estimada: un verso de 10 segundos tarda unos 1 minuto con MLX en un MacBook Air M2, 3 minutos con PyTorch en MPS y de 6 a 10 minutos con ONNX en CPU.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nandinī | ~337 M | no disponible | CER 3,81 % (Su-śrotā, 60 versos) | Apache-2.0 con restricciones heredadas | Hugging Face, repo GitHub |
| Vāgdhenu (fine-tune) | ~337 M | no disponible | CER 3,67 % (Su-śrotā, 60 versos) | Apache-2.0 | Hugging Face, web propia |
| IndicF5 (base) | ~337 M | no disponible | no disponible | MIT | Hugging Face (AI4Bharat) |

La comparación directa más relevante es con Vāgdhenu, del que Nandinī hereda arquitectura, receta y banco de referencias, y con IndicF5 como modelo base. No se dispone de comparación con otros sistemas TTS de sánscrito en la información proporcionada.

## Limitaciones y advertencias

- No sintetiza svaras védicos; el alcance es canto sánscrito clásico.
- La prosodia depende del clip de referencia, no de un diseño libre; no se puede especificar melodía o tempo de forma arbitraria.
- Los índices de error provienen de Su-śrotā, el mismo reconocedor que seleccionó los clips de entrenamiento, por lo que son optimistas.
- La melodía fue juzgada por un único oyente, no en un estudio de escucha controlado.
- Puede pausar en lugares distintos a los de Vāgdhenu, lo que afecta a la fidelidad de la recitación.
- El conjunto ONNX compacto es una aproximación y no alcanzó los umbrales de calidad fijados de antemano.
- Restricciones de uso: la voz procede de Indic-Speak (licencia Bodhan AI Open Model License), cuyas restricciones de uso aceptable se aplican al modelo y a sus salidas, incluyendo la prohibición de clonar voces de personas reales sin consentimiento y de usar el modelo para llamadas automáticas o phishing de voz.
- No debe usarse para suplantar a ninguna persona.
- El modelo no es multilingüe: solo sánscrito, enrutado por script kannada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ramgathreya/nandini
- Dataset de entrenamiento: https://huggingface.co/datasets/ramgathreya/nandini-data
- Repositorio de código: https://github.com/ram-g-athreya/nandini
- Artículo en alphaXiv: https://www.alphaxiv.org/abs/2611.nandini-sanskrit-chant-synthesis
- Repositorio de Vāgdhenu: https://github.com/prathoshap/vagdhenu
- Dataset de Vāgdhenu: https://huggingface.co/datasets/prathoshap/vagdhenu-data
- Modelo base IndicF5: https://huggingface.co/ai4bharat/IndicF5
- Modelo de voz Indic-Speak: https://huggingface.co/bodhan-ai/indic-speak
