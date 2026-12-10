# ramgathreya/nandini

## Resumen

Nandinī es un modelo de síntesis de voz (text-to-speech) especializado en la recitación de cánticos sánscritos (pārāyaṇa). Lo desarrolla Ram G Athreya como una voz femenina para Vāgdhenu, un sistema TTS de sánscrito consciente del metro poético (vṛtta). El modelo se construye sin grabar a ninguna recitadora real: el corpus de Vāgdhenu se convierte a voz femenina y se afina IndicF5 sobre él con la receta de entrenamiento del propio Vāgdhenu.

Arquitectónicamente es un modelo de flow matching basado en un Diffusion Transformer (DiT) de dimensión 1024, profundidad 22 y 16 cabezas, con aproximadamente 337 millones de parámetros, seguido de un vocoder BigVGAN-v2. El sánscrito se enruta a través del alfabeto kannada y la melodía y el ritmo proceden del clip de referencia, no de un diseño libre. Se distribuye con pesos en PyTorch, ONNX completo y ONNX compacto (int8), además de una banco de referencias por metro y el vocabulario del tokenizador.

Es relevante porque aborda una tarea de nicho con pocos recursos —la síntesis de cántico sánscrito con prosodia dependiente del metro— y lo hace con licencia Apache-2.0, pesos exportables a ONNX y un rendimiento en CPU viable en hardware de consumo. La evaluación publicada compara su tasa de error de caracteres (3,81 %) con la del fine-tune de Vāgdhenu (3,67 %), sin diferencias estadísticamente significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow-matching DiT (F5-TTS / IndicF5) + vocoder BigVGAN-v2 |
| Parametros totales | ~337 M (transformer) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (ONNX completo), int8 con AdaLN factorizado a rango 32 (ONNX compacto) |
| Idiomas soportados | sánscrito (sa), enrutado a través del alfabeto kannada |
| Licencia | Apache-2.0 (con restricciones de uso aceptable heredadas de Indic-Speak) |
| Formato de pesos | PyTorch (.pt), ONNX (.onnx) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Vāgdhenu: un transformer de difusión con flow matching (F5-TTS, en la variante IndicF5 de AI4Bharat) de dimensión 1024, 22 capas y 16 cabezas de atención, con unos 337 millones de parámetros. La salida del transformer se convierte en audio mediante un vocoder BigVGAN-v2 afinado específicamente sobre el corpus de Nandinī; la model card indica que el vocoder original de Vāgdhenu añade eco a esta voz y que el vocos de IndicF5 produce inestabilidad en notas sostenidas. El texto sánscrito se procesa a través del alfabeto kannada, y la melodía y el tempo se derivan del clip de referencia correspondiente al metro detectado.

El entrenamiento parte de IndicF5 y se afina sobre el corpus `ramgathreya/nandini-data`, una conversión a voz femenina del corpus de Vāgdhenu, usando el script y los ajustes de entrenamiento de Vāgdhenu hasta 14.800 pasos; solo se conservan los pesos EMA. La voz femenina de origen procede de una muestra generada con Indic-Speak (Bodhan AI / AI4Bharat, speaker Bharati). No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición detallada del dataset más allá de su procedencia.

## Capacidades

- Síntesis de voz de cánticos sánscritos clásicos con prosodia dependiente del metro poético.
- Detección automática del metro a partir del verso, con posibilidad de sobrescribirlo mediante `--meter`.
- Control de melodía y tempo a través del clip de referencia del banco de referencias.
- Generación determinista mediante semilla (por defecto 60, como en el sitio web de Vāgdhenu).
- Exportación a ONNX (completo en fp32 y compacto en int8) para inferencia sin PyTorch.
- Backend MLX para GPUs de Apple Silicon.
- No soporta svaras védicos.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Recitación de textos sánscritos para estudio: el modelo genera el cántico de un verso con el metro correcto, útil para estudiantes que necesitan una referencia auditiva de la prosodia.
- Accesibilidad para personas con discapacidad visual: permite convertir textos sánscritos en audio recitado con una voz femenina consistente, ejecutable en CPU mediante ONNX.
- Producción de material didáctico: integración en pipelines que generan audio para cursos o aplicaciones de aprendizaje de sánscrito, con control del metro y de la semilla para reproducibilidad.
- Archivado y divulgación de textos clásicos: generación de versiones cantadas de pasajes sin necesidad de una recitadora humana, con licencia Apache-2.0.
- Prototipado en hardware de consumo: el conjunto ONNX compacto (344 MB más vocos) permite experimentar en portátiles sin GPU dedicada.
- Investigación en TTS de bajos recursos: base para estudiar transferencia de voz y adaptación de dominio en lenguas con pocos datos, dado que el modelo se construyó sin grabaciones de una recitadora femenina.
- Aplicaciones de meditación o escucha: generación de cánticos de duración corta (unos 10 s por verso) con tiempos de render de 1 a 10 minutos según backend.

