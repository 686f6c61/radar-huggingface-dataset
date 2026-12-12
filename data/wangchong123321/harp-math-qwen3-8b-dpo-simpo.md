# wangchong123321/HARP-Math-Qwen3-8B-DPO-SimPO

## Resumen

HARP-Math-Qwen3-8B-DPO-SimPO es un ajuste fino del modelo base Qwen3-8B-Base, desarrollado en el marco del proyecto HARP-Math por el usuario wangchong123321. Su propósito no es la resolución general de problemas matemáticos, sino la generación de enunciados de problemas de matemáticas de bachillerato chino a partir de cuatro restricciones explícitas: punto de conocimiento, dificultad, competencia matemática y categoría de tarea MATH. El modelo produce cada problema estructurado en tres partes (enunciado, desarrollo y respuesta) y cierra la salida con un marcador textual de fin de proposición.

Técnicamente es un transformer denso de 8.190.735.360 parámetros (aproximadamente 8,2 mil millones), distribuido en formato bf16 ya fusionado, por lo que puede cargarse directamente con transformers sin necesidad de aplicar adaptadores. La cadena de entrenamiento parte del modelo base, pasa por un ajuste supervisado (SFT) sobre 25.021 ejemplos y termina con una fase de preferencias SimPO sobre 1.500 pares. Este repositorio concreto es la variante SimPO del proyecto, pensada como línea base para comparar el efecto de la función objetivo frente a la variante DPO del método principal.

El interés de esta ficha radica en que documenta un caso muy específico de especialización vertical: un modelo pequeño, con licencia permisiva Apache 2.0, orientado a una única tarea educativa y en un solo idioma (chino). No es un modelo de propósito general y sus datos publicados son escasos, lo que condiciona su evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), decodificador autoregresivo |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No se documentan cuantizaciones publicadas; los pesos se distribuyen en bf16 |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16 fusionado) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-8B-Base, un transformer denso de tipo decodificador con aproximadamente 8,2 mil millones de parámetros. El repositorio no detalla la configuración interna (número de capas, dimensión oculta, cabezas de atención ni mecanismos de atención lineal o decodificación especulativa), por lo que esos extremos quedan como no disponibles. Los pesos se publican ya fusionados en bf16, lo que simplifica el despliegue pero incrementa el tamaño del repositorio hasta 16,4 GB.

El entrenamiento sigue una cadena de tres etapas: partida desde Qwen3-8B-Base, ajuste supervisado con 25.021 ejemplos del proyecto HARP-Math y una fase final de optimización de preferencias con SimPO sobre 1.500 pares de preferencia, reutilizando exactamente el mismo conjunto que la variante principal (DPO). La única diferencia respecto a esa variante principal es la función objetivo, lo que convierte a este checkpoint en un experimento controlado sobre el impacto de SimPO frente a DPO. El filtrado de preferencias se apoya en una evaluación de siete dimensiones realizada con qwen-plus, un proceso que el propio autor reconoce que introduce ruido de juicio. No se especifican el número total de tokens de entrenamiento, la composición exacta del corpus SFT ni si hubo etapas adicionales de RLHF.

## Capacidades

- Generación de enunciados de problemas de matemáticas de bachillerato chino condicionados por cuatro ejes: punto de conocimiento, dificultad, competencia matemática y categoría de tarea MATH.
- Salida estructurada en tres bloques (enunciado, desarrollo y respuesta) con un marcador de cierre de proposición.
- Generación de texto conversacional en chino con la plantilla de diálogo de Qwen.
- Ajuste fino de preferencias orientado a la calidad y adecuación de los problemas generados.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso como agente, visión, audio ni modo de pensamiento explícito.
- El soporte multilingüe se limita al chino según la model card; no se declaran otros idiomas.

## Casos de uso

