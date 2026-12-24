# Renesas/ARWKV-R1-1.5B-GGUF

## Resumen
ARWKV-R1-1.5B-GGUF es la variante convertida a GGUF del modelo ARWKV-R1-1B5 de RWKV-Red-Team, publicada por Renesas como referencia optimizada para ejecutarse en la NPU NPX6 del SoC R-Car X5H. El repositorio no contiene pesos: enlaza el fichero GGUF FP16 publicado por mradermacher en el commit exacto con el que se hicieron las mediciones, y proporciona el SDK NPX_Toolkit (construido sobre llama.cpp con backend de NPU) para desplegarlo en el hardware.

El modelo pertenece a la familia RWKV (arquitecturas recurrentes alternativas a los transformers), con aproximadamente 1.500 millones de parametros segun el nombre del repositorio, y resuelve el caso de uso de inferencia de texto en dispositivos empotrados de grado automocion. Su relevancia radica en que demuestra la ejecucion de un LLM en NPU con cuantizacion en tiempo de carga (W8A8) y cifras medidas de rendimiento y fidelidad numerica frente a una ejecucion CPU en F32.

La ficha debe leerse como una ficha de despliegue de hardware mas que como una ficha de modelo: la informacion disponible se centra en el rendimiento en R-Car X5H y en el procedimiento de ejecucion, no en el entrenamiento ni en los benchmarks academicos del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-Red-Team/ARWKV-R1-1B5 (familia RWKV; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 1.500 millones (segun el nombre del repositorio; no detallado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens en los comandos de ejemplo de NPX_Toolkit (`-c 4096`); maximo soportado no disponible |
| Tipos de cuantizacion | FP16 (GGUF) y W8A8 (cuantizacion aplicada por NPX_Toolkit al cargar con `NPX_W8A8=1`); otras cuantizaciones no listadas en este repositorio |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo upstream RWKV-Red-Team/ARWKV-R1-1B5) |
| Formato de pesos | GGUF (FP16); el repositorio no aloja pesos |

## Arquitectura y entrenamiento
El repositorio corresponde a un modelo de la familia RWKV publicada por RWKV-Red-Team con identificador ARWKV-R1-1B5. La model card de este repositorio no describe la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. Tampoco detalla innovaciones tecnicas del modelo base.

La contribucion tecnica documentada en este repositorio es de despliegue: NPX_Toolkit es llama.cpp con un backend de NPU, y ofrece una unica interfaz para todos los modelos soportados (llama-cli, llama-server con API compatible con OpenAI, llama-bench). El flujo de trabajo incluye soporte para memoria NPU configurable (`NPX_MEMORY_MB=18432`), flash attention activada (`-fa on`), desactivacion de KV cache en la NPU (`-nkvo`), `--no-mmap` y cuantizacion W8A8 aplicada en tiempo de carga. Se incluye verificacion SHA-256 del fichero GGUF y del paquete del SDK.

## Capacidades
- Generacion de texto autoregresiva mediante llama.cpp con backend de NPU.
- Servidor con API compatible con OpenAI a traves de `start-llama-server.sh`, apto para integrarse en aplicaciones existentes.
- Ejecucion local en SoC automocion R-Car X5H (NPU NPX6, 12 nucleos a 1066 MHz), sin GPU dedicada.
- Dos modos de precision seleccionables: FP16 y W8A8, con distinto equilibrio entre velocidad y fidelidad.
- Contexto de trabajo de hasta 4096 tokens en los ejemplos suministrados; las pruebas de prefill y decode llegan a 2048 tokens en cache.
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes o multilingues no documentadas en la informacion proporcionada.

## Casos de uso
- Inferencia local en plataformas automocion: el modelo se ejecuta en la NPU NPX6 del R-Car X5H con 12,7 tok/s en decode FP16 y 17,1 tok/s en W8A8, lo que permite integrar generacion de texto en la propia ECU sin depender de la nube.
- Asistentes de voz o texto dentro del vehiculo para respuestas acotadas: con 167-172 tok/s de prefill en prompts de 512 tokens, la latencia de procesamiento del prompt es moderada y adecuada para respuestas cortas con prompts locales.
- Clasificacion y extraccion de informacion en el borde: tareas de resumen o etiquetado sobre textos cortos que no requieren el contexto largo de modelos mas grandes y que se benefician de la cuantizacion W8A8.
- Prototipado de servicios LLM con API compatible con OpenAI: `llama-server` expone un endpoint compatible que permite apuntar clientes existentes al dispositivo sin reescribir codigo, util para demos y validaciones de integracion.
- Validacion de precision numerica frente a CPU: la model card proporciona KL divergence (0,0016 en FP16 y 0,0076 en W8A8) contra una ejecucion CPU F32, util para equipos que necesitan justificar la cuantizacion ante requisitos de calidad.
- Benchmarking y caracterizacion de la NPU en pipelines internos: `llama-bench` con prefill de 512 tokens y decode de 64, con y sin cache de 2048 tokens, permite comparar configuraciones (FP16 frente a W8A8) en el mismo hardware.
- Despliegue en entornos con requisitos de soberania de datos: al ejecutarse en un SoC local con pesos GGUF y SDK extraido de un portal seguro de Renesas, los datos no salen del dispositivo.

## Benchmarks y rendimiento
Datos medidos por el autor en una instancia de NPU NPX6 (12 nucleos, 1066 MHz), batch 1, con NPX_Toolkit 1.0-rc5:

| Precision | Decode (tok/s) | Prefill 512 tokens (tok/s) | Decode con 2048 en cache (tok/s) | Prefill con 2048 en cache (tok/s) | KL vs CPU F32 | Same top token |
|---|---:|---:|---:|---:|---:|---:|
| FP16 | 12,7 | 167 | 12,6 | 168 | 0,0016 | 99,0 % |
| W8A8 | 17,1 | 172 | 17,1 | 174 | 0,0076 | 96,3 % |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- NPU objetivo: NPX6 integrada en el Renesas R-Car X5H, 12 nucleos a 1066 MHz; memoria NPU configurable (en los ejemplos se reservan 18432 MB).
- Sistema operativo de referencia: xOS v4.32, con el driver de la NPU cargado.
- SDK necesario: NPX_Toolkit 1.0-rc5 (`npx-llm-b001-1.0-rc5.tgz`), distribuido a traves del portal seguro de Renesas con login myRenesas; no es un binario publico abierto.
- El repositorio no incluye instrucciones para ejecucion en GPU consumer; no se dispone de estimaciones de VRAM para A100, H100, RTX 4090 o GPUs consumer en la informacion proporcionada.
- Opciones de despliegue documentadas: `llama-cli`, `llama-server` (API compatible con OpenAI) y `llama-bench`, todas a traves de los scripts `start-llama-*.sh` de NPX_Toolkit.
- Throughput y latencia medidos: los de la tabla anterior; con 2048 tokens ya en cache las cifras de decode son practicamente identicas (12,6 tok/s FP16, 17,1 tok/s W8A8), lo que sugiere coste de atencion bajo en este rango de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Renesas/ARWKV-R1-1.5B-GGUF | ~1.500 M | 4096 en ejemplos | 12,7 tok/s FP16 y 17,1 tok/s W8A8 en NPU NPX6 | Apache 2.0 | GGUF publico (mradermacher); SDK bajo portal seguro |
| RWKV-Red-Team/ARWKV-R1-1B5 (upstream) | ~1.500 M | no disponible | no disponible en la informacion proporcionada | Apache 2.0 | Publico en Hugging Face |
| Otros modelos GGUF de ~1-2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos que permitan una comparativa cuantitativa con alternativas; Renesas ofrece un cuadro comparativo en su AI Dashboard, que no se ha consultado para esta ficha.

## Limitaciones y advertencias
- El repositorio no contiene pesos: la ejecucion depende de descargar un fichero GGUF de un tercero (mradermacher) y verificar su SHA-256; el commit validado es `9706ca4`.
- El SDK NPX_Toolkit es software en release candidate (1.0-rc5) y se distribuye por un portal seguro con autenticacion, lo que limita la reproducibilidad publica.
- Solo se documentan pruebas en R-Car X5H con xOS v4.32; no hay datos de portabilidad a otras plataformas.
- W8A8 introduce degradacion medible: KL divergence de 0,0076 frente a 0,0016 en FP16 y coincidencia de top token del 96,3 % frente al 99,0 %, por lo que tareas sensibles a precision deberian usar FP16.
- No hay informacion sobre idiomas soportados; no debe asumirse un buen rendimiento en castellano.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo; en produccion habria que acotar el ambito de las respuestas.
- Licencia Apache 2.0 heredada del modelo upstream: permite uso comercial con atribucion y sin garantia; verificar el cumplimiento de los terminos del portal de Renesas para el SDK, que no se detallan aqui.
- El identificador del repositorio menciona "1.5B" mientras que el modelo base se llama "1B5"; la cifra exacta de parametros no se detalla.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Renesas/ARWKV-R1-1.5B-GGUF
- Modelo upstream: https://huggingface.co/RWKV-Red-Team/ARWKV-R1-1B5
- GGUF FP16 de mradermacher (commit validado): https://huggingface.co/mradermacher/ARWKV-R1-1B5-GGUF/blob/9706ca4524ed41829db4eaa2cc294cfe4c24bb4e/ARWKV-R1-1B5.f16.gguf
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal de descarga del SDK (requiere myRenesas): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