## Benchmarks y rendimiento

| Métrica | Nandinī | Vāgdhenu (fine-tune publicado) |
|---|---|---|
| Tasa de error de caracteres (Su-śrotā, 60 versos) | 3,81 % | 3,67 % |
| Intervalo de confianza del 95 % de la diferencia | −0,38 a +0,64 puntos | — |
| Duración relativa de los renders | ~4,5 % más largos | referencia |
| Tono (semitonos sobre Vāgdhenu) | +6,64 | — |

En la comparación ONNX, sobre cinco versos de prueba renderizados desde el mismo ruido, el conjunto ONNX completo produce la misma longitud y los mismos errores de Su-śrotā que PyTorch; el conjunto compacto difiere del completo aproximadamente tanto como un render con otra semilla, y no alcanzó los umbrales fijados de antemano, por lo que se ofrece como aproximación. Las tasas de error provienen del reconocedor Su-śrotā, que también seleccionó los clips de entrenamiento, por lo que son optimistas. La melodía fue juzgada por un único oyente en 8 pares ciegos, no en un estudio controlado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el transformer ocupa 1.358 MB en fp32 y el vocoder 451 MB, más 54 MB de vocos, lo que sugiere un consumo moderado en GPU.
- GPU recomendadas: no se especifican modelos concretos; se documentan backends para PyTorch (MPS en Apple Silicon), ONNX (CPU) y MLX (GPUs de Apple Silicon).
- Cabe en GPU de consumo: sí, por el tamaño de los pesos; el render con MLX en un MacBook Air M2 tarda unos 1 minuto para un verso de 10 s.
- Opciones de despliegue: PyTorch, ONNX Runtime (completo o compacto) y MLX, a través del repositorio de Nandinī.
- Latencia: ~1 minuto por verso de 10 s con MLX en M2; ~3 minutos con PyTorch en MPS; 6 a 10 minutos con ONNX en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nandinī | ~337 M | no disponible | CER 3,81 % (Su-śrotā) | Apache-2.0 | Hugging Face, GitHub |
| Vāgdhenu (fine-tune) | ~337 M | no disponible | CER 3,67 % (Su-śrotā) | Apache-2.0 | Hugging Face, GitHub |
| IndicF5 (AI4Bharat) | ~337 M | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos comparativos con otros sistemas TTS de sánscrito en la información proporcionada.

## Limitaciones y advertencias

- No sintetiza svaras védicos.
- La prosodia depende del clip de referencia; no hay diseño libre de melodía.
- Las tasas de error son optimistas porque el reconocedor Su-śrotā también eligió los clips de entrenamiento.
- La melodía fue evaluada por un único oyente, sin estudio controlado.
- Nandinī puede pausar en lugares distintos a Vāgdhenu.
- El conjunto ONNX compacto es una aproximación y no alcanzó los umbrales previstos.
- Restricciones de uso aceptable heredadas de Indic-Speak: prohibido clonar voces de personas reales sin consentimiento y prohibidos robocalls o phishing de voz.
- No debe usarse para suplantar a nadie.
- El idioma soportado es únicamente sánscrito, enrutado por kannada.
- No disponible información sobre sesgos más allá de las restricciones de uso indicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ramgathreya/nandini
- Dataset: https://huggingface.co/datasets/ramgathreya/nandini-data
- Repositorio Nandinī: https://github.com/ram-g-athreya/nandini
- Repositorio Vāgdhenu: https://github.com/prathoshap/vagdhenu
- Paper en alphaXiv: https://www.alphaxiv.org/abs/2611.nandini-sanskrit-chant-synthesis
- DOI: https://doi.org/10.83249/6qxd-bx74
- Modelo base IndicF5: https://huggingface.co/ai4bharat/IndicF5
- Indic-Speak: https://huggingface.co/bodhan-ai/indic-speak
- Corpus Vāgdhenu: https://huggingface.co/datasets/prathoshap/vagdhenu-data
