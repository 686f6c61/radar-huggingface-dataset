# Xylolabs/Aion-1.0-Instruct-2.3B-Tenstorrent-Tensix

## Resumen

Aion-1.0-Instruct-2.3B-Tenstorrent-Tensix es una version cuantizada en bloque de punto flotante (block-floating-point, BFP) del modelo instructivo Aion-1.0-Instruct-2.3B de Microsoft, publicada por Xylolabs con el objetivo de ejecutarlo sobre aceleradores Tenstorrent Tensix mediante la pila tt-metal y TT-NN. No es un modelo entrenado desde cero: es un artefacto de cuantizacion derivado del checkpoint original (`microsoft/Aion-1.0-Instruct-2.3B`, revision `28902cbf`), con pesos safetensors en BF16 cuyas matrices lineales cuantizadas caen de forma exacta a nivel de bit sobre la rejilla de `ttnn.bfloat4_b` o `ttnn.bfloat8_b`.

El repositorio ofrece dos variantes empaquetadas: BFP4 (MLP y expertos en `bfloat4_b`, atencion en `bfloat8_b`, normas y embeddings en BF16, 2,111 GB) y BFP8 (capas lineales del decodificador en `bfloat8_b`, normas y embeddings en BF16, 2,816 GB). La relevancia practica de esta publicacion es su caracter experimental y de nicho: habilita inferencia de un modelo de 2,3B en hardware de Tenstorrent, algo que hasta ahora solo era viable con pesos cuantizados alineados a las rejillas del acelerador.

El proyecto se presenta como una iniciativa comunitaria independiente, no afiliada ni respaldada por Tenstorrent Inc., y se distribuye bajo licencia MIT heredada del modelo base. El repo no registra descargas ni likes en el momento de redactar esta ficha, y su fecha de actualizacion es diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador con capas MLP/expertos y atencion (arquitectura base de microsoft/Aion-1.0-Instruct-2.3B; detalles completos no disponibles) |
| Parametros totales | 2,3 mil millones (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (BFP4), `bfloat8_b` (BFP8), BF16 para normas y embeddings; cuantizacion block-floating-point (GPTQ tensix-bfp-gptq) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16 con matrices cuantizadas a la rejilla `ttnn.bfloat4_b` / `ttnn.bfloat8_b`) |

Datos adicionales del repositorio: tamano total de 9,2 GB; pipeline `text-generation`; etiquetas `tensix`, `tenstorrent`, `tt-metal`, `ttnn`, `block-floating-point`, `quantized`.

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base `microsoft/Aion-1.0-Instruct-2.3B`, un transformer decodificador de 2,3 mil millones de parametros ajustado para instrucciones. El repo derivado no modifica la topologia: sustituye los pesos lineales por matrices cuantizadas a punto flotante en bloque, donde cada bloque comparte exponente y los elementos se representan con mantisa reducida (4 bits en `bfloat4_b`, 8 bits en `bfloat8_b`). Las normas y los embeddings se mantienen en BF16 para preservar la estabilidad numerica. La cuantizacion se realiza con la libreria `tensix-bfp-gptq`, que aplica una pasada tipo GPTQ para minimizar el error de reconstruccion sobre las rejillas del acelerador.

No se documenta el origen de los datos de entrenamiento del modelo base (numero de tokens, composicion del corpus, uso de RLHF/DPO) en la informacion disponible. Tampoco se describen innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La unica innovacion destacable aportada por este repositorio es la cuantizacion alineada a nivel de bit con las instrucciones de matriz de Tenstorrent, lo que permite ejecutar el modelo sin reempaquetado en tiempo de carga.

## Capacidades

- Generacion de texto en modo instructivo (pipeline `text-generation`).
- Razonamiento encadenado y conversacion multi-turno, sujeto a la ventana de contexto del modelo base (no disponible).
- Generacion de codigo y matematicas: capacidad inherente al modelo base, sin evaluacion especifica publicada en este repo.
- Tool calling y function calling: no disponible en la documentacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentacion.
- Multilingue: no disponible; el modelo base no declara idiomas.
- Ejecucion en hardware Tenstorrent Tensix mediante TT-NN (`ttnn.bfloat4_b` / `ttnn.bfloat8_b`), y carga directa con `transformers` en plataformas convencionales.
- Dos niveles de fidelidad: BFP8 prioriza calidad, BFP4 prioriza huella de memoria.

## Casos de uso

