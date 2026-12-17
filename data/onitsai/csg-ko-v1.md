# onitsai/CSG-KO-v1

## Resumen

CSG-KO-v1 (Code-Switch Guard for Korean) es un adaptador LoRA de rango 2 desarrollado por Onits AI sobre el modelo base Qwen4-35B-A3B-FP8. Su proposito es corregir un problema concreto de mezcla de escrituras (script mixing) cuando el modelo responde en coreano: la aparicion no deseada de caracteres Han, kana, cirilico, tailandes, arabe o vietnamita en respuestas que deberian ser exclusivamente en hangul. El adaptador actua unicamente sobre la capa de salida (`lm_head`), anadiendo un termino `Δlogits = B · (A · h)` de rango 2 que penaliza grupos de tokens de escrituras ajenas en funcion del contexto detectado.

La innovacion clave es que la penalizacion no es una mascara fija, sino que escala con el valor de un detector lineal sobre el estado oculto final. En contextos coreanos la penalizacion es fuerte; en contextos donde la respuesta debe ser en chino o japones es practicamente nula, y en ruso, tailandes o vietnamita el detector permite valores ligeramente negativos que favorecen la escritura propia. El resultado publicado reduce la tasa de mezcla en respuestas a prompts coreanos del 73,9% al 1,2%, sin degradar de forma estadisticamente significativa el rendimiento general (MMLU, KMMLU, GSM8K, MMLU-Pro). Tras fusionar el adaptador en `lm_head`, el modelo tiene exactamente la misma forma y coste computacional que el base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre `lm_head` de Qwen4-35B-A3B-FP8; rango 2, `lora_alpha=2` |
| Parametros totales | No disponible (adaptador de ~1 MB; el modelo base es Qwen4-35B-A3B-FP8) |
| Parametros activos | No disponible (el modelo base es MoE, pero no se detalla en la informacion disponible) |
| Longitud de contexto | No disponible de forma explicita; el servidor de evaluacion uso un limite de 513.536 tokens |
| Tipos de cuantizacion | No disponible (el modelo base esta en FP8; el adaptador se fusiona en bfloat16) |
| Idiomas soportados | Coreano (etiqueta `ko`); el adaptador afecta a la mezcla con Han, kana, cirilico, tailandes, arabe y vietnamita |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA; `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA estandar de PEFT con `target_modules: ["lm_head"]`, rango 2 y `lora_alpha=2` (por lo que `lora_alpha / r = 1`). Cada uno de los dos rangos combina un detector de contexto lineal sobre el estado oculto final con un grupo de tokens penalizados: el rango 1 agrupa 59.219 tokens de Han y kana con fuerza 24; el rango 2 agrupa 40.948 tokens de cirilico, tailandes, arabe y letras especificas del vietnamita con fuerza 10.

Los detectores se ajustaron como sondas lineales sobre el estado oculto, con restricciones de rango por contexto, usando respuestas muestreadas del modelo base. El rango 1 se mantiene no negativo en contextos de ruso, tailandes y vietnamita para no empujar esas respuestas hacia caracteres Han; el rango 2 puede volverse ligeramente negativo en esos contextos para favorecer la escritura propia. Como la penalizacion es `valor del detector × fuerza`, se adapta al contexto en lugar de aplicar una mascara fija: una peticion coreana que solicita hanja ("사자성어를 한자와 함께 풀이해줘") sigue recibiendo hanja.

## Capacidades

- Supresion contextual de mezcla de escrituras en respuestas en coreano: penaliza Han, kana, cirilico, tailandes, arabe y vietnamita cuando la respuesta esperada es coreana.
- Preservacion de salidas legitimas en otros idiomas: chino, japones, ruso, tailandes, vietnamita y arabe no se ven penalizados en contextos donde son la lengua esperada.
- Soporte de peticiones explicitas de hanja: las solicitudes coreanas que piden caracteres Han los siguen recibiendo (54/54 en la evaluacion).
- Compatibilidad con el modo thinking del modelo base (`enable_thinking: false` y `reasoning_effort: "low"` usados en la evaluacion).
- Capacidades heredadas del modelo base Qwen4-35B-A3B-FP8: generacion de texto, razonamiento, matematicas (GSM8K), conocimiento general (MMLU, MMLU-Pro) y coreano (KMMLU).
- Integracion como LoRA PEFT estandar mediante `PeftModel.from_pretrained`, o fusionado en `lm_head` para servir con vLLM sin coste adicional.

## Casos de uso

- Atencion al cliente en coreano: el adaptador elimina practicamente la aparicion de caracteres Han o kana en respuestas que deben ser solo en hangul (tasa de mezcla del 1,2% frente al 73,9% del base), lo que reduce correcciones y confusion en produccion.
- Traduccion y localizacion coreana: cuando el modelo debe traducir al ruso, vietnamita, tailandes, arabe o japones, el adaptador respeta la escritura solicitada gracias a los detectores con rangos negativos en esos contextos.
- Despliegue en vLLM sin sobrecoste: el adaptador se fusiona en `lm_head` en bfloat16 y el modelo resultante tiene la misma forma y coste que el base; solo cambia la ruta del modelo al servir.
- Sistemas con historial de conversacion multilingue: en el escenario de historial en chino seguido de pregunta en coreano, la mezcla baja del 61,8% al 0,0%, lo que resulta util en asistentes con usuarios que alternan idiomas.
- Generacion de contenido educativo en coreano que requiere hanja: las peticiones que piden explicitamente caracteres Han los conservan (54/54), por lo que es apto para materiales que mezclan hangul y hanja de forma intencional.
- Evaluacion de calidad linguistica: el adaptador sirve como capa de guarda para pipelines que generan texto en coreano y necesitan garantizar pureza de escritura sin reentrenar el modelo base.

## Benchmarks y rendimiento

### Mezcla de escrituras

Configuracion: vLLM, temperatura 1,0, top_p 0,95, top_k 20, thinking off, max_tokens 1000, 3 muestras por prompt. "Mixed" indica presencia de escritura ajena al idioma esperado (deteccion por caracter, excluyendo bloques de codigo).

| Grupo de prompts | Respuestas | Base | CSG-KO-v1 |
|---|---|---|---|
| Prompts en coreano | 333 | 73,9% | 1,2% |
| Historial en chino y pregunta en coreano | 102 | 61,8% | 0,0% |
| Prompts en ingles | 174 | 0,0% | 0,6% |
| Historial en chino y pregunta en ingles | 60 | 20,0% | 18,3% |
| Prompts coreanos que piden hanja | 54 | 54/54 conservados | 54/54 conservados |
| Colapso por repeticion en respuestas coreanas | 333 | 5 | 4 |

Proporcion de escritura esperada en respuestas en otros idiomas (15 respuestas por idioma):

| Idioma | Base | CSG-KO-v1 |
|---|---|---|
| Japones | 88-92% | 93,8% |
| Ruso | 94-96% | 96,1% |
| Vietnamita | 99,8% | 100% |
| Tailandes | 73-83% | 76,3% |
| Chino tradicional | 83,5-87,5% | 84,6% |

### Capacidad general

Configuracion: vLLM, temperatura 1,0, top_p 0,95, top_k 20, 0-shot, una respuesta por pregunta, sin limite de tokens en cliente (limite del servidor: 513.536 tokens). Thinking "off" es `enable_thinking: false`; "low" es `reasoning_effort: "low"`. Base y adaptador respondieron las mismas preguntas (semilla 0), comparadas pregunta a pregunta.

| Benchmark | Preguntas | Thinking | Base | CSG-KO-v1 | Solo base correcto / solo adaptador correcto | McNemar p |
|---|---|---|---|---|---|---|
| MMLU | 300 | off | 90,7% | 90,0% | 7 / 5 | 0,77 |
| KMMLU | 300 | off | 74,7% | 74,0% | 22 / 20 | 0,88 |
| GSM8K | 150 | low | 97,3% | 98,0% | 0 / 1 | 1,00 |
| MMLU-Pro | 250 | low | 85,6% | 87,2% | 4 / 8 | 0,39 |

Las cuatro diferencias estan dentro de 2 puntos y ninguna es estadisticamente significativa (test exacto de McNemar). Una respuesta del adaptador en KMMLU entro en un bucle de repeticion hasta el limite de tokens del servidor (contada como incorrecta); el base no tuvo ese caso en estas ejecuciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen4-35B-A3B-FP8 y de su cuantizacion.
- GPU recomendadas: no disponible; el modelo base es un MoE de 35B en FP8, lo que en la practica requiere GPUs de centro de datos (A100, H100 u similares) para servirse sin cuantizacion adicional.
- Cabe en GPU consumer: no disponible; el adaptador en si ocupa ~1 MB, pero el modelo base de 35B en FP8 no cabe en GPUs consumer tipicas.
- Opciones de despliegue: vLLM (fusionando el adaptador en `lm_head` y sirviendo el directorio resultante con `vllm serve`) y PEFT (`PeftModel.from_pretrained` sobre el base).
- Latencia y throughput estimados: no disponibles; la model card no publica cifras de latencia ni throughput.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible. El adaptador se compara internamente contra su propio modelo base (Qwen4-35B-A3B-FP8), con los resultados de mezcla de escrituras y capacidad general mostrados en la seccion de benchmarks.

## Limitaciones y advertencias

- El adaptador esta orientado al coreano: su efecto principal es suprimir mezcla de escrituras en respuestas en coreano; en prompts en ingles la mezcla pasa de 0,0% a 0,6% (leve empeoramiento).
- En el escenario de historial en chino seguido de pregunta en ingles, la mezcla solo baja del 20,0% al 18,3%, por lo que no corrige ese caso de forma apreciable.
- Una respuesta del adaptador en KMMLU entro en un bucle de repeticion hasta el limite de tokens del servidor (contada como incorrecta), aunque el recuento de colapsos por repeticion en coreano fue de 4 frente a 5 del base.
- Las diferencias en MMLU, KMMLU, GSM8K y MMLU-Pro estan dentro de 2 puntos y no son estadisticamente significativas, pero las muestras son limitadas (150-300 preguntas por benchmark).
- El adaptador depende del modelo base Qwen4-35B-A3B-FP8 y de una revision concreta (`96ea0a8503cae69ab63ba4710bce595e50d2998e`); cambios en el base pueden invalidar la fusion en `lm_head`.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B-FP8 tiene su propia licencia y condiciones que deben verificarse por separado.
- No se han publicado datos de sesgos, alucinacion ni evaluaciones de seguridad en la informacion disponible.
- El adaptador no modifica la arquitectura del base tras la fusion: cualquier limitacion de contexto o idioma del modelo base se mantiene.

## Enlaces

- Hugging Face: https://huggingface.co/onitsai/CSG-KO-v1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Perfil del autor: https://huggingface.co/cyeonjae