- Generación de bancos de ejercicios para docentes: el modelo produce problemas de matemáticas de bachillerato ajustados a un punto de conocimiento y un nivel de dificultad concretos, lo que permite crear baterías de ejercicios homogéneas sin redacción manual.
- Creación de material de evaluación por competencias: al aceptar la competencia matemática como restricción, se pueden generar pruebas que midan habilidades específicas en lugar de solo contenidos.
- Alineación con categorías MATH: la restricción por categoría de tarea MATH facilita construir conjuntos de problemas etiquetados de forma consistente para investigación en evaluación de razonamiento matemático.
- Aumento de datos para entrenamiento de correctores automáticos: los problemas generados con su desarrollo y respuesta asociados sirven como pares de datos para entrenar o validar modelos de verificación de soluciones.
- Prototipado de asistentes educativos en chino: integrado en una aplicación de estudio, el modelo puede proponer ejercicios personalizados a partir de las debilidades detectadas en un alumno, siempre con revisión humana.
- Investigación sobre optimización de preferencias: al ser una línea base SimPO frente a la variante DPO del mismo proyecto con idénticos datos, es útil para estudiar experimentalmente el efecto de la función objetivo en tareas de generación educativa.
- Generación de contenido para plataformas de práctica matemática: permite poblar catálogos de ejercicios con estructura uniforme y metadatos de dificultad y competencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 16-17 GB solo para pesos, más memoria para el contexto y el estado de atención; se recomienda al menos 24 GB para un uso cómodo.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para bf16; GPUs con 16 GB requerirían cuantización, que no está documentada en el repositorio.
- Cabe en GPU de consumo: sí, en RTX 4090 o RTX 3090 con 24 GB en bf16; en tarjetas de 16 GB solo mediante cuantización no oficial.
- Opciones de despliegue: transformers (soporte nativo declarado), text-generation-inference (etiqueta endpoints_compatible) y, previsiblemente, vLLM o llama.cpp tras conversión a GGUF, aunque estas dos últimas no están verificadas en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HARP-Math-Qwen3-8B-DPO-SimPO | 8,2 B | No disponible | Generación de problemas de matemáticas (zh) | Apache 2.0 | Hugging Face y ModelScope |
| Qwen3-8B-Base | 8,2 B | No disponible en esta ficha | Modelo base generalista multilingüe | Apache 2.0 | Hugging Face |
| Variante DPO del proyecto HARP-Math | 8,2 B | No disponible | Misma tarea, función objetivo DPO | Apache 2.0 | Repositorio del proyecto |
| Modelos generalistas de 7-9 B (p. ej. Llama 3.1 8B) | ~8 B | Variable | Propósito general, matemáticas como capacidad secundaria | Licencia propia | Hugging Face |

La comparación relevante es interna al proyecto: frente a la variante DPO, este checkpoint aísla el efecto de SimPO con datos idénticos. Frente a modelos generalistas del mismo tamaño, la diferencia es de especialización, no de escala. No se dispone de datos de rendimiento comparado.

## Limitaciones y advertencias

- El modelo está diseñado exclusivamente para la generación condicionada de problemas de matemáticas de bachillerato chino; no es un resolutor general de matemáticas ni un asistente conversacional general.
- El filtrado de preferencias depende de juicios de siete dimensiones generados por qwen-plus, con ruido reconocido por el autor, lo que puede sesgar la selección de problemas hacia los patrones que ese evaluador favorece.
- Solo se declara soporte de chino; su uso en castellano u otros idiomas no está validado y probablemente degrade la calidad.
- Riesgo de alucinación en los desarrollos y respuestas: al ser un modelo generativo de enunciados, las soluciones pueden contener errores matemáticos y requieren verificación.
- No se documentan la longitud de contexto efectiva ni el comportamiento con prompts largos, lo que limita la planificación de despliegues con contexto extenso.
- Es un checkpoint de línea base con muy poca tracción (27 descargas, 0 likes) y sin benchmarks publicados; no hay evidencia externa de calidad.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre la corrección del contenido generado recae en el integrador.
- No se documentan cuantizaciones oficiales, por lo que el despliegue en hardware limitado exige conversión propia y validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wangchong123321/HARP-Math-Qwen3-8B-DPO-SimPO
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Dataset del proyecto (1.500 pares de preferencia y puntuaciones de siete dimensiones): https://www.modelscope.cn/datasets/tjnu_edu_community/HARP-Math-Dataset_qwen3-8B
- Repositorio ModelScope equivalente: tjnu_edu_community/harp-math-baseline-simpo-8B (en https://www.modelscope.cn)
