# UltimateIntent/TSUNDERE-12B

## Resumen

TSUNDERE-12B es un modelo de generacion de texto de 12.900 millones de parametros publicado por UltimateIntent, derivado mediante edicion de pesos del checkpoint abliterado de Gemma 4 12B de huihui-ai. El modelo esta afinado especificamente para roleplay conversacional y personajes, incorporando tecnicas de activation steering y model editing para reforzar un perfil de personalidad marcado, ademas de una ablacion de los rechazos que permite contenido para adultos.

El modelo se distribuye principalmente en formato GGUF para su uso con llama.cpp, lo que facilita el despliegue en hardware de consumo. Se trata de un modelo experimental orientado a la generacion de personajes y roleplay sin restricciones, no a tareas de razonamiento general o uso empresarial. Su publicacion es reciente (diciembre de 2026) y acumula cerca de 7.000 descargas.

La relevancia de esta ficha radica en documentar con rigor un modelo de nicho: util para desarrolladores que construyen aplicaciones de personajes conversacionales, pero con advertencias claras sobre su naturaleza experimental, la ausencia de benchmarks publicados y las implicaciones de su entrenamiento orientado a contenido NSFW.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4), modificado con activation steering y abliteration |
| Parametros totales | 12.913.983.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (multiples cuantizaciones publicadas en el repo); base derivada de un checkpoint QAT q4_0 desquantizado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria llama.cpp); safetensors para el conteo de parametros |

## Arquitectura y entrenamiento

El modelo parte de `huihui-ai/Huihui-gemma-4-12B-it-qat-q4_0-unquantized-abliterated`, un checkpoint de Gemma 4 12B instruction-tuned que fue cuantizado con quantizacion consciente del entrenamiento (QAT) a q4_0, desquantizado posteriormente y sometido a ablacion de rechazos. Sobre esa base, UltimateIntent aplica tecnicas de edicion de modelo y activation steering para inducir un perfil de personalidad "tsundere" orientado a roleplay.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO adicionales. La innovacion tecnica destacable es el uso combinado de abliteration (para eliminar comportamientos de rechazo) y activation steering (para dirigir el estilo de respuesta hacia un personaje concreto), una aproximacion propia de la comunidad de roleplay mas que de pipelines de alineamiento convencionales. No se documentan tecnicas de decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno orientada a interpretacion de personajes.
- Roleplay y mantenimiento de persona consistente mediante steering de activaciones.
- Generacion de contenido para adultos (NSFW/ERP) tras la ablacion de rechazos.
- Conversacion general y respuesta a instrucciones heredadas del modelo base Gemma 4 instruction-tuned.
- Soporte de tool calling / function calling: no documentado; no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; no es el foco del modelo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Aplicaciones de personajes conversacionales: el modelo mantiene una persona definida a lo largo de conversaciones multi-turno gracias al steering de activaciones, adecuado para chatbots de entretenimiento y compania.
- Plataformas de roleplay interactivo: su orientacion explicita a ERP y NSFW lo hace apto para entornos de ficcion para adultos con las salvaguardas adecuadas.
- Prototipado rapido de agentes con personalidad: al distribuirse en GGUF, permite iterar localmente con llama.cpp sin infraestructura GPU dedicada.
- Generacion de dialogos para guiones y narrativa: util para escribir conversaciones con voz de personaje consistente en produccion creativa.
- Investigacion sobre edicion de modelos: sirve como caso de estudio de activation steering y abliteration aplicados a un modelo base conocido.
- Despliegue en local para privacidad: al ejecutarse en hardware de consumo, permite conversaciones sensibles sin enviar datos a la nube.
- Evaluacion de tecnicas de desquantizacion: el pipeline QAT q4_0 desquantizado permite comparar el impacto de la cuantizacion en la calidad conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7-8 GB en cuantizacion Q4, 13-14 GB en Q8 y en torno a 26 GB en FP16 (12.900 millones de parametros).
- GPU recomendadas: RTX 4090 o RTX 3090 para FP16; RTX 4070/4080 o superiores para cuantizaciones Q4-Q8.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando cuantizaciones Q4; 12-16 GB para mayor calidad.
- Opciones de despliegue: llama.cpp y Ollama (formato GGUF nativo); vLLM y TGI requeririan conversion a safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| TSUNDERE-12B | 12,9 B | no disponible | Roleplay / personaje (abliterated) | Apache 2.0 | GGUF |
| Huihui-gemma-4-12B-it-abliterated (base) | 12 B | no disponible | Instrucciones sin rechazos | Apache 2.0 | safetensors / GGUF |
| Gemma 4 12B it (original) | 12 B | no disponible | Instrucciones generales | Gemma license | safetensors |

No se dispone de datos de rendimiento comparativos publicados para establecer diferencias cuantitativas entre estos modelos.

## Limitaciones y advertencias

- Modelo experimental: la propia model card lo etiqueta como experimental; no apto para produccion sin validacion exhaustiva.
- Contenido NSFW: la ablacion de rechazos elimina salvaguardas de seguridad, por lo que puede generar contenido inapropiado sin filtros externos.
- Riesgo de alucinacion: elevado en tareas factuales, ya que el ajuste prioriza estilo de personaje sobre precision.
- Sesgos: hereda los sesgos del modelo base Gemma y puede amplificarlos por el estilo de personaje forzado.
- Contexto e idiomas: no documentados; se desconoce el soporte multilingue real y la ventana de contexto efectiva.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Gemma puede imponer condiciones adicionales que conviene verificar.
- Desquantizacion: el paso QAT q4_0 a desquantizado puede introducir perdida de calidad respecto al checkpoint original.
- Uso responsable: requiere moderacion externa en cualquier despliegue publico.

## Enlaces

- Hugging Face: https://huggingface.co/UltimateIntent/TSUNDERE-12B
- Modelo base: https://huggingface.co/huihui-ai/Huihui-gemma-4-12B-it-qat-q4_0-unquantized-abliterated
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
