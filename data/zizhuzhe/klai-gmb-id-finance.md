# zizhuzhe/KLAI-GMB-ID-FINANCE

## Resumen

KLAI GMB ID-Finance v9.0 es un ajuste fino del modelo base google/gemma-4-E4B-it, desarrollado por el autor independiente zizhuzhe (bajo la denominación Mbah Hogi Bejo / Quantum Bhinneka Lingua Research Lab). El modelo está orientado a la alfabetización, educación y exploración de la regulación financiera de Indonesia, e incorpora una persona conversacional denominada "Koboi-Filsuf" (Lingua Higienis). Se distribuye principalmente como pesos GGUF cuantizados para su ejecución local con Ollama.

El modelo parte de una arquitectura transformer multimodal de Gemma 4 (variante E4B-it), con aproximadamente 7.500 millones de parámetros totales según los pesos en safetensors del repositorio. La model card declara una ventana de contexto de hasta 131.072 tokens y capacidad de razonamiento con modo thinking, aunque las entradas multimodales nativas (imagen y audio) requieren un fichero proyector mmproj separado en el ecosistema GGUF.

Su relevancia es limitada y muy específica: se trata de un modelo de nicho para el dominio financiero-regulatorio indonesio, con licencia Apache 2.0 sobre los pesos, cero descargas y cero interacciones en el momento de la ficha. No dispone de pipeline declarado ni de resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Gemma 4 E4B-it); no se detalla la variante exacta en la model card |
| Parametros totales | 7.518.069.290 (~7,5 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (declarado en la model card) |
| Tipos de cuantizacion | GGUF Q4_K_M (fichero principal, ~5,0 GB); otras cuantizaciones no disponibles |
| Idiomas soportados | indonesio (id), ingles (en) |
| Licencia | Apache 2.0 (pesos y Modelfile); documentación, persona y "birth certificate" bajo CC BY-NC-ND 4.0 |
| Formato de pesos | GGUF (fichero principal); el repositorio reporta también safetensors por los parámetros reales |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (finetune) del modelo base google/gemma-4-E4B-it, por lo que hereda su arquitectura transformer multimodal. La model card no detalla la composición del dataset de ajuste fino, el número de tokens empleados, ni si se aplicaron técnicas de RLHF, DPO o SFT. Tampoco se especifica el método exacto de alineación ni la receta de entrenamiento.

La innovación declarada es de tipo de producto y no arquitectónica: el modelo se presenta como la "capa 2" de una arquitectura de tres capas (RAG externo sobre normativa financiera indonesia, pesos ajustados con persona y consulta web externa a fuentes oficiales como JDIH u OJK). La model card indica explícitamente que los pesos GGUF y el Modelfile incluidos cubren únicamente esa capa 2, y que para fundamentar las respuestas en regulación actualizada debe combinarse con un pipeline RAG propio. Se menciona capacidad de razonamiento con modo thinking, pero no se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional en indonesio e inglés.
- Razonamiento con modo thinking (según la model card).
- Alfabetización y educación sobre regulación financiera indonesia (UU, POJK, PADK), siempre que se combine con RAG externo.
- Ventana de contexto larga de hasta 131.072 tokens, adecuada para documentos regulatorios extensos.
- Capacidades multimodales nativas heredadas de Gemma 4 E4B (imagen y audio), condicionadas a disponer del fichero proyector mmproj en el runtime GGUF.
- Persona conversacional integrada ("Koboi-Filsuf", Lingua Higienis).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües más allá de indonesio e inglés: no disponible.

## Casos de uso

- Educación financiera en indonesio: el modelo puede explicar conceptos de regulación financiera (UU, POJK, PADK) en un registro conversacional y didáctico, adecuado para materiales de formación o chatbots educativos.
- Asistente de consulta normativa con RAG: integrado con un pipeline RAG sobre el corpus regulatorio indonesio (la model card menciona 4.724 fragmentos de 27 documentos), el modelo puede responder preguntas citando la normativa recuperada.
- Ejecución local soberana: al distribuirse en GGUF Q4_K_M (~5,0 GB), puede desplegarse en equipos con GPU de 6-8 GB de VRAM o incluso en CPU, lo que encaja en escenarios con requisitos de soberanía de datos.
- Prototipado rápido con Ollama: el flujo `ollama create` + `ollama run` descrito en la model card permite poner en marcha un asistente financiero local en minutos para pruebas internas.
- Análisis de documentos regulatorios largos: su contexto de 131.072 tokens permite procesar textos normativos extensos en una sola pasada, útil para resúmenes o extracción de obligaciones.
- Investigación académica sobre ajuste fino de dominio: sirve como caso de estudio de adaptación de un modelo base multimodal a un dominio regulado con una persona definida y una licencia permisiva.
- Base para asistentes multilingües indonesio-inglés: útil en organizaciones que operan en ambos idiomas y necesitan respuestas coherentes entre ellos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~5,0 GB para el fichero GGUF Q4_K_M; la model card indica que es apto para GPU de 6-8 GB de VRAM y para CPU.
- GPU recomendadas: no se especifican modelos concretos; por tamaño, cabría en RTX 3060/4060 de 8 GB, RTX 4070/4080, y en GPUs de datacenter como A100 o H100 si se requiere mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 6-8 GB de VRAM para la cuantización Q4_K_M.
- Opciones de despliegue: Ollama (flujo documentado con Modelfile); llama.cpp es compatible por el formato GGUF. vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| KLAI GMB ID-Finance v9.0 | ~7,5 B | 131.072 | Apache 2.0 (pesos) | GGUF en Hugging Face | Ajuste fino de dominio financiero indonesio |
| google/gemma-4-E4B-it (base) | ~7,5 B | 131.072 (heredado) | Apache 2.0 | Pesos oficiales de Google | Modelo base multimodal sin ajuste de dominio |
| Alternativas de dominio financiero indonesio | no disponible | no disponible | no disponible | no disponible | No se dispone de comparables verificables en la información proporcionada |

No se dispone de datos de benchmarks que permitan comparar el rendimiento relativo frente a otros modelos de la misma categoría.

## Limitaciones y advertencias

- La model card declara explícitamente que las salidas no constituyen asesoramiento financiero, de inversión, fiscal o legal vinculante; toda cita regulatoria debe verificarse en fuentes oficiales (JDIH, OJK, Bank Indonesia).
- Riesgo de alucinación en citas normativas: al no incluir el corpus RAG en el repositorio, el modelo puede generar referencias a UU, POJK o PADK inexistentes o desactualizadas.
- Cobertura lingüística limitada a indonesio e inglés; no se garantiza un comportamiento correcto en otros idiomas.
- Sesgos: no se documentan evaluaciones de sesgo en la información proporcionada.
- Licencia mixta: los pesos son Apache 2.0, pero la documentación, la persona y el "birth certificate" están bajo CC BY-NC-ND 4.0, lo que restringe su uso comercial y la creación de obras derivadas de esos materiales.
- Las capacidades multimodales requieren un fichero mmproj separado que no se incluye en el repositorio.
- Modelo sin tracción verificable: cero descargas y cero interacciones en el momento de la ficha, sin pipeline declarado ni benchmarks publicados; no se recomienda para producción sin una evaluación propia.
- La fecha de creación del repositorio (2026-12-13) es posterior a la fecha habitual de referencia; conviene verificar la vigencia y procedencia del artefacto antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/zizhuzhe/KLAI-GMB-ID-Finance
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Organización del autor: https://huggingface.co/zizhuzhe
- Portal del proyecto: https://superherocafeinside.com
- Portal del proyecto: https://gigimenyanyibot.org
- Portal del proyecto: https://cloningbetterme.com
- "Birth certificate" (ES): https://gigimenyanyibot.org/08_Akta_Kelahiran_KLAI_GMB_ID-Finance_v9.0.html?lang=en
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
