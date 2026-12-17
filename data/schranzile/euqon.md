# Schranzile/EuQon

## Resumen

EuQon es un modelo de lenguaje conversacional publicado por el usuario Schranzile en Hugging Face, distribuido en formato GGUF y con un total de 100.092.672 parámetros de pesos (aproximadamente 100 millones). El repositorio ocupa 0,2 GB, lo que es coherente con un modelo del orden de 100M de parámetros cuantizado. La model card no aporta información técnica sustancial: únicamente declara el idioma alemán (`de`) y una licencia marcada como `unknown`.

El modelo está etiquetado como `conversational` y `endpoints_compatible`, lo que sugiere que está pensado para su uso en conversaciones y para desplegarse mediante endpoints compatibles con la API de Hugging Face. No se dispone de información sobre la arquitectura, el dataset de entrenamiento, el contexto máximo ni los métodos de cuantización empleados.

Su relevancia actual es muy limitada: se trata de un modelo con 5 descargas y 0 likes, sin documentación técnica ni benchmarks publicados, por lo que no es posible evaluar su calidad frente a alternativas consolidadas. Se incluye esta ficha por completitud, pero cualquier uso en producción requeriría una evaluación propia y una aclaración previa de la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 100.092.672 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo se distribuye en GGUF; no se detallan los niveles) |
| Idiomas soportados | aleman (`de`) |
| Licencia | unknown |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo en la model card ni en los metadatos del repositorio. El único dato estructural disponible es el número total de parámetros (100.092.672) y el formato de distribución (GGUF), lo que indica que el modelo está preparado para inferencia con motores compatibles con GGUF, como llama.cpp u Ollama, pero no permite deducir si se trata de un transformer denso, un MoE o una arquitectura híbrida.

Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas como decodificación especulativa o atención lineal. La model card únicamente declara el idioma alemán y una licencia desconocida, sin sección de entrenamiento ni de evaluación.

## Capacidades

- Generación de texto en alemán, según el único idioma declarado en la model card.
- Uso conversacional: el tag `conversational` indica que está orientado a diálogo multi-turno, aunque no se especifica el formato de prompt ni la plantilla de chat.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que puede desplegarse a través de la infraestructura de endpoints de Hugging Face.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; solo se declara alemán.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Prototipado de chatbots en alemán: al ser un modelo de ~100M de parámetros en GGUF, puede ejecutarse en hardware muy modesto (incluso CPU) para validar pipelines conversacionales antes de migrar a un modelo mayor.
- Experimentación educativa con cuantización GGUF: su tamaño reducido (0,2 GB de repo) lo hace adecuado para aprender a cargar y ejecutar modelos GGUF con llama.cpp u Ollama en un portátil.
- Pruebas de integración con endpoints compatibles: el tag `endpoints_compatible` permite usarlo como banco de pruebas para verificar integraciones con la API de endpoints de Hugging Face sin coste elevado de cómputo.
- Generación de texto auxiliar en alemán de baja latencia: para tareas simples como completar frases o generar respuestas cortas en entornos con recursos limitados, siempre que se valide la calidad mediante evaluación propia.
- Evaluación comparativa interna: puede servir como línea base de un modelo pequeño en alemán frente a alternativas como GEITje o Llama pequeños, aunque carece de benchmarks publicados.
- Filtrado o clasificación conversacional ligera: si el modelo responde de forma coherente a instrucciones, podría emplearse en tareas de etiquetado o clasificación de texto en alemán, previa verificación empírica de su precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~100M de parámetros, en cuantización de 4 bits ocuparía del orden de 50-70 MB de pesos; en FP16, alrededor de 200 MB. Estas cifras son estimaciones basadas en el número de parámetros, no datos publicados por el autor.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) es sobradamente suficiente; también puede ejecutarse en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer e incluso en Raspberry Pi o dispositivos con poca memoria.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; también endpoints compatibles de Hugging Face según el tag del repositorio.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EuQon (Schranzile) | 100.092.672 | no disponible | de | unknown | GGUF en Hugging Face |
| GEITje 7B | ~7.000M | no disponible en esta ficha | nl, de parcial | no disponible en esta ficha | Hugging Face |
| Llama 3.2 1B | ~1.200M | 128K (según documentación pública de Meta) | multilingüe | Llama 3.2 Community License | Hugging Face |

La comparativa es orientativa: no se dispone de datos de rendimiento de EuQon, y las cifras de los modelos alternativos provienen de documentación pública general, no de una evaluación conjunta. EuQon es un orden de magnitud menor que GEITje 7B y que Llama 3.2 1B, y carece de benchmarks que permitan situarlo.

## Limitaciones y advertencias

- Licencia desconocida (`unknown`): no se puede asumir permiso de uso comercial ni redistribución; es imprescindible contactar con el autor antes de cualquier uso en producción.
- Ausencia total de documentación técnica: no hay información sobre arquitectura, datos de entrenamiento, contexto ni formato de prompt, lo que impide reproducir o auditar el modelo.
- Riesgo de alucinación: sin benchmarks ni evaluación publicada, no hay evidencia de fiabilidad; en un modelo de ~100M de parámetros el riesgo de respuestas incoherentes o inventadas es alto.
- Limitación de idioma: solo se declara alemán; no hay garantía de funcionamiento en castellano ni en otros idiomas.
- Sesgos conocidos: no disponibles; al desconocerse el dataset de entrenamiento no se pueden evaluar sesgos.
- Advertencia para producción: con 5 descargas y 0 likes, el modelo no cuenta con validación comunitaria; se recomienda tratarlo como experimental y realizar una evaluación propia antes de integrarlo en cualquier sistema.

## Enlaces

- Hugging Face: https://huggingface.co/Schranzile/EuQon
