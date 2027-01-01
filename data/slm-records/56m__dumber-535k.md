# SLM-Records/56m__dumber-535k

## Resumen

Dumber-535K es un modelo de lenguaje extremadamente compacto de 535.584 parámetros desarrollado por SLM-Records, entrenado desde cero sobre 500 millones de tokens del conjunto de datos FineWeb-Edu. Se presenta como un fine-tune del modelo base 56m/Dumber-1 y está orientado a experimentos de leyes de escalado (scaling laws) y a la investigación sobre despliegue en dispositivos de borde.

El modelo emplea una arquitectura de tipo Llama con un tamaño oculto de 96 dimensiones, un vocabulario reducido de 768 tokens y una ventana de contexto de 512 tokens. Su entrenamiento requirió aproximadamente una hora en una única GPU NVIDIA T4, lo que subraya su carácter de experimento de eficiencia extrema más que de utilidad práctica general.

Resulta relevante para investigadores interesados en dinámicas de entrenamiento a escala mínima, validación de recetas de entrenamiento antes de escalar a modelos mayores y estudios sobre comportamiento de arquitecturas transformer con presupuestos de parámetros sub-1M. No está pensado para aplicaciones de producción ni para tareas que requieran coherencia lingüística sostenida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (family: llama) |
| Parámetros totales | 535.584 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | No disponible (pesos en safetensors; cuantizaciones GGUF no confirmadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Tamaño oculto (hidden size) | 96 |
| Tamaño del vocabulario | 768 |
| Datos de entrenamiento | FineWeb-Edu, 500M tokens |
| Modelo base | 56m/Dumber-1 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama con dimensiones muy reducidas: 96 unidades en la capa oculta y un vocabulario de 768 entradas. No hay información disponible sobre el número de capas ni sobre la configuración de cabezas de atención. El entrenamiento se realizó desde cero sobre aproximadamente 500 millones de tokens de FineWeb-Edu, un corpus de contenido educativo en inglés, lo que supone una relación de tokens a parámetros de 122 veces la referencia Chinchilla (el autor indica "122x Chinchilla"), un régimen fuertemente sobredimensionado en datos para este tamaño de modelo.

No se ha publicado información sobre métodos de ajuste por preferencias (RLHF, DPO) ni sobre innovaciones técnicas adicionales como decodificación especulativa o atención lineal. El coste de entrenamiento reportado es de aproximadamente una hora en una única NVIDIA T4, lo que lo convierte en un caso de estudio de eficiencia y velocidad de iteración experimental.

## Capacidades

- Generación de texto en inglés a nivel de experimento, con inestabilidad frecuente en las salidas.
- No hay evidencia de capacidades de razonamiento complejo, matemáticas ni generación de código de calidad utilizable.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multiturno: no disponible.
- Capacidades multilingües: limitadas al inglés; sin cobertura de castellano.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponibles.
- Ajuste por instrucciones: el modelo es base/fine-tune sobre Dumber-1; no se documenta formato de chat ni plantilla de prompt.

## Casos de uso

- Investigación sobre leyes de escalado: el modelo sirve como punto de partida para validar recetas de entrenamiento y comparar curvas de pérdida a presupuestos mínimos de parámetros, antes de replicar configuraciones en modelos mayores.
- Estudio de eficiencia de vocabulario reducido: con 768 tokens de vocabulario, es adecuado para experimentos que midan el impacto de la tokenización en la calidad de representaciones y en la velocidad de convergencia.
- Referencia rápida de tokenización y pipelines: al ser un modelo mínimo, permite probar de extremo a extremo flujos de Hugging Face (transformers, TGI, endpoints compatibles) sin costes de cómputo significativos.
- Pruebas de cuantización y despliegue en dispositivos de borde: su tamaño permite ejecutarlo en CPU o en microcontroladores con capacidad de inferencia, útil para validar cadenas de conversión a safetensors/GGUF y mediciones de latencia a escala mínima.
- Docencia y demostraciones técnicas: sirve para explicar cómo se entrena un transformer desde cero, con datos reproducibles (FineWeb-Edu) y un coste de una hora en una T4.
- Análisis de alucinación y patrones repetitivos: al ser un modelo propenso a inestabilidad, puede usarse como caso base en estudios comparativos sobre fallos de coherencia y repetición en modelos de contexto corto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa; con 535.584 parámetros y pesos en fp32 se requieren aproximadamente 2,1 MB de pesos, más overhead de activaciones y tokenizador (total típicamente por debajo de 100 MB).
- GPU recomendadas: no requiere GPU; el entrenamiento se realizó en una NVIDIA T4. Cualquier GPU consumer (RTX 3060, RTX 4090) es más que suficiente. Funciona en CPU sin problemas.
- Cabe en GPU consumer: sí, en cualquier GPU moderna, integrada o dedicada, y también en CPU y dispositivos de borde.
- Opciones de despliegue: transformers (librería principal), text-generation-inference (tag text-generation-inference) y endpoints compatibles; conversión a llama.cpp u Ollama no está documentada, aunque el formato LaMP/llama lo permitiría.
- Latencia y throughput estimados: no disponibles; dado el tamaño es esperable una latencia de milisegundos en CPU y microsegundos en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la información proporcionada. Como contexto estructural, el modelo base 56m/Dumber-1 es el punto de referencia inmediato, y la familia de modelos tipo Llama de Hugging Face podría servir de comparación cualitativa, pero no hay datos de rendimiento ni tablas comparativas oficiales en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SLM-Records/56m__dumber-535k | 535.584 | 512 | Apache 2.0 | Hugging Face (pesos safetensors) |
| 56m/Dumber-1 (base) | No disponible | No disponible | No disponible | Hugging Face (referenciado como base_model) |
| Otros modelos de la misma categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: entrenado únicamente con FineWeb-Edu en inglés, lo que hereda los sesgos del corpus educativo filtrado y excluye otras variedades lingüísticas y culturales.
- Riesgo de alucinación: alto; el autor advierte explícitamente de inestabilidad, alucinación y patrones repetitivos en las salidas.
- Limitaciones de contexto e idioma: ventana de 512 tokens, solo inglés; no soporta castellano ni otras lenguas de forma fiable.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribución; sin embargo, la calidad del modelo hace inviable su uso en producción.
- Caveats para producción: es una vista previa experimental de investigación (research checkpoint), no un modelo listo para despliegue. No incluye plantilla de chat documentada ni soporte de herramientas o agentes.
- No usar como base para tareas de razonamiento, matemáticas o generación de código de calidad.
- El modelo es un fine-tune de 56m/Dumber-1; no hay detalle de los datos o el procedimiento de ajuste respecto al modelo base.

## Enlaces

- [Hugging Face: SLM-Records/56m__dumber-535k](https://huggingface.co/SLM-Records/56m__dumber-535k)
- [Dataset FineWeb-Edu](https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu)
- [Modelo base 56m/Dumber-1](https://huggingface.co/56m/Dumber-1)
