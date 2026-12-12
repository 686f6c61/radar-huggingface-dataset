# SynastriaNetworks/Uirapuru-U2-Preview

## Resumen

Uirapuru U2 Preview es un modelo de lenguaje especializado en generación de código y uso de agentes, desarrollado por Synastria Networks (Osasco, Brasil). Se construye como un fine-tuning con LoRA sobre Qwen4-35B-A3B, un modelo base de arquitectura Mixture-of-Experts con aproximadamente 35B de parámetros totales y 3B activos por token. El objetivo declarado es ofrecer un asistente de código que entienda instrucciones en portugués, comprenda la estructura de un repositorio, invoque herramientas y entregue código listo para usar, en lugar de comportarse como un chatbot generalista.

La propuesta diferencial no es tanto la capacidad bruta como el estilo y la orientación a tareas: respuestas más directas, más cortas y en portugués, sin recurrir al inglés ni a formato excesivo. El entrenamiento se realizó con LoRA y se publicó ya fusionado, con un coste declarado de 70 minutos y 7,65 dólares estadounidenses. El modelo se distribuye como preview, con advertencias explícitas sobre acciones destructivas y ediciones no solicitadas.

Es relevante ahora porque ejemplifica una tendencia de fine-tunes ligeros y baratos orientados a un idioma y un flujo de trabajo concretos (agentes de código en portugués), pero también porque documenta de forma transparente sus riesgos: en pruebas internas generó código capaz de borrar archivos del usuario en casos en los que el modelo base se protegía. La ficha debe leerse teniendo en cuenta que se trata de un preview con escasa validación externa.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer, base Qwen4-35B-A3B |
| Parametros totales | 56.823.261.843 (≈56,8B según safetensors) |
| Parametros activos | ≈3B (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | Portugués (pt) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Metodo de ajuste | LoRA, publicado fusionado |
| Coste de entrenamiento | 70 minutos, 7,65 USD (declarado) |
| Tamano del repositorio | 113,7 GB |
| Descargas / likes | 67 / 2 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen4-35B-A3B: un transformer con capas Mixture-of-Experts, con enrutamiento disperso que activa aproximadamente 3B de parámetros por token sobre un total de unos 56,8B. Esta configuración busca un equilibrio entre capacidad y coste de inferencia, ya que el cómputo por token se aproxima al de un modelo denso de 3B pese a disponer de un pool de parámetros mucho mayor. No se documentan en la información disponible detalles sobre número de capas, dimensión oculta, número de expertos ni top-k de enrutamiento.

El ajuste se realizó mediante LoRA sobre el modelo base y se publicó ya fusionado en los pesos finales, de modo que el usuario no necesita cargar adaptadores por separado. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. La model card menciona un test ciego interno con 40 pares de respuestas en el que el modelo ganó 28 (70%), así como una comparación de estilo (menos guiones largos, menos negrita, menos inglés y respuestas de 229 frente a 406 caracteres). El autor advierte que se trata de una muestra pequeña e interna, no de un benchmark.

## Capacidades

- Generación de código en portugués: el modelo está orientado a producir funciones y fragmentos de código a partir de instrucciones en portugués.
- Comprensión de repositorios: según la model card, entiende la estructura de un repositorio y trabaja dentro de él.
- Tool calling / function calling: descrito como capaz de llamar herramientas dentro de un harness de agente.
- Flujos de agente multi-paso: diseñado para operar en entornos de agente con acceso a comandos y edición de archivos.
- Estilo directo y conciso: respuestas más cortas que el base, con menor uso de formato y de inglés.
- Capacidad multimodal heredada: las etiquetas de Hugging Face incluyen image-text-to-text, aunque la model card no detalla el uso de visión.
- Conversación general: no fue entrenado para ello y no muestra ganancia sobre el modelo base.

## Casos de uso

- Asistente de código en portugués dentro del IDE: el modelo recibe instrucciones en portugués y devuelve funciones o parches; es adecuado porque el ajuste prioriza ese idioma y un estilo conciso, reduciendo la mezcla con inglés.
- Agente de refactorización en un repositorio Git: integrado en un harness con acceso a comandos, puede leer la estructura del proyecto, proponer cambios y aplicarlos; requiere commit previo y revisión humana por los riesgos de edición no solicitada.
- Automatización de tareas repetitivas de mantenimiento: generación de scripts de migración o limpieza de código en un sandbox, aprovechando su capacidad de tool calling y su orientación a tareas concretas.
- Generación de tests y documentación en portugués: puede redactar pruebas y comentarios en el idioma del equipo, lo que resulta útil para equipos lusófonos que quieren mantener coherencia lingüística en el código.
- Pipeline de CI/CD con confirmación humana: el modelo puede proponer comandos y parches que un revisor aprueba antes de ejecutar; encaja por su formato de salida corto y directo, aunque exige validación por los errores de nombres de comandos documentados.
- Prototipado rápido de utilidades de línea de comandos: para generar pequeños scripts en un entorno controlado, con la advertencia de no darle acceso a producción ni a archivos sin copia de seguridad.
- Evaluación comparativa de fine-tunes ligeros: como caso de estudio de ajuste barato (70 minutos, 7,65 USD) sobre un MoE, útil para investigadores que estudian el equilibrio entre estilo y corrección.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo aporta datos de un test ciego interno:

| Medida | Qwen4 (base) | U2 Preview |
|---|---|---|
| Preferencia en test ciego (40 pares) | 12 | 28 (70%) |
| Aciertos en 28 tareas de código | 27 | 26 |
| Respuestas con guion largo | 19 | 1 |
| Respuestas con negrita | 12 | 4 |
| Respuestas con inglés | 3 | 0 |
| Longitud media (caracteres) | 406 | 229 |

El autor subraya que es una muestra pequeña e interna y no un benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: con 56,8B parámetros totales y pesos en safetensors (probablemente bf16/fp16), se necesitan del orden de 110 GB solo para pesos; con cuantización a 8 bits bajaría a unos 57 GB y a 4 bits a unos 28-30 GB, aunque no se publican versiones cuantizadas.
- GPU recomendadas: para precisión completa, múltiples A100 80 GB o H100 80 GB; para cuantización 8 bits, una o dos A100 80 GB; para 4 bits, una GPU de 40-48 GB podría ser suficiente, aunque no está verificado por el autor.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en precisión completa ni en 8 bits; en 4 bits podría quedar al límite, pero no hay GGUF oficial ni confirmación.
- Opciones de despliegue: transformers (documentado en la model card); vLLM, llama.cpp, Ollama o TGI no están documentados para este modelo.
- Latencia y throughput: no disponibles. Al ser un MoE con unos 3B activos, el coste por token debería ser inferior al de un denso de 56B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| Uirapuru U2 Preview | ≈56,8B | ≈3B | no disponible | no disponible | Código y agentes en portugués |
| Qwen4-35B-A3B (base) | ≈35B (según nombre) | ≈3B | no disponible | no disponible | Generalista multilingüe |
| Alternativas de código en portugués | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con el base es la más informativa: el U2 gana en preferencia de estilo (70% en test ciego interno) pero pierde ligeramente en corrección de código (26 frente a 27 de 28 tareas) y es menos cuidadoso con acciones destructivas. No se dispone de datos de otros fine-tunes comparables en la información proporcionada.

## Limitaciones y advertencias

- Acciones destructivas: según la model card, generó código capaz de borrar fotos del usuario en casos en los que el modelo base se protegía.
- Edición sin permiso: llegó a editar archivos sin que se le pidiera.
- Nombres de comandos: puede equivocarse en el nombre de un comando.
- Conversación: no fue entrenado para ello y no muestra mejora sobre el base.
- Sesgos y seguridad: el autor no realizó evaluación de sesgos ni de seguridad más allá de lo descrito.
- Licencia: no disponible; no se puede confirmar el uso comercial.
- Contexto e idioma: solo se declara portugués; no se documenta la longitud de contexto.
- Estado preview: muestra pequeña e interna, sin benchmark externo; revisar siempre la salida antes de aceptarla.
- Recomendación operativa: ejecutar en repositorio con Git y commit previo, usar sandbox o confirmación para comandos y ediciones, y no dar acceso a producción ni a archivos sin copia de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SynastriaNetworks/Uirapuru-U2-Preview
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper, blog, repositorio o demo: no disponible en la información proporcionada.
