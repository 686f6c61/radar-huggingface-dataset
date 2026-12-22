# tempssr0404/qwen4-ssr

## Resumen

qwen4-ssr es una distribucion empaquetada del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario tempssr0404 en Hugging Face. No es un modelo entrenado desde cero, sino una cuantizacion y un runtime especifico para Apple Silicon: incluye un binario (`qwen4-ssr`) que descarga los pesos, verifica checksums, arranca la inferencia y expone una API compatible con OpenAI en `http://127.0.0.1:8010/v1`, ademas de una interfaz de chat web y un modo de agente de programacion (`qwen4-ssr opencode`).

El modelo base es un MoE de Qwen con 35B de parametros totales y 3B activos por token (de ahi el sufijo A3B). El repo declara 56.376.690.560 parametros en los metadatos del Hub (56,4B), lo que sugiere pesos en precision superior a la del conteo nominal de 35B; el tamano del repositorio es de 38,2 GB. La propuesta diferencial es ejecutar el modelo en un Mac portatil con solo 18 GB de memoria unificada, manteniendo la mayoria de expertos en el SSD y leyendolos bajo demanda, con contexto de hasta 256K tokens y modo thinking activado.

Es relevante para desarrolladores que quieren inferencia local de un MoE grande en hardware Apple sin servidor, con una API estandar y un flujo de instalacion reproducible. La licencia es Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B) |
| Parametros totales | 35B nominales (56.376.690.560 segun metadatos del Hub) |
| Parametros activos | 3B (sufijo A3B) |
| Longitud de contexto | Hasta 256K tokens (segun la model card) |
| Tipos de cuantizacion | GGUF con imatrix; safetensors en el repo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos por token. La distribucion qwen4-ssr no aporta informacion sobre el entrenamiento del modelo base: no se detallan tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. Tampoco se documenta si el modelo base usa atencion lineal, decodificacion especulativa u otras innovaciones.

La innovacion tecnica de esta distribucion es el runtime: un unico ejecutable para macOS en Apple Silicon que gestiona la descarga (unos 38 GB), la verificacion de checksums integrados, la carga del modelo y la exposicion de una API compatible con OpenAI. El mecanismo clave es el offloading de expertos a SSD: como el modelo no cabe en 18 GB de memoria unificada, la mayoria de expertos permanece en disco y se lee a medida que los tokens los requieren. El binario escala automaticamente los ajustes de memoria en Macs no probados y lo indica al usuario. Incluye estadisticas en vivo de velocidad de escritura y lectura, tiempo hasta la primera palabra, memoria y temperatura.

## Capacidades

- Generacion de texto conversacional en modo chat, con thinking activado por defecto segun la model card.
- Razonamiento y matematicas: la model card reporta unos 110 tokens por segundo en codigo y matematicas en un M3 Pro de 18 GB.
- Generacion de codigo y uso como agente de programacion mediante el subcomando `qwen4-ssr opencode`.
- Contexto largo de hasta 256K tokens.
- API compatible con OpenAI en `http://127.0.0.1:8010/v1`, lo que permite conectar clientes y frameworks existentes.
- Interfaz web de chat en `http://127.0.0.1:8010`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente de programacion local en Mac: el subcomando `qwen4-ssr opencode` arranca un agente de codigo contra la API local, adecuado para desarrolladores que quieren autocompletado y refactorizacion sin enviar codigo a la nube.
- Chat privado con documentos largos: con hasta 256K tokens de contexto, el modelo puede analizar repositorios, informes o libros completos en local, manteniendo los datos en el equipo.
- Backend de aplicaciones con API OpenAI: al exponer un endpoint compatible, se pueden redirigir clientes que ya usan la API de OpenAI cambiando solo la URL base y la clave, sin reescribir integraciones.
- Prototipado de agentes multi-paso: el modo thinking y el contexto largo permiten cadenas de razonamiento extensas en pruebas de agentes antes de migrar a infraestructura de servidor.
- Evaluacion de modelos MoE en Apple Silicon: util para investigadores que quieren medir latencia, throughput y comportamiento del offloading a SSD en un M3 Pro u otros chips.
- Demostraciones offline: el binario descarga y verifica todo lo necesario, lo que facilita montar demos en portatiles sin conexion estable una vez descargados los 38 GB.
- Analisis de codigo y matematicas en local: la model card reporta el mejor rendimiento (unos 110 tokens por segundo) en tareas de codigo y matematicas, lo que lo hace adecuado para scripts de analisis repetitivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta cifras de rendimiento de inferencia en un MacBook Pro con M3 Pro y 18 GB de memoria, con thinking activado:

