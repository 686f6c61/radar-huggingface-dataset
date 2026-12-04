# nokeepai/Inkling-2-Mini-Honed

## Resumen

Inkling-2-Mini-Honed es un ajuste fino (finetune) del modelo de razonamiento multimodal Inkling-2-Mini de Thinking Machines Lab, publicado por nokeepai bajo licencia Apache 2.0. El objetivo declarado del ajuste es reducir el "sobrepensamiento" del modelo base: producir cadenas de razonamiento mas cortas y decisivas, escribir codigo en lugar de solo describirlo, y mitigar los bucles de repeticion en sesiones de agente largas. El modelo conserva la misma arquitectura, ficheros y plantilla de chat que el modelo base, por lo que funciona como sustituto directo en cualquier pipeline que ya ejecute Inkling-2-Mini.

Tecnicamente se trata de un modelo MoE (mixture of experts) multimodal de tipo image-text-to-text, con 26.388.646.440 parametros totales segun los pesos en safetensors y un repositorio de 39,7 GB. El ajuste se aplica mediante un adaptador LoRA entrenado exclusivamente sobre tareas consideradas inocuas, sin modificar el resto de los pesos. La model card describe mejoras medidas en la tasa de bucles sobre prompts retenidos, aunque reconoce que el modelo sigue presentando bucles en ocasiones y que no es una version sin censura.

La relevancia actual del modelo radica en su enfoque: en lugar de reentrenar o ampliar el modelo base, aplica una correccion quirurgica sobre un problema concreto (los bucles en razonamiento y en llamadas a herramientas repetidas), con metricas de evaluacion pareadas y intervalos de confianza publicados. Esto lo hace interesante para equipos que despliegan agentes de codigo de multiples pasos y necesitan respuestas mas deterministas y menos costosas en tokens de pensamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), segun tags del repo; detalles internos no disponibles |
| Parametros totales | 26.388.646.440 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluacion menciona sesiones de agente de 30k, 80k y 110k tokens) |
| Tipos de cuantizacion | 8-bit (modelopt); se mencionan ficheros GGUF comprimidos del modelo base |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers); existen variantes GGUF del ecosistema del modelo base |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Inkling-2-Mini: un transformer con mezcla de expertos (MoE) capaz de procesar texto e imagenes y de generar razonamiento privado antes de la respuesta final. El ajuste publicado por nokeepai no altera la arquitectura ni los ficheros: consiste en un adaptador LoRA, denominado "Prime add-on", entrenado unicamente sobre tareas sin riesgo. En la version v1.1 de este ajuste, el adaptador se entreno 20 pasos adicionales especificamente orientados a reducir bucles, partiendo del mismo modelo base y manteniendo el mismo tamano, disposicion de ficheros y ajustes recomendados.

La innovacion tecnica principal no esta en la arquitectura sino en la metodologia de evaluacion y correccion: el autor publica comparaciones pareadas con intervalos de confianza al 95% sobre prompts retenidos (640 ejecuciones para prompts generales, 88 para prompts propensos a bucles y 72 sesiones de agente largas). Se define un bucle como una respuesta cuyo pensamiento o texto repite un fragmento de 32 palabras tres veces, una frase de 30 palabras veinte veces, o que alcanza el limite de pensamiento. Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento privado (etiquetas think) antes de la respuesta visible.
- Procesamiento de imagenes ademas de texto (pipeline image-text-to-text).
- Generacion de codigo, con enfasis en escribir codigo ejecutable en lugar de solo describirlo.
- Soporte de tool calling y function calling, orientado a agentes multi-paso.
- Razonamiento de multiples pasos en sesiones de agente largas, con contexto gestionado hasta al menos 110k tokens segun la evaluacion.
- Capacidad de depuracion iterativa: segun la model card, completa tareas de debugging de multiples pasos en lugar de estancarse.
- Multilingue limitado: solo ingles declarado.
- No es una version sin censura: mantiene un comportamiento de rechazo similar al modelo base.

## Casos de uso

