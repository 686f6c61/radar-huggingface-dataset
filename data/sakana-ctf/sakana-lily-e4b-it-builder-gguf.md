# Sakana-ctf/Sakana-Lily-E4b-it-Builder-gguf

## Resumen

Sakana-Lily-E4b-it-Builder-gguf es un repositorio de pesos en formato GGUF publicado por el usuario Sakana-ctf bajo licencia Apache 2.0. Por el nombre se deduce que se trata de una cuantización GGUF de un modelo de la familia Sakana Lily, concretamente una variante de 4.000 millones de parámetros (E4b) ajustada para instrucciones (it) y orientada a tareas de construcción o generación de código (Builder). El repositorio se creó y actualizó el 13 de diciembre de 2026 y, en el momento de la consulta, no registra descargas ni interacciones.

La model card publicada es prácticamente vacía: solo contiene la declaración de licencia, sin descripción de arquitectura, datos de entrenamiento, benchmarks ni instrucciones de uso. Toda la información técnica adicional que aparece en esta ficha se infiere del identificador del repositorio y debe tratarse como orientativa, no como dato confirmado por el autor.

La relevancia de este repositorio es limitada pero concreta: ofrece pesos cuantizados en GGUF, el formato estándar para inferencia en CPU y GPU de consumo con llama.cpp y Ollama, lo que facilita probar el modelo en hardware modesto. No obstante, la ausencia de documentación y de métricas hace imprescindible una validación propia antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (por el nombre, transformer denso de la familia Sakana Lily; sin confirmar) |
| Parametros totales | aproximadamente 4.000 millones (inferido de "E4b"; no confirmado) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no especificados en la model card) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No hay información publicada sobre la arquitectura interna del modelo en la model card. El identificador "E4b" sugiere un modelo denso de aproximadamente 4.000 millones de parámetros, y el sufijo "it" indica un ajuste por instrucciones, presumiblemente con técnicas de fine-tuning supervisado y posiblemente preferencias (RLHF o DPO), aunque el autor no lo documenta. El sufijo "Builder" apunta a un ajuste orientado a tareas de generación de código o de construcción de artefactos, sin más detalle.

Tampoco se especifican el volumen de tokens de entrenamiento, la composición del dataset, el tokenizador ni innovaciones técnicas como decodificación especulativa o atención lineal. El repositorio solo distribuye pesos en formato GGUF, lo que implica que el modelo ya ha sido convertido y cuantizado a partir de un checkpoint original, pero no se indica el proceso de conversión ni la herramienta utilizada.

## Capacidades

- Generación de texto y respuestas a instrucciones en formato conversacional, según el sufijo "it".
- Generación de código y tareas de construcción, según el sufijo "Builder"; el alcance exacto no está documentado.
- Inferencia en CPU y GPU de consumo mediante llama.cpp, Ollama u otros motores compatibles con GGUF.
- Soporte de tool calling, agentes, razonamiento multi-paso, visión, audio o modo thinking: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Prototipado local en portátil: cargar el GGUF en Ollama o llama.cpp para probar un modelo de 4.000 millones de parámetros en CPU o en una GPU de consumo, sin necesidad de infraestructura en la nube.
- Evaluación comparativa interna: usar el modelo como candidato en una batería de pruebas de generación de código y seguir instrucciones frente a otros modelos de tamaño similar, siempre con validación propia dada la falta de benchmarks.
- Asistente de código en el editor: integrar el GGUF en extensiones compatibles con servidores locales (por ejemplo, llama.cpp server) para autocompletado y explicación de fragmentos, con la latencia propia de un modelo de 4.000 millones.
- Generación de scripts y automatizaciones: emplear el modelo para redactar scripts de shell, Python o configuración en flujos de trabajo internos, revisando siempre la salida antes de ejecutarla.
- Entornos con requisitos de privacidad: al ejecutarse en local y con licencia Apache 2.0, permite procesar código y texto sensible sin enviar datos a servicios externos.
- Base para fine-tuning posterior: al ser Apache 2.0, los pesos pueden servir como punto de partida para ajustes específicos de dominio, aunque la falta de documentación obliga a verificar primero la calidad base.
- Despliegue en dispositivos de borde: el formato GGUF y el tamaño de 4.000 millones permiten ejecución en mini-PC o dispositivos con poca VRAM, con cuantizaciones agresivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: orientativamente entre 2,5 y 3 GB en cuantización Q4 para un modelo de 4.000 millones de parámetros; entre 5 y 6 GB en FP16. Cifras estimadas por tamaño, no confirmadas por el autor.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 o superiores para mayor throughput; A100/H100 solo si se necesita servir muchas peticiones concurrentes.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 6 GB o más de VRAM en cuantizaciones de 4 bits, y también en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF (llama.cpp server, LM Studio) y, con conversión previa, otros motores; vLLM y TGI no consumen GGUF de forma nativa.
- Latencia y throughput: no disponibles; dependerán del hardware y del nivel de cuantización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sakana-Lily-E4b-it-Builder-gguf | aprox. 4.000 M (inferido) | no disponible | Apache 2.0 | GGUF | Sin benchmarks ni documentación |
| Qwen2.5-Coder-3B-Instruct | 3.000 M | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Benchmarks publicados de código |
| Llama 3.2 3B Instruct | 3.000 M | 128.000 tokens | Llama 3.2 Community License | safetensors, GGUF | Amplia documentación y ecosistema |
| Phi-3.5-mini-instruct | 3.800 M | 128.000 tokens | MIT | safetensors, GGUF | Benchmarks publicados |

La comparación es orientativa: los datos de los modelos alternativos provienen de sus respectivas documentaciones públicas, mientras que del modelo analizado solo se conoce el tamaño aproximado y la licencia.

## Limitaciones y advertencias

- La model card está vacía salvo la licencia: no hay información verificable sobre arquitectura, entrenamiento, idiomas ni rendimiento.
- Riesgo elevado de alucinación y de comportamiento impredecible al no existir evaluación publicada ni guía de uso.
- Sesgos desconocidos: sin documentación sobre datos de entrenamiento no es posible evaluar sesgos de género, idioma o dominio.
- Contexto e idiomas no confirmados; no asumir soporte multilingüe ni ventanas largas.
- El repositorio no registra descargas ni interacciones, lo que reduce la validación comunitaria disponible.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la falta de garantías del autor hace recomendable una auditoría propia antes de desplegarlo en producción.
- Verificar la integridad de los pesos GGUF y la versión de llama.cpp compatible antes de usarlos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Sakana-ctf/Sakana-Lily-E4b-it-Builder-gguf
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
