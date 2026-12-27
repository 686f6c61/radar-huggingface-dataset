# Xylolabs/Qwen3-32B-tt-model

## Resumen
Qwen3-32B-tt-model es un paquete de despliegue preparado por Xylolabs para ejecutar el modelo Qwen/Qwen3-32B en un unico chip Tenstorrent Blackhole. Se distribuye como un bundle compatible con `tt-model-manager`; los pesos se cargan desde el repositorio hermano Xylolabs/Qwen3-32B-Tenstorrent-Tensix en su directorio `bfp4-packed/`. El objetivo practico es servir chat de texto de 32B en hardware especializado con el formato bfp4, evitando la infraestructura GPU habitual.

La relevancia del repositorio es operativa: el launcher fija versiones de TT-NN, SFPI y kernels, precarga los pesos y hace warmup de prefill y decode antes de admitir peticiones. Para integradores, significa un despliegue reproducible en x86-64 Linux con un Blackhole, con server HTTP en el puerto 20000.

No es un modelo entrenado desde cero: deriva del checkpoint base Qwen3-32B, mantiene la licencia Apache-2.0 y hereda la arquitectura transformer de Qwen3 de 32 mil millones de parametros. La ficha no detalla la longitud de contexto del bundle, aunque indica conservar el ajuste de contexto suministrado por el launcher.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3-32B; detalles no disponibles) |
| Parametros totales | 32B (segun modelo base) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible; el card indica conservar el ajuste suministrado por el launcher |
| Tipos de cuantizacion | bfp4 (`bfp4-packed/`), formato empaquetado para Tenstorrent Blackhole |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (codigo del bundle y pesos) |
| Formato de pesos | Pesos empaquetados bfp4 accesibles mediante tt-model pull; no safetensors/GGUF en este repo |

## Arquitectura y entrenamiento
El modelo subyacente es Qwen/Qwen3-32B, un transformer de 32B parametros lineales, no MoE. Este repositorio no representa un nuevo entrenamiento: es un modelo comunitario de Xylolabs para el stack de Tenstorrent. El bundle emplea las librerias tensix-runner y tensix-kernels con commits fijados en `install.sh`, y el formato bfp4 que cuantiza los pesos para ejecutarse en el Tensix core del chip.

No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni si el modelo base uso RLHF/DPO. Lo que si documenta el card es el modo de razonamiento: el modo thinking esta desactivado por defecto y se activa por peticion con `"chat_template_kwargs": {"enable_thinking": true}`, lo que implica que el checkpoint conserva el comportamiento de thinking de Qwen3.

## Capacidades
- Generacion de chat de texto en un solo chip, con prefill y decode calentados antes de servir peticiones.
- Razonamiento opcional mediante modo thinking activado por peticion.
- Cumplimiento de plantillas de chat de Qwen3 con `chat_template_kwargs`.
- Aritmetica y tareas basicas de razonamiento; el ejemplo del card comprueba `17 * 24`.
- Uso de etiquetas de tool calling en las respuestas, conservadas segun el changelog del 2026-12-27.
- Control de errores para peticiones mal formadas; el changelog indica mensajes claros para bad requests.
- Soporte multilingue: heredado del modelo base, aunque este repositorio no enumera idiomas.

## Casos de uso
- Servidor de chat privado en un solo Blackhole: `tt-model serve` expone un endpoint local en el puerto 20000. Adecuado para entornos con consumo controlado o sin GPUs.
- Asistente de codificacion interno: el modelo base Qwen3-32B rinde en generacion de codigo; el despliegue en hardware propio evita enviar prompts a API externas.
- Integracion con agentes de programacion: el card propone un flujo donde un agente ejecuta `tt-model pull` y `tt-model serve`; util para aprovisionamiento automatico de entornos.
- Evaluacion de hardware Tenstorrent: permite comparar el rendimiento real de Qwen3-32B en bfp4 frente a referencias en GPU con la misma tarea.
- Pruebas de razonamiento activado: con `enable_thinking: true` se puede medir latencia y calidad en tareas de razonamiento por pasos en el propio chip.
- Validacion de tool calling en local: el changelog confirma que las respuestas con etiquetas de herramientas se conservan, util para probar integraciones antes de produccion.
- Prototipado de asistentes de mesa de ayuda: el modelo mantiene conversacion multi-turno con plantilla de chat Qwen3 en un despliegue aislado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Hardware obligatorio: un chip Tenstorrent Blackhole; x86-64 Linux.
- Entorno: `install.sh` instala TT-NN 0.83.0 y SFPI 7.96.0.
- Plataformas referenciadas en tags: Blackhole, p150, quietbox2.
- VRAM: no aplica GPU; el modelo se ejecuta en el chip Blackhole con pesos bfp4.
- GPU consumer: no se ha documentado compatibilidad; el bundle es especifico de Tenstorrent.
- Despliegue: `tt-model pull Xylolabs/Qwen3-32B-tt-model --with-weights` y `tt-model serve ... --port 20000` mediante tt-model-manager.
- Validacion: `tt-model check --no-tools "What is 17 * 24?"`.
- Latencia y throughput: no disponibles; el card solo indica que se hace warmup de prefill y decode antes de admitir peticiones.
- Longitud de contexto: el launcher debe conservar el ajuste suministrado; no se especifica el valor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-32B-tt-model | 32B | No disponible | bfp4, Tenstorrent Blackhole | Apache-2.0 | HF, bundle tt-model |
| Qwen/Qwen3-32B | 32B | No disponible en esta ficha | safetensors, GPU o CPU | Apache-2.0 | Hugging Face |
| Xylolabs/Qwen3-32B-Tenstorrent-Tensix | 32B | No disponible | Pesos bfp4 (fuente del bundle) | No disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias
- El repositorio es especifico de Tenstorrent Blackhole: no es desplegable directamente en GPU NVIDIA o AMD con los comandos indicados.
- El modo thinking esta desactivado por defecto; si se necesita razonamiento explicito, hay que activarlo por peticion.
- No hay datos publicados de benchmarks ni de longitud de contexto en la ficha; conviene validar calidad y ventana antes de produccion.
- Riesgo de alucinacion propio de Qwen3-32B: el card no cita mitigaciones especificas del bundle.
- Idioma queda fuera de la informacion: no se enumeran idiomas efectivos aunque el base sea multilingue.
- Dependencias fijadas a commits concretos: reproducer requiere `install.sh`; actualizar TT-NN, SFPI o kernels puede romper el bundle.
- Changelog del 2026-12-27 recomienda volver a descargar el bundle para obtener mensajes de error claros y conservacion de etiquetas de herramientas.
- Licencia Apache-2.0 en pesos y codigo; los nombres Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc. Este proyecto no esta afiliado ni patrocinado por Tenstorrent.

## Enlaces
- Repositorio del modelo: https://huggingface.co/Xylolabs/Qwen3-32B-tt-model
- Pesos bfp4: https://huggingface.co/Xylolabs/Qwen3-32B-Tenstorrent-Tensix/tree/ac2c93de02e167128df2685a03c08358aad9bf30/bfp4-packed
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Proyecto tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
