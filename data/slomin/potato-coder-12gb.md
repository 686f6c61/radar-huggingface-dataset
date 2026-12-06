# Slomin/Potato-CODER-12GB

## Resumen

Potato-CODER-12GB es un paquete de despliegue (no un modelo reentrenado) publicado por el usuario Slomin que permite ejecutar un modelo de mezcla de expertos de aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos en una única GPU de 12 GB, manteniendo una ventana de contexto de 131.072 tokens, visión y tool calling activos. Los pesos proceden sin modificar de la cuantización UD-IQ3_XXS de peculiar-ragdoll sobre el modelo base ornith-ai/Ornith-1.5-35B-A3B, una arquitectura de tipo `qwen35moe` según los metadatos GGUF.

El valor del proyecto no está en los pesos sino en la receta de servicio: 26 de las capas de expertos se sirven desde RAM del sistema mediante `--n-cpu-moe 26`, la caché KV se mantiene en q8_0/q8_0, se reserva un presupuesto de razonamiento de 16.384 tokens con un mensaje de cierre, y se desactivan las penalizaciones de repetición por considerarlas contraproducentes en flujos agénticos. Con esa configuración el autor reporta un pico de 8.949 MiB de VRAM sobre un sobre de 11.836 MiB, dejando unos 2.886 MiB de margen con el proyector visual Q8_0 residente.

Es relevante ahora porque demuestra que un MoE de 35B con 131k de contexto puede entrar en tarjetas de consumo de gama media-alta (RTX 4070, RTX 3060 de 12 GB) sin runtime parcheado, usando llama.cpp upstream. El autor advierte además de un hallazgo contraintuitivo: con 22 capas descargadas a CPU el modelo falla la prueba de recuperación en profundidad de contexto, mientras que con 26 la supera, y los fallos observados no eran errores de memoria sino degradación de calidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), etiquetada `qwen35moe` en GGUF; base Ornith-1.5-35B-A3B |
| Parámetros totales | 34.660.610.688 (~35B) |
| Parámetros activos | ~3B (configuración 35B-A3B) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantización | UD-IQ3_XXS (~3,0 bits/peso, receta unsloth-dynamic con imatrix propia); caché KV q8_0/q8_0; proyector visual Q8_0 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal GGUF separado |
| Tamaño en disco | 12,3 GiB (modelo); repo completo 13,8 GB |
| RAM de sistema recomendada | 16 GB (el autor limitó el servidor a 10 GiB en sus pruebas) |
| Pipeline | image-text-to-text (visión) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, identificado en los metadatos GGUF como `qwen35moe`. El modelo base es ornith-ai/Ornith-1.5-35B-A3B, sobre el que peculiar-ragdoll produjo la cuantización UD-IQ3_XXS usando una imatrix propia; Slomin no ha reentrenado ni recuantizado nada, y afirma haber verificado que todos los tensores son byte-idénticos al origen, con solo los metadatos `general.*` reescritos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La innovación técnica destacable no está en el entrenamiento sino en la receta de inferencia: descarga selectiva de 26 capas de expertos a RAM del sistema, caché KV cuantizada a q8_0, atención con `-fa on`, batch de 512 y 2.048, `--no-context-shift`, plantilla de chat "Sharp" embebida en el GGUF activada con `--jinja`, y un presupuesto de razonamiento de 16.384 tokens acompañado de un mensaje de cierre que fuerza al modelo a concluir y escribir el código final. El autor señala que el presupuesto por sí solo trunca la cadena de pensamiento y que el mensaje es lo que la convierte en respuesta terminada.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think), con `reasoning_effort` aceptado por la plantilla y presupuesto de razonamiento configurable.
- Programación y trabajo agéntico sobre repositorios: el autor lo describe como el más fuerte de sus dos variantes en tareas multi-paso de repositorio.
- Tool calling / function calling verificado en esta configuración (llamada a herramienta en 2,7 s en RTX 3090).
- Capacidades de agente multi-paso, pensado para integrarse con OpenCode, Cline o mini-SWE-agent mediante API compatible con OpenAI.
- Visión: proyector Q8_0 residente en GPU, con capturas de pantalla y fotografías verificadas a profundidad completa de contexto.
- Contexto largo de 131.072 tokens en una sola ranura, con recuperación en profundidad validada según el autor.
- Multilingüe limitado a inglés y chino.

## Casos de uso

