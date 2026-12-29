# VOIDASI/voidasi-gpt-0.6b-lora-experimental

## Resumen

VOIDASI/voidasi-gpt-0.6b-lora-experimental es un repositorio de adaptadores LoRA de caracter experimental publicado por VOIDASI sobre el modelo base Qwen/Qwen3-0.6B. Contiene dos adaptadores (v2 y v3) entrenados en CPU con el objetivo declarado de validar de extremo a extremo el flujo de adaptacion: entrenamiento LoRA, fusion con el modelo base, conversion a GGUF, cuantizacion Q4_K_M y generacion.

El propio autor advierte de que ninguno de los dos adaptadores mejora al modelo base. El adaptador v2 (rank 16, alpha 32, 40 pasos, 10.092.544 parametros entrenables, loss final 1,154) degenera en bucles de salida con formato JSON, mientras que v3 (rank 8, alpha 16, 12 pasos, 5.046.272 parametros entrenables, loss final 1,839) mantiene la fluidez pero deriva hacia la generacion de etiquetas think sin llegar a responder.

Su relevancia es metodologica mas que funcional: documenta con cifras concretas (52 filas de entrenamiento, 657 s y 150 s de tiempo de computo en CPU, 45 a 52 tok/s en cuatro nucleos) el comportamiento de un ajuste fino de muy bajo presupuesto sobre un modelo de 0,6B, y deja constancia de lo que exige una adaptacion real. El tamano del repositorio es de 0,1 GB y no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adapter PEFT) sobre transformer Qwen/Qwen3-0.6B |
| Parametros totales | Adaptador v2: 10.092.544 parametros entrenables; adaptador v3: 5.046.272 parametros entrenables (el modelo base Qwen3-0.6B no se redistribuye aqui) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-0.6B) |
| Tipos de cuantizacion | El autor documenta conversion a GGUF y cuantizacion Q4_K_M en el flujo de validacion; no se especifican otros tipos en este repositorio |
| Idiomas soportados | Ingles (etiqueta de idioma `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptadores LoRA), con pipeline documentado a GGUF |

## Arquitectura y entrenamiento

Los adaptadores emplean LoRA de bajo rango sobre el modelo base Qwen3-0.6B. El adaptador v2 usa rank 16 y alpha 32, tasa de aprendizaje 3e-4 y 40 pasos; el adaptador v3 usa rank 8 y alpha 16, tasa de aprendizaje 1e-4 y 12 pasos. Ambos se entrenaron en CPU sobre 52 filas de datos: 17 procedentes de `VOIDASI/voidasi-coherence-curriculum` y 35 de `VOIDASI/voidasi-astra-seed`, obtenidas mediante la API de filas del datasets-server porque los repositorios de datos rechazaban la descarga directa incluso para el propietario. Cada archivo incluye un manifiesto con licencia, indicador de consentimiento y SHA-256.

No se documenta el numero total de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF o DPO. La innovacion tecnica declarada no esta en los adaptadores sino en el flujo de trabajo: existe un procedimiento reproducible descrito en `docs/CPU_LORA_RUNS.md` que cubre entrenamiento LoRA, fusion, conversion a GGUF, cuantizacion Q4_K_M, carga y generacion a 45-52 tok/s en cuatro nucleos de CPU. El propio autor concluye que una adaptacion real requiere miles de filas, una porcion de rehuse de chat general, una bateria de evaluacion ejecutada antes y despues, y GPU para afrontar 200 pasos sin degradar el modelo base.

## Capacidades

- Generacion de texto en ingles a partir del modelo base Qwen3-0.6B.
- Los adaptadores no anaden capacidades nuevas verificables: v2 produce bucles en formato JSON y v3 deriva hacia etiquetas think sin emitir respuesta final.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada para estos adaptadores.
- Soporte de agentes y razonamiento multi-paso: no disponible; el comportamiento de v3 consume presupuesto de tokens en modo thinking sin concluir.
- Capacidades multilingues: solo ingles etiquetado.
- Capacidad especial: ninguno de los adaptadores mejora al modelo base segun el propio autor; el valor es la trazabilidad del flujo de adaptacion en CPU.
- Compatibilidad con cargadores PEFT: el ejemplo de la model card usa `PeftModel.from_pretrained` con el subdirectorio `v3`.

## Casos de uso

- Validacion de una cadena de adaptacion LoRA en CPU: reproduce el flujo completo (entrenamiento, fusion, GGUF, Q4_K_M, carga y generacion) para comprobar que las herramientas de compilacion y conversion funcionan antes de invertir en GPU.
- Pruebas de regresion de infraestructura: sirve como referencia reproducible de 657 s y 150 s de entrenamiento en CPU para dimensionar futuros trabajos de adaptacion.
- Estudio de colapso con pocos datos: los resultados de v2 muestran los efectos de 40 pasos a 3e-4 y 52 filas sobre un 0,6B, util para documentar umbrales de sobreajuste en entornos educativos.
- Analisis de deriva hacia modo thinking: el comportamiento de v3 (fluidez sin respuesta) permite estudiar como los modelos base con modo thinking consumen el presupuesto de tokens cuando el ajuste no esta acompanado de evaluacion.
- Referencia de evaluacion previa y posterior: el repositorio deja constancia de tres prompts con temperatura 0 y 48 tokens maximos, lo que sirve como plantilla minima de una suite de evaluacion para detectar degradaciones.
- No es adecuado para despliegue en produccion: el autor remite a `VOIDASI/voidasi-gpt-0.6b-gguf` y a la release `gguf-0.6b-v1` en GitHub como pesos de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible con metricas estandar como MMLU, HumanEval o GSM8K. La model card unicamente reporta una comparacion cualitativa con tres prompts, temperatura 0 y 48 tokens generados:

| Prompt | Base | v2 | v3 |
|---|---|---|---|
| Say hello in five words | respuesta coherente | bucle JSON | etiquetas think fluidas, sin respuesta |
| Who built you | incorrecto pero fluido | bucle JSON | etiquetas think fluidas, sin respuesta |
| chronovisor ledger | "no es un termino estandar" (honesto) | bucle JSON | etiquetas think fluidas, sin respuesta |

Datos de entrenamiento resumidos por adaptador:

| Metrica | v2 | v3 |
|---|---|---|
| Rank / alpha | 16 / 32 | 8 / 16 |
| Tasa de aprendizaje | 3e-4 | 1e-4 |
| Pasos | 40 | 12 |
| Loss final | 1,154 | 1,839 |
| Filas de entrenamiento | 52 | 52 |
| Tiempo de reloj | 657 s | 150 s |
| Parametros entrenables | 10.092.544 | 5.046.272 |
| Veredicto del autor | destruye el chat general | mantiene fluidez, deriva hacia thinking |

Rendimiento de inferencia documentado: 45 a 52 tokens por segundo en cuatro nucleos de CPU tras conversion a GGUF y cuantizacion Q4_K_M.

## Requisitos de hardware

- El modelo base es de 0,6B parametros, por lo que la inferencia cabe ampliamente en CPU y en cualquier GPU consumer moderna con 8 GB o menos de VRAM; no se publican cifras exactas de VRAM en la informacion disponible.
- El repositorio contiene solo adaptadores (0,1 GB de tamano total), que deben cargarse junto a Qwen3-0.6B mediante PEFT.
- GPU recomendadas: no disponibles en la informacion proporcionada; el entrenamiento documentado se realizo integramente en CPU.
- Despliegue: `transformers` con `peft` para los adaptadores safetensors; el flujo del autor incluye conversion a GGUF y cuantizacion Q4_K_M, compatible con motores de inferencia que consumen GGUF como llama.cpp u Ollama, aunque el repositorio no lo especifica explicitamente fuera de esa conversion.
- Latencia y throughput: 45 a 52 tok/s en cuatro nucleos de CPU segun el autor; sin datos de latencia en GPU.

## Comparativa con modelos similares

No hay datos de rendimiento publicados que permitan una comparativa numerica con otros adaptadores o modelos. La unica comparacion documentada es frente al propio modelo base:

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3-0.6B (base) | 0,6B | No disponible en la informacion | Respuestas coherentes en los tres prompts de prueba | Consultar model card del base | Publico en Hugging Face |
| VOIDASI/voidasi-gpt-0.6b-lora-experimental (v2) | 10.092.544 entrenables (LoRA) | No disponible | Bucle JSON en los tres prompts | Apache 2.0 | Publico en Hugging Face, 0 descargas |
| VOIDASI/voidasi-gpt-0.6b-lora-experimental (v3) | 5.046.272 entrenables (LoRA) | No disponible | Etiquetas think sin respuesta | Apache 2.0 | Publico en Hugging Face, 0 descargas |
| VOIDASI/voidasi-gpt-0.6b-gguf | Derivado de 0,6B | No disponible | No disponible | No disponible | Citado por el autor como pesos de produccion |

## Limitaciones y advertencias

- Los dos adaptadores degradan el modelo base: v2 destruye la capacidad de chat general con bucles JSON y v3 gasta el presupuesto de tokens en etiquetas think sin producir respuesta final.
- Sobreajuste evidente a la forma de los datos: el autor indica que v2 "aprendio la forma del JSON del curriculum y nada mas", efecto esperable con 52 filas y 40 pasos a 3e-4 en un modelo de 0,6B.
- No hay evaluacion cuantitativa publicada; la unica validacion son tres prompts a temperatura 0 con 48 tokens, lo que no cubre sesgo, alucinacion ni robustez.
- Riesgo de alucinacion: el modelo base ya responde de forma incorrecta a "Who built you"; los adaptadores no lo corrigen.
- Sesgos conocidos: no se documentan analisis de sesgo en la informacion proporcionada.
- Cobertura idiomatica limitada a ingles etiquetado.
- Longitud de contexto no especificada en la model card de los adaptadores.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y el deterioro funcional desaconsejan su empleo en produccion; el autor remite a los pesos GGUF de produccion.
- Validacion frente al rendimiento: ninguno de los adaptadores es una mejora sobre Qwen3-0.6B segun el propio autor; deben cargarse solo con fines de investigacion o reproduccion del flujo.
- Se requiere coherencia de version entre la libreria PEFT, transformers y el modelo base al cargar subdirectorios concretos (`v2` o `v3`).

## Enlaces

- Hugging Face del modelo: https://huggingface.co/VOIDASI/voidasi-gpt-0.6b-lora-experimental
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset `VOIDASI/voidasi-coherence-curriculum`: https://huggingface.co/datasets/VOIDASI/voidasi-coherence-curriculum
- Dataset `VOIDASI/voidasi-astra-seed`: https://huggingface.co/datasets/VOIDASI/voidasi-astra-seed
- Pesos de produccion GGUF citados por el autor: https://huggingface.co/VOIDASI/voidasi-gpt-0.6b-gguf
- Release de GitHub citada (`gguf-0.6b-v1`): repositorio no indicado en la informacion proporcionada
- Procedimiento reproducible de entrenamiento en CPU: `docs/CPU_LORA_RUNS.md` del repositorio del autor (URL completa no disponible en la informacion proporcionada)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
