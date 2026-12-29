# Yuyyxin/Llama-3-8B-Magpie-ThinkSafe-SFT-Quantized

## Resumen

Llama 3 8B Magpie ThinkSafe SFT Quantized es un repositorio de checkpoints cuantizados publicado por el usuario Yuyyxin, derivado de un ajuste fino de seguridad (safety SFT) de parámetro completo sobre Magpie-Align/Llama-3-8B-Magpie-Align-v0.1. El checkpoint SFT de origen corresponde a la época 1, paso de optimizador 4.808, trabajando sobre un modelo base Llama 3 de 8.000 millones de parámetros.

El objetivo declarado es recopilar en un mismo repositorio variantes cuantizadas del checkpoint de seguridad ThinkSafe (métodos como HQQ, SpinQuant, QuaRot y FlatQuant), junto a manifiestos por método con digests, hashes y estado de verificación. El BF16 original se excluye del release y solo se usa como referencia de evaluación.

Su relevancia actual es limitada pero concreta: el repositorio tiene 0 descargas y 0 likes, el tamaño es de 0.0 GB, la pipeline no está especificada y la información pública sobre arquitectura fina, datos de entrenamiento y resultados de evaluación es escasa. Es material útil únicamente para quien quiera reproducir o auditar un experimento de cuantización orientado a alineamiento de seguridad, siempre con evaluación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, no disponible más detalle |
| Parametros totales | 8.000 millones (indicado por el nombre del modelo) |
| Parametros activos | No aplica, no es MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | HQQ, SpinQuant, QuaRot, FlatQuant (variantes empaquetadas con metadatos y estado de runtime específicos) |
| Idiomas soportados | No disponible |
| Licencia | llama3 |
| Formato de pesos | Directorios por método bajo epoch-1; alguna variante requiere wrappers de runtime específicos |

## Arquitectura y entrenamiento

El modelo se apoya en Llama 3 8B, un transformer denso de 8.000 millones de parámetros, ajustado primero con Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 y posteriormente mediante un SFT de seguridad de parámetro completo llamado ThinkSafe (época 1, paso de optimizador 4.808).

Los experimentos de cuantización usan 32 ventanas de calibración cuando la calibración es necesaria, con 920 prompts de seguridad y cuatro benchmarks de utilidad. La tarjeta del modelo indica que la cuantización puede alterar el comportamiento de rechazo, la precisión y la calidad de generación, y que no se publican prompts de evaluación, respuestas ni datos privados de entrenamiento.

## Capacidades

- Generación de texto en el modelo base Llama 3 8B; no se documentan capacidades específicas del checkpoint más allá de su orientación a alineamiento de seguridad.
- Comportamiento de rechazo y seguridad entrenado mediante SFT (ThinkSafe), sujeto a variación por método de cuantización.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Auditoría de cuantización en seguridad: comparar los distintos métodos publicados (HQQ, SpinQuant, QuaRot, FlatQuant) frente a la referencia BF16 y verificar cómo cambia el comportamiento de rechazo sobre prompts de seguridad.
- Evaluación independiente de utilidad: ejecutar los cuatro benchmarks de utilidad mencionados para medir la degradación introducida por cada formato cuantizado.
- Investigación sobre alineamiento de seguridad: reproducir el pipeline SFT ThinkSafe a partir de Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 y comparar puntos de control en torno al paso 4.808.
- Validación de formatos empaquetados: probar los tensores empaquetados y wrappers de runtime de HQQ y SpinQuant, leyendo manifest, method card y runtime.json antes de inferir.
- Estudio de calibración de baja ventana: comprobar el efecto de usar solo 32 ventanas de calibración sobre estabilidad de precisión y calidad de generación.
- Base para despliegues experimentales en local: usar las variantes cuantizadas como material de referencia en pruebas de integración, siempre con evaluación independiente previa a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta menciona 920 prompts de seguridad y cuatro benchmarks de utilidad, además de BF16 como referencia de evaluación, pero no ofrece cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. En términos generales, un modelo denso de 8.000 millones consume decenas de gigabytes en BF16 y bastante menos en formatos cuantizados, pero el repositorio no publica cifras por método.
- GPU recomendadas: no disponible. Los formatos empaquetados de HQQ, SpinQuant, QuaRot y FlatQuant requieren wrappers de runtime específicos, por lo que la compatibilidad depende de cada implementación.
- Cabe en consumer GPU: no disponible; depende del método y del runtime.
- Opciones de despliegue: no documentadas; las variantes de investigación no son intercambiables con un checkpoint estándar de Transformers y requieren leer runtime.json y la method card de cada método.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama 3 8B Magpie ThinkSafe SFT Quantized | 8.000 M | no disponible | sin datos publicados | llama3 | Hugging Face, 0 descargas |
| Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 | 8.000 M | no disponible | no disponible | según repo original | Hugging Face |
| Llama 3 8B Instruct (Meta) | 8.000 M | no disponible | no disponible | llama3 | Hugging Face, amplia adopción |

No se proporcionan datos suficientes para comparar rendimiento entre alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; heredados, en su caso, de Llama 3 y del dataset Magpie.
- Riesgo de alucinación: no evaluado en la información disponible.
- La cuantización puede cambiar el comportamiento de rechazo, la precisión y la calidad de generación; se exige evaluación independiente antes de cualquier despliegue.
- Los formatos HQQ, SpinQuant, QuaRot y FlatQuant no son intercambiables con checkpoints estándar de Transformers y pueden requerir wrappers de runtime específicos.
- El BF16 original no está incluido en el release, por lo que no se puede comparar directamente desde el repositorio.
- No se publican prompts de evaluación, respuestas ni datos privados de entrenamiento, lo que limita la reproducibilidad completa.
- Licencia llama3: es necesario revisar LICENSE y NOTICE para los términos de redistribución y atribución.
- El repositorio aparece con 0 descargas y 0 likes, tamaño 0.0 GB y sin pipeline especificada, lo que sugiere un estado preliminar o incompleto de publicación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yuyyxin/Llama-3-8B-Magpie-ThinkSafe-SFT-Quantized
- Modelo base: https://huggingface.co/Magpie-Align/Llama-3-8B-Magpie-Align-v0.1
- Directorio de checkpoints por método: https://huggingface.co/Yuyyxin/Llama-3-8B-Magpie-ThinkSafe-SFT-Quantized/tree/main/epoch-1
