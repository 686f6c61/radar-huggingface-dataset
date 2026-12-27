# Xylolabs/MiniCPM5-1B-DEEPX

## Resumen

MiniCPM5-1B-DEEPX es una distribucion cuantizada del modelo abierto openbmb/MiniCPM5-1B (commit `ac83f813ba7d`), publicada por Xylolabs el 14 de diciembre de 2026, orientada a ejecutar inferencia sobre la NPU DEEPX DX-M1 mediante el runtime abierto `dx-open-runtime`. No es un modelo entrenado desde cero: es un empaquetado de grafos DXNN de 6 y 8 bits acompanado del material necesario para ejecutarlo (tokenizador, pesos de host y grafo de atencion), pensado para despliegue en el borde.

El paquete contiene 89 grafos de decodificacion y 96 grafos de prompt que procesan 16 tokens por llamada; el host se encarga de embeddings, normalizaciones, atencion, muestreo y, en la capa 4 y en los grafos de prompt, de los 8 mayores valores de entrada de las proyecciones `down` de cada token. Lo relevante es que consigue 41,4 tok/s de decodificacion (24,1 ms/token) con 1,11 GiB de memoria en la NPU y una primera respuesta en 396 ms para un prompt de 128 tokens, con una perdida de fidelidad muy contenida frente al modelo en FP32 (KL de 0,0090 en WikiText-2 token a token y 0,0060 usando grafos de prompt).

El repositorio ocupa 2,1 GB, de los cuales 0,8 GB corresponden al material de host (`pack/`). La licencia heredada es Apache 2.0, lo que permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia MiniCPM5 (modelo base openbmb/MiniCPM5-1B, commit `ac83f813ba7d`), empaquetado como grafos DXNN para NPU DEEPX DX-M1 |
| Parametros totales | 1B (segun la denominacion del modelo base; no se detalla desglose) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | Tabla RoPE de 8.192 posiciones; ejemplo de ejecucion con `--ctx 1024` |
| Tipos de cuantizacion | W6 y W8 (grafos DXNN de 6 y 8 bits; el W8 se aplica a una porcion de las entradas `down` que ejecuta el host) |
| Idiomas soportados | no disponible (las pruebas de respuesta mencionan ingles y coreano: EN/KO) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (`graphs/`, `prefill_s16/`) mas `pack/` de host con `tokenizer.json`; no son safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del MiniCPM5-1B de OpenBMB, un transformer denso de aproximadamente 1.000 millones de parametros con tabla RoPE de 8.192 posiciones. Xylolabs no entrena el modelo: lo compila para el formato DXNN de la NPU DX-M1 y reparte la carga de computo entre dispositivo y host. La NPU ejecuta las matrices compiladas de las capas y el host ejecuta embeddings, normalizacion, atencion completa, muestreo, y ademas los 8 mayores valores de entrada de las proyecciones `down` por token en la capa 4 y en los grafos de prompt, lo que permite mantener precision en los elementos de mayor magnitud sin salir del presupuesto de memoria de la NPU.

Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO) no se detallan en la informacion proporcionada y se remiten a la model card original de OpenBMB. Lo especifico de esta distribucion es la cuantizacion: los grafos se generan con el proyecto `tensix-bfp-gptq` de Xylolabs, y el changelog del 24 de diciembre de 2026 documenta una revision en la que se reemplazaron 187 archivos, bajando la KL frente al FP32 en WikiText-2 de 0,0865 a 0,0090 y el tiempo de decodificacion de 22,7 a 24,1 ms/token. El grafo de prompt procesa 16 tokens por llamada, lo que reduce el coste fijo por prompt.

## Capacidades

