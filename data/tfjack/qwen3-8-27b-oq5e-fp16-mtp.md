# tfjack/Qwen3.8-27B-oQ5e-fp16-mtp

## Resumen

Qwen3.8-27B-oQ5e-fp16-mtp es una cuantizacion comunitaria del modelo multimodal Qwen3.8-27B desarrollado por el equipo Qwen (Alibaba). El autor de la conversion es el usuario de Hugging Face tfjack, que ha aplicado el esquema oQe (Enhanced Quantization) de la herramienta oMLX para generar una version de precision mixta de aproximadamente 5,9 bits por peso, optimizada especificamente para Apple Silicon. El modelo base resuelve tareas de comprension conjunta de imagen, video y texto con una ventana de contexto nativa de 262.144 tokens, ampliable a 1.000.000 mediante escalado YaRN.

La relevancia de esta ficha es doble. Por un lado, documenta un formato de cuantizacion poco habitual (oQe con asignacion dinamica de bits guiada por sensibilidad e imatrix) que permite ejecutar un modelo de 27.781 millones de parametros en equipos con memoria unificada de gama alta. Por otro, advierte de un detalle critico: la model card marca el repositorio como obsoleto y confirma que los pesos han sido retirados. El mantenedor original de oMLX (Jundot) publica ahora cuantizaciones oficiales de este mismo modelo base con una mejora de hasta un 73% en KL a igual nivel de cuantizacion.

Arquitectura transformer densa con torre de vision preservada en float32, cabezas de prediccion multi-token (MTP) intactas y licencia Apache 2.0. El repositorio conserva 21,2 GB de tamano total, aunque los ficheros de pesos ya no estan disponibles para descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (vision-language), con cabezas MTP |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con escalado YaRN (RoPE) |
| Tipos de cuantizacion | oQe enhanced (precision mixta dinamica, ~5,9 bpw); variantes oficiales oQ2.5e, oQ3e, oQ3.5e, oQ4e, oQ6e y oQ8e en fp16 y bf16 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (compatible con oMLX, mlx-lm, mlx-vlm y LM Studio) |
| Precision no cuantizada | float16 (bf16 en M3 y posteriores) |
| Codificador de vision | Preservado en float32 |
| Tamano de fichero de salida | 19,76 GiB (21,21 GB) |
| Tamano del repositorio | 21,2 GB |
| Soporte MTP | Si, cabezas de prediccion multi-token intactas |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27.780 millones de parametros con capacidad multimodal: procesa imagenes y video junto con texto mediante una torre de vision que en esta cuantizacion se mantiene sin tocar en float32, de modo que la comprension visual no se degrada por el proceso de cuantizacion del lenguaje. Incluye cabezas de prediccion multi-token (MTP), un mecanismo de decodificacion especulativa que permite proponer varios tokens por paso y acelera la generacion en runtimes que lo soportan, como el motor oMLX. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; esa informacion corresponde al modelo base y no se reproduce en la informacion disponible.

