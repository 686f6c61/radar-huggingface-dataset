# Xylolabs/granite-vision-5.0-4b-Tenstorrent-Tensix

## Resumen

Granite-vision-5.0-4b-Tenstorrent-Tensix es una distribucion cuantizada del modelo multimodal ibm-granite/granite-vision-5.0-4b de IBM (revision `3f336654`), publicada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent de arquitectura Tensix. El problema que resuelve es llevar un modelo vision-lenguaje de 4.000 millones de parametros a matrices que encajan exactamente en la rejilla numerica de bloque flotante que consumen las unidades Tensix, de modo que la inferencia sobre silicio Tenstorrent (Blackhole) no requiera conversion en tiempo de carga ni perdida adicional de precision respecto a la representacion destino.

El repositorio ofrece dos variantes: BFP4 (capas MLP y de expertos en `bfloat4_b`, atencion en `bfloat8_b`, normas y embeddings en `bf16`) con 3,789 GB empaquetados y BFP8 (capas lineales del decodificador en `bfloat8_b`, resto en `bf16`) con 5,047 GB. La variante BFP8 conserva un 97,59 % de Top-1 y una divergencia KL media de 0,002104 frente al BF16 de referencia; la BFP4 baja a 88,72 % de Top-1 y 0,054906 de KL media.

Es relevante ahora porque permite evaluar modelos de vision-lenguaje sobre hardware no NVIDIA con pesos listos para `ttnn`, y porque el repo es un proyecto comunitario independiente, no respaldado por Tenstorrent ni por IBM, con licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base: ibm-granite/granite-vision-5.0-4b); pesos cuantizados en formatos Tensix block-floating-point |
| Parametros totales | 4.000 millones (heredados del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | `bfloat4_b` y `bfloat8_b` (block-floating-point de Tensix) con `bf16` en normas y embeddings; variantes bfp4 y bfp8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16 con matrices lineales cuantizadas bit-exacto en la rejilla `ttnn.bfloat4_b` / `ttnn.bfloat8_b`) |
| Tamano del repositorio | 16,0 GB en total; 3,789 GB (bfp4) y 5,047 GB (bfp8) en pesos empaquetados |
| Pipeline declarado | text-generation |
| Modelo base | ibm-granite/granite-vision-5.0-4b (relacion: quantized) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento, no un reentrenamiento: parte de los pesos de ibm-granite/granite-vision-5.0-4b y los transforma para que cada matriz lineal cuantizada caiga de forma exacta en la rejilla de bloque flotante de Tensix. La herramienta que realiza el empaquetado es `tensix-bfp-gptq`, que convierte las matrices en mosaicos `ttnn.bfloat4_b` y `ttnn.bfloat8_b`. El esquema de precision es mixto: en la variante BFP4 las capas MLP y de expertos usan 4 bits de bloque flotante y la atencion usa 8 bits; en BFP8 todas las capas lineales del decodificador usan 8 bits; en ambos casos las normas y los embeddings permanecen en `bf16`.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO. Los unicos datos cuantitativos de fidelidad publicados son la divergencia KL media frente al BF16 y la tasa de coincidencia Top-1: 0,002104 y 97,59 % para BFP8, y 0,054906 y 88,72 % para BFP4. La cuantizacion es estatica y determinista: no hay decodificacion especulativa ni atencion lineal documentadas en esta distribucion.

## Capacidades

- Generacion de texto autorregresiva sobre la rejilla Tensix; el pipeline declarado es text-generation.
- El modelo base es de tipo vision-lenguaje, pero la distribucion para Tenstorrent expone solo texto: `tensix-runner` no lee imagenes ni documentos con este modelo.
- Carga directa con `transformers` desde cualquiera de las dos carpetas (`bfp4/` o `bfp8/`).
- Ejecucion en un unico chip Blackhole mediante `tensix-runner` v0.2.1 o posterior.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento (etiquetas think), audio ni capacidades multilingues.
- No se documentan capacidades de codigo o matematicas en la informacion proporcionada.

## Casos de uso

