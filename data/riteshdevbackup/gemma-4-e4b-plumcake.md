# riteshdevbackup/gemma-4-e4b-plumcake

## Resumen

Plumcake es una modificación experimental e independiente de Gemma 4 E4B IT, el modelo multimodal de Google con pipeline image-text-to-text. La publicación, alojada por el usuario riteshdevbackup, incluye el checkpoint BF16 modificado en cuatro shards de safetensors y una conversión cuantizada Q8_0 en GGUF para uso local con llama.cpp o LM Studio. El autor declara explícitamente que Google no produjo ni respaldó esta modificación.

El cambio afecta a matrices de pesos del decodificador de texto del modelo base. La relevancia de esta ficha es fundamentalmente evaluativa: se trata de un modelo con 0 descargas y 0 likes, sin benchmarks publicados, cuya model card advierte de que puede responder a peticiones inseguras que el modelo original rechazaría. No debe confundirse con el Gemma 4 E4B IT oficial de Google.

Al no existir datos de entrenamiento, evaluación ni procedencia detallada del ajuste, esta ficha documenta únicamente lo verificable en la información disponible y marca como "no disponible" todo lo que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de google/gemma-4-E4B-it) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint original modificado) y Q8_0 (GGUF, solo texto) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards + indice) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

La arquitectura no está documentada en la model card. Por herencia del modelo base google/gemma-4-E4B-it se trata de un modelo multimodal de tipo image-text-to-text, con decodificador de texto y componente de visión, pero la ficha no detalla capas, atención, número de parámetros ni ventana de contexto.

El único dato de entrenamiento disponible es que se modificaron matrices de pesos del decodificador de texto del checkpoint base BF16. No se especifica el método (fine-tuning, edición selectiva de pesos, merging), el volumen de datos, la composición del dataset ni si hubo RLHF o DPO. La conversión Q8_0 se realizó con llama.cpp en un commit concreto (7ccfbb8c0393097afe9a23c853d21d49446c2fc7). No hay innovaciones técnicas declaradas más allá de la modificación de pesos.

## Capacidades

- Generación de texto e inferencia multimodal de tipo image-text-to-text, heredadas del modelo base.
- Conversación multi-turno (el tag "conversational" está presente en la ficha).
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Carga mediante la librería transformers con los cuatro shards de safetensors.
- Inferencia local solo texto con el GGUF Q8_0 en llama.cpp o LM Studio.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento ni capacidades de audio.
- Capacidades multilingües: no disponibles (idiomas no declarados).

## Casos de uso

- Evaluación de seguridad de modelos: el propio autor advierte de que Plumcake puede aceptar peticiones que el Gemma 4 E4B IT original rechaza, por lo que es un caso de estudio útil en investigación de robustez y red-teaming controlado, siempre en entornos aislados.
- Pruebas de regresión de cuantización: comparar las salidas del BF16 modificado frente al Q8_0 permite medir cómo la cuantización altera el comportamiento en tareas de texto.
- Investigación de edición de pesos: analizar qué cambia en un decodificador de texto tras modificar matrices concretas, usando el checkpoint BF16 como referencia.
- Experimentos académicos reproducibles en local: el GGUF Q8_0 permite ejecutar el modelo en estaciones de trabajo sin GPU de datacenter, con llama.cpp o LM Studio.
- Integración en prototipos de pipeline image-text-to-text con transformers, aprovechando la estructura de shards e índice exportados.
- Docencia sobre riesgos de modelos derivados no auditados: sirve como ejemplo práctico de por qué no se deben desplegar checkpoints comunitarios sin evaluación propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la conversión Q8_0 no tiene benchmark de comportamiento independiente y que los controles realizados no establecen calidad general, precisión factual ni seguridad.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio es de 23,9 GB, pero incluye safetensors BF16, GGUF Q8_0 y ficheros auxiliares, por lo que no permite inferir el tamaño real de pesos ni la VRAM necesaria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el GGUF Q8_0 está pensado para LM Studio y llama.cpp, lo que sugiere despliegue en hardware local, pero sin cifras verificadas.
- Opciones de despliegue: transformers (safetensors), llama.cpp y LM Studio (GGUF Q8_0). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.
- Nota: el GGUF Q8_0 no incluye proyector multimodal, por lo que en llama.cpp o LM Studio el uso queda restringido a texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| riteshdevbackup/gemma-4-e4b-plumcake | no disponible | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas |
| google/gemma-4-E4B-it (base oficial) | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face, modelo oficial de Google |
| Otras variantes comunitarias de Gemma 4 E4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación fiable es con el modelo base oficial: Plumcake modifica pesos del decodificador de texto, carece de evaluación propia y el autor advierte de posibles diferencias de comportamiento y de seguridad frente al original.

## Limitaciones y advertencias

- El autor advierte de que Plumcake puede responder a peticiones inseguras que el modelo original rechazaría. No debe usarse en producción sin evaluación de seguridad propia.
- No hay benchmarks de calidad, precisión factual ni seguridad; los controles realizados no establecen ninguna de esas propiedades.
- La cuantización Q8_0 puede alterar las salidas respecto al BF16.
- El GGUF Q8_0 es solo texto: no incluye proyector multimodal, por lo que se pierde la capacidad image-text-to-text en ese formato.
- El modelo es una modificación no oficial: Google no lo produjo ni lo respaldó.
- No se documentan idiomas soportados, sesgos conocidos ni longitud de contexto.
- Uso comercial: la licencia declarada es Apache 2.0, pero al derivar de un modelo de Google conviene verificar los términos del modelo base antes de cualquier despliegue comercial.
- Mantener el modelo alejado de herramientas no supervisadas y de decisiones críticas de seguridad, según la propia model card.
- El repositorio presenta 0 descargas y 0 likes, sin historial de uso que permita validar su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/riteshdevbackup/gemma-4-e4b-plumcake
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it/tree/4ecc2ba63bcac23ba4a767fc87025b1450f84c9c
- llama.cpp (commit usado para la conversión): https://github.com/ggml-org/llama.cpp/tree/7ccfbb8c0393097afe9a23c853d21d49446c2fc7
- Fichero GGUF Q8_0: https://huggingface.co/riteshdevbackup/gemma-4-e4b-plumcake/blob/main/gemma-4-e4b-plumcake-Q8_0.gguf
- Sumas de verificación: https://huggingface.co/riteshdevbackup/gemma-4-e4b-plumcake/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/riteshdevbackup/gemma-4-e4b-plumcake/blob/main/LICENSE
