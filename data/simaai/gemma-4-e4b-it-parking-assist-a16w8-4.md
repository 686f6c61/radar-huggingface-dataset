# simaai/Gemma-4-E4B-it-parking-assist-a16w8-4

## Resumen

Gemma-4-E4B-it-parking-assist-a16w8-4 es un paquete de despliegue compilado que combina el modelo base google/gemma-4-E4B-it con el adaptador LoRA `parking_assist`, ambos empaquetados para la plataforma de inferencia en el borde SiMa.ai Modalix y su demo de cabina (Palette IVI). Lo publica el usuario simaai y esta pensado para ejecutarse sobre hardware Modalix de 32 GB con el runtime Neat/LLiMa/PyNeat 0.6.1. No se trata de un modelo entrenado desde cero, sino de una compilacion de pesos en precision mixta (activaciones BF16, pesos INT8 en prefill e INT4 en decodificacion) que conserva el codificador de vision nativo de Gemma 4 en BF16.

El modelo resuelve un caso de uso muy concreto: asistencia de aparcamiento multimodal sobre imagenes de 288 × 864 pixeles, con un limite de 4096 tokens de contexto. La relevancia actual es que ejemplifica el flujo de trabajo de compilar un modelo grande de Gemma 4 para un acelerador de borde, algo poco habitual en el ecosistema open source, donde la mayoria de artefactos publicados son checkpoints de pesos en safetensors o GGUF para GPU de escritorio o servidor.

