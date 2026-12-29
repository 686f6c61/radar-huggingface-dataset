# sorryhyun/hy-mt3-manga-lora

## Resumen

Hy-MT3-7B manga translator (Japanese → Korean), INT8 (W8A8, ConvRot) es un ajuste mediante LoRA del modelo base tencent/Hy-MT3-7B, orientado especificamente a la traduccion de globos de dialogo en manga y doujinshi del japones al coreano. Lo desarrolla el usuario sorryhyun y se publica en Hugging Face con licencia Apache-2.0.

El problema que resuelve es la falta de naturalidad del modelo base al trasladar habla coloquial japonesa a coreano hablado y la discrepancia en los saltos de linea respecto al original, algo critico en la maquetacion de globos. Para ello se entreno un LoRA de rango 16 sobre 3.903 globos de doujinshi con traduccion aficionada al coreano, y se fusiono con el modelo base en una version cuantizada a int8 (W8A8 con rotacion de Hadamard, formato `int8_tensorwise` + `convrot` de ComfyUI) que ocupa 7,0 GiB frente a los 14 GiB en bf16 del original.

El modelo traduce texto, no imagenes: se recomienda combinarlo con un lector OCR especifico de manga (el autor referencia paddleocr-vl-1.8-manga-ft) para extraer el texto de la pagina. Es relevante ahora porque propone un flujo completo y ligero (OCR + traduccion cuantizada a int8 en una sola GPU de consumo) para localizacion automatizada de manga, aunque su alcance linguistico y de dominio esta deliberadamente acotado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de tencent/Hy-MT3-7B) con LoRA de rango 16 fusionado sobre las siete lineales de las 32 capas |
| Parametros totales | 7B (modelo base); parametros exactos tras la fusion y cuantizacion no disponibles |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (el ejemplo de inferencia usa `max_new_tokens=256`) |
| Tipos de cuantizacion | int8 W8A8 con rotacion ConvRot (Hadamard por grupos de 256 columnas), pesos en `int8_tensorwise`, `weight_scale` en fp32 por fila; las normas se mantienen en bf16 |
| Idiomas soportados | japones (ja) y coreano (ko); traduccion ja → ko unicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`hy_mt3_7b_manga_ja_ko_int8_convrot.safetensors`, 7,0 GiB), un unico archivo en `preview/` |

## Arquitectura y entrenamiento

El modelo parte de tencent/Hy-MT3-7B, un transformer denso de 7B parametros con 32 capas. Sobre el se entreno un LoRA de rango 16 (alpha 16, dropout 0.05) aplicado a las siete lineales de cada una de las 32 capas, sobre el modelo base ya cuantizado a int8. El entrenamiento uso AdamW con learning rate 5e-5 y planificacion coseno, lotes de 16 globos por paso, durante 2 epocas (488 pasos). En los casos en que el texto coreano de referencia tenia mas lineas que el japones (1.512 de los 3.903 globos), parte de los saltos de linea del coreano se descartaron para forzar la correspondencia.

Tras el entrenamiento, el LoRA se fusiono y se cuantizaron las 224 lineales del decodificador y la tabla de tokens (atada entre entrada y salida): cada peso se rotaciona mediante una matriz de Hadamard por grupo de 256 columnas (ConvRot), se redondea al entero mas cercano y se guarda una escala `weight_scale` en fp32 por fila. En la multiplicacion matricial (W8A8), la entrada se rotaciona con la misma Hadamard y se redondea a int8 por token mediante `comfy_kitchen.int8_linear`. Segun el autor, la cuantizacion int8 tiene un coste minimo: sobre el modelo base, la divergencia KL respecto a fp32 es de 7e-4 nats por token (frente a 1,3e-4 en bf16), y el valor de nats por token sobre la referencia pasa de 1.890 a 1.892.

Los datos de entrenamiento proceden de 3.903 globos de dialogo de doujinshi traducidos por aficionados, con texto japones y coreano extraido mediante OCR y etiquetado. No se redistribuye ni el texto original ni imagenes.

## Capacidades

- Traduccion de texto japones a coreano centrada en dialogo coloquial de manga.
- Generacion de coreano hablado (no formal) ajustado al registro de los globos.
- Replica de saltos de linea del original japones: en el conjunto de prueba, 371 lineas producidas por el base frente a 390 del modelo ajustado, con 393 lineas en el japones de referencia.
- Traduccion con contexto de pagina: acepta como entrada los demas globos de la pagina (en orden de lectura) como informacion de fondo, ademas del globo objetivo.
- Inferencia en un unico modelo cuantizado a int8 compatible con el flujo de ComfyUI (`int8_tensorwise` + `convrot`) mediante el cargador incluido en el repositorio.
- No soporta vision: no lee imagenes; requiere un motor OCR externo (p. ej. el modelo de manga referenciado por el autor).
- No hay informacion sobre tool calling, agentes, modo de razonamiento o capacidades multilingues adicionales; el autor indica que los otros idiomas e instrucciones del modelo base no se probaron tras el ajuste.

## Casos de uso

