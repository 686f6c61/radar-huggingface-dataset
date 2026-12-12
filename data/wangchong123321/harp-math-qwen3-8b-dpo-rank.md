# wangchong123321/HARP-Math-Qwen3-8B-DPO-Rank

## Resumen

HARP-Math-Qwen3-8B-DPO-Rank es un ajuste fino del modelo base Qwen3-8B-Base, desarrollado por el usuario wangchong123321 en el marco del proyecto HARP-Math. El modelo está especializado en la generación de problemas de matemáticas para bachillerato chino bajo restricciones explícitas: punto de conocimiento, nivel de dificultad, competencia matemática y categoría de tarea MATH. No es un solucionador de problemas general, sino un generador de enunciados con formato estructurado (enunciado, desarrollo y respuesta).

La relevancia del modelo es metodológica: se publica como la variante "Rank" de un experimento de ablación dentro del proyecto HARP-Math. La cadena de entrenamiento parte del modelo base, pasa por un SFT con 25.021 ejemplos y termina en un DPO por pares construido a partir de un ranking de siete dimensiones generado por qwen-plus sobre cinco candidatos por condición. El objetivo es comparar esta selección por ranking frente al método principal del proyecto.

Con 8.190 millones de parámetros, pesos fusionados en bf16 y licencia Apache 2.0, es un modelo de tamaño medio orientado a un dominio estrecho y a un único idioma (chino). Su utilidad práctica queda acotada a pipelines de generación de bancos de problemas educativos y a la investigación sobre preferencias sintéticas en DPO.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | pesos publicados en bf16; el entrenamiento DPO usó LoRA r16 con cuantización 4bit NF4 |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 16,4 GB, pesos fusionados en bf16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3-8B-Base. Sobre esa base se aplicó primero un SFT con 25.021 ejemplos y después un DPO por pares con 1.500 pares de preferencia. El DPO se ejecutó con LoRA de rango 16, cuantización 4bit NF4, β=0,1 y una época; posteriormente los adaptadores se fusionaron en pesos bf16 completos, que es lo que se distribuye en el repositorio.

La innovación metodológica está en la construcción de los pares de preferencia. Para cada condición (combinación de conocimiento, dificultad, competencia y categoría MATH) se generaron cinco candidatos, y qwen-plus los ordenó según siete dimensiones (C/K/D/R/M/S/U) con puntuación 0, 1 o 2. El primer clasificado se usó como *chosen* y el quinto como *rejected*. Esta variante "Rank" se compara con el método principal del proyecto HARP-Math como ablación. El modelo produce salidas con una estructura fija de enunciado, desarrollo y respuesta, cerrada con el marcador `【命题结束】`.

## Capacidades

- Generación de problemas de matemáticas de bachillerato chino condicionados por cuatro restricciones: punto de conocimiento, dificultad, competencia matemática y categoría de tarea MATH.
- Producción de soluciones desarrolladas paso a paso junto al enunciado, en el formato enunciado / desarrollo / respuesta.
- Generación de texto conversacional con la plantilla de chat de Qwen.
- Seguimiento de instrucciones de formato estrictas, incluido el marcador de cierre `【命题结束】`.
- No dispone de tool calling, function calling ni capacidades de agente documentadas.
- No dispone de visión, audio ni modo de razonamiento extendido documentados.
- Capacidad multilingüe limitada al chino según la model card.

## Casos de uso

- Generación de bancos de ejercicios para plataformas educativas chinas: el modelo crea enunciados nuevos a partir de una especificación de conocimiento y dificultad, lo que permite poblar catálogos sin redacción manual.
- Evaluación automática de currículos de matemáticas: dado un temario, se le piden problemas por cada combinación de competencia y categoría MATH para comprobar la cobertura del banco existente.
- Aumento de datos para entrenar correctores automáticos: los problemas generados con solución desarrollada sirven como corpus supervisado para modelos de corrección paso a paso.
- Investigación sobre DPO con preferencias sintéticas: el par de pesos y el dataset de puntuaciones de cinco candidatos permiten reproducir el experimento de ablación y medir el efecto del ranking frente a otros criterios de selección.
- Personalización de dificultad en tutores conversacionales: integrado con la plantilla de chat de Qwen, puede generar un problema nuevo cuando el alumno pide otro de un nivel concreto.
- Filtrado y clasificación de contenido matemático: la estructura de salida fija facilita el parseo automático y la validación por reglas en pipelines de control de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, más caché KV y activaciones; en la práctica, 20-24 GB para contextos moderados.
- VRAM en cuantización de 8 bits: en torno a 9-10 GB de pesos, con margen adicional para el estado de inferencia.
- VRAM en cuantización de 4 bits (GGUF/AWQ/GPTQ): alrededor de 5-6 GB de pesos, viable en GPUs de consumo con 8 GB o más.
- GPUs recomendadas: A100 40/80 GB o H100 para servicio en bf16 con lotes grandes; RTX 4090 (24 GB) para bf16 en una sola tarjeta; RTX 3090, 4080 o 4070 Ti para cuantizaciones de 8 y 4 bits.
- Cabe en GPU de consumo: sí, en cuantizaciones de 4 y 8 bits; en bf16 requiere al menos 24 GB.
- Opciones de despliegue: transformers (ruta oficial documentada), text-generation-inference (el repo está etiquetado como compatible con endpoints), vLLM y llama.cpp/Ollama previa conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HARP-Math-Qwen3-8B-DPO-Rank | 8,19 B | no disponible | Generación de problemas de matemáticas (chino) | Apache 2.0 | Hugging Face, ModelScope |
| Qwen/Qwen3-8B-Base | 8,19 B | no disponible | Modelo base generalista | Apache 2.0 | Hugging Face |
| HARP-Math (método principal) | 8,19 B | no disponible | Generación de problemas de matemáticas (chino) | no disponible | no disponible |

La comparación con alternativas de la misma categoría (generadores de problemas matemáticos ajustados) no está disponible en la información proporcionada. El modelo base Qwen3-8B-Base es el referente directo, ya que este ajuste parte de él y comparte arquitectura y tamaño.

## Limitaciones y advertencias

- Dominio estrecho: está diseñado para generar problemas de matemáticas de bachillerato chino bajo cuatro restricciones, no para resolver problemas ni para matemáticas de otros niveles.
- Idioma único: la model card declara únicamente chino; el rendimiento en castellano u otros idiomas no está documentado y previsiblemente será deficiente.
- Ruido en las preferencias: la selección de pares depende de las puntuaciones de siete dimensiones de qwen-plus, un juez automático; la propia model card reconoce ruido de juicio.
- Riesgo de alucinación matemática: al ser un generador y no un verificador, los enunciados y soluciones pueden contener errores; requiere validación automática o humana antes de publicarse.
- Es una variante de ablación (Rank), no el método principal del proyecto; su uso en producción debería contrastarse con la variante principal.
- Contexto máximo no documentado: conviene fijar límites conservadores en despliegue hasta verificar el comportamiento con secuencias largas.
- Licencia Apache 2.0: permite uso comercial, pero no se ofrece garantía alguna sobre la calidad del contenido generado.
- Descargas muy bajas (71) y ausencia de likes: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wangchong123321/HARP-Math-Qwen3-8B-DPO-Rank
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Dataset de preferencias y puntuaciones (ModelScope): https://www.modelscope.cn/datasets/tjnu_edu_community/HARP-Math-Dataset_qwen3-8B
- Repositorio ModelScope del modelo: https://www.modelscope.cn/models/tjnu_edu_community/harp-math-baseline-rank-8B