El repositorio ocupa 11,4 GB e incluye los directorios `devkit/`, `elf_files/` y `npy_files/`, que deben mantenerse juntos. La model card advierte que los recuentos de aparcamiento son sensibles al prompt y que el artefacto esta destinado a demostracion y evaluacion, no a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4) con codificador de vision nativo; adaptador LoRA en capas de lenguaje |
| Parametros totales | no disponible (modelo base Gemma-4-E4B-it; el sufijo E4B sugiere ~4B, dato no confirmado en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (maximo de tokens configurado en la compilacion) |
| Tipos de cuantizacion | Activaciones BF16; pesos INT8 en prefill e INT4 en decodificacion (a16w8-4); vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible para el artefacto compilado; el modelo base Gemma 4 se cita como Apache 2.0 |
| Formato de pesos | Artefactos compilados para Modalix (`elf_files/`, `npy_files/`, `devkit/`), no safetensors ni GGUF |
| Entrada de imagen | 288 × 864 (alto × ancho) |
| Runtime probado | Modalix 32 GB, Platform 3.0.0, Neat/LLiMa/PyNeat 0.6.1 |
| Tamano del repo | 11,4 GB |

## Arquitectura y entrenamiento

El artefacto es una compilacion del checkpoint base google/gemma-4-E4B-it, no un modelo reentrenado. La model card indica explicitamente que se compilo "desde pesos originales FP/BF16, no desde un checkpoint GPTQ previamente cuantizado", lo que preserva la precision mixta durante el proceso. El codificador de vision se mantiene en BF16 nativo, mientras que las capas de lenguaje usan activaciones BF16 con pesos INT8 en la fase de prefill e INT4 en la decodificacion. El adaptador `parking_assist` se aplica unicamente sobre las capas de lenguaje, no sobre el encoder visual.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO en el modelo base. Tampoco se detalla el dataset usado para entrenar el adaptador LoRA `parking_assist`; la model card solo enlaza al repositorio del adaptador fuente. La innovacion tecnica destacable es el pipeline de compilacion para el acelerador Modalix mediante la receta `recipe/compile-local.sh`, que permite recompilar desde el checkpoint base y el adaptador fuente conservando la precision mixta, aunque sin aplicar la personalizacion de plantilla de chat de Palette IVI.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre imagenes de entrada, orientada a la interpretacion de escenas de aparcamiento.
- Procesamiento de vision con el encoder nativo de Gemma 4 a resolucion 288 × 864.
- Aplicacion del adaptador `parking_assist` para tareas de asistencia de aparcamiento (recuento de plazas, interpretacion de la escena).
- Soporte de conversacion multi-turno dentro del limite de 4096 tokens.
- Integracion con el backend de Palette IVI y seleccion del adaptador `parking_assist` en tiempo de ejecucion.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo thinking en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Demostracion de asistencia de aparcamiento en cabina: el modelo procesa imagenes de 288 × 864 y responde consultas sobre plazas disponibles, integrado en la demo Palette IVI sobre hardware Modalix. Es adecuado porque el adaptador esta entrenado especificamente para esa tarea.
- Evaluacion de compilacion de modelos Gemma 4 en aceleradores de borde: sirve como referencia para medir el rendimiento de un modelo multimodal compilado en Modalix de 32 GB con precision mixta INT8/INT4.
- Pruebas de sensibilidad a prompts en tareas de conteo: la model card advierte que los recuentos son sensibles al prompt, por lo que el artefacto es util para estudiar la robustez de prompts en tareas de percepcion.
- Prototipado de asistentes de vision en vehiculo: el paquete incluye los artefactos necesarios para desplegar un asistente visual en la cabina mediante Palette IVI y el backend documentado.
- Recompilacion y ajuste del pipeline: mediante `recipe/compile-local.sh` se puede regenerar el artefacto desde el checkpoint base y el adaptador LoRA fuente, util para equipos que quieran adaptar la receta a otra configuracion.
- Investigacion sobre cuantizacion mixta en el borde: el uso de INT8 en prefill e INT4 en decodificacion con vision en BF16 ofrece un caso concreto para estudiar el impacto de la cuantizacion en modelos multimodales pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/acelerador: el artefacto esta compilado para SiMa.ai Modalix; la configuracion probada es Modalix de 32 GB.
- GPU: no aplica; no se documenta ejecucion en GPU convencional (A100, H100, RTX 4090) porque los pesos estan en formato compilado para Modalix, no en safetensors ni GGUF.
- Consumer GPU: no disponible; el artefacto no esta pensado para GPU de consumo.
- Despliegue: runtime Neat/LLiMa/PyNeat 0.6.1 sobre Platform 3.0.0, con el backend de Palette IVI apuntando al directorio del modelo y el adaptador `parking_assist` seleccionado.
- Latencia y throughput: no disponibles. La model card menciona que la reconstruccion estable de LLiMa 0.6.1 esta pendiente de subida y que los binarios alojados actualmente aun no se han reemplazado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-it-parking-assist-a16w8-4 | no disponible (base E4B) | 4096 tokens | Artefactos compilados Modalix | no disponible (base Apache 2.0) | Hugging Face, 0 descargas |
| google/gemma-4-E4B-it (base) | no disponible (E4B) | no disponible | Pesos originales (safetensors presumiblemente) | Apache 2.0 segun la model card | Hugging Face |
| simaai/Gemma-4-E4B-it-parking-assist-LoRA (adaptador fuente) | no disponible | no disponible | Adaptador LoRA | no disponible | Hugging Face |

No se dispone de informacion suficiente para comparar rendimiento con alternativas de la misma categoria; los datos de benchmarks no estan publicados.

## Limitaciones y advertencias

- Los recuentos de aparcamiento son sensibles al prompt; la model card lo advierte explicitamente y lo orienta a demostracion y evaluacion, no a produccion.
- El contexto maximo es de 4096 tokens, insuficiente para conversaciones largas o documentos extensos.
- La licencia del artefacto compilado no esta declarada; solo se indica que el modelo base Gemma 4 es Apache 2.0, por lo que el uso comercial del paquete compilado requiere verificacion adicional.
- El artefacto solo funciona en hardware SiMa.ai Modalix con el runtime Neat/LLiMa/PyNeat 0.6.1; no es portable a GPU convencional sin recompilacion.
- La receta de recompilacion no aplica la personalizacion de plantilla de chat de Palette IVI, lo que puede alterar el comportamiento conversacional respecto al artefacto publicado.
- Los binarios alojados actualmente no se han reemplazado por la reconstruccion estable de LLiMa 0.6.1, segun la propia model card.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/simaai/Gemma-4-E4B-it-parking-assist-a16w8-4
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Adaptador LoRA fuente: https://huggingface.co/simaai/Gemma-4-E4B-it-parking-assist-LoRA
- Repositorio Palette IVI: https://github.com/SiMa-ai/demo-palette-ivi
- Guia de configuracion del backend: https://github.com/SiMa-ai/demo-palette-ivi/blob/main/backend/README.md