- Traduccion automatizada de fan scans de manga y doujinshi: extraer el texto de cada globo con el OCR de manga y pasar cada globo, junto con el resto de globos de la pagina como contexto, al modelo para obtener coreano hablado con saltos de linea compatibles con la maquetacion.
- Pipelinas de localizacion en editoriales o grupos de scanlation: el ajuste a int8 permite ejecutar el modelo en una sola GPU de consumo dentro de un flujo por lotes, reduciendo el coste computacional frente a bf16 (7,0 GiB frente a 14 GiB).
- Integracion con ComfyUI: los pesos estan en el formato `int8_tensorwise` + `convrot` que usa ComfyUI, lo que facilita encadenar OCR y traduccion como nodos en un flujo visual de localizacion.
- Herramientas de asistencia a traductores: ofrecer borradores de traduccion globo a globo con contexto de pagina para revision humana, agilizando el trabajo de un traductor que corrige nombres propios y terminos historicos.
- Investigacion sobre OCR + traduccion de extremo a extremo en manga: el par OCR (paddleocr-vl-1.8-manga-ft) + este traductor sirve como referencia reproducible para evaluar calidad con chrF en un conjunto retenido de 15 obras.
- Post-edicion de dialogos de videojuegos o novelas visuales en formato japones a coreano: el modelo genera registro coloquial y respeta la segmentacion por lineas, util para cuerdas de dialogo de longitud corta.

## Benchmarks y rendimiento

Conjunto de evaluacion: 199 globos de 15 obras retenidas fuera del entrenamiento, decodificacion greedy, ambos modelos en el mismo formato int8 y referencias de traduccion aficionada. chrF ignora los espacios en blanco.

| Modelo | chrF (globo solo) | chrF (con su pagina) | nats/token (solo / con pagina) | Lineas generadas (con pagina) |
|---|--:|--:|--:|--:|
| tencent/Hy-MT3-7B (base, int8) | 36,0 | 36,0 | 1,682 / 1,635 | 371 |
| sorryhyun/hy-mt3-manga-lora (int8) | 37,5 | 36,7 | 0,857 / 0,849 | 390 |
| Referencia japonesa (lineas) | - | - | - | 393 |

El autor indica que releer el mismo modelo dos veces desplaza chrF en torno a 0,3 puntos y que buena parte de la bajada de nats por token se debe al estilo de los traductores (redaccion y saltos de linea). No hay comparacion externa de las traducciones por parte de terceros. No se publican resultados de benchmarks estandar como MMLU o HumanEval en la informacion disponible.

## Requisitos de hardware

- VRAM de inferencia: el ejemplo de inferencia con el modelo int8 alcanzo un pico de 7,0 GiB.
- Entorno: tarjeta NVIDIA, `transformers` (el autor cita la version 5.26) y `comfy_kitchen`; el autor indica que uso una compilacion propria de `comfy_kitchen` (v0.2.43-anima.5) y no probo la instalacion estandar `pip install comfy-kitchen`.
- Compatibilidad con GPU de consumo: con 7,0 GiB de pico cabe en GPU de consumo con 8 GiB o mas; no hay informacion sobre pruebas en modelos concretos.
- `flash_attention_2` se puede activar si esta instalado.
- Carga: `from_pretrained` no lee estos pesos; es obligatorio usar el cargador `hy_mt3_int8.py` del repositorio.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI; la unica via documentada es el cargador incluido con transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Cuantizacion/formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| sorryhyun/hy-mt3-manga-lora | 7B | no disponible | ja → ko | int8 W8A8 ConvRot, safetensors (7,0 GiB) | Apache-2.0 | chrF 37,5 (globo solo), 36,7 (con pagina) |
| tencent/Hy-MT3-7B (base) | 7B | no disponible | multilingue (no probado tras el ajuste) | bf16 original (14 GiB); admite la cuantizacion int8 indicada | Apache-2.0 | chrF 36,0 en el mismo conjunto |
| Otros modelos de traduccion especificos de manga | no disponible | no disponible | no disponible | no disponible | no disponible | no se han identificado alternativas comparables en la informacion disponible |

La diferencia observada del ajuste frente al base es de +1,5 puntos de chrF en el globo aislado y +0,7 con contexto de pagina, con una reduccion de nats por token de 1,682 a 0,857 (solo) y de 1,635 a 0,849 (con pagina).

## Limitaciones y advertencias

- Nombres propios y terminos historicos: puede leer los kanji de un nombre en coreano de forma distinta entre globos (`無惨`: 무잔 o 무참) e incluso donde el modelo base acierta; cada globo se traduce de forma independiente, por lo que hay que revisar nombres.
- Efectos de sonido: a menudo se transcriben por sonido en lugar de traducirse.
- Alcance linguistico: solo japones → coreano; los demas idiomas e instrucciones del modelo base no se probaron tras el entrenamiento.
- Contenido adulto: la mayor parte del texto de entrenamiento procede de obras para adultos y el modelo traduce ese tipo de texto sin suavizarlo.
- Alucinacion: no se documenta una evaluacion especifica; el autor advierte que no ha habido comparacion externa de las traducciones.
- Calidad evaluada solo por el autor sobre 199 globos de 15 obras retenidas; la variacion entre ejecuciones del mismo modelo es de unos 0,3 puntos de chrF.
- Licencia: Apache-2.0 heredada del modelo base (© 2026 Tencent), sin restricciones de uso comercial indicadas en la model card; los datos de entrenamiento no se redistribuyen.
- Produccion: la cuantizacion no es cargable con `from_pretrained`; hay que usar el cargador `hy_mt3_int8.py` y la dependencia `comfy_kitchen`, y el `generation_config.json` incluido es el del modelo base y muestrea por defecto (el autor recomienda decodificacion greedy en sus resultados).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sorryhyun/hy-mt3-manga-lora
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- OCR de manga recomendado por el autor: https://huggingface.co/sorryhyun/paddleocr-vl-1.8-manga-ft
- Compilacion de comfy_kitchen usada: https://github.com/sorryhyun/comfy-kitchen/releases/tag/v0.2.43-anima.5
