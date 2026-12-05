# Pravincoder/nyay-llm-7b-gguf

## Resumen

Nyay-LLM 7B GGUF es una distribucion cuantizada del modelo Qwen2.5-7B-Instruct afinado por Pravincoder para tareas del ambito legal. El repositorio publica un unico archivo GGUF en cuantizacion Q4_K_M de aproximadamente 4,4 GB, generado con Unsloth, y esta pensado para ejecucion local mediante Ollama en Windows o macOS. No se trata de un modelo entrenado desde cero, sino de un fine-tune sobre la base instructiva de Qwen2.5 con un system prompt propio ("Nyay") orientado a consultas legales.

La relevancia del artefacto es acotada: se publica como distribucion de pesos para inferencia local, no como modelo de referencia. El autor indica explicitamente que la pagina distribuye los pesos y que el modelo no ofrece asesoramiento legal. El codigo de entrenamiento, el cuaderno de Colab y los scripts de evaluacion se alojan en un repositorio de GitHub externo, de modo que la trazabilidad del proceso de ajuste depende de ese repositorio y no de la model card de Hugging Face.

El modelo hereda la arquitectura y el tokenizador de Qwen2.5-7B-Instruct, con 7,6 mil millones de parametros y licencia Apache-2.0. La ventana de contexto declarada en el Modelfile de Ollama es de 2048 tokens, muy por debajo de la capacidad nativa de la base, lo que condiciona su uso practico en conversaciones largas o documentos extensos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tune de Qwen2.5-7B-Instruct |
| Parametros totales | 7,6 mil millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens segun el Modelfile de Ollama |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado, ~4,4 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La base es Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7,6 mil millones de parametros con atencion causal estandar y tokenizador propio de la familia Qwen2.5. Sobre esa base se aplico un fine-tune supervisado cuyo codigo, cuaderno de Colab y scripts de evaluacion se encuentran en el repositorio github.com/pravincoder/Nyay-LLM. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset legal utilizado ni si hubo fases de RLHF o DPO adicionales; esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica declarada se limita al pipeline de cuantizacion: el autor indica que el GGUF Q4_K_M fue generado con Unsloth, lo que reduce el peso a unos 4,4 GB y permite inferencia en CPU o GPU de gama media. El Modelfile emplea el formato de chat ChatML de Qwen e incorpora un system prompt especifico ("Nyay") para orientar las respuestas al dominio legal. No se documentan tecnicas de decodificacion especulativa, atencion lineal ni arquitecturas hibridas.

## Capacidades

- Generacion de texto en ingles con estilo instructivo heredado de Qwen2.5-7B-Instruct.
- Respuestas orientadas al dominio legal mediante el system prompt Nyay incluido en el Modelfile.
- Ejecucion local mediante Ollama, con soporte para Windows y macOS segun la model card.
- Compatibilidad con el formato de chat ChatML de Qwen, lo que facilita su integracion en plantillas de conversacion existentes.
- Capacidad multilingue limitada: el campo `language` declara unicamente ingles, aunque la base Qwen2.5 soporta mas idiomas de forma nativa; el fine-tune no documenta soporte adicional.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, vision, audio ni modo de pensamiento en la informacion disponible.

## Casos de uso

- Consulta legal exploratoria en local: el modelo puede responder preguntas generales sobre terminologia juridica en ingles ejecutandose en un portatil con Ollama, sin enviar datos a servicios externos, lo que resulta adecuado para entornos con requisitos de privacidad.
- Prototipado de asistentes juridicos: sirve como base para validar flujos de preguntas y respuestas en un dominio legal antes de invertir en un modelo mayor o en un RAG completo, gracias a su tamano manejable y a su licencia permisiva.
- Demostraciones offline en portatiles de desarrollo: al pesar unos 4,4 GB en Q4_K_M, cabe en equipos de consumo y permite presentaciones sin conectividad.
- Filtrado y clasificacion de texto legal: puede etiquetar fragmentos de contratos o clausulas en ingles en pipelines por lotes ejecutados en CPU, aunque con contexto limitado a 2048 tokens.
- Generacion de borradores de resumenes de documentos cortos: util para condensar clausulas o parrafos legales de extension reducida, siempre con revision humana posterior.
- Base para experimentacion con fine-tuning adicional: al derivar de Qwen2.5-7B-Instruct y publicarse en Apache-2.0, puede reutilizarse como punto de partida para ajustes especificos de jurisdiccion o idioma.
- Educacion y formacion juridica: escenarios de practica con preguntas y respuestas controladas en ingles, donde el contexto corto y el aviso de no asesoramiento encajan con un uso formativo y no vinculante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con la cuantizacion Q4_K_M publicada (~4,4 GB de pesos mas overhead de contexto y cache KV).
- GPU recomendadas: tarjetas con 8 GB o mas de VRAM para mantener el modelo completo en GPU (RTX 3060 Ti, RTX 4060 Ti, RTX 4070); en A100 o H100 se ejecutaria con holgura pero sin ventaja practica dado el tamano del modelo.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM; tambien puede ejecutarse en CPU, aunque con mayor latencia.
- Opciones de despliegue: Ollama es el metodo documentado por el autor (`ollama run hf.co/Pravincoder/nyay-llm-7b-gguf`); al ser un GGUF, tambien es compatible con llama.cpp y otras herramientas que lean este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nyay-LLM 7B GGUF | 7,6 B | 2048 tokens (Modelfile) | Apache-2.0 | GGUF Q4_K_M | Fine-tune legal en ingles, distribucion solo GGUF |
| Qwen2.5-7B-Instruct | 7,6 B | 32 768 tokens nativos (ampliable) | Apache-2.0 | safetensors, GGUF | Modelo base sin ajuste legal; contexto muy superior |
| Mistral-7B-Instruct | 7,2 B | 32 768 tokens | Apache-2.0 | safetensors, GGUF | Alternativa generalista en ingles con ecosistema amplio |
| Llama 3.1 8B Instruct | 8,0 B | 131 072 tokens | Llama 3.1 Community License | safetensors, GGUF | Contexto muy largo, licencia con restricciones de uso |

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo no ofrece asesoramiento legal; no debe usarse como sustituto de un profesional del derecho.
- La ventana de contexto de 2048 tokens configurada en el Modelfile es muy reducida para documentos legales, que suelen superar con creces esa longitud.
- El fine-tune esta orientado a ingles; el campo de idioma declara unicamente `en`, por lo que el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion relevante en un dominio donde la precision factica es critica; no se documentan evaluaciones que cuantifiquen este riesgo.
- No se detalla la composicion del dataset de entrenamiento legal, lo que impide evaluar sesgos jurisdiccionales o de otro tipo.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- Solo se publica la cuantizacion Q4_K_M; no hay safetensors ni otras cuantizaciones disponibles en este repositorio.
- Aunque la licencia Apache-2.0 permite uso comercial, la ausencia de evaluaciones y el aviso del autor desaconsejan su uso en produccion sin validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Pravincoder/nyay-llm-7b-gguf
- Repositorio GitHub (codigo de entrenamiento, cuaderno de Colab y scripts de evaluacion): https://github.com/pravincoder/Nyay-LLM
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
