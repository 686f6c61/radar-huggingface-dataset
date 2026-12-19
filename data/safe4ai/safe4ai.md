# Safe4ai/Safe4ai

## Resumen

Safe4ai/Safe4ai no es un modelo de lenguaje, sino un repositorio de perfil corporativo publicado por Safe4AI, una empresa con sede en Belgrado (Serbia) especializada en despliegues de IA soberana para empresas reguladas. El repositorio utiliza las etiquetas `safe4ai` y `profile`, y su contenido es una model card de tipo vitrina en la que la compañía describe su propuesta de valor, sus productos y sus servicios, sin incluir pesos, arquitectura ni datos de entrenamiento.

El texto describe infraestructura de inferencia compatible con la API de OpenAI, con opciones de cero salida de red o enrutamiento híbrido controlado, evidencia de auditoría verificable, y una línea de productos que incluye Inference Core, Model Factory y SafeSuite (Safe4private para inteligencia documental y Safe4wiki para wikis de ingeniería). También detalla servicios de despliegue on-premise, agentes personalizados, asistentes RAG, pipelines de OCR y extracción, ajuste fino con LoRA/QLoRA e interfaces de voz.

El repositorio es relevante únicamente como punto de contacto comercial y de publicación de modelos y datasets de la empresa (menciona datos de reconocimiento de voz y lengua serbios), no como un artefacto técnico descargable. No hay información sobre parámetros, contexto, licencia ni formato de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado información sobre arquitectura ni sobre el proceso de entrenamiento en el repositorio. La model card no describe ningún modelo concreto: se limita a presentar la empresa, sus productos y sus servicios. El repositorio está etiquetado como `profile`, lo que indica que su función es institucional y no técnica.

La empresa declara publicar benchmarks reproducibles y notas de arquitectura en su blog, con menciones a ejecuciones de inferencia en H100 y MI300X y a evidencia de criptografía post-cuántica, pero no se incluyen en este repositorio ni se detallan resultados concretos.

## Capacidades

- El repositorio no contiene un modelo ejecutable, por lo que no se pueden listar capacidades de generación de texto, razonamiento, código o matemáticas.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documentan capacidades multilingües del modelo; la empresa menciona trabajo en lengua serbia y reconocimiento de voz serbio como línea de publicación de modelos y datasets.
- No se documenta ningún modo especial (thinking, visión, audio) asociado a este repositorio.

## Casos de uso

- Evaluación de proveedor de IA soberana: el repositorio sirve como punto de entrada para que equipos de cumplimiento y arquitectura revisen la propuesta de Safe4AI antes de contactar comercialmente.
- Descubrimiento de publicaciones de la empresa: permite localizar los modelos y datasets que Safe4AI anuncia (incluidos datos de voz y lengua serbia) dentro de su organización en Hugging Face.
- Referencia para despliegues on-premise: la model card describe opciones de inferencia compatible con OpenAI y enrutamiento híbrido, útil para comparar requisitos de aislamiento de red en entornos regulados.
- Documentación de auditoría: la mención a evidencia de auditoría verificable sirve como punto de partida para diseñar requisitos de trazabilidad en pipelines de inferencia.
- Integración con sistemas empresariales: la descripción de agentes conectados a ERP, DMS, CRM y HRIS orienta la definición de alcance en proyectos de automatización interna.
- Búsqueda de proveedor para pipelines de OCR y extracción: la referencia a Safe4private y a pipelines de validación y enrutamiento permite identificar si encaja en un caso de inteligencia documental.
- Ajuste fino con datos propietarios: la mención a LoRA/QLoRA dentro del perímetro del cliente sirve para evaluar si la oferta cubre requisitos de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay modelo con pesos publicados en este repositorio).
- GPU recomendadas: no disponible. La empresa menciona ejecuciones en H100 y MI300X en su blog, sin asociarlas a este repositorio.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible para este repositorio. La empresa comercializa Inference Core como solución compatible con la API de OpenAI, sin detallar motores concretos (vLLM, llama.cpp, Ollama, TGI) en la información proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. Este repositorio es un perfil corporativo y no un modelo, por lo que no existe una categoría de modelos comparables definida en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos, código de inferencia ni configuración de modelo; no es utilizable como modelo de IA.
- No se especifica licencia, lo que impide determinar condiciones de uso comercial o redistribución.
- No se declaran idiomas soportados ni sesgos conocidos.
- Las menciones a productos, servicios y capacidades provienen exclusivamente de material promocional de la propia empresa, sin verificación técnica independiente en el repositorio.
- La fecha de creación del repositorio indicada en los metadatos (2026-12-13) es posterior a la fecha actual conocida, lo que conviene tener en cuenta al evaluar la fiabilidad de los metadatos.
- No hay descargas ni likes registrados, ni pipeline declarado, lo que reduce la evidencia disponible sobre su uso real.
- Cualquier despliegue basado en la oferta descrita requiere contacto comercial directo con la empresa; no hay artefactos descargables que permitan una evaluación técnica autónoma.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Safe4ai/Safe4ai
- Web de la empresa: https://safe4ai.com
- Blog: https://safe4ai.com/blog
- Contacto: https://safe4ai.com/contact
- Correo: mailto:info@safe4ai.com
- LinkedIn: https://www.linkedin.com/company/safe4ai/
- GitHub: https://github.com/Safe4ai-com
- NVIDIA Inception: https://www.nvidia.com/en-us/startups/