- Generacion de texto autoregresiva con decodificacion en streaming (41,4 tok/s en DX-M1 M.2).
- Prompt processing por grafos de 16 tokens, con primera token en 396 ms para 128 tokens.
- Capacidad multilingue, al menos ingles y coreano, verificada en las pruebas de respuesta del propio paquete.
- Capacidad de razonamiento con modo thinking activado o desactivado (se evaluan ambos: 22/33 con thinking off y 4/7 con thinking on en las pruebas EN/KO).
- Ejecucion completamente local en NPU de borde, sin llamadas a servicios externos.
- Ruta de despliegue reproducible con `dx-open-runtime` (Rust) sobre Linux con `dxm1-open`.
- No se documenta soporte de tool calling, function calling, vision, audio ni orquestacion multi-agente en la informacion disponible.

## Casos de uso

- Asistentes de texto en dispositivo de borde: el modelo cabe en 1,11 GiB de memoria de NPU y da 41,4 tok/s, suficiente para un asistente conversacional en hardware empotrado sin conexion a la nube.
- Autocompletado y correccion en aplicaciones de escritorio o embebidas: con una primera respuesta de 396 ms y un tokenizador de 0,8 GB en el host, se puede integrar en editores de texto, terminales o interfaces industriales que requieran baja latencia interactiva.
- Procesamiento local de informacion sensible: al ejecutarse integramente en una NPU, evita enviar prompts a servidores externos en escenarios de salud, legal o industrial donde los datos no pueden salir del equipo.
- Clasificacion y extraccion sobre lotes de texto corto: los grafos de prompt de 16 tokens permiten procesar documentos fragmentados con throughput razonable usando el runtime `dx_open_llm` en modo `--prefill`.
- Generacion en sistemas con GPU inexistente o descartada: el paquete esta disenado para DX-M1, por lo que encaja en equipos industriales con esa NPU instalada (M.2 PCIe 3.0 x4) donde no hay margen para una GPU de escritorio.
- Prototipos de investigacion en precision mixta: las metricas KL y top-1 frente a FP32 publicadas permiten usar el paquete como referencia de cuantizacion W6/W8 en NPU, con o sin modo thinking.
- Aplicaciones en coreano e ingles: las pruebas de respuesta EN/KO respaldan su uso en tareas de generacion para usuarios de esos dos idiomas.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos sobre una DX-M1 en formato M.2 con PCIe 3.0 x4:

| Metrica | Valor |
|---|---|
| Decodificacion | 41,4 tok/s (24,1 ms/token) |
| Primera token con prompt de 128 tokens | 396 ms |
| WikiText-2 KL / top-1, token a token (4.088 filas) | 0,0090 / 93,7 % |
| WikiText-2 KL / top-1, grafos de prompt | 0,0060 / 94,9 % |
| Chat KL / top-1, token a token (301 filas) | 0,0204 / 92,7 % |
| Chat KL / top-1, grafos de prompt | 0,0146 / 91,0 % |
| Comprobacion de respuestas, thinking off (33 items, EN/KO) | 22/33 (FP32: 20/33, una perdida) |
| Comprobacion de respuestas, thinking on (7 items, EN/KO) | 4/7 (FP32: 4/7, ninguna perdida) |
| Memoria de la NPU | 1,11 GiB (185 grafos, 0,8 s de carga) |
| Descarga | 2,1 GB totales, de ellos 0,8 GB para el host (`pack/`) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras tareas estandar en la informacion disponible.

## Requisitos de hardware

