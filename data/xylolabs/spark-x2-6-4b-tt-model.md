# Xylolabs/Spark-X2.6-4B-tt-model

## Resumen
Spark-X2.6-4B-tt-model es un paquete de despliegue para hardware Tenstorrent Blackhole que permite ejecutar el modelo XHToken/Spark-X2.6-4B (4.000 millones de parametros) sobre un chip Blackhole P150. Lo mantiene Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent, y se apoya en `tensix-runner`, `tensix-kernels` y `ttnn==0.83.0` para exponer un servidor HTTP compatible con la API de OpenAI.

El modelo subyacente es un modelo de generacion de texto de 4B con modo de razonamiento opcional (desactivado por defecto). La aportacion de este repositorio es la compilacion de pesos en formato bfp8 (8,91 GB) y la integracion con el gestor `tt-model-manager`, de forma que un usuario con una placa Blackhole P150 pueda lanzar inferencia con unos pocos comandos.

Es relevante porque demuestra una ruta de inferencia funcionando sobre aceleradores de tenstorrent fuera del ecosistema GPU habitual, con metricas medibles (TTFT de 125 ms, 47 tok/s a 1 usuario, ISL 512 / OSL 128) y soporte de tool calling. El bundle se actualizo el 27 de diciembre de 2026 con mejoras de manejo de resultados de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura interna detallada no disponible; derivada del modelo base XHToken/Spark-X2.6-4B) |
| Parametros totales | 4.000 millones (segun nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | `max_model_len = 4224` tokens en el servidor desplegado |
| Tipos de cuantizacion | bfp8 (Block Floating Point de 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y manifiesto; pesos bajo Apache-2.0 heredados de XHToken/Spark-X2.6-4B) |
| Formato de pesos | bfp8 en directorio `bfp8/`, 8,91 GB (checkpoint `8766860fe81b`); no safetensors ni GGUF en este paquete |

## Arquitectura y entrenamiento
El paquete no documenta la arquitectura interna del modelo base. Se sabe que es un transformer de 4.000 millones de parametros con un modo de razonamiento opcional activable mediante `chat_template_kwargs.enable_thinking` (la model card menciona etiquetas think). La inferencia se ejecuta con `tensix-runner` y `tensix-kernels` sobre `ttnn==0.83.0`, con las revisiones fijadas en `install.sh`.

Los pesos se cuantizan a bfp8 (Block Floating Point), un formato de 8 bits que reduce el peso a 8,91 GB, apto para caber en la memoria de un solo chip Blackhole P150. No se publican detalles sobre datos de entrenamiento, numero de tokens, composicion del dataset ni sobre fases de RLHF/DPO en la informacion disponible.

## Capacidades
- Generacion de texto en un servidor HTTP compatible con la API de OpenAI.
- Tool calling / function calling nativo: el paquete admite `tt-model check --tools` y, segun el changelog, devuelve resultados de herramientas en el formato propio del modelo y conserva las etiquetas de herramientas en las respuestas.
- Modo de razonamiento opcional activable por peticion (`enable_thinking`), desactivado por defecto.
- Diferenciacion de errores: rechaza peticiones mal formadas con mensajes claros.
- Concurrencia limitada: el servidor es de peticion unica (`max_num_seqs = 1`).
- Capacidades multilingues: no disponibles en la documentacion.
- Vision, audio o multimodal: no soportado (pipeline text-generation).

## Casos de uso
- Despliegue en placas Tenstorrent Blackhole P150: ejecutar inferencia de un modelo 4B en hardware especializado sin GPU, mediante `tt-model pull` y `tt-model serve`, algo util para pruebas academicas o entornos aislados donde no hay CUDA.
- Prototipos de agentes con tool calling: activar `tt-model check --tools` para validar el bucle de seleccion de funciones y verificacion de resultados en respuesta; el changelog documenta soporte explicito.
- Tareas de razonamiento con modo thinking: activar `enable_thinking` por peticion para obtener cadenas de razonamiento en problemas de logica o matematicas sencillos, dentro del limite de 4.224 tokens de contexto.
- Evaluacion comparativa de cuantizacion bfp8: comparar la fidelidad de las respuestas frente al modelo base original (siguiendo los KL divergence y answer-check accuracy enlazados en el modelo `Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix`).
- Automatizacion de pruebas de calidad en CI de modelos: el servidor HTTP unico permite scripts reproducibles para verificar que un cambio en `tensix-kernels` no degrada la generacion.
- Servidor de desarrollo personal: con 47 tok/s a un usuario y 125 ms de TTFT, el modelo queda dentro de un rango aceptable para asistencia en tiempo real de un unico operador, por ejemplo en un entorno de investigacion interna.

## Benchmarks y rendimiento

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 125,0 | 4.096,6 | 47,06 | 63,2 | 1,307 | 1 chip bfp8 (d4096: 45,09) |

Medido en QuietBox 2 (4 placas Blackhole p300c, TDP 180 W, `ttnn==0.83.0`). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- Chip Tenstorrent Blackhole P150 (1 unidad) como minimo.
- Sistema operativo Linux x86_64.
- Controlador TT-KMD >= 2.11.
- `tt-model-manager` instalado y SFPI 7.96.0 (que `install.sh` instala en el venv del bundle si falta).
- Entorno de referencia: QuietBox 2 con 4 placas Blackhole p300c (TDP 180 W) y CPU Ryzen 9 9950X (si bien el primer arranque compila kernels TT-NN; el siguiente tardo 48 s en 4 nucleos).
- No requiere GPU NVIDIA; no es aplicable VRAM/GGUF/llama.cpp/vLLM clasicos en este paquete, aunque se etiqueta con vllm por compatibilidad de formatos.
- Memoria: peso bfp8 de 8,91 GB, mas contexto; debe caber en la SRAM/DRAM disponible del chip Blackhole P150.
- Latencia observada: TTFT 125 ms con ISL 512; 47,06 tok/s de generacion; 63,2 W y 1,307 J por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| Xylolabs/Spark-X2.6-4B-tt-model | 4B | 4.224 | Apache-2.0 | Hugging Face (bundle bfp8) | Despliegue especifico para Blackhole P150 |
| XHToken/Spark-X2.6-4B | 4B | no disponible | Apache-2.0 | Hugging Face | Modelo base original, puede ejecutarse en GPU convencionales |
| Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix | 4B | no disponible | Apache-2.0 | Hugging Face | Contiene pesos bfp8 y metricas KL |

No se dispone de datos publicos sobre modelos de 4B comparables con rendimiento medido en esta ficha, por lo que la comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias
- Servidor pensado para peticion unica (`max_num_seqs = 1`), por lo que no escala a carga multiusuario concurrente.
- Ventana de contexto efectiva restringida a `max_model_len = 4224` tokens, suficiente para tareas cortas pero no para documentos extensos.
- La primera ejecucion compila los kernels TT-NN; la puesta en marcha inicial puede tardar varios minutos.
- Requiere hardware Tenstorrent Blackhole P150 especifico y Linux x86_64 con TT-KMD >= 2.11; no hay soporte documentado para otras GPU o sistemas operativos.
- Las etiquetas think y el modo razonamiento estan desactivados por defecto; si el solicitante no pasa `enable_thinking`, no se obtiene cadena de razonamiento.
- Riesgo de alucinacion y sesgos: no evaluado ni documentado en la card; el modelo base pesa 4B parametros, lo que habitualmente implica mayor propension a errores factuales que modelos mas grandes.
- Idiomas y sesgos culturales: no disponibles, por lo que debe validarse el comportamiento en castellano antes de uso en produccion.
- Aviso de marca: proyecto comunitario de Xylolabs, no afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas suyas.
- Descargas y validacion en el momento de la consulta: 0 descargas y 0 likes, por lo que no hay evidencia publica de uso en produccion; conviene auditar el bundle antes de desplegarlo en entornos criticos.

## Enlaces
- Hugging Face del paquete: https://huggingface.co/Xylolabs/Spark-X2.6-4B-tt-model
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Pesos y metricas: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix
- `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Repo de cuantizacion (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- `tt-model-manager`: https://github.com/tenstorrent/tt-model-manager
