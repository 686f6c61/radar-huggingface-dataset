# Safe4ai/Safe4ai

## Resumen

Safe4ai/Safe4ai es un repositorio publicado en Hugging Face por Safe4AI, una empresa con sede en Belgrado (Serbia) dedicada a infraestructura de IA "soberana" para empresas reguladas. El repositorio no contiene, según la información disponible, una model card técnica al uso: el README describe la propuesta de valor de la empresa (despliegue on-premise, agentes personalizados, asistentes RAG, inteligencia documental, fine-tuning LoRA/QLoRA y voz) y anuncia que el espacio se usará para publicar modelos y datasets propios, incluyendo reconocimiento de voz y datos de lengua serbia.

No se dispone de datos sobre arquitectura, número de parámetros, longitud de contexto, tokenizador ni proceso de entrenamiento. El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y no declara licencia, idiomas ni pipeline. Por tanto, esta ficha debe interpretarse como una descripción del contenedor organizativo de Safe4AI en Hugging Face y no como la evaluación de un modelo concreto.

La relevancia actual del proyecto radica en su enfoque de despliegue en perímetro propio (air-gapped o nube privada) con evidencia de auditoría verificable, un nicho creciente entre empresas sujetas a requisitos regulatorios estrictos. Sin embargo, la ausencia de artefactos técnicos publicados impide cualquier evaluación de rendimiento o de idoneidad para producción.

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

No se ha publicado información sobre la arquitectura del modelo (transformer, MoE, SSM o híbrida), el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. El README menciona que Safe4AI realiza investigación orientada a benchmarks en su "Model Factory" y que ofrece servicios de fine-tuning con LoRA y QLoRA sobre datos propietarios del cliente, pero no detalla ninguna innovación técnica concreta ni publica notas de arquitectura en el propio repositorio.

La única referencia técnica indirecta es la mención de benchmarks reproducibles y notas de arquitectura en el blog de la empresa, que incluirían ejecuciones de inferencia en H100 y MI300X y material sobre criptografía post-cuántica. Estos materiales no forman parte de la información proporcionada y no permiten caracterizar el modelo.

## Capacidades

- No se documentan capacidades específicas del modelo en la información disponible.
- El README de la organización menciona, a nivel de servicios de empresa, agentes personalizados integrados con ERP, DMS, CRM y HRIS, asistentes RAG con citación de fuentes y pipelines de OCR y extracción documental, pero no atribuye estas capacidades a un modelo concreto publicado.
- Se anuncia la publicación futura de modelos y datasets propios, incluidos datos de reconocimiento de voz y lengua serbia, sin especificar tareas, idiomas ni modalidades del modelo actual.
- No hay información sobre tool calling, razonamiento multi-paso, modo de pensamiento ni soporte multimodal.

## Casos de uso

- Evaluación de proveedor de IA soberana: el repositorio sirve como punto de entrada para que un equipo de arquitectura revise la oferta de Safe4AI antes de contactar comercialmente; es adecuado porque centraliza enlaces a web, correo, LinkedIn y GitHub de la empresa.
- Despliegue on-premise en entornos regulados: según el README, la empresa ofrece clústeres de GPU, serving de modelos y endpoints de inferencia aislados de proveedores externos, lo que encaja en banca, sanidad o sector público con requisitos de residencia de datos.
- Asistentes RAG sobre documentación interna: la propuesta de respuestas con fuentes citadas a partir de documentos propios es aplicable a bases de conocimiento corporativas, aunque no se detalla el modelo subyacente.
- Inteligencia documental: pipelines de OCR y extracción con validación y enrutado, útiles en gestión documental y procesos administrativos con alto volumen de PDFs.
- Fine-tuning con datos propietarios: el servicio de LoRA/QLoRA dentro del perímetro del cliente permite adaptar modelos a dominios específicos sin exportar datos sensibles.
- Integración con sistemas empresariales: agentes conectados a ERP, CRM, DMS y HRIS bajo los controles de acceso del cliente, orientado a automatización de flujos internos.
- Interfaces de voz en serbio: dado el interés declarado en reconocimiento y síntesis de voz en lengua serbia, podría emplearse en atención telefónica o transcripción de reuniones en ese idioma, pendiente de publicación de los artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al desconocerse el tamaño del modelo.
- GPU recomendadas: no disponible. El README menciona ejecuciones de inferencia en NVIDIA H100 y AMD MI300X en el contexto de sus benchmarks, pero no las vincula a un modelo concreto publicado.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el README menciona inferencia compatible con la API de OpenAI, sin especificar motores (vLLM, TGI, llama.cpp, Ollama) ni formatos de pesos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se puede establecer una comparativa con modelos de la misma categoría porque no se conocen parámetros, contexto ni licencia del modelo, y el repositorio no contiene artefactos técnicos evaluables.

## Limitaciones y advertencias

- El repositorio no contiene, según la información disponible, pesos, tokenizador, configuración ni model card técnica; no es utilizable para inferencia tal cual.
- Ausencia de licencia declarada: no se puede determinar si el uso comercial está permitido.
- Cero descargas y cero likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- El contenido del README es material de marketing corporativo, no documentación técnica verificable; no debe tomarse como evidencia de capacidades del modelo.
- No hay información sobre sesgos, riesgo de alucinación, limitaciones idiomáticas ni comportamiento en producción.
- Las afirmaciones sobre cumplimiento, auditoría y aislamiento de red provienen del propio proveedor y no están respaldadas por documentación técnica publicada en el repositorio.
- Fecha de creación registrada en 2026-12-13, posterior a la fecha habitual de consulta; conviene verificar la vigencia de los datos antes de cualquier decisión.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Safe4ai/Safe4ai
- Sitio web: https://safe4ai.com
- Blog de benchmarks y notas de arquitectura: https://safe4ai.com/blog
- Contacto: https://safe4ai.com/contact
- Correo: mailto:info@safe4ai.com
- LinkedIn: https://www.linkedin.com/company/safe4ai/
- GitHub: https://github.com/Safe4ai-com
- NVIDIA Inception: https://www.nvidia.com/en-us/startups/