| Metrica | Valor |
|---|---|
| Throughput en codigo y matematicas | Aproximadamente 110 tokens/s |
| Throughput en respuestas largas abiertas | Aproximadamente 70 tokens/s |
| Tiempo hasta la primera palabra (prompt corto) | Aproximadamente 0,5 s |
| Hardware de prueba | MacBook Pro, M3 Pro, 18 GB |

## Requisitos de hardware

- Memoria: minimo 18 GB de memoria unificada en Apple Silicon; el modelo no cabe completo en 18 GB y la mayoria de expertos se leen desde el SSD.
- Disco: 50 GB libres necesarios para la descarga y ejecucion.
- Sistema operativo: macOS 26.4 o posterior, exclusivamente Apple Silicon.
- GPU: no aplica en el sentido tradicional; se ejecuta sobre la GPU integrada de los chips Apple. No hay soporte documentado para A100, H100 ni RTX.
- Compatibilidad con GPU de consumo: si, en chips Apple Silicon con 18 GB o mas; otros Macs "deberian funcionar pero no han sido probados" segun la model card, con escalado automatico de ajustes de memoria.
- Opciones de despliegue: binario propio `qwen4-ssr` con API compatible con OpenAI; el repo incluye GGUF con imatrix, por lo que en teoria podria usarse con llama.cpp u otros runners GGUF, aunque no se documenta en la model card.
- Latencia y throughput: aproximadamente 0,5 s hasta la primera palabra en prompt corto, 110 tokens/s en codigo y matematicas, 70 tokens/s en respuestas largas abiertas (M3 Pro, 18 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen4-ssr (esta ficha) | 35B totales, 3B activos | Hasta 256K | Apache 2.0 | Hugging Face, runtime propio para macOS |
| Qwen4-35B-A3B | 35B totales, 3B activos | No disponible | Apache 2.0 | Hugging Face (modelo base) |
| Alternativas de otros fabricantes | No disponible | No disponible | No disponible | No disponible |

La unica comparativa documentada es frente al modelo base Qwen4-35B-A3B, del que esta distribucion hereda arquitectura y licencia y al que anade el runtime para Apple Silicon y la cuantizacion GGUF con imatrix. No hay datos en la informacion proporcionada sobre otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Alcance de hardware muy restringido: solo Apple Silicon con macOS 26.4 o posterior y al menos 18 GB de memoria; no hay soporte para Linux, Windows ni GPUs NVIDIA.
- Rendimiento dependiente del SSD: al mantener los expertos en disco, la velocidad de lectura del almacenamiento condiciona el throughput; un SSD lento degradara la generacion.
- Solo probado en un M3 Pro de 18 GB; en otros Macs el comportamiento es estimado y el propio binario avisa de que escala ajustes desde la configuracion probada.
- Riesgo de alucinacion: no hay datos especificos del modelo base en la informacion proporcionada; como cualquier LLM, puede generar contenido incorrecto, especialmente en contextos muy largos.
- Idiomas soportados no documentados, por lo que no se puede garantizar calidad multilingue.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los componentes incluidos.
- El binario se descarga desde el repositorio y se ejecuta localmente; si se obtiene via navegador, macOS lo bloquea por cuarentena y requiere `xattr -d com.apple.quarantine qwen4-ssr`. La verificacion de checksums integrada mitiga el riesgo de manipulacion, pero el binario no esta firmado ni notarizado segun la model card.
- Repositorio con 0 descargas y 2 likes en el momento de la consulta: es una publicacion reciente y de un autor individual, sin historial de mantenimiento.
- El contexto de hasta 256K tokens no implica que la calidad se mantenga en toda la ventana; no hay evaluaciones publicadas al respecto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tempssr0404/qwen4-ssr
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Descarga directa del binario: https://huggingface.co/tempssr0404/qwen4-ssr/resolve/main/bin/qwen4-ssr