- Inferencia on-premise sobre Tenstorrent: equipos con tarjetas Wormhole o Blackhole pueden servir el modelo de 2,3B con pesos BFP8 (2,816 GB) o BFP4 (2,111 GB) sin recompilar kernels, usando `ttnn` y `tensix-runner`.
- Laboratorios de investigacion en arquitecturas alternativas: comparar la degradacion KL frente al checkpoint BF16 (0,037496 en BFP4 frente a 0,000716 en BFP8) para calibrar el impacto de la cuantizacion block-floating-point en modelos sub-3B.
- Prototipos de asistentes conversacionales con presupuesto de memoria reducido: la variante BFP4 reduce el peso a ~2,1 GB, lo que permite cargar el modelo en un acelerador de gama media y reservar la memoria restante para cache KV.
- Evaluacion de calidad post-cuantizacion: el par de metricas publicado (mean KL y top-1 agreement) sirve como gate de calidad en pipelines de compresion propios antes de desplegar variantes cuantizadas.
- Despliegue de tareas auxiliares de bajo coste: clasificacion de intenciones, extraccion de campos, reformulacion de prompts y resumenes cortos, con la variante BFP8 para minimizar alucinaciones.
- Portabilidad y benchmarking cruzado: cargar el mismo checkpoint con `transformers` (GPU/CPU) y con `ttnn` (Tensix) para medir latencias y validar equivalencia funcional entre backends.

## Benchmarks y rendimiento

El autor solo publica metricas de fidelidad respecto al modelo BF16:

| Variante | Formato | Tamano (GB) | Mean KL a BF16 | Top-1 |
|---|---|---:|---:|---:|
| Xylolabs BFP4 (`bfp4/`) | MLP/expertos `bfloat4_b`, atencion `bfloat8_b`, normas/embeddings `bf16` | 2,111 | 0,037496 | 90,37 % |
| Xylolabs BFP8 (`bfp8/`) | Capas lineales del decodificador `bfloat8_b`, normas/embeddings `bf16` | 2,816 | 0,000716 | 98,69 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: ~2,5 GB para BFP4 y ~3,2 GB para BFP8, considerando pesos empaquetados (2,111 y 2,816 GB) mas cache KV y activaciones.
- GPU consumidor: el modelo cabe en cualquier GPU con 6 GB o mas de VRAM (RTX 3060 6 GB, RTX 4060 8 GB, RTX 4090) si se carga con `transformers`; la cuantizacion `bfloat4_b`/`bfloat8_b` es especifica de Tenstorrent.
- Hardwares de destino nativos: acceleradores Tenstorrent Wormhole y Blackhole mediante `ttnn`; no se detallan configuraciones minimas de chip o placa en la informacion disponible.
- GPU de datacenter: A100, H100 o L40S sobradamente capaces para servirlo con `transformers`, aunque no es el objetivo del artefacto.
- Opciones de despliegue: TT-NN / `tensix-runner` sobre hardware Tenstorrent; `transformers` para carga directa en plataformas convencionales. vLLM, llama.cpp, Ollama y TGI soportan `transformers` en GPU, pero no existe documentacion especifica de este repo para esos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma objetivo |
|---|---:|---|---|---|
| Aion-1.0-Instruct-2.3B-Tenstorrent-Tensix (BFP8) | 2,3B | no disponible | MIT | Tenstorrent Tensix / `transformers` |
| microsoft/Aion-1.0-Instruct-2.3B (BF16) | 2,3B | no disponible | MIT | GPU y CPU convencionales |
| Llama-3.2-3B-Instruct (referencia de tamano) | 3,2B | 128K (segun documentacion publica) | Llama 3.2 Community License | GPU, CPU, multiples motores |

La comparativa con Llama-3.2-3B-Instruct se aporta como referencia de tamano y categoria; no existen evaluaciones emparejadas publicadas en la informacion disponible. La diferencia clave del artefacto de Xylolabs no es la calidad del modelo sino el formato de pesos alineado a las rejillas `ttnn.bfloat4_b`/`ttnn.bfloat8_b`, que reduce el tamano frente al BF16 original y habilita su ejecucion en silicio de Tenstorrent.

## Limitaciones y advertencias

- Sesgos: no se documenta ninguna evaluacion de sesgo o toxicidad ni para el modelo base ni para las variantes cuantizadas.
- Alucinacion: la variante BFP4 presenta una perdida medible de fidelidad (top-1 de 90,37 % y KL de 0,037496 frente a BF16), lo que puede incrementar errores respecto al original; para tareas sensibles se recomienda BFP8 (top-1 de 98,69 %, KL de 0,000716).
- Contexto e idiomas: no se publica longitud de contexto ni lista de idiomas; no debe asumirse soporte multilingue ni ventanas largas.
- Disponibilidad practica: el repositorio tiene 0 descargas y 0 likes en el momento de la ficha, y los formatos BFP requieren hardware Tenstorrent o cargadores especificos (`tensix-bfp-gptq`, `tensix-runner`); cargarlo como BF16 standard en `transformers` puede requerir conversion previa.
- Licencia MIT: permisiva para uso comercial, pero el proyecto es una iniciativa comunitaria independiente; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc. sin afiliacion con esta publicacion.
- Caveat de produccion: no hay benchmark de comportamiento, latencias ni evaluaciones de seguridad publicadas; el despliegue productivo requeriria validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/aion-1.0-instruct-2.3b-tenstorrent-tensix/
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
