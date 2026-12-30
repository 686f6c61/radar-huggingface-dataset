# Xylolabs/Mistral-7B-Instruct-v0.3-tt-model

## Resumen
Xylolabs/Mistral-7B-Instruct-v0.3-tt-model es un bundle de despliegue creado por Xylolabs para ejecutar el modelo Mistral-7B-Instruct-v0.3 de Mistral AI sobre un chip Blackhole de Tenstorrent. No es un modelo entrenado desde cero: es una distribucion optimizada que incluye pesos en formato bfp8, codigo de servicio, kernels de TT-NN y configuracion lista para lanzar un servidor de generacion de texto compatible con la API de chat de OpenAI.

El paquete resuelve el problema de llevar un modelo de 7.000 millones de parametros a hardware de aceleracion tensorial no convencional (arquitectura Tensix de Tenstorrent) con un flujo de instalacion reproducible, gerenciado por la herramienta tt-model. Utiliza el checkpoint base Mistral-7B-Instruct-v0.3 y su plantilla de instrucciones original, con una ventana de contexto de 32.000 tokens.

Es relevante ahora porque demuestra la portabilidad de LLM abiertos a accelerators alternativos a GPU, con una licencia permisiva (Apache-2.0), y porque ofrece una ruta de ejecucion en un solo chip Blackhole con pesos cuantizados en bfp8 (formato de 8 bits con bloque de punto flotante propio de Tenstorrent) y kernels compilados para TT-NN 0.83.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mistral-7B (modelo base: mistralai/Mistral-7B-Instruct-v0.3) |
| Parametros totales | 7B (heredados del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | bfp8 (bfp8-packed, formato de Tenstorrent) |
| Idiomas soportados | No disponible (no especificado en la model card) |
| Licencia | Apache-2.0 (bundle y pesos) |
| Formato de pesos | bfp8-packed (bundle para tt-model) |

## Arquitectura y entrenamiento
El modelo subyacente es Mistral-7B-Instruct-v0.3, un transformer denso de 7.000 millones de parametros con atencion de ventana deslizante y 32.000 tokens de contexto, ajustado por Mistral AI para instrucciones. La model card de este bundle no documenta el entrenamiento del modelo base (datos, tokens, tecnicas de ajuste como RLHF o DPO); solo indica que deriva de mistralai/Mistral-7B-Instruct-v0.3.

La innovacion tecnica de este paquete es de despliegue: incluye pesos cuantizados en bfp8-packed, un importador que genera el formato de tensor de Tenstorrent, y kernels TT-NN/SFPI compilados. La primera ejecucion compila los kernels de TT-NN; las ejecuciones posteriores reutilizan la cache. El launcher usa tensix-runner y tensix-kernels, con commits fijados en install.sh, y el servidor formatea los mensajes de chat de OpenAI con la plantilla de Mistral del checkpoint.

## Capacidades
- Generacion de texto autoregresiva con plantilla de chat de Mistral (mistral-instruct).
- Servidor compatible con la API de chat de OpenAI (formatos de mensajes de chat).
- Tool calling / function calling, con tipado de argumentos (segun el changelog: "Tool calls keep argument types").
- Streaming de respuestas que preserva listas y oculta las cadenas de parada.
- Ejecucion en un solo chip Blackhole de Tenstorrent.
- Aviso de puerto ocupado antes de cargar el modelo.
- Pin de pesos especifico (bfp8-packed en commit b664fed664e1) para reproducibilidad.
- No incluye vision, audio ni modo de razonamiento explicito (no documentado).

## Casos de uso
- Inferencia local en hardware Tenstorrent: desplegar Mistral-7B-Instruct-v0.3 en un unico chip Blackhole mediante tt-model, evitando GPU NVIDIA; util para laboratorios de investigacion con hardware Tenstorrent o entornos on-premise.
- Backend de chatbot con API OpenAI-like: el servidor formatea mensajes de chat y permite integrar el modelo en aplicaciones existentes que usan la API de OpenAI sin cambiar el cliente.
- Generacion de codigo asistida en pipelines: el soporte de tool calling con tipos de argumentos permite encadenar el modelo con herramientas de ejecucion controlada, aunque con generacion secuencial (una a la vez).
- Automatizacion de flujos multi-turno con ventana de 32.000 tokens: adecuado para sesiones largas de soporte o analisis documental en una sola Blackwell.
- Experimentacion academica con accelerators emergentes: comparar rendimiento y accuracy de Mistral-7B en bfp8 frente a cuantizaciones GGUF/AWQ sobre GPU, gracias a la reproducibilidad del pin de pesos y commits de kernels.
- Evaluacion de tool use y agentes: el changelog indica mejoras en la preservacion de tipos de argumentos y streaming, lo que facilita probar agentes de un paso en entornos controlados.
- Entornos air-gapped: instalacion via install.sh + tt-model pull con pesos incluidos, sin dependencia de servicios en linea una vez descargado el bundle.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Plataforma: chip Tenstorrent Blackhole (single chip), sistema x86-64 Linux.
- Software: TT-NN 0.83.0 y SFPI 7.96.0 (instalados por install.sh).
- VRAM/memoria: no disponible (no se especifica en la model card).
- Rendimiento temporal documentado: primera ejecucion compila kernels; el segundo lanzamiento tardo 87 segundos en 4 nucleos de un Ryzen 9 9950X (datos de la model card).
- Throughput: generacion secuencial, el servidor maneja una generacion a la vez (no disponible la cifra de tokens/s).
- No aplica GPU NVIDIA/A100/H100/RTX 4090: el bundle esta orientado a TT-NN/Blackhole; para GPU se usaria directamente mistralai/Mistral-7B-Instruct-v0.3.
- Opciones de despliegue: tt-model-manager (`tt-model pull`, `tt-model serve --port 20000`, `tt-model check`), tensix-runner y tensix-kernels.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma | Rendimiento documentado |
|---|---|---|---|---|---|
| Xylolabs/Mistral-7B-Instruct-v0.3-tt-model | 7B | 32.000 | Apache-2.0 | Blackhole (TT-NN) | No disponible |
| mistralai/Mistral-7B-Instruct-v0.3 (base) | 7B | 32.000 | Apache-2.0 | GPU (CUDA) / CPU | No citado en la informacion |
| Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix | 7B | 32.000 | Apache-2.0 (no especificado en la informacion) | Tenstorrent (Tensix) | No disponible |
| Mistral-7B-Instruct en GGUF (llama.cpp) | 7B | 32.000 | Apache-2.0 | CPU/GPU | No disponible |

La comparativa se limita a los datos citados; no hay numeros de benchmarks para la variante TT-model.

## Limitaciones y advertencias
- Generacion secuencial: el servidor atiende una generacion a la vez, lo que limita concurrencia y throughput en produccion.
- Dependencia de hardware y stack especificos: requiere chip Blackhole, TT-NN 0.83.0, SFPI 7.96.0 y Linux x86-64; no es un modelo para GPU convencional.
- Cuantizacion bfp8: la perdida de precision frente a FP16 no se cuantifica en la model card; hay que validar accuracy en la tarea concreta.
- No hay datos sobre sesgos, idiomas soportados ni alucinacion; el modelo hereda las limitaciones de Mistral-7B-Instruct-v0.3, no documentadas en el bundle.
- Proyecto comunitario independiente: no afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas.
- Primera ejecucion lenta por compilacion de kernels TT-NN (el segundo lanzamiento tardo 87 s en 4 nucleos de Ryzen 9 9950X).
- Licencia Apache-2.0 para codigo y pesos, segun la model card; verificar terminos del modelo base Mistral con atencion (Mistral 7B-Instruct v0.3 esta bajo Apache-2.0).
- No se especifica soporte de multi-GPU ni escalado; el bundle apunta a un solo chip.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-tt-model
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Pesos Tenstorrent/Tensix: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix/tree/b664fed664e181bb77927cdf6782918b6cdfd73c/bfp8-packed
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/mistral-7b-instruct-v0.3-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq (assets/logotipo): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
