# OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-LoRA

## Resumen

OpenInline Java FIM 1.5B LoRA es un adaptador PEFT (LoRA) de 73,9 MB que se monta sobre el modelo base Qwen2.5-Coder-1.5B para especializarlo en autocompletado de codigo Java mediante la tarea de fill-in-the-middle (FIM). Lo desarrolla OpenInline, autor tambien de la extension de VS Code del mismo nombre, y su objetivo es ofrecer sugerencias de codigo en linea que se ejecutan en local, sin depender de servicios en la nube ni de suscripciones.

El adaptador no modifica los pesos del modelo base: se carga con `PeftModel` sobre la revision concreta de Qwen2.5-Coder-1.5B y se desactiva al cambiar de lenguaje. El prompt debe construirse con los tokens especiales de FIM (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`) y sin plantilla de chat; la salida es la insercion literal en el cursor, conservando espacios en blanco.

La relevancia practica esta en su tamano: el adaptador pesa 73,9 MB y el modelo base de 1.5B cabe en GPU de consumo e incluso en Apple silicon con cuantizacion de 8 o 4 bits, lo que permite completado de codigo con baja latencia en el propio portatil. La version documentada es la v0.2.0, publicada con checksums SHA256 y variantes adicionales en BF16, MLX-8bit, MLX-4bit y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2ForCausalLM |
| Parametros totales | No disponible para el adaptador (73,9 MB de pesos); modelo base Qwen2.5-Coder-1.5B de 1.500 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-Coder-1.5B) |
| Tipos de cuantizacion | Adaptador en safetensors; variantes publicadas en BF16, MLX-8bit, MLX-4bit y GGUF |
| Idiomas soportados | No disponibles (especializado en codigo Java) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`, 73,9 MB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-1.5B, un transformer decoder-only con atencion causal. La especializacion se realiza mediante LoRA, de modo que el modelo base permanece intacto y el adaptador solo anade matrices de bajo rango entrenadas para la tarea de fill-in-the-middle en Java. El entrenamiento se realizo sobre el dataset `OpenInline/OpenInline-FIM`, segun los metadatos de la model card.

El uso previsto impone un protocolo estricto: el codigo anterior al cursor se pasa como `prefix`, el posterior como `suffix`, y el modelo genera el `middle`. No se emplea plantilla de chat y se recomienda decodificacion greedy (`do_sample=False`) con un limite de 128 tokens en las evaluaciones del autor. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Autocompletado de codigo Java en linea mediante fill-in-the-middle con tokens especiales de FIM.
- Generacion de inserciones que respetan el espacio en blanco original, incluido el espacio inicial.
- Decisiones de parada: el adaptador puede devolver una insercion vacia cuando no procede sugerir codigo.
- Continuaciones cortas, identificadores, expresiones y fixtures independientes dentro de un fichero Java.
- Integracion con la extension OpenInline para VS Code y con servidores locales compatibles con la API `/v1`.
- No soporta tool calling, agentes, vision ni audio segun la informacion disponible.
- Capacidades multilingues de codigo no documentadas; el adaptador esta pensado para desactivarse al cambiar de lenguaje.

## Casos de uso

- Autocompletado en el editor para desarrolladores Java: el adaptador se carga sobre el base en un servidor local (por ejemplo oMLX en Apple silicon) y la extension de VS Code envia el prefijo y el sufijo del cursor para recibir la insercion, manteniendo el codigo en la maquina.
- Entornos con requisitos de privacidad: al ejecutarse en local sin servicio en la nube, es adecuado para equipos que no pueden enviar codigo propietario a APIs externas.
- Relleno de cuerpos de metodo y expresiones: completar sumas, condiciones y llamadas a partir del contexto inmediato, como el ejemplo `return a +` que devuelve `' b'`.
- Generacion de fixtures y pruebas unitarias cortas: la evaluacion del autor incluye fixtures independientes y continuaciones de identificadores entre los casos puntuados.
- Asistencia en formacion y revision de codigo: sugerencias visibles que el usuario acepta con Tab, utiles para explicar patrones Java sin salir del IDE.
- Prototipado en portatiles sin GPU dedicada: con las variantes MLX-4bit u 8bit el modelo cabe en memoria unificada de Apple silicon, lo que permite completado interactivo en equipos de consumo.
- Filtrado de sugerencias en pipelines de edicion: la capacidad de devolver una insercion vacia permite suprimir ofertas cuando el contexto no justifica completar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica en su lugar comparativas propias sobre casos Java historicos, con generacion greedy serial y limite de 128 tokens, usando un base MLX 8-bit:

| Check | v0.1.0 | v0.2.0 | Cambio |
|---|---:|---:|---:|
| Decisiones correctas | 598 / 1.099 | 633 / 1.099 | +35 |
| Huecos naturales | 78 / 210 | 81 / 210 | +3 |
| Hechos soportados | 23 / 144 | 49 / 144 | +26 |
| Paradas intactas | 61 / 68 | 65 / 68 | +4 |
| Paradas por informacion ausente | 1 / 72 | 0 / 72 | -1 |
| Comprobaciones de tipos | 36 / 36 | 35 / 36 | -1 |

La comparativa de desarrollo del autor usa 2.256 casos Java puntuados con el base MLX 8-bit. En 432 prompts con informacion ausente, el modelo ajustado ofrecio texto en 417 ocasiones, y en 120 comprobaciones emparejadas de booleanos nunca acerto ambas respuestas cambiadas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador ocupa 73,9 MB y el base de 1.5B en BF16 ronda los 3 GB de pesos, por lo que la inferencia completa cabe en GPUs de 6-8 GB.
- GPU recomendadas: no hay recomendaciones del autor; por tamano, cualquier GPU consumer con 6 GB o mas es suficiente, y A100/H100 no son necesarias.
- Cabe en GPU consumer: si, incluidas RTX 3060/4060 y superiores en BF16; con cuantizacion GGUF o MLX-4bit el margen aumenta.
- Apple silicon: el autor documenta el uso con oMLX sobre base en 8 bits y publica variantes MLX-8bit y MLX-4bit.
- Opciones de despliegue: PEFT + transformers (ejemplo oficial), oMLX, llama.cpp/Ollama mediante la variante GGUF, y servidores locales con endpoint `/v1` para la extension de VS Code.
- Latencia y throughput: no disponibles; la model card solo indica generacion greedy con limite de 128 tokens en las evaluaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Java FIM 1.5B LoRA | Adaptador de 73,9 MB sobre base de 1.5B | No disponible | FIM en Java, autocompletado en linea | Apache 2.0 | Hugging Face, variantes BF16/MLX/GGUF |
| Qwen2.5-Coder-1.5B (base) | 1.5B | No disponible en la informacion | Generacion de codigo general multilingue | Apache 2.0 | Hugging Face |
| OpenInline Java FIM 1.5B BF16 | 1.5B (pesos completos) | No disponible | Misma tarea, pesos fusionados | Apache 2.0 | Hugging Face |

El adaptador se distingue del base por estar especializado en FIM para Java y por su huella minima al cargarse como LoRA; el base conserva capacidades generales de codigo pero sin el ajuste especifico de insercion en Java.

## Limitaciones y advertencias

- El modelo tiende a inventar cuando falta informacion: ofrecio texto en 417 de 432 prompts con datos ausentes, por lo que hay que revisar supuestos, literales y argumentos repetidos.
- Puede modificar codigo ya completo y generar cambios no solicitados.
- En 120 comprobaciones emparejadas de booleanos no acerto ambas respuestas cambiadas.
- Regresion de calidad en v0.2.0: una comprobacion de tipos menos que v0.1.0 (35/36 frente a 36/36), y en un caso Java escribio un bucle pero omitio el `return` requerido.
- Requiere usar los tokens FIM sin plantilla de chat; un uso incorrecto del prompt degrada la salida.
- El adaptador esta pensado para Java y debe desactivarse al cambiar de lenguaje; no hay datos de rendimiento en otros lenguajes.
- Las comparativas del autor se hicieron con base MLX 8-bit y decodificacion greedy, no con el ejemplo PEFT en BF16, por lo que los numeros pueden no trasladarse exactamente.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-Coder-1.5B tiene su propia licencia que debe verificarse.
- Riesgo de alucinacion en logica de negocio y condiciones; se recomienda ejecutar build y tests sobre cualquier insercion aceptada.

## Enlaces

- Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Variante BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-BF16
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-MLX-8bit
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-MLX-4bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-GGUF
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-LoRA/blob/main/SHA256SUMS
- Documentacion: https://docs.openinline.dev/
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Extension VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
- Dataset: OpenInline/OpenInline-FIM (referenciado en los metadatos, sin URL directa en la informacion proporcionada)
