# UTMSit/slesa-wander-base-42mDEP

## Resumen

slesa-wander-base-42mDEP es un modelo de lenguaje causal de tipo base, desarrollado por UTMSit, disenado exclusivamente para continuacion de tokens. Se trata de un modelo entrenado desde inicializacion aleatoria, sin pesos preentrenados externos, sobre un corpus local de prosa (libros, textos historicos y material de formato largo). No incorpora ajuste por instrucciones, gramatica de tool calling ni SFT conversacional, por lo que su proposito es servir como punto de partida para post-entrenamiento.

El modelo pertenece a la clase de aproximadamente 42M parametros segun la metrica DEP (Dense-Equivalent Parameters) del framework uzaLEAT, que mide la capacidad sumando las dimensiones de las matrices tensor-train mas el embedding y la cabeza de salida. La arquitectura es de tipo causal personalizada, compatible con uzaLEAT, y no se documentan sus internals en la model card. El objetivo de contexto es de 250.000 tokens, con un suelo duro del motor de 150.000.

Su relevancia actual radica en su enfoque en inferencia sobre GPUs de gama baja mediante Vulkan, lo que lo situa en la categoria de modelos pequenos para experimentacion local y research sobre runtimes ligeros. La licencia UOPL-1.6.4 restringe el uso al permiso del autor, lo que limita su adopcion comercial sin autorizacion explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal next-token LM, arquitectura personalizada compatible con uzaLEAT (tensor-train) |
| Parametros totales | ~42M DEP (Dense-Equivalent Parameters); parametros almacenados no disponibles |
| Parametros activos | DEP activo menor por forward pass; valor exacto no disponible |
| Longitud de contexto | Objetivo 250.000 tokens; suelo duro del motor 150.000 tokens |
| Tipos de cuantizacion | No disponible (checkpoint en formato propietario .uleat) |
| Idiomas soportados | Ingles (en), ruso (ru) |
| Licencia | UOPL-1.6.4 (uso solo con permiso del autor) |
| Formato de pesos | .uleat (checkpoint propietario con tokenizer BPE embebido); tokenizer.bin separado |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura causal personalizada compatible con el framework uzaLEAT, basada en matrices tensor-train para la representacion de pesos. La model card indica explicitamente que los internals de la arquitectura no se documentan. El checkpoint es un modelo de 42M DEP, donde DEP se calcula como la suma de `d_out * d_in` sobre las matrices tensor-train mas el embedding y la cabeza de salida, lo que permite comparacion con modelos densos Transformer/RWKV/Mamba. El DEP activo en un forward pass es menor que el DEP total, lo que sugiere un esquema de activacion parcial tipo MoE o similar, aunque el mecanismo exacto no se detalla.

El entrenamiento se realizo desde inicializacion aleatoria, sin pesos preentrenados externos, con objetivo de prediccion de siguiente token aplicado a cada token de la secuencia. El corpus es una coleccion local de prosa: libros, textos historicos y material de formato largo. No se usaron pares instruccion/respuesta, trazas de herramientas, logs conversacionales ni pesos de modelos fundacionales. No se menciona RLHF, DPO ni ninguna fase de alineacion. La innovacion tecnica destacable es la orientacion a inferencia Vulkan sobre GPUs de gama baja y el uso de la metrica DEP para comparacion justa con arquitecturas densas.

## Capacidades

- Generacion de texto por continuacion de tokens (next-token prediction) sobre prosa en ingles y ruso.
- Modelo base sin ajuste por instrucciones: no sigue ordenes ni responde como asistente.
- Sin soporte de tool calling ni function calling (explicitamente ausente).
- Sin capacidades de agente ni razonamiento multi-paso.
- Multilinguee limitado a ingles y ruso.
- Sin modo thinking, vision ni audio.
- Tokenizer BPE embebido en el checkpoint y disponible como archivo separado.
- Inferencia mediante runner propietario (slesa-chat-runner) y libreria compartida libslesa_chat.so, con simbolos de load/generate/tokenizer/cleanup.

## Casos de uso

- Post-entrenamiento y fine-tuning para chat: el modelo sirve como base para SFT conversacional, ya que parte de inicializacion limpia sin sesgos de instruccion previos; se usaria como punto de partida en pipelines de fine-tuning supervisado.
- Fine-tuning para codigo o tool use: al no contener gramatica de tool calling, el desarrollador puede introducirla mediante datasets especificos sin conflicto con comportamientos preexistentes.
- Experimentacion con continuacion de prosa: adecuado para generar continuaciones de textos literarios o historicos en ingles y ruso, dado que el corpus de entrenamiento es de prosa de formato largo.
- Research sobre runtimes ligeros: util para evaluar el framework uzaLEAT y la metrica DEP en entornos controlados, comparando su comportamiento con modelos densos de tamano equivalente.
- Inferencia en hardware de gama baja: gracias al runtime Vulkan, puede desplegarse en GPUs de consumo sin requisitos de VRAM elevados, adecuado para prototipos locales.
- Pruebas de contexto largo: con un objetivo de 250.000 tokens, sirve para validar mecanismos de atencion o memoria en secuencias extensas dentro de entornos de research.
- Generacion de texto en lote para enriquecimiento de corpus: puede usarse para producir continuaciones sinteticas que luego se filtren y revisen en pipelines de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; al tratarse de un modelo de ~42M DEP y formato propietario, la huella deberia ser reducida, pero no se aportan cifras.
- GPU recomendadas: no disponible; el modelo esta orientado a inferencia Vulkan en GPUs de gama baja (commodity GPUs), sin modelos concretos especificados.
- Cabe en GPU de consumo: si, segun la model card (Vulkan en GPUs de gama baja), aunque no se detallan modelos ni VRAM minima.
- Opciones de despliegue: runner propietario slesa-chat-runner con libslesa_chat.so; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no proporciona comparaciones con otros modelos y la arquitectura propietaria uzaLEAT no permite emparejamiento directo con alternativas estandar sin datos de benchmarks.

## Limitaciones y advertencias

- Es un modelo base, no un asistente: puede producir continuaciones incoherentes, repetitivas o factualmente incorrectas.
- Entrenado sobre un corpus pequeno y curado localmente, lo que limita la cobertura tematica y la calidad general.
- Sin tuning de seguridad ni garantia de seguimiento de instrucciones.
- Sin soporte de tool calling ni comportamiento conversacional; para chat debe usarse el checkpoint post-entrenado UTMSit/slesa-wander-chat-42mDEP.
- Idiomas limitados a ingles y ruso; no se garantiza calidad en castellano ni en otros idiomas.
- Licencia UOPL-1.6.4: uso solo con permiso del autor, lo que restringe el uso comercial sin autorizacion explicita.
- Checkpoint en formato propietario .uleat, posiblemente envuelto en un contenedor ofuscado ULEATX1 que requiere clave via --key-env; esto complica la integracion con herramientas estandar.
- Arquitectura no documentada, lo que dificulta la auditoria tecnica y la reproducibilidad.
- Riesgo de alucinacion elevado por el tamano reducido y la ausencia de alineacion.

## Enlaces

- Hugging Face: https://huggingface.co/UTMSit/slesa-wander-base-42mDEP
- Framework uzaLEAT: https://github.com/UTMSit/uzaLEAT
- Checkpoint de chat post-entrenado: UTMSit/slesa-wander-chat-42mDEP (referenciado en la model card; URL no proporcionada)