- Agentes de codigo autonomos: el modelo puede ejecutar tareas de depuracion de multiples pasos con llamadas a herramientas, y el ajuste reduce la probabilidad de repetir la misma llamada con los mismos argumentos en sesiones largas (de 5,6% a 2,8% en la evaluacion del autor).
- Asistentes de desarrollo en IDE: al producir cadenas de pensamiento mas cortas y codigo ejecutable, encaja en flujos donde el usuario espera una respuesta rapida y accionable en lugar de una explicacion extensa.
- Automatizacion de pipelines de CI/CD: mediante tool calling puede integrarse en pasos que requieren generar parches, interpretar errores de compilacion y proponer correcciones dentro de una conversacion con contexto largo.
- Analisis de documentacion tecnica con imagenes: al aceptar entradas image-text-to-text, puede procesar capturas de pantalla, diagramas de arquitectura o errores visuales junto con texto explicativo.
- Sesiones de agente de larga duracion: la evaluacion sobre contextos de 30k, 80k y 110k tokens lo hace adecuado para tareas que acumulan historial extenso, donde el ajuste reduce el riesgo de agotar el limite de pensamiento.
- Generacion de planes de build y arquitectura: aunque los prompts de este tipo son los mas propensos a bucles, la v1.1 reduce la tasa del 19,3% al 4,5% en prompts retenidos especificos, lo que lo hace viable con supervision.
- Prototipado de asistentes conversacionales en ingles: su licencia Apache 2.0 y su compatibilidad con endpoints permiten desplegarlo en entornos comerciales sin restricciones adicionales.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las tasas de bucles comparadas entre la version v1.0 y v1.1 del ajuste Prime, no del modelo Honed de forma aislada:

| Prueba | Prime v1.0 | Prime v1.1 | Diferencia pareada (puntos) | n |
|---|---|---|---|---|
| Prompts retenidos, temperatura 0,6 | 1,6% [0,8; 2,9] | 0,8% [0,3; 1,8] | -0,8 [-1,9; +0,2] | 640 |
| Prompts retenidos, temperatura 1,0 | 1,2% [0,6; 2,5] | 0,2% [0,0; 0,9] | -1,1 [-2,0; -0,3] | 640 |
| Prompts retenidos propensos a bucles, ambas temperaturas | 19,3% [12,4; 28,8] | 4,5% [1,8; 11,1] | -14,8 [-23,9; -6,8] | 88 |
| Sesiones de agente largas: misma llamada a herramienta repetida | 5,6% [2,2; 13,4] | 2,8% [0,8; 9,6] | -2,8 [-8,3; +2,8] | 72 |
| Sesiones de agente largas: turno con texto en bucle | 0,0% [0,0; 5,1] | 0,0% [0,0; 5,1] | +0,0 | 72 |
| Sesiones de agente largas: detenido en el limite de pensamiento | 0,0% [0,0; 5,1] | 0,0% [0,0; 5,1] | +0,0 | 72 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 26,4 mil millones de parametros totales, en BF16 se requieren aproximadamente 53 GB solo para pesos, mas overhead de activaciones y cache KV; en 8-bit (modelopt) baja a unos 27-28 GB.
- GPU recomendadas: para BF16, A100 80 GB, H100 80 GB o configuraciones multi-GPU; para 8-bit, una A100 40 GB o L40S 48 GB puede ser suficiente.
- GPU de consumo: no cabe en GPUs consumer de 24 GB en precision completa; las variantes GGUF cuantizadas del ecosistema del modelo base podrian permitir su ejecucion en RTX 4090 (24 GB) con cuantizaciones agresivas, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles (tag endpoints_compatible), y presumiblemente vLLM, TGI y llama.cpp/Ollama para variantes GGUF, aunque solo transformers y endpoints estan confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Inkling-2-Mini-Honed | 26,4B | no disponible | Apache 2.0 | Ajuste para reducir sobrepensamiento y bucles |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | Modelo base de razonamiento multimodal |
| nokeepai/Inkling-2-Mini-Prime | mismo tamano que el base | no disponible | Apache 2.0 | Ajuste equivalente, version v1.1 con menos bucles |

No se dispone de datos de rendimiento comparativo con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo sigue presentando bucles en ocasiones: la propia model card afirma que v1.1 "loops less often; it still loops sometimes".
- La mejora en llamadas a herramienta repetidas no es concluyente: el intervalo de confianza de la diferencia pareada incluye cero, y el autor no reclama haberlo resuelto.
- Un criterio de release no se cumplio: una metrica de release quedo por debajo de v1.0 mas alla del ruido, segun reconoce el autor.
- No es una version sin censura: mantiene rechazos similares al modelo base y es ligeramente mas cauteloso en peticiones sensibles que v1.0.
- Solo soporta ingles, lo que limita su uso en produccion multilingue.
- Riesgo de alucinacion inherente a los modelos de razonamiento; no se publican tasas de alucinacion.
- El limite de pensamiento puede truncar respuestas en tareas muy complejas, aunque la evaluacion reporta 0% de sesiones detenidas en ese limite.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y su procedencia deben verificarse de forma independiente.
- El tamano del repositorio (39,7 GB) y los requisitos de VRAM lo alejan del despliegue en hardware de consumo sin cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nokeepai/Inkling-2-Mini-Honed
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Version Prime v1.1 (referenciada en la model card): https://huggingface.co/nokeepai/Inkling-2-Mini-Prime
- Tag v1.0 de Prime: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime/tree/v1.0
- Sitio del autor: https://nokeep.ai/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
