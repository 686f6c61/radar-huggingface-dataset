# Tugrases/trenet-plus-v4-high

## Resumen
`trenet-plus-v4-high` es un modelo de lenguaje conversacional en turco de 115,5 millones de parámetros entrenado desde cero por Tugrases. No es un ajuste fino de un modelo preexistente: la arquitectura, el tokenizador y los pesos pertenecen a la familia trenet. Se ha entrenado con 12.000 millones de tokens de preentrenamiento y un ajuste fino conversacional posterior.

El modelo emplea una arquitectura `trenet4` de tipo decoder-only Transformer con 19 capas, dimensión de modelo de 704 y un tokenizador BPE a nivel de byte de 8.192 tokens orientado al turco. Su ventana de contexto es de 2.048 tokens y el repositorio ocupa aproximadamente 0,2 GB, con pesos en float16 (~231 MB). Es relevante como ejemplo de modelo pequeño de idioma específico entrenado íntegramente desde cero, con licencia MIT y requisitos de hardware muy bajos (~1 GB de VRAM o inferencia en CPU).

El autor lo califica explícitamente como un experimento de investigación: el modelo puede afirmar información errónea con seguridad y no debe usarse en ámbitos de salud, legal, financiero o de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `trenet4`, decoder-only Transformer, 19 capas, dimensión 704 |
| Parametros totales | 115.520.582 (115,5 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float16) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors (float16, ~231 MB) |

## Arquitectura y entrenamiento
`trenet-plus-v4-high` es un Transformer decoder-only de la familia `trenet4` con 19 capas, dimensión de modelo 704 y 115,5 millones de parámetros. El tokenizador es un BPE a nivel de byte de 8.192 tokens diseñado específicamente para turco, también propio de la familia trenet. El modelo se ha entrenado desde cero, sin partir de pesos de otro modelo; los pesos y el tokenizador son propios del proyecto.

El preentrenamiento consumió 12.000 millones de tokens y se complementó con un ajuste fino de aproximadamente 112 millones de tokens objetivo centrados en conversación y habilidades. El modelo base es `Tugrases/trenet-plus-v4-high-base` y la versión publicada es un ajuste fino de dicho modelo base. No se describe en la información disponible el uso de RLHF, DPO ni técnicas como decodificación especulativa o atención lineal. La model card menciona un mecanismo de prevención de repeticiones en la generación y una opción de búsqueda web en el script de chat, aunque no se detalla su implementación.

## Capacidades
- Generación de texto y conversación multi-turno en turco, con memoria del historial de la conversación (el ejemplo de la model card recuerda el nombre y la edad de una mascota entre turnos).
- Resolución de problemas aritméticos sencillos y verbales de varios pasos (ejemplo verificado: descuento del 20 % sobre 125 TL; problema de pasajeros en un autobús).
- Conocimiento general básico en turco (geografía, cultura general), con errores frecuentes en datos elementales.
- Comprensión lectora y gramática en pruebas propias del proyecto.
- Seguimiento de instrucciones de complejidad moderada (IFEval-TR con un 27,4 % en modo estricto).
- Empatía y respuestas sociales básicas en conversación cotidiana.
- Soporte de tool calling / function calling: no disponible según la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible; el razonamiento multi-paso se limita a problemas aritméticos simples.
- Capacidades multilingües: únicamente turco.
- Capacidad especial: modo conversacional con tokens de chat que se pueden desactivar mediante la opción `/ham` del script de chat.

## Casos de uso
- Prototipos de chat conversacional en turco de bajo coste: el modelo cabe en ~1 GB de VRAM o se ejecuta en CPU, lo que permite desplegar un asistente conversacional básico en prototipos y demostraciones sin GPU dedicada.
- Investigación en modelos pequeños de idioma específico: sirve como referencia reproducible (licencia MIT, arquitectura propia y tokenizador propio) para estudiar el rendimiento de modelos de ~100 millones de parámetros entrenados desde cero con 12.000 millones de tokens.
- Experimentación educativa en ajuste fino: al ser un modelo pequeño con pesos safetensors y código de chat en Python, es adecuado para ejercicios de ajuste fino y evaluación en entornos con recursos limitados.
- Aplicaciones de chat con memoria de conversación corta: el modelo gestiona turnos con recuerdo de datos recientes dentro de una ventana de 2.048 tokens, útil en bots de demostración con conversaciones breves.
- Evaluación comparativa de modelos turcos pequeños: la model card publica resultados en pruebas propias (IFEval-TR, GSM8K-TR y un conjunto de pruebas de conversación) que permiten usar el modelo como línea base en proyectos de investigación.
- Ejercicios de aritmética verbal de varios pasos: en tareas controladas de una o dos operaciones (por ejemplo, cálculo de descuentos o conteo de pasajeros), el modelo produce cadenas de razonamiento correctas según los ejemplos de la model card.
- Generación de texto y respuestas sencillas en entornos sin GPU: la opción de inferencia en CPU con PyTorch permite integrar el modelo en scripts locales y demostraciones offline.

## Benchmarks y rendimiento

Las comparaciones publicadas son únicamente con el modelo hermano `v4-medium` (70 millones de parámetros) y pertenecen al propio conjunto de pruebas del proyecto, por lo que no son comparables con cifras publicadas de otros modelos.

| Test | `v4-medium` (70M) | `v4-high` (115M) |
|---|---:|---:|
| Prueba de chat y habilidades (1.000 respuestas) | 623 | 640 |
| Prueba mixta (1.098 preguntas) | 54,6 % | 63,4 % |
| Prueba de chat de un turno (/190) | 121 | 130 |
| Prueba de chat multi-turno (/44) | 29 | 29 |
| Seguimiento de instrucciones (IFEval-TR, 350 preguntas, estricto) | 21,1 % | 27,4 % |
| Matemática verbal (GSM8K-TR, 200 preguntas) | 3,0 % | 9,0 % |

