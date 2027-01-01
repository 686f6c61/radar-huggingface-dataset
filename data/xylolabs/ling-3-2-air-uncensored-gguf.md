# Xylolabs/Ling-3.2-air-Uncensored-GGUF

## Resumen

Xylolabs/Ling-3.2-air-Uncensored-GGUF es una cuantización en formato GGUF del modelo base inclusionAI/Ling-3.2-air, publicada por el usuario Xylolabs. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 127.486.405.600 parámetros totales según los metadatos del Hub, redistribuido en cuantizaciones orientadas a llama.cpp y a inferencia local eficiente. La variante "Uncensored" implica que los pesos han sido modificados mediante técnicas de abliteración para eliminar los mecanismos de rechazo del modelo original.

El modelo resuelve la necesidad de ejecutar un MoE de gran escala en entornos con recursos limitados, aprovechando que solo una fracción de los expertos se activa por token. Es relevante ahora porque ofrece una alternativa local y sin filtros del modelo base, con licencia MIT y compatibilidad con el ecosistema GGUF y los endpoints de Hugging Face. El repositorio ocupa 540,7 GB e incluye múltiples ficheros de cuantización; el acceso es restringido y requiere aceptar las condiciones en Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), basada en transformer |
| Parámetros totales | 127.486.405.600 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (varias cuantizaciones; niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo deriva de inclusionAI/Ling-3.2-air y hereda su arquitectura MoE: un transformer con capas de mezcla de expertos donde cada token activa un subconjunto de parámetros. Los metadatos del Hub confirman 127.486.405.600 parámetros totales, pero no se especifica el número de parámetros activos por token, el número de expertos, la dimensión de las capas ni la longitud de contexto nativa. La cuantización GGUF se genera para permitir la ejecución con llama.cpp y motores derivados.

La variante "Uncensored" se obtiene mediante abliteración: la edición de los pesos para suprimir direcciones de activación asociadas al rechazo. No se documenta en la información disponible el dataset de entrenamiento del modelo base, el número de tokens, la composición del corpus ni si hubo fases de RLHF o DPO. Tampoco se detalla el proceso concreto de abliteración aplicado por Xylolabs.

## Capacidades

- Generación de texto conversacional y de propósito general, con detección automática de etiquetas de plantilla ("conversational" en el pipeline).
- Inferencia local mediante llama.cpp, con soporte para cuantizaciones GGUF.
- Compatibilidad con endpoints de Hugging Face, lo que permite servirlo vía la API de Inference Endpoints.
- Razonamiento de múltiples pasos, sujeto a la capacidad inherente del modelo base (no documentada en detalle).
- Al eliminar el rechazo, el modelo responde a solicitudes que el modelo base bloquearía; se debe interpretar como una capacidad de generación sin filtros, no como una mejora de conocimiento.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Experimentación en inferencia local de un MoE de gran escala: la versión GGUF permite cargar el modelo con llama.cpp en estaciones de trabajo con memoria suficiente, usando capas cuantizadas para reducir el requisito de VRAM.
- Investigación sobre seguridad y alineamiento: un modelo abliterado sirve para estudiar qué mecanismos de rechazo existen en el modelo base y cómo se comporta tras suprimirlos, sin depender de servicios comerciales.
- Evaluación de robustez de sistemas de moderación: usar el modelo como generador adversario para probar clasificadores de contenido que deban filtrar respuestas no alineadas.
- Prototipos de asistentes conversacionales sin filtros editoriales: integrable vía endpoint de Hugging Face o servidor llama.cpp para casos donde la política de contenido la define el operador.
- Generación de contenido creativo con baja restricción de estilo: guiones, narrativa o diálogo donde el modelo base rechazaría temas sensibles.
- Benchmarks comparativos de cuantizaciones: al estar disponible en varios ficheros GGUF, permite medir el degradado de calidad entre niveles de cuantización sobre un MoE de 127,5 mil millones de parámetros.
- Despliegue en entornos sin acceso a APIs cerradas: la licencia MIT facilita ejecutar el modelo en instalaciones propias con requisitos de datos locales, sujeta a las condiciones de acceso del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 127,5 mil millones de parámetros totales, una cuantización de 4 bits requiere aproximadamente 64-80 GB de memoria solo para los pesos, más la caché KV y el estado de activaciones. Cuantizaciones de 2-3 bits bajarían a unos 40-55 GB. Con cuantizaciones de 8 bits se superan los 120 GB.
- GPU recomendadas: H100 80 GB, A100 80 GB o configuraciones multi-GPU (2 x A100 40 GB, 2 x RTX 4090 con reparto por capas). Las cuantizaciones de menor bit permiten un RTX 4090 24 GB si se combina con memoria de host.
- Cabe en GPU de consumo: sí, de forma parcial, con cuantizaciones bajas y descarga de capas a RAM del sistema; la latencia aumenta significativamente.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (si se publica el correspondiente Modelfile), servidores derivados como llama-cpp-python, así como endpoints de Hugging Face; vLLM y TGI requieren normalmente pesos en safetensors y no consumen GGUF directamente.
- Latencia y throughput: no disponibles. Dependerán de la cuantización, el número de parámetros activos por token (no documentado) y la GPU empleada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Ling-3.2-air-Uncensored-GGUF | 127,5 mil millones (total) | no disponible | no disponible | MIT | GGUF, acceso restringido |
| inclusionAI/Ling-3.2-air | no disponible | no disponible | no disponible | no disponible | modelo base original |
| No disponible: otros MoE abliterados en GGUF de tamaño comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con el modelo base inclusionAI/Ling-3.2-air es la referencia natural; sin embargo, sus especificaciones completas no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Abliteración: la eliminación de mecanismos de rechazo altera el comportamiento del modelo y puede degradar la coherencia, la precisión y la utilidad en tareas que requieren seguir instrucciones de seguridad.
- Riesgo de alucinación: al estar basado en un modelo de gran tamaño sin datos de benchmarks públicos en esta ficha, no se puede cuantificar su fiabilidad factual; se recomienda validación empírica.
- Idiomas y contexto: no disponibles, por lo que no se puede garantizar soporte multilingüe ni ventanas largas.
- Licencia MIT: permite uso comercial, pero el acceso al repositorio está restringido y requiere aceptar condiciones; las restricciones del modelo base podrían afectar a la redistribución.
- Contenido sensible: al ser una versión sin filtros, puede generar texto inapropiado, peligroso o ilegal según el contexto; el operador debe implementar sus propias capas de moderación.
- Producción: el tamaño del repositorio (540,7 GB) y la falta de datos sobre parámetros activos dificultan planificar el coste de inferencia; se requieren pruebas locales de latencia y calidad antes de desplegar.
- Advertencia: no se recomienda su uso en aplicaciones orientadas al público sin una política de contenido y auditoría previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ling-3.2-air-Uncensored-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Documentación de llama.cpp (formato GGUF): https://github.com/ggerganov/llama.cpp