- Clasificacion y puntuacion de texto en periferico: ejecutar un modelo de 4.000 millones de parametros en un Blackhole permite clasificar tickets, correos o resenas cerca del dato sin GPU NVIDIA; la variante BFP8 es la adecuada cuando se necesita mantener el 97,59 % de Top-1.
- Prototipado de IA generativa sobre hardware Tenstorrent: usar `tensix-runner` v0.2.1 con `bfp8/` para validar pipelines de texto en un chip antes de comprometerse con una arquitectura de despliegue.
- Comparacion de fidelidad de cuantizacion: servir la misma peticion con `bfp4/` y `bfp8/` y medir la degradacion real con la KL y el Top-1 publicados como referencia (0,054906 frente a 0,002104).
- Generacion de texto en entornos con restriccion de memoria: la variante BFP4 ocupa 3,789 GB empaquetados frente a los 5,047 GB de BFP8, lo que reduce la huella cuando el margen de calidad admite un 88,72 % de Top-1.
- Evaluacion de modelos Apache 2.0 en infraestructura propia: la licencia permite uso comercial y modificacion, de modo que el modelo puede integrarse en productos internos siempre que se cumplan las condiciones del modelo base.
- Banco de pruebas para `tensix-bfp-gptq`: reproducir el empaquetado de matrices BF16 a mosaicos `bfloat4_b`/`bfloat8_b` tomando este repo como referencia de salida esperada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento publicados son las metricas de fidelidad de cuantizacion frente al BF16 del modelo base:

| Variante | Formatos | Tamano empaquetado (GB) | KL media a BF16 | Top-1 |
|---|---|---:|---:|---:|
| Xylolabs BFP4 (`bfp4/`) | MLP/expertos `bfloat4_b`, atencion `bfloat8_b`, normas/embeddings `bf16` | 3,789 | 0,054906 | 88,72 % |
| Xylolabs BFP8 (`bfp8/`) | Capas lineales del decodificador `bfloat8_b`, normas/embeddings `bf16` | 5,047 | 0,002104 | 97,59 % |

## Requisitos de hardware

- Acelerador objetivo: un chip Tenstorrent Blackhole por ejecucion con `tensix-runner` v0.2.1 o posterior; no se documenta ejecucion multi-chip.
- Memoria de dispositivo necesaria: 3,789 GB de pesos empaquetados en la variante BFP4 y 5,047 GB en BFP8, mas el coste de activaciones y cache KV, que no se especifica.
- El repositorio completo ocupa 16,0 GB, por lo que conviene descargar solo la carpeta deseada con `hf download --include "bfp8/*"`.
- No se documenta compatibilidad con GPU consumer (RTX 4090, etc.), A100 ni H100; los pesos estan empaquetados en la rejilla `ttnn.bfloat4_b`/`ttnn.bfloat8_b`.
- Opciones de despliegue documentadas: `tensix-runner` v0.2.1 o superior para inferencia en Blackhole y `transformers` para cargar las carpetas. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Incompatibilidad conocida: `tensix-runner` v0.2.0 no soporta este modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Hardware objetivo | Licencia |
|---|---|---|---|---|---|
| Xylolabs/granite-vision-5.0-4b-Tenstorrent-Tensix (bfp8) | 4.000 M | No disponible | `bfloat8_b` + `bf16` en normas/embeddings | Blackhole (Tensix) | Apache 2.0 |
| Xylolabs/granite-vision-5.0-4b-Tenstorrent-Tensix (bfp4) | 4.000 M | No disponible | `bfloat4_b` + `bfloat8_b` + `bf16` | Blackhole (Tensix) | Apache 2.0 |
| ibm-granite/granite-vision-5.0-4b | 4.000 M | No disponible en la informacion | BF16 de referencia | GPU y CPU | Apache 2.0 |

No se dispone de datos sobre modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es una cuantizacion post-entrenamiento: la variante BFP4 pierde un 11,28 % de Top-1 frente a BF16 y eleva la KL media a 0,054906, aproximadamente 26 veces la de BFP8; usarla en produccion exige validacion propia.
- La distribucion para Tensix solo procesa texto con `tensix-runner`: no lee imagenes ni documentos, pese a que el modelo base es vision-lenguaje. Cualquier caso de uso multimodal requiere la libreria `transformers` u otro runtime.
- No se documentan idiomas soportados ni la ventana de contexto; no es posible planificar conversaciones largas ni despliegues multilingues solo con esta informacion.
- No se documenta soporte de tool calling, agentes, modo de pensamiento (etiquetas think) ni benchmark alguno de calidad; el riesgo de alucinacion del modelo base no esta medido en esta distribucion.
- La cuantizacion puede introducir sesgos o degradaciones no uniformes por idioma o tipo de contenido; no hay evaluacion publicada al respecto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia y condiciones del modelo base ibm-granite/granite-vision-5.0-4b antes de redistribuir.
- `tensix-runner` v0.2.0 no es compatible; se requiere v0.2.1 o superior.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc. ni por IBM. Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El repositorio tiene 0 descargas y 1 like en el momento de la ficha, y el motor acaba de actualizarse (23 de diciembre de 2026): el ecosistema de ejecucion alrededor de estos pesos es muy reciente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/granite-vision-5.0-4b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-vision-5.0-4b
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/granite-vision-5.0-4b-tenstorrent-tensix/
- Runner para Tensix: https://github.com/XylolabsInc/tensix-runner
- Herramienta de empaquetado BFP-GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