La innovacion tecnica de esta version concreta es el esquema oQe: una cuantizacion de precision mixta dinamica con asignacion de bits guiada por sensibilidad, mejorada con matrices de importancia (imatrix). El resultado son aproximadamente 5,9 bits por peso, con capas mas sensibles conservadas a mayor precision y capas robustas comprimidas con mas agresividad. Sin embargo, la propia model card advierte de que esta conversion es anterior a la mejora de oMLX 0.7.3 (PR #4776), que rebajo la divergencia KL hasta un 73% a igual nivel de cuantizacion; las versiones oficiales de Jundot incorporan ese reparto de bits mejorado y son las recomendadas.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto nativo de 262.144 tokens.
- Comprension de imagenes y video (pipeline image-text-to-text) con torre de vision intacta en float32.
- Razonamiento en modo thinking activado por defecto, con profundidad ajustable mediante `reasoning_effort` (valores `xhigh`, `medium` y `low`).
- Modo instruct sin razonamiento explicito para respuestas directas y de baja latencia.
- Razonamiento matematico y generacion de codigo, segun las capacidades declaradas del modelo base Qwen3.8-27B.
- Soporte de tool calling y function calling heredado del modelo base (no detallado en la model card de la cuantizacion).
- Capacidades agenticas y razonamiento multi-paso, con presupuestos de salida recomendados de 262.144 tokens para razonamiento y 131.072 para respuesta final.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Decodificacion especulativa mediante cabezas MTP en runtimes compatibles.

## Casos de uso

- Asistente local multimodal en Mac: cargar el modelo en LM Studio con el motor MLX nativo para consultas sobre capturas de pantalla, documentos escaneados o fotografias, aprovechando que la torre de vision se conserva en float32 y no pierde fidelidad.
- Analisis de video en estaciones de trabajo Apple Silicon: resumir o extraer informacion de clips mediante mlx-vlm, con contexto suficiente para mantener varios fotogramas y la transcripcion en la misma ventana.
- Agente de codigo con razonamiento extendido: usar el modo thinking con `reasoning_effort` en `xhigh` para tareas de refactorizacion o depuracion que requieren cadenas de razonamiento largas, y bajar a `low` en tareas triviales para reducir latencia.
- Procesamiento de documentos extensos: contratos, informes tecnicos o expedientes de mas de 200.000 tokens caben en la ventana nativa sin fragmentacion, lo que simplifica pipelines de extraccion y resumen.
- Prototipado de agentes con tool calling en local: validar flujos multi-paso con llamadas a funciones antes de desplegar en infraestructura cloud, sin coste de API y con datos que no salen del equipo.
- Investigacion en cuantizacion: servir como referencia para comparar el esquema oQe frente a las versiones oficiales de Jundot y medir el impacto del reparto de bits en la divergencia KL.
- Generacion asistida de codigo en entornos con requisitos de privacidad: al ejecutarse en local sobre Apple Silicon, el codigo propietario no abandona la maquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta la cifra de mejora de divergencia KL (hasta un 73% menos a igual nivel de cuantizacion) que introduce oMLX 0.7.3 frente al reparto de bits usado en esta conversion, sin valores absolutos de MMLU, HumanEval, GSM8K ni otros conjuntos.

## Requisitos de hardware

- Memoria unificada estimada: el fichero de pesos ocupa 19,76 GiB (21,21 GB); con cache KV para contexto largo se recomienda un minimo de 32 GB de memoria unificada, y 64 GB o mas para explotar la ventana completa de 262.144 tokens.
- Plataforma: exclusivamente Apple Silicon (M1, M2, M3, M4 y posteriores). No es ejecutable en GPU NVIDIA ni AMD con los runtimes indicados.
- Cabe en equipos consumer de gama alta: MacBook Pro con M2/M3/M4 Max (32-128 GB), Mac Studio con M2 Ultra o M3 Ultra. No cabe en configuraciones de 16 GB.
- Runtimes de despliegue: motor oMLX (soporte nativo de cabezas MTP y cache KV por niveles en SSD), mlx-lm y mlx-vlm para Python, y LM Studio mediante el motor mlx-engine.
- Aceleracion: la precision float16 se eligio por un prefill aproximadamente un 20% mas rapido en M1 y M2; en M3 y posteriores se recomienda bfloat16, soportado a plena velocidad por el hardware.
- La extension a 1.000.000 de tokens mediante YaRN no esta expuesta en oMLX; requiere frameworks de servido como vLLM, SGLang o TokenSpeed.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tfjack/Qwen3.8-27B-oQ5e-fp16-mtp | 27,78 B | 262.144 nativo / 1 M con YaRN | oQ5e, ~5,9 bpw | Apache 2.0 | Pesos retirados, repositorio obsoleto |
| Jundot/Qwen3.8-27B-oQ4e-fp16-mtp | 27,78 B | 262.144 nativo / 1 M con YaRN | oQ4e, reparto de bits mejorado | Apache 2.0 | Activo, mantenido oficialmente |
| Qwen/Qwen3.8-27B (base) | 27,78 B | 262.144 nativo / 1 M con YaRN | Sin cuantizar (fp16/bf16) | Apache 2.0 | Activo |

La diferencia principal entre las tres opciones no esta en capacidades sino en el esquema de cuantizacion y en el estado de mantenimiento. La version de Jundot aplica el reparto de bits de oMLX 0.7.3, con hasta un 73% menos de divergencia KL a igual nivel de cuantizacion, y ofrece un abanico mas amplio de niveles (oQ2.5e a oQ8e) en fp16 y bf16. El modelo base sin cuantizar requiere aproximadamente 55 GB en fp16 y no es practico en la mayoria de configuraciones de memoria unificada de consumo.

## Limitaciones y advertencias

- Repositorio obsoleto: la model card declara explicitamente que esta version queda sustituida por las cuantizaciones oficiales de oMLX y que los ficheros de pesos han sido eliminados. No es posible descargar el modelo desde este repositorio.
- Divergencia de cuantizacion: el reparto de bits es anterior a la mejora de oMLX 0.7.3, por lo que la calidad a igual nivel de cuantizacion es inferior a la de las versiones oficiales.
- Riesgo de alucinacion: inherente al modelo base, especialmente en modo thinking con cadenas de razonamiento largas; la model card no documenta mitigaciones especificas.
- Sesgos conocidos: no disponibles en la informacion proporcionada; deben consultarse en la model card del modelo base Qwen3.8-27B.
- Cobertura idiomatica: no disponible en la informacion proporcionada.
- Restricciones de plataforma: la cuantizacion MLX solo se ejecuta en Apple Silicon; no hay version GGUF ni pesos compatibles con llama.cpp o vLLM en este repositorio.
- Presupuesto de tokens unico: los runtimes locales exponen un solo parametro `max_tokens` que cubre razonamiento y respuesta final, por lo que no se pueden aplicar por separado los limites recomendados de 262.144 y 131.072 tokens.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de una conversion comunitaria conviene verificar los terminos del modelo base y citar Qwen3.8-Max segun el BibTeX de la model card.
- Model card generada con asistencia de IA: el propio autor lo indica, de modo que los detalles tecnicos deben contrastarse con la documentacion oficial del modelo base.

## Enlaces

- Repositorio de esta cuantizacion: https://huggingface.co/tfjack/Qwen3.8-27B-oQ5e-fp16-mtp
- Reemplazo oficial recomendado: https://huggingface.co/Jundot/Qwen3.8-27B-oQ4e-fp16-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Blog oficial de Qwen3.8: https://qwen.ai/blog?id=qwen3.8
- Mejora de oQ en oMLX (PR #4776): https://github.com/jundot/omlx/pull/4776
