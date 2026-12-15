# piranhap/piranha-dork-1.5b

## Resumen

piranha-dork-1.5b es un modelo de generacion de texto conversacional publicado por el usuario piranhap en Hugging Face, derivado del modelo base mlx-community/Qwen2.5-1.5B-Instruct-4bit. Se trata, por tanto, de un ajuste o derivado de Qwen2.5-1.5B-Instruct en su variante cuantizada a 4 bits y empaquetada para la libreria MLX de Apple, orientada a ejecucion en silicio de Apple (chips M-series).

El modelo hereda la arquitectura Qwen2 y el enfoque instruct/chat del original, con un tamano nominal de 1.500 millones de parametros y una ventana de contexto que, en la familia Qwen2.5-1.5B-Instruct, alcanza los 32.768 tokens. Su relevancia practica es limitada: se publica bajo licencia Apache 2.0, con cero descargas y cero likes en el momento de la consulta, y la model card no aporta informacion sobre datos de entrenamiento, proceso de ajuste ni evaluaciones.

La ficha se redacta a partir de la informacion disponible en Hugging Face; los datos no documentados se marcan explicitamente como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.500 millones (1.5B, segun el identificador del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-1.5B-Instruct; no se especifica en la model card) |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo deriva de mlx-community/Qwen2.5-1.5B-Instruct-4bit, que a su vez es una conversion a MLX y cuantizacion a 4 bits del Qwen2.5-1.5B-Instruct de Alibaba. La arquitectura subyacente es un transformer decoder-only de la familia Qwen2, con atencion por grupos (GQA) y normalizacion RMSNorm, en su version densa de 1.5B parametros. El pipeline declarado es text-generation y la libreria de ejecucion es MLX, lo que implica que los pesos estan preparados para inferencia en Apple Silicon.

No se dispone de informacion sobre el proceso de ajuste aplicado por piranhap: la model card no documenta dataset, numero de tokens, metodo de entrenamiento (SFT, DPO, RLHF) ni hiperparametros. Tampoco se indica si el modelo fue reentrenado o simplemente reempaquetado o renombrado a partir del base. Cualquier afirmacion sobre innovaciones tecnicas adicionales seria especulativa y no se recoge.

## Capacidades

- Generacion de texto conversacional en ingles, con formato de chat instruct.
- Razonamiento basico y respuesta a instrucciones, heredados de Qwen2.5-1.5B-Instruct.
- Generacion de codigo y matematicas a nivel basico, limitado por el tamano de 1.5B parametros.
- Soporte de conversaciones multi-turno dentro de la ventana de contexto del modelo base.
- Ejecucion en Apple Silicon mediante MLX, con cuantizacion de 4 bits para reducir huella de memoria.
- No se documenta soporte explicito de tool calling, function calling, modo thinking, vision ni audio en la informacion disponible.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Prototipado local en macOS: el modelo permite probar flujos de chat en un Mac con chip M-series sin depender de servicios en la nube, gracias a su formato MLX y cuantizacion de 4 bits.
- Asistentes conversacionales ligeros en ingles: adecuado para tareas de pregunta-respuesta simple, resumenes cortos o reescritura de texto donde no se requiera razonamiento profundo.
- Generacion de texto en aplicaciones de escritorio para Apple: integrable en apps nativas mediante la libreria MLX, con consumo de memoria reducido por la cuantizacion.
- Filtrado y clasificacion de texto en ingles: el modelo puede etiquetar o categorizar entradas breves en pipelines locales de bajo coste.
- Educacion y experimentacion: util como modelo de referencia para estudiar cuantizacion 4-bit en MLX y comparar calidad frente al modelo base sin cuantizar.
- Generacion de borradores de codigo en entornos de desarrollo locales: para autocompletado o sugerencias simples en un IDE, aceptando las limitaciones de un modelo de 1.5B.
- Chat de bajo consumo en dispositivos con memoria unificada limitada: su tamano permite ejecucion en equipos con 8 GB de RAM unificada o superior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: al tratarse de una cuantizacion de 4 bits de un modelo de 1.5B parametros, la huella de pesos ronda los 0,8-1 GB; con overhead de ejecucion se recomienda al menos 2-4 GB de memoria unificada.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el uso de MLX. No esta pensado para GPUs NVIDIA en su formato actual.
- Cabe en equipos consumer: si, en cualquier Mac con Apple Silicon y 8 GB o mas de memoria unificada.
- Opciones de despliegue: libreria MLX (mlx-lm) en macOS; para otros entornos seria necesario convertir los pesos a otro formato, lo cual no esta documentado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| piranha-dork-1.5b | 1.5B | 32.768 (heredado) | Apache 2.0 | MLX 4-bit | Hugging Face (0 descargas) |
| Qwen2.5-1.5B-Instruct | 1.5B | 32.768 | Apache 2.0 | Safetensors | Hugging Face, ampliamente usado |
| mlx-community/Qwen2.5-1.5B-Instruct-4bit | 1.5B | 32.768 | Apache 2.0 | MLX 4-bit | Hugging Face, comunidad MLX |
| Llama 3.2 1B Instruct | 1.2B | 131.072 | Llama 3.2 Community License | Safetensors, GGUF | Hugging Face |

El modelo es funcionalmente equivalente a su base cuantizado; no se documentan diferencias de rendimiento respecto a mlx-community/Qwen2.5-1.5B-Instruct-4bit.

## Limitaciones y advertencias

- No hay documentacion sobre el proceso de ajuste: se desconoce si el modelo difiere del base o si es un simple reempaquetado, lo que impide evaluar su calidad real.
- Cero descargas y cero likes en el momento de la consulta: sin validacion comunitaria ni evidencia de uso en produccion.
- Sesgos conocidos: no documentados; al heredar de Qwen2.5-1.5B-Instruct es previsible que presente los sesgos tipicos de modelos entrenados principalmente con datos en ingles.
- Riesgo de alulcinacion: elevado en modelos de 1.5B parametros, especialmente en tareas de razonamiento o conocimiento factual.
- Limitacion de idioma: solo ingles declarado; el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los datos de ajuste si los hubiera.
- Caveat para produccion: al ser un derivado no documentado de un modelo cuantizado a 4 bits, la perdida de precision frente al original no esta medida; no se recomienda su uso en produccion sin evaluacion previa.
- Dependencia de Apple Silicon: el formato MLX limita su despliegue a ecosistemas Apple o requiere conversion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/piranhap/piranha-dork-1.5b
- Modelo base en Hugging Face: https://huggingface.co/mlx-community/Qwen2.5-1.5B-Instruct-4bit
- Modelo original Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Licencia Apache 2.0: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/blob/main/LICENSE