Resultados de la prueba mixta por temática (puntuación / número de preguntas):

| Tema | `v4-medium` | `v4-high` | Preguntas |
|---|---:|---:|---:|
| Aritmética | 72 | 85 | 90 |
| Memoria (en conversación) | 77 | 81 | 90 |
| Conocimiento general | 80 | 92 | 110 |
| Comprensión lectora | 44 | 66 | 90 |
| Gramática | 53 | 65 | 90 |
| Sentido común | 51 | 58 | 88 |
| Matemática verbal (breve) | 43 | 50 | 90 |
| Seguridad | 44 | 49 | 90 |
| Calendario | 48 | 48 | 90 |
| Lógica | 38 | 46 | 90 |
| Seguimiento de instrucciones | 36 | 45 | 90 |
| Código | 13 | 11 | 90 |

Resultados de la prueba de chat y habilidades por temática:

| Tema | `v4-medium` | `v4-high` | Respuestas |
|---|---:|---:|---:|
| Charla cotidiana | 119 | 124 | 150 |
| Empatía | 95 | 90 | 100 |
| Multi-turno | 67 | 74 | 100 |
| Conocimiento general | 58 | 67 | 100 |
| Memoria | 74 | 74 | 120 |
| Incertidumbre | 49 | 53 | 70 |
| Persona | 34 | 33 | 60 |
| Lengua | 38 | 41 | 80 |
| Lógica | 42 | 44 | 100 |
| Instrucciones | 47 | 40 | 120 |

Benchmarks abiertos en turco (0-shot / 5-shot, precisión en porcentaje, probabilidad logarítmica de las opciones; en Belebele-TR y TurkishMMLU las opciones no se incluyen en el prompt, por lo que el método difiere del oficial de lm-eval):

| Benchmark | Azar | `medium-base` | `medium` | `high-base` | `high` |
|---|---:|---:|---:|---:|---:|
| XCOPA-TR | 50,0 | 56,8 / 57,6 | 57,0 / 58,4 | 58,0 / 58,6 | 58,2 / 58,4 |

El resto de benchmarks de esta sección aparece truncado en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1 GB de VRAM con los pesos en float16 (~231 MB), según la model card.
- GPU recomendadas: no se especifican modelos concretos; cualquier GPU con ~1 GB de VRAM libre es suficiente. El modelo funciona también solo con CPU.
- GPU de consumo: cabe en cualquier GPU de consumo moderna con al menos 1 GB de VRAM disponible; la model card destaca la opción de ejecución en CPU.
- Opciones de despliegue: el autor proporciona un script `chat.py` basado en PyTorch 2.5 o superior (probado con PyTorch 2.10), `tokenizers`, `safetensors` y `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos de terceros. La única comparación publicada es con el modelo de la misma familia de menor tamaño:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| `trenet-plus-v4-high` | 115,5 M | 2.048 tokens | MIT | Hugging Face |
| `trenet-plus-v4-medium` | 70 M | no disponible | no disponible | Hugging Face |
| `trenet-plus-v4-high-base` | no disponible (base del mismo proyecto) | no disponible | no disponible | Hugging Face |

En la prueba mixta propia del proyecto, `v4-high` obtiene un 63,4 % frente al 54,6 % de `v4-medium`; en IFEval-TR estricto, un 27,4 % frente al 21,1 %; y en GSM8K-TR, un 9,0 % frente al 3,0 %. En la prueba de chat y habilidades, `v4-high` obtiene 640 puntos frente a 623 de `v4-medium`, aunque no supera a `v4-medium` en todos los temas (por ejemplo, en empatía, persona e instrucciones).

## Limitaciones y advertencias
- El autor declara explícitamente que se trata de un experimento de investigación y desaconseja su uso en temas de salud, legal, financiero o de seguridad.
- Riesgo alto de alucinación: el modelo puede afirmar información errónea con seguridad. Ejemplos documentados: afirma que el agua hierve a 0 grados y responde que Fatih Sultan Mehmet inventó el teléfono móvil en 1453.
- No corrige suposiciones falsas del usuario y tiende a confirmarlas.
- No resuelve multiplicaciones con números grandes (el ejemplo de 847 × 36 produce salida corrupta).
- No respeta el formato solicitado en la mayoría de los casos (por ejemplo, el número de versos en un poema).
- Genera ocasionalmente caracteres corruptos.
- En conocimiento elemental y razonamiento matemático el rendimiento es bajo: GSM8K-TR estricto del 9,0 % e IFEval-TR estricto del 27,4 %.
- En los benchmarks abiertos en turco los resultados están cerca del nivel de azar, según el propio autor.
- La ventana de contexto es de 2.048 tokens, lo que limita conversaciones y documentos largos.
- El modelo solo soporta turco; no hay capacidades multilingües documentadas.
- Licencia MIT: permite uso comercial, pero las advertencias del autor sobre fiabilidad desaconsejan su uso en producción en dominios críticos.
- La model card menciona una opción de búsqueda web y un mecanismo de prevención de repeticiones en el script de chat; dichas funcionalidades dependen del código de ejemplo y no se documentan como capacidades intrínsecas del modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es nula.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Tugrases/trenet-plus-v4-high
- Modelo base: https://huggingface.co/Tugrases/trenet-plus-v4-high-base
- Modelo de tamaño inferior de la misma familia: https://huggingface.co/Tugrases/trenet-plus-v4-medium
- Paper, blog, repositorio y demo: no disponible en la información proporcionada.
