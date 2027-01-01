# SLM-Records/SupraLabs__Supra-1.5-50M-base-exp

## Resumen
Supra-1.5-50M-base-exp es un modelo de lenguaje de tipo base desarrollado por SupraLabs y distribuido en el Hub a traves de la cuenta SLM-Records. Se trata de un modelo Llama-style de aproximadamente 50 millones de parametros (51.786.240 segun los metadatos del Hub) obtenido mediante preentrenamiento continuado (continued pretraining) a partir de Supra-50M-Base. Su objetivo principal es ampliar la ventana de contexto utilizable de 1.024 a 5.120 tokens aplicando escalado de RoPE y preentrenamiento continuado a peso completo.

Es relevante porque representa un caso de estudio poco frecuente en el ecosistema: un modelo de escala muy reducida, con licencia Apache 2.0, orientado no a la inferencia en produccion directa sino a servir como punto de partida para SFT y RL. La mezcla de datos de su preentrenamiento continuado incluye proporciones significativas de tool calling y conversaciones ChatML, lo que sugiere que busca dotar a un modelo de 50M de capacidades basicas de formato estructurado sin pasar por una fase de instruccion supervisada.

El modelo conserva la arquitectura y el tokenizador originales de Supra-50M: 12 capas, tamano oculto 512, 8 cabezas de atencion y 4 cabezas KV, con un vocabulario de 32.000 tokens BPE a nivel de byte. El repositorio ocupa aproximadamente 0,2 GB y se publica en formato safetensors compatible con transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 51.786.240 (~50M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 5.120 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La arquitectura es un transformer decoder-only estilo Llama, con 12 capas, dimension oculta de 512, 8 cabezas de atencion, 4 cabezas KV (atencion con query grouping) y un vocabulario de 32.000 tokens mediante un tokenizador BPE a nivel de byte propio de la familia Supra. La innovacion tecnica declarada es el escalado de RoPE combinado con preentrenamiento continuado a peso completo, que permite pasar de 1.024 a 5.120 tokens de contexto sin cambiar la topologia del modelo.

El entrenamiento es preentrenamiento continuado (CPT), no ajuste fino de instrucciones. Se usa texto empaquetado con perdida estandar de modelado de lenguaje causal: las etiquetas son iguales a los input_ids, se entrena sobre todos los tokens no de relleno y no hay mascaras por rol (system/user/assistant) ni por respuesta. Tampoco se emplean adaptadores LoRA en la ejecucion por defecto. La mezcla de datos preparada para la ejecucion consta de 3.000.000.062 tokens de CPT con la siguiente composicion: 30% tool calling, 30% conversaciones ChatML, 25% texto factual (articulos, ensayos, blogs) y 15% preguntas de matematicas y logica. No se documenta el uso de RLHF, DPO ni ninguna otra fase de alineacion.

## Capacidades
- Generacion de texto autoregresiva en ingles como modelo base, sin post-entrenamiento de instrucciones.
- Formato de tool calling y de conversacion ChatML expuesto durante el CPT, aunque sin garantia de seguimiento fiable de instrucciones al no existir fase SFT.
- Razonamiento matematico y logico basico, reforzado por el 15% de la mezcla dedicado a preguntas de matematicas y logica.
- Ventana de contexto de 5.120 tokens, cinco veces superior a la del modelo de origen.
- Punto de partida para SFT y RL, que es el uso previsto declarado por el autor.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- No se documentan modo thinking, vision, audio ni otras modalidades.

## Casos de uso
- Ajuste fino supervisado (SFT) de un modelo pequeno para tareas de clasificacion o generacion de dominio: el modelo sirve como inicializacion ya adaptada a 5.120 tokens de contexto, lo que reduce el coste de entrenar desde cero.
- Investigacion de escalado de contexto: permite reproducir y analizar el efecto del escalado de RoPE en un modelo de 50M, con un coste computacional muy bajo para experimentos controlados.
- Prototipado de pipelines de agentes en entornos de pruebas: el CPT sobre tool calling y ChatML proporciona un formato de partida para validar plantillas de function calling antes de migrar a modelos mayores.
- Educacion y ensenanza de tecnicas de CPT: el modelo ejemplifica un flujo completo de preentrenamiento continuado con mezcla de datos documentada y licencia permisiva.
- Experimentos de destilacion: al ser un modelo de 50M con licencia Apache 2.0, puede emplearse como alumno en procesos de destilacion desde modelos mayores sin restricciones de uso comercial.
- Entornos con recursos muy limitados: la huella de 0,2 GB en safetensors permite cargar el modelo en CPU o en GPU de gama baja para pruebas de inferencia y de tokens por segundo.
- Generacion de texto factual en ingles a pequena escala: el 25% de la mezcla de texto factual lo hace adecuado para tareas de continuacion de texto en dominios generales, siempre tras una evaluacion previa.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en precision completa (fp32, ~207 MB de pesos): inferior a 1 GB incluyendo el contexto de 5.120 tokens, apta para cualquier GPU consumer, incluso integradas.
- En fp16/bf16 (~104 MB de pesos): cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en CPU con RAM suficiente.
- GPU recomendadas: no se requieren aceleradores de datacenter; el modelo esta pensado para ejecutarse en hardware modesto. Para SFT o RL, una unica GPU consumer es suficiente.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta text-generation-inference en el Hub) y endpoints compatibles. No se documentan recetas para llama.cpp, Ollama ni vLLM, aunque al ser una arquitectura Llama y publicarse en safetensors, la conversion a GGUF es tecnicamente viable.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| Supra-1.5-50M-base-exp | 51.786.240 | 5.120 | Apache 2.0 | en | Hub de Hugging Face (SLM-Records) |
| Supra-50M-Base (modelo de origen) | ~50M | 1.024 | no disponible en la informacion | no disponible | Referenciado como origen en la model card |
| Alternativas de ~50M | no disponible | no disponible | no disponible | no disponible | No se identifican modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias
- Es un modelo base sin SFT ni alineacion: no sigue instrucciones de forma fiable y puede producir texto incoherente o repetitivo.
- La ventana de 5.120 tokens se amplia mediante escalado de RoPE y CPT; la calidad de la atencion mas alla de 1.024 tokens no esta respaldada por benchmarks publicados.
- Riesgo de alucinacion elevado por el tamano reducido (50M) y por la ausencia de fases de RLHF o DPO.
- Sesgos conocidos: no se documentan analisis de sesgo; al entrenarse principalmente en ingles y con datos de origen no especificado, se esperan sesgos propios del corpus.
- Limitacion idiomatica: solo ingles declarado; el rendimiento en castellano no esta garantizado ni evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; no hay restricciones adicionales documentadas.
- Advertencia para produccion: el autor declara explicitamente que el uso previsto es SFT y RL, no inferencia directa en produccion. El nombre "-exp" sugiere caracter experimental.
- La mezcla de datos incluye 30% de conversaciones ChatML y 30% de tool calling, pero sin mascaras por rol; el modelo no distingue turnos de forma garantizada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria ni informes de terceros.

## Enlaces
- Hugging Face: https://huggingface.co/SLM-Records/SupraLabs__Supra-1.5-50M-base-exp
- Modelo de origen referenciado en la model card: SupraLabs/Supra-50M-Base (no se proporciona URL directa en la informacion disponible)
- Creditos declarados en la model card: @QyrouNnet-AI (no se proporciona URL directa en la informacion disponible)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
