# Xylolabs/MiniCPM5-1B-DX-M1

## Resumen
MiniCPM5-1B-DX-M1 es una cuantizacion especifica de MiniCPM5-1B (desarrollado por OpenBMB, con publicacion por parte de Xylolabs) empaquetada como grafos DXNN para la NPU DEEPX DX-M1, pensada para inferencia de un modelo de lenguaje de 1.000 millones de parametros directamente sobre hardware de borde. Xylolabs distribuye el modelo en dos precisiones de peso (W6 y W8) junto con 89 grafos de decodificacion y 96 grafos de prompt que procesan 16 tokens por llamada, consumiendo 1,11 GiB de memoria en la NPU.

El paquete no contiene pesos en formato estandar como safetensors o GGUF: la carga util son grafos precompilados y un directorio `pack/` con tokenizer y datos para el host. El host (CPU) ejecuta las partes no aceleradas, mientras que la NPU DX-M1 se encarga de la mayoria de las operaciones matriciales. Esta division arquitectonica es relevante porque convierte al modelo en un destino de despliegue cerrado para placas DX-M1 (M.2 o PCIe), no en un modelo portable entre frameworks.

La relevancia actual radica en la combinacion de un modelo base tiny (1B, licencia Apache 2.0) con un runtime de codigo abierto (`dx-open-runtime`) y firmware con soporte para drivers (`dxm1-open`). Es un caso temprano de cuantizacion orientada a NPUs de terceros no documentada por el fabricante, con metricas de fidelidad frente a PyTorch FP32 medidas sobre WikiText-2 y un conjunto de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base MiniCPM5-1B); empaquetado como grafos DXNN para NPU DX-M1 |
| Parametros totales | 1B (por el nombre y el modelo base; la model card no desglosa el recuento exacto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 posiciones segun la tabla RoPE; la ejecucion de referencia usa `--ctx 512` y `--ctx 1024` |
| Tipos de cuantizacion | W6 y W8 (grafos DXNN); pesos cuantizados para la NPU DX-M1 |
| Idiomas soportados | EN y KO segun la evaluacion de respuestas. El modelo base probablemente soporta mas, pero no se documenta en esta ficha |
| Licencia | Apache 2.0 (heredada de openbmb/MiniCPM5-1B) |
| Formato de pesos | Grafos DXNN (no safetensors ni GGUF). Directorios `pack/`, `graphs/`, `prefill_s16/` mas tokenizer.json |
| Tamano del repositorio | 3,7 GB |
| Tamano de depuracion | 2,1 GB (de ellos 0,8 GB en `pack/` para el host) |

## Arquitectura y entrenamiento
El modelo base es MiniCPM5-1B de OpenBMB, un transformer denso de 1.000 millones de parametros. En esta ficha no se distribuyen pesos originales ni se reproduce el entrenamiento; la ficha documenta el empaquetado de Xylolabs para DX-M1.

La parte tecnica especifica es la division de trabajo entre NPU y host. Los grafos DXNN contienen las operaciones que la NPU puede ejecutar con su DDR y su unidad de computo: se habla de 89 grafos de decodificacion y 96 grafos de prompt que leen 16 tokens por llamada. El host realiza la generacion de embeddings, las normalizaciones, la atencion completa, el muestreo y, de forma destacable, en la capa 4 (y en los grafos de prompt) los 8 inputs `down` mas grandes de cada token. Esta excepcion sobre la capa 4 y los mayores inputs `down` sugiere una tipica estrategia de cuantizacion mixta: las operaciones mas sensibles o de mayor magnitud se delegan al host (FP32) mientras el resto de proyecciones usan W6/W8. La model card no detalla el esquema exacto de cuantizacion ni si hay recalibracion tipo GPTQ, AWQ o SmoothQuant en el pipeline, mas alla del tag `w6`/`w8`.

## Capacidades
- Generacion de texto autoregresiva en ingles y coreano (segun los checks de 33 y 7 items).
- Razonamiento en dos modos: "thinking off" y "thinking on", con puntuacion de respuestas (22/33 y 4/7 respectivamente).
- Decodificacion codiciosa verificada (128 tokens en el benchmark de latencia).
- Atencion con memoria extendida: tabla RoPE de 8.192 posiciones, ejecucion verificada a 512 y 1.024 tokens de contexto.
- Integracion con runtime de codigo abierto `dx-open-runtime` (Rust) y driver `dxm1-open`.
- No se documentan tool calling, capacidades multilingues amplias, vision ni audio en la informacion disponible.

## Casos de uso
- Asistentes en dispositivo de borde: ejecucion de un 1B generativo en una placa M.2 DX-M1 de bajo consumo, util en kioscos, electrodomesticos o dispositivos industriales sin GPU.
- Clasificacion y etiquetado offline: respuestas cortas y deterministicas en modo decodificacion codiciosa (41 tok/s) para procesar lotes locales sin salida a internet.
- Dialogo corto controlado: contexto de hasta 1.024 tokens permite conversaciones multi-turno breves en habilidades de voz o mandos.
- Evaluacion comparativa de cuantizacion: el reparto de capas y las cifras KL permiten estudiar la perdida de calidad de W6/W8 frente a FP32 en un modelo tiny.
- Prototipos de investigacion en cuantizacion para NPUs no-CUDA: el repositorio y runtime permiten reproducir y modificar el pipeline de conversion y medicion.
- Base de generacion con thinking: los modos con y sin razonamiento permiten experimentar con prompts de razonamiento en un presupuesto de memoria muy ajustado (1,11 GiB de NPU).
- Inferencia local con requisitos de privacidad: al ejecutarse en placa local no se envia texto ni embeddings a un servicio externo.

## Benchmarks y rendimiento
Los datos proceden del benchmark en DX-M1 M.2 (PCIe 3.0 x4, firmware 2.8.1), Ryzen 5 9600X, `dxm1-open 3.2.3` y `dx_open_llm` v0.5.0. La prueba usa 128 tokens de prompt de WikiText-2, 128 tokens codiciosos con `--ctx 512` y mediana de 6 ejecuciones iniciadas a 48-49 C. La caceria de respuestas usa `--ctx 1024`.

| Metrica | Valor |
|---|---:|
| Decodificacion | 41,4 tok/s (24,1 ms/tok) |
| Primer token con prompt de 128 tokens | 396 ms |
| WikiText-2 KL / top-1 token a token (4.088 filas) | 0,0090 / 93,7 % |
| WikiText-2 KL / top-1 con grafos de prompt | 0,0060 / 94,9 % |
| Chat KL / top-1 token a token (301 filas) | 0,0204 / 92,7 % |
| Chat KL / top-1 con grafos de prompt | 0,0146 / 91,0 % |
| Check de respuestas, thinking off (33 items, EN/KO) | 22/33 (FP32: 20/33, uno perdido) |
| Check de respuestas, thinking on (7 items, EN/KO) | 4/7 (FP32: 4/7, ninguno perdido) |
| Memoria NPU | 1,11 GiB (185 grafos, carga en 0,8 s) |
| Descarga | 2,1 GB (de ellos 0,8 GB para el host `pack/`) |

No hay resultados MMLU, HumanEval, GSM8K ni benchmarks estandar de modelos en la informacion disponible; solo se presentan las metricas propias de fidelidad y latencia del empaquetado.

## Requisitos de hardware
- NPU DEEPX DX-M1 (PCIe, formato M.2 en la prueba publicada) con firmware 2.8.1; la memoria de NPU usada son 1,11 GiB para los 185 grafos cargados, con un tiempo de carga de 0,8 s.
- CPU host: Ryzen 5 9600X en las mediciones; el host ejecuta embeddings, normalizaciones, atencion, muestreo y, en la capa 4 y grafos de prompt, los 8 inputs `down` mayores de cada token.
- Sistema operativo: Linux con driver `dxm1-open`; el runtime `dx-open-runtime` se compila con Rust (`cargo build --release --locked`).
- GPU: no aplica, el empaquetado DXNN es especifico para DX-M1; no se documenta ejecucion en CUDA ni en GPUs de consumo.
- Despliegue: `dx_open_llm` de `dx-open-runtime` (v0.5.0) con los directorios `pack/`, `graphs/` y `prefill_s16/`; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia estimada: 24,1 ms por token en decodificacion, primer token en 396 ms con prompt de 128 tokens y `--ctx 512` en la prueba.
- Almacenamiento: descarga de 2,1 GB (repo 3,7 GB) y espacio libre para compilacion del runtime en `/tmp/dx-build`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | NPU objetivo | Licencia | Disponibilidad |
|---|---|---|---|---:|---|---|
| MiniCPM5-1B-DX-M1 | 1B | 8.192 posiciones (RoPE) | Grafos DXNN + pack para host | DEEPX DX-M1 | Apache 2.0 | Hugging Face, descarga 2,1 GB (repo 3,7 GB) |
| openbmb/MiniCPM5-1B (modelo base) | 1B | no disponible en la ficha | Pesos originales (no documentado en esta ficha) | CPU/GPU generica (no consta) | Apache 2.0 | Hugging Face |
| No se han encontrado modelos comparables con empaquetado DXNN para DX-M1 en la informacion disponible | | | | | | |

## Limitaciones y advertencias
- Empaquetado especifico de hardware: los grafos DXNN solo funcionan en DEEPX DX-M1 con firmware compatible (probado en 2.8.1) y driver `dxm1-open`; no es portable a CUDA, CPU o Apple Silicon.
- Los directorios `pack/`, `graphs/` y `prefill_s16/` deben usarse juntos; descargar solo una parte produce un paquete no funcional.
- Fidelidad degradada frente a FP32: KL de 0,0060 a 0,0204 y top-1 entre 91,0 % y 94,9 % segun prompt; en el check con thinking off se reporta una perdida de 1 respuesta (22/33 frente a 20/33 del FP32, mejor, pero con un item perdido). En thinking on no se pierde ninguna respuesta (4/7).
- La evaluacion de respuestas es muy reducida (33 y 7 items, EN/KO) y no sustituye una validacion de seguridad o tareas abiertas.
- Cubierto en contextos cortos en la prueba (512 y 1.024 tokens): no hay evidencia sobre comportamiento con prompts largos cerca del limite RoPE de 8.192 posiciones.
- Idiomas: solo se reportan EN y KO; no se documenta el rendimiento en castellano ni otros idiomas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: proyecto nuevo/experimental (creado el 14 de diciembre de 2026), sin validacion comunitaria.
- Licencia Apache 2.0 heredada, pero debe revisarse el archivo `NOTICE` del repo para atribuciones.
- Marca: proyecto comunitario no afiliado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de DEEPX.
- Al ejecutarse en hardware de borde con memoria de NPU de 1,11 GiB, no se pueden anadir muchos grafos extra ni contextos largos sin revalidar el uso de memoria.
- No hay datos de rendimiento de tool calling, agentes, multimodalidad ni codigo en la informacion disponible; no asumir esas capacidades por el nombre MiniCPM.

## Enlaces
- [Hugging Face - Xylolabs/MiniCPM5-1B-DX-M1](https://huggingface.co/Xylolabs/MiniCPM5-1B-DX-M1)
- [Modelo base - openbmb/MiniCPM5-1B (commit ac83f813ba7d)](https://huggingface.co/openbmb/MiniCPM5-1B/tree/ac83f813ba7da263c51a9f3ec37c2072597e54af)
- [dx-open-runtime](https://github.com/XylolabsInc/dx-open-runtime)
- [dx-open-driver (dxm1-open)](https://github.com/XylolabsInc/dx-open-driver)
- [tensix-bfp-gptq (assets y utilidades de Xylolabs)](https://github.com/XylolabsInc/tensix-bfp-gptq)
