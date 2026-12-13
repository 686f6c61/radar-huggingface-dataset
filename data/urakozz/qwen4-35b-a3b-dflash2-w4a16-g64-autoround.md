# urakozz/Qwen4-35B-A3B-DFlash2-W4A16-g64-AutoRound

## Resumen

Qwen4-35B-A3B-DFlash2-W4A16-g64-AutoRound es una cuantización de 4 bits del modelo borrador (draft model) DFlash 2 para Qwen4-35B-A3B, publicada por el usuario urakozz. No se trata de un modelo de lenguaje autónomo: es un drafter de decodificación especulativa que propone tokens que luego son verificados por el modelo objetivo (urakozz/Qwen4-35B-A3B-W4A16-g64-AutoRound-GPTQ), de modo que la salida final es idéntica a la que se obtendría sin el borrador, pero con mayor velocidad de generación.

El modelo base es incoai/Qwen4-35B-A3B-DFlash2, un ajuste fino sobre datos de contexto largo de RadixArk/Qwen4-35B-A3B-Dflash2, orientado a sesiones de agente de código. Esta versión reduce el peso de 0,79 GB en bf16 a 0,40 GB mediante cuantización AutoRound W4A16 con grupo 64 y simetría, manteniendo normas, kernels convolucionales base y codebooks del selector en precisión original.

Su relevancia es práctica: permite ejecutar decodificación especulativa con el modelo objetivo cuantizado en tarjetas Intel Arc Pro B70 dentro del servidor intel-arc-inference-server, un ecosistema de inferencia todavía poco cubierto por herramientas mainstream. El repositorio acumula 141 descargas y no cuenta con likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft model para decodificacion especulativa (DFlash 2) sobre Qwen4-35B-A3B; incluye convoluciones y selector con codebooks |
| Parametros totales | 165.445.888 (segun safetensors del repo) |
| Parametros activos | no disponible (el modelo base Qwen4-35B-A3B es MoE, pero no se detalla el reparto activo del drafter) |
| Longitud de contexto | no disponible (el modelo base fue ajustado con datos de contexto largo) |
| Tipos de cuantizacion | W4A16 (int4 en pesos lineales, activaciones de 16 bits), grupo 64, simetrica, formato auto_gptq |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |
| Tamano del repo | 0,8 GB (pesos cuantizados: 0,40 GB) |
| Cuantizacion | AutoRound W4A16, 200 iteraciones, 128 muestras de sesiones de agente de codigo |
| Modelo base | incoai/Qwen4-35B-A3B-DFlash2 |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificación especulativa DFlash 2, una arquitectura ligera que predice varios tokens candidatos por paso para que el modelo objetivo los verifique en paralelo. La model card menciona componentes específicos que se mantienen en precisión original: normas, kernels convolucionales base y codebooks del selector, lo que sugiere un diseño híbrido con capas convolucionales y un mecanismo de selección discreto, más allá de un transformer denso convencional. El embedding y la cabeza de salida pertenecen al modelo objetivo.

El ajuste fino original (incoai) se realizó sobre datos de contexto largo derivados de RadixArk/Qwen4-35B-A3B-Dflash2. La cuantización AutoRound se calibró sobre los estados ocultos del modelo objetivo cuantizado (urakozz/Qwen4-35B-A3B-W4A16-g64-AutoRound-GPTQ), con 200 iteraciones sobre 128 muestras extraídas de sesiones grabadas de agente de código. La receta completa está en dflash_recipe.json. No se detallan el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa; no genera texto de forma autónoma.
- Aceleración de inferencia del modelo objetivo Qwen4-35B-A3B cuantizado, con salida verificada token a token.
- Ajustado específicamente para cargas de trabajo de agente de código (la calibración proviene de sesiones de coding agent).
- Optimizado para contexto largo, heredado del ajuste fino del modelo base.
- Integración con intel-arc-inference-server en tarjetas Intel Arc Pro B70.
- No soporta tool calling, agentes ni multimodalidad por sí mismo; esas capacidades residen en el modelo objetivo.
- Capacidades multilingües: no disponibles como dato explícito.

## Casos de uso

- Aceleración de asistentes de código en producción: el drafter propone tokens que el modelo objetivo verifica, reduciendo la latencia por token en autocompletado y generación de parches dentro de pipelines de CI/CD.
- Despliegue en hardware Intel Arc: combinado con el modelo objetivo cuantizado, permite servir Qwen4-35B-A3B en tarjetas Arc Pro B70 sin GPUs NVIDIA, usando intel-arc-inference-server.
- Sesiones de agente de código de larga duración: al estar calibrado con datos de coding agents y ajustado sobre contexto largo, mantiene utilidad en conversaciones multi-turno con historiales extensos.
- Reducción de coste por token en servicios de generación: al disminuir el número de pasos de decodificación del modelo grande, baja el cómputo total manteniendo exactitud de salida.
- Prototipado de decodificación especulativa: sirve como referencia para evaluar la ganancia de velocidad de DFlash 2 frente a decodificación autoregresiva estándar.
- Inferencia en entornos con memoria limitada: los 0,40 GB de pesos del drafter se suman al modelo objetivo sin un coste de VRAM significativo, permitiendo activar especulación en configuraciones ajustadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de aceptación de tokens, speedup medido ni métricas de latencia.

## Requisitos de hardware

- VRAM estimada: 0,40 GB para los pesos del drafter en int4; debe sumarse la del modelo objetivo Qwen4-35B-A3B cuantizado W4A16.
- GPU recomendadas: Intel Arc Pro B70 (objetivo declarado por el autor); no se documenta soporte verificado en otras GPU.
- GPU de consumo: no se confirma compatibilidad con GPUs de consumo; el motor de referencia es específico para Intel Arc.
- Opciones de despliegue: intel-arc-inference-server (repositorio del autor); la model card marca inference: false en el pipeline estándar de transformers, por lo que no está pensado para uso directo con transformers, vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| urakozz/Qwen4-35B-A3B-DFlash2-W4A16-g64-AutoRound (este) | 165,4 M | no disponible | W4A16 g64 AutoRound | no disponible | Hugging Face, 141 descargas |
| incoai/Qwen4-35B-A3B-DFlash2 (bf16) | no disponible (0,79 GB) | no disponible | bf16 | no disponible | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| urakozz/Qwen4-35B-A3B-W4A16-g64-AutoRound-GPTQ (modelo objetivo) | no disponible | no disponible | W4A16 g64 | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo objetivo y un servidor de decodificación especulativa; cargarlo aislado no produce generación válida.
- La calibración está atada a los estados ocultos de una cuantización concreta del modelo objetivo; usar otro objetivo puede degradar la tasa de aceptación.
- El motor de referencia está orientado a Intel Arc Pro B70; el soporte en otras plataformas no está documentado.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar el repositorio del modelo base.
- Idiomas soportados no documentados.
- Al ser un drafter verificado, no introduce alucinaciones adicionales respecto al modelo objetivo, pero hereda sus sesgos y errores.
- Sesgos conocidos: no disponibles.
- Riesgo en producción: la falta de benchmarks de speedup impide estimar la ganancia real antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/urakozz/Qwen4-35B-A3B-DFlash2-W4A16-g64-AutoRound
- Modelo base: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Modelo previo del ajuste: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo: https://huggingface.co/urakozz/Qwen4-35B-A3B-W4A16-g64-AutoRound-GPTQ
- Servidor de inferencia: https://github.com/urakozz/intel-arc-inference-server