- NPU destino: DEEPX DX-M1, con driver `dxm1-open` sobre Linux y runtime `dx-open-runtime` v0.5.0 (construido desde Rust con `cargo build --release --locked`).
- Memoria de NPU: 1,11 GiB para los 185 grafos cargados (0,8 s de carga inicial).
- Almacenamiento y memoria de host: 2,1 GB de descarga total; 0,8 GB corresponden a `pack/` (tokenizador y pesos de host), que se usan para embeddings, atencion, muestreo y las entradas `down` de la capa 4.
- GPU: no se utiliza GPU; el despliegue esta pensado para el modulo DX-M1 con interconexion PCIe 3.0 x4. No hay soporte documentado para A100, H100, RTX 4090 ni otras tarjetas graficas.
- Cabe en hardware de borde con NPU DX-M1, no en consumer GPU convencional (no aplica, al no haber soporte de CUDA).
- Opciones de despliegue: `dx_open_llm` de dx-open-runtime (`--prefill`, `--fast`, `--fast-math`, `--threads`, `--spin-us`, `--ctx`, `--max-new`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 24,1 ms por token en decodificacion y 396 ms hasta la primera token con 128 tokens de prompt, en DX-M1 M.2 PCIe 3.0 x4; el preprocesado de prompt usa grafos de 16 tokens por llamada.
- El ejemplo de ejecucion propone `--ctx 1024`, `--threads 6` y `--spin-us 2000`, con una tabla RoPE de hasta 8.192 posiciones disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Rendimiento | Licencia |
|---|---|---|---|---|---|
| MiniCPM5-1B-DEEPX (este) | 1B | RoPE hasta 8.192 posiciones | Grafos DXNN W6/W8 para NPU DX-M1 | 41,4 tok/s; KL WikiText-2 0,0090 frente a FP32 | Apache 2.0 |
| openbmb/MiniCPM5-1B | 1B | no disponible en la informacion | Pesos originales, ejecucion en GPU/CPU | Referencia FP32 usada en las comparativas del paquete (respuestas 20/33 y 4/7 en las pruebas EN/KO) | Apache 2.0 |
| Otras cuantizaciones de 1B para NPU/CPU | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de benchmarks comparativos con otros modelos de 1B en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a la ausencia de alternativas verificables para la NPU DX-M1.

## Limitaciones y advertencias

- No es un modelo original: hereda los sesgos y limitaciones del MiniCPM5-1B de OpenBMB, que no se detallan en la ficha.
- La cuantizacion W6/W8 introduce una perdida medible frente a FP32: KL de 0,0090 en WikiText-2 token a token y 0,0204 en chat, con top-1 de 93,7 % y 92,7 % respectivamente. En tareas sensibles puede degradar la calidad.
- El ejemplo de ejecucion limita la ventana practica a `--ctx 1024`, aunque la tabla RoPE cubra 8.192 posiciones; no se documenta el comportamiento en contextos muy largos.
- El repositorio es de 2,1 GB, con 0,8 GB de material de host obligatorio; no es un simple fichero de pesos.
- Dependencia fuerte de la plataforma: requiere Linux, driver `dxm1-open` y `dx-open-runtime` v0.5.0 compilado con Rust. No hay soporte documentado para GPU, macOS ni Windows.
- La cuantizacion se aplica de forma asimetrica entre NPU y host (la atencion y las proyecciones `down` de mayor magnitud de la capa 4 corren en host), por lo que las cifras de latencia y memoria dependen del reparto descrito y no son extrapolables a otros entornos.
- El proyecto es de comunidad e independiente; no esta afiliado, respaldado ni patrocinado por DEEPX Co., Ltd. DEEPX y DX-M1 son marcas registradas de esa compania.
- El changelog indica reemplazos de 187 archivos el 24 de diciembre de 2026; conviene descargar de nuevo el paquete en un directorio vacio si se tenia una copia anterior.
- La licencia Apache 2.0 permite uso comercial con atribucion, pero las condiciones adicionales de `NOTICE` deben revisarse antes de redistribuir.
- No se documentan capacidades de tool calling, agentes ni vision, por lo que no debe asumirse su disponibilidad sin verificar el modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-1B-DEEPX
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B/tree/ac83f813ba7da263c51a9f3ec37c2072597e54af
- Runtime: https://github.com/XylolabsInc/dx-open-runtime (tag v0.5.0)
- Driver para DX-M1: https://github.com/XylolabsInc/dx-open-driver
- Proyecto de cuantizacion GPTQ del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Condiciones y detalles de benchmarks: `BENCHMARKS.md` dentro del repositorio
- Licencia: `LICENSE` dentro del repositorio
- Aviso de atribucion: `NOTICE` dentro del repositorio
