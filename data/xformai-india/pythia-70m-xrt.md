# XformAI-india/pythia-70m-xrt

## Resumen

pythia-70m-xrt es un paquete de pesos del modelo base EleutherAI/pythia-70m preparado por XformAI-india para su runtime propietario XformAI (formato `.xrt`). No es un modelo nuevo: es una conversión del checkpoint original a anchos de 16, 8, 6, 5, 4 y 3 bits, publicada el 25 de diciembre de 2026. El modelo subyacente es un transformer causal de 70 millones de parámetros orientado a generación de texto por continuación, sin plantilla de chat.

Su relevancia es limitada y de nicho: sirve como banco de pruebas para el runtime `.xrt` en un modelo diminuto, no como componente de producción. La propia model card advierte de que el modelo pierde mucha calidad al cuantizarlo y recomienda usar 8 bits o más, y de que no se ha probado en teléfono. Con 0 descargas y 0 likes en el momento de la consulta, no hay evidencia de adopción comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only), heredada de EleutherAI/pythia-70m |
| Parametros totales | 70 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 16, 8, 6, 5, 4 y 3 bits en formato `.xrt` (`pythia-70m-q16.xrt` ... `pythia-70m-q3.xrt`) |
| Idiomas soportados | No disponible; la model card solo indica continuaciones en ingles en las pruebas realizadas |
| Licencia | Apache 2.0 |
| Formato de pesos | `.xrt` (runtime XformAI); no se mencionan safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no describe arquitectura ni entrenamiento propios: el paquete es una conversión de EleutherAI/pythia-70m al formato `.xrt` del runtime XformAI. Por tanto, las características del transformer, los datos de entrenamiento (volumen de tokens, composición) y cualquier etapa de ajuste por preferencias corresponden al modelo base, no a este repositorio, y no aparecen documentadas en la información proporcionada.

La única innovación técnica que se documenta es la fidelidad de la conversión: en precisión completa, el runtime selecciona el mismo token que la implementación de referencia en 96 de 96 posiciones de evaluación. Además, se probó cada ancho de cuantización con la entrada "Once upon a time, there was a little girl who" en un portátil, obteniendo continuaciones en inglés en todos los casos; en 4 y 3 bits las frases divagan y aparecen palabras de otros idiomas. No hay datos sobre tamaño de dataset, tokens, RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto por continuación (text-generation): el modelo continúa una secuencia dada; no dispone de plantilla de chat.
- Multilingüe: no documentado; las pruebas descritas solo reportan continuaciones en inglés, y en cuantizaciones muy bajas aparecen palabras en otros idiomas.
- Tool calling y function calling: no soportado ni documentado.
- Agentes y razonamiento multi-paso: no soportado ni documentado.
- Modo de razonamiento especial (etiquetas think): no disponible.
- Visión, audio y otras modalidades: no disponibles.
- Despliegue mediante el runtime XformAI en formato `.xrt`, con seis anchos de bit (16, 8, 6, 5, 4 y 3 bits).

## Casos de uso

- Validación de conversión de pesos: usar el paquete para comprobar que una réplica del pipeline `.xrt` produce los mismos tokens que la implementación de referencia; el dato de 96/96 posiciones en precisión completa lo convierte en una prueba de regresión concreta.
- Pruebas de integración del runtime XformAI: ejecutar generación de texto por continuación en un entorno de desarrollo para verificar carga de ficheros, gestión de memoria y API de inferencia antes de abordar modelos mayores.
- Medición de degradación por cuantización: comparar las salidas de `pythia-70m-q16.xrt` con las de q8, q6, q5, q4 y q3 sobre una misma entrada para cuantificar la pérdida de perplejidad y de coherencia a cada ancho de bit.
- Laboratorio docente y prototipado: un modelo de 70 millones de parámetros con licencia Apache 2.0 permite ilustrar conceptos de generación autoregresiva en un portátil sin requisitos de GPU. La model card confirma que las pruebas se hicieron en un portátil.
- Generación de texto y completado de frases en aplicaciones muy acotadas donde el vocabulario y el estilo estén controlados por el prompt, asumiendo que se trabaja con 8 bits o más por la pérdida de calidad documentada.
- Reproductibilidad y experimentación con licencia permisiva: al heredar Apache 2.0 y no haber sido entrenado con RLHF documentado, el paquete es utilizable en experimentos académicos sin restricciones de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de evaluación presente es interno y no es un benchmark: en precisión completa, el runtime coincide con la implementación de referencia en 96 de 96 posiciones de token generado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como orientación derivada del tamaño base de 70 millones de parámetros, la inferencia cabe holgadamente en cualquier GPU consumer y previsiblemente en CPU; el dato exacto para el formato `.xrt` no se proporciona.
- GPU recomendadas: no indicadas en la información. El autor solo señala que las pruebas se ejecutaron en un portátil y que el modelo no se ha ejecutado en un teléfono.
- GPU consumer: compatible por tamaño con tarjetas de gama de entrada y media; no se especifica modelo concreto.
- Opciones de despliegue: exclusivamente el runtime XformAI en formato `.xrt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y no hay pesos en safetensors ni GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| pythia-70m-xrt | 70 M | No disponible | Apache 2.0 | Formato `.xrt` para runtime XformAI |
| EleutherAI/pythia-70m | 70 M | No disponible en la informacion | Apache 2.0 | Pesos originales en Hugging Face |
| Otros modelos de ~70 M | No disponible | No disponible | No disponible | No disponible |

El único comparable documentado es EleutherAI/pythia-70m, del que este paquete es una conversión: misma arquitectura y mismo tamaño, pero distinto formato de pesos y distinto runtime. No se indican otros modelos comparables ni datos de rendimiento frente a ellos.

## Limitaciones y advertencias

- Calidad muy baja al cuantizar: el autor pide explícitamente usar 8 bits o más; en 4 y 3 bits las frases divagan y aparecen palabras de otros idiomas.
- Tamaño reducido: 70 millones de parámetros implican riesgo alto de alucinación y coherencia limitada en textos largos, como admite la model card al señalar que el modelo "pierde enormemente al redondearse".
- Sin formato de chat: es un modelo de continuación de texto; usarlo en interfaces conversacionales requiere envolver el prompt manualmente y no hay garantía de comportamiento de asistente.
- Dependencia de formato: los pesos solo están en `.xrt`, por lo que requieren el runtime XformAI y no se pueden cargar directamente con herramientas estándar del ecosistema (Transformers, llama.cpp, vLLM) sin conversión.
- No probado en teléfono: la model card indica explícitamente que no se ejecutó sobre dispositivo móvil.
- Idiomas no especificados: no se documenta oficialmente qué idiomas soporta.
- Contexto sin documentar: al no figurar la longitud de contexto, cualquier uso en producción debe validar primero el límite real de la ventana en el runtime.
- Licencia Apache 2.0: permisiva para uso comercial, sin restricción explícita documentada; no obstante, hereda las limitaciones del modelo base.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/XformAI-india/pythia-70m-xrt
- Modelo base: https://huggingface.co/EleutherAI/pythia-70m
