# vyogotech/Vyogo-Coder-v1-Devstral-24B

## Resumen

Vyogo-Coder-v1-Devstral-24B es un ajuste fino (fine-tune) del modelo Devstral-Small-2-24B-Instruct-2512 de Mistral AI, publicado por el usuario vyogotech en Hugging Face. El modelo hereda la arquitectura Mistral 3 (tag `mistral3`) y esta orientado a tareas de generacion de codigo y agentes de programacion, con enfasis declarado en el ecosistema Frappe/ERPNext segun los tags del repositorio. Cuenta con 24.011.361.280 parametros totales y un repositorio de 48,1 GB en formato safetensors.

El modelo se distribuye bajo licencia Elastic 2.0 (etiquetada como `other` en Hugging Face) y esta restringido mediante gating: es necesario aceptar las condiciones en la plataforma antes de descargarlo. Solo declara soporte para ingles (`en`). Su pipeline es text-generation y admite despliegue mediante vLLM y transformers.

La relevancia de esta ficha radica en documentar un fine-tune comunitario de bajo volumen de descargas (142 en el momento de la consulta, 0 likes), lo que implica poca validacion externa. No se dispone de model card detallada, datos de entrenamiento ni resultados de benchmarks publicados en la informacion proporcionada, por lo que varias secciones se limitan a lo verificable desde los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral 3 (tag `mistral3`; arquitectura exacta no detallada en la informacion) |
| Parametros totales | 24.011.361.280 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo solo con safetensors; sin GGUF publicado) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Elastic 2.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors |
| Modelo base | unsloth/Devstral-Small-2-24B-Instruct-2512 |
| Modalidad | image-text-to-text (segun tags), pipeline text-generation |
| Acceso | restringido (gated) |
| Tamano del repo | 48,1 GB |
| Descargas / likes | 142 / 0 |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint Devstral-Small-2-24B-Instruct-2512, que a su vez deriva de la familia Mistral Small con capacidades de agente de codigo. La arquitectura base es un transformer decoder-only de la familia Mistral 3, con 24.011 millones de parametros. Los tags incluyen `image-text-to-text`, lo que sugiere que el modelo base conserva capacidades multimodales de entrada de imagen y texto, aunque la pipeline declarada es text-generation.

No se dispone de informacion sobre el dataset de ajuste fino, el numero de tokens de entrenamiento, la composicion de los datos ni si se aplicaron tecnicas de RLHF, DPO o SFT. Los tags `frappe` y `erpnext` indican que el ajuste se oriento presumiblemente hacia codigo y flujos del framework Frappe y el ERP ERPNext, pero no hay model card que lo confirme con detalle. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de codigo y asistencia a programacion, heredada del modelo base Devstral.
- Capacidades de agente de codigo y razonamiento multi-paso (tags `coding-agent`, `agents`).
- Soporte de tool calling / function calling (inferido del modelo base Devstral; no verificado en la model card de este fine-tune).
- Entrada multimodal imagen-texto segun el tag `image-text-to-text` (no confirmado en la pipeline declarada).
- Uso conversacional (tag `conversational`).
- Especializacion declarada en el ecosistema Frappe/ERPNext (tags `frappe`, `erpnext`).
- Soporte multilingue limitado al ingles (`en`).
- Compatibilidad con endpoints (`endpoints_compatible`) y despliegue con vLLM.

## Casos de uso

- Asistente de codigo para Frappe/ERPNext: el ajuste declarado hacia este ecosistema lo hace adecuado para generar y revisar scripts de personalizacion, hooks y controladores de DocType en despliegues ERP.
- Agente de refactorizacion en pipelines de CI/CD: integrable mediante vLLM para tareas de generacion y correccion de codigo en repositorios con contexto de varios ficheros.
- Atencion al desarrollador en IDE: autocompletado y explicacion de fragmentos de codigo Python y JavaScript propios de aplicaciones Frappe.
- Generacion de pruebas unitarias: a partir de modulos existentes, producir tests para validar logica de negocio en entornos ERP.
- Migracion y modernizacion de codigo legacy: reescritura de scripts hacia las convenciones actuales de Frappe, apoyandose en el ajuste especifico del modelo.
- Documentacion tecnica automatizada: generar docstrings y documentacion de API para modulos de una aplicacion ERPNext.
- Bot de soporte tecnico interno: respuestas multi-turno sobre el codigo y la configuracion del sistema, en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 48 GB solo para pesos, mas overhead de KV cache; requiere GPU de 80 GB (A100/H100) para contexto amplio.
- Cuantizacion a 8 bits: aproximadamente 24 GB de VRAM; cabe en A100 40 GB, L40S 48 GB o RTX 4090 24 GB con contexto reducido.
- Cuantizacion a 4 bits: aproximadamente 12-14 GB de VRAM; viable en RTX 4090, RTX 3090 y GPUs consumer de 16 GB o mas, con degradacion de calidad no medida.
- No se publican ficheros GGUF en el repositorio; para llama.cpp u Ollama seria necesario convertir y cuantizar los safetensors manualmente.
- Despliegue recomendado: vLLM (soporte declarado en tags) o transformers; TGI no confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Vyogo-Coder-v1-Devstral-24B | 24,0 B | no disponible | Elastic 2.0 | Fine-tune comunitario, gated, solo ingles |
| Devstral-Small-2-24B-Instruct-2512 (base) | 24,0 B | no disponible | no disponible en esta ficha | Modelo base de Mistral AI para agentes de codigo |
| Mistral Small 3 (familia base) | ~24 B | no disponible | Apache 2.0 en algunas variantes | Referencia de la arquitectura subyacente |
| Qwen2.5-Coder-32B | 32,5 B | 131.072 tokens | Apache 2.0 | Alternativa open source para codigo, multilingue |

Los datos de contexto, rendimiento y licencia de los modelos comparados no se han verificado en la informacion proporcionada; se incluyen como referencia de categoria y deben contrastarse antes de decidir.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga.
- Licencia Elastic 2.0: no es una licencia open source aprobada por la OSI; restringe el uso comercial y de redistribucion segun sus terminos, que deben revisarse antes de produccion.
- Solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Fine-tune comunitario con 142 descargas y 0 likes: sin validacion externa ni benchmarks publicados.
- Riesgo de alucinacion en codigo y en afirmaciones tecnicas, comun en modelos de esta categoria y no medido en este checkpoint.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- La especializacion en Frappe/ERPNext puede degradar el rendimiento en dominios de codigo ajenos a ese ecosistema.
- Sin ficheros GGUF ni cuantizaciones oficiales; el despliegue en consumer requiere conversion manual.
- El tag `image-text-to-text` no esta confirmado por la pipeline declarada; verificar capacidades multimodales antes de asumirlas.

## Enlaces

- Hugging Face: https://huggingface.co/vyogotech/Vyogo-Coder-v1-Devstral-24B
- Modelo base: https://huggingface.co/unsloth/Devstral-Small-2-24B-Instruct-2512
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