- Agente de código en local sobre repositorios medianos: con 131k de contexto puede cargar varios ficheros y el historial de una sesión de refactorización, y el tool calling verificado permite encadenar lecturas, ediciones y ejecuciones de tests desde OpenCode o Cline apuntando a `http://127.0.0.1:8080/v1`.
- Revisión de pull requests con capturas de interfaz: al aceptar entrada image-text-to-text, puede analizar simultáneamente el diff y una captura del fallo visual, algo útil en equipos de frontend.
- Automatización de tareas de mantenimiento en CI/CD: el servidor expone una API compatible con OpenAI, de modo que un job puede lanzar el modelo en una máquina con una RTX 4070 y generar parches o mensajes de commit sin depender de servicios externos.
- Asistente de depuración con contexto profundo: la ventana de 131k permite mantener trazas de error extensas, logs y el código relevante en una sola conversación; el autor validó explícitamente la recuperación de información a profundidad con 26 capas descargadas.
- Prototipado de agentes multi-paso en estaciones de trabajo con GPU de 12 GB: equipos que no pueden costear A100 o H100 pueden reproducir flujos agénticos completos con latencias de decodificación de decenas de tokens por segundo.
- Análisis de documentación técnica bilingüe inglés-chino: para equipos que trabajan con proveedores o bases de código de origen chino, el soporte nativo de ambos idiomas cubre lectura de documentación y generación de comentarios.
- Entornos con requisitos de privacidad: al ejecutarse íntegramente en local con licencia MIT, encaja en escenarios donde el código no puede salir de la red corporativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta métricas de servicio medidas en una RTX 3090 con una ranura y dentro del sobre de 12 GB:

| Métrica | Valor |
|---|---|
| Decodificación | 53 tok/s |
| Prefill a 60k de contexto | 744 tok/s |
| Tiempo de carga | 18 s |
| Turno con imagen | 4,9 s |
| Llamada a herramienta | 2,7 s |
| VRAM pico | 8.949 MiB de 11.836 MiB |
| Margen de VRAM | 2.886 MiB |

No se dispone de datos de MMLU, HumanEval, GSM8K ni de comparaciones numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada: pico de 8.949 MiB con contexto completo de 131k, caché KV q8_0 y proyector visual residente; sobre útil de 11.836 MiB en una tarjeta de 12 GB tras reservar 452 MiB para escritorio y driver.
- GPU objetivo: RTX 4070 y RTX 3060 de 12 GB según el autor; las pruebas de velocidad se hicieron en RTX 3090.
- RAM de sistema: 16 GB recomendados; el autor limitó el servidor a 10 GiB y se mantuvo dentro de ese límite.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB con 26 capas MoE descargadas a CPU. Si falla la asignación, el autor sugiere bajar `-c` a 114.688 y luego subir `--n-cpu-moe`.
- Despliegue: llama.cpp upstream sin parches; el autor publica binarios en github.com/potato-os/llama.cpp/releases con SASS para sm_75/80/86/89/120 más PTX genérico. En Windows requiere CUDA 12.4 (RTX 20xx-40xx) o 13.4 (RTX 50xx) y desactivar el fallback a memoria del sistema en el panel de NVIDIA.
- Throughput y latencia: 53 tok/s de decodificación y 744 tok/s de prefill a 60k en RTX 3090; carga en 18 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| Potato-CODER-12GB | ~35B totales, ~3B activos | 131.072 | UD-IQ3_XXS, 12,3 GiB | MIT | 26 capas MoE en RAM; visión y tools; 53 tok/s en RTX 3090 |
| Potato-CODER-12GB-Fast | ~35B totales, ~3B activos | 131.072 | no disponible | MIT | Mismo autor; ~2,4× más rápido, modelo completo en GPU, más débil en trabajo multi-paso de repositorio |
| Tiel-Coder-35B-A3B (peculiar-ragdoll) | ~35B totales, ~3B activos | no disponible | UD-IQ3_XXS y otras | no disponible en la información | Origen de los pesos y del proyector visual; sin la receta de despliegue para 12 GB |

No se dispone de datos de rendimiento comparativo en benchmarks frente a otras alternativas.

## Limitaciones y advertencias

- Idiomas: solo inglés y chino; no hay soporte declarado de castellano, por lo que la calidad en español no está garantizada.
- El modelo es una cuantización agresiva a ~3,0 bits por peso; cabe esperar degradación frente a los pesos en mayor precisión, aunque el autor no publica comparativas.
- Riesgo de alucinación: no se documenta ninguna evaluación específica; en tareas de código y agentes conviene verificar las salidas.
- La receta depende de parámetros concretos: con `--n-cpu-moe 22` el autor reporta fallo en la prueba de recuperación en profundidad de contexto. Acortar el contexto sin mantener el offload degrada la calidad.
- Las penalizaciones de repetición se desaconsejan explícitamente para uso agéntico; el autor argumenta que un agente repite rutas de fichero legítimamente.
- El presupuesto de razonamiento de 16.384 tokens trunca la cadena si no se acompaña del mensaje de cierre.
- En Windows, si no se desactiva el fallback a memoria del sistema, la generación puede caer a unos pocos tokens por segundo sin reportar error.
- Licencia MIT, que permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento en producción; se trata de una versión rc1.
- El rendimiento reportado se midió en RTX 3090 dentro del sobre de 12 GB; en tarjetas de gama inferior las cifras serán distintas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Slomin/Potato-CODER-12GB
- Variante rápida: https://huggingface.co/Slomin/Potato-CODER-12GB-Fast
- Cuantizaciones de origen: https://huggingface.co/peculiar-ragdoll/Tiel-Coder-35B-A3B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Binarios de llama.cpp del autor: https://github.com/potato-os/llama.cpp/releases
