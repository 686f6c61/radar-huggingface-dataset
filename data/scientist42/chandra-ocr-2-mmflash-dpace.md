# Scientist42/chandra-ocr-2-mmflash-dpace

## Resumen

Chandra-OCR-2 MMFlash D-PACE es un modelo borrador (draft model) de decodificacion especulativa, no un modelo generativo autonomo. Lo desarrolla el usuario Scientist42 y esta disenado especificamente para acelerar la inferencia de `datalab-to/chandra-ocr-2`, un modelo OCR de Datalab, manteniendo los pesos del modelo objetivo completamente congelados. Su proposito es reducir el numero de pasos de decodificacion limitados por ancho de banda de memoria sin alterar en absoluto la distribucion de salida, gracias al muestreo de rechazo exacto propio de la decodificacion especulativa.

Parte de un calentamiento (warm-start) sobre `FSCCS/Qwen3.5-4B-MMFlash`, del que conserva 5 capas y un `block_size=16`, y se afina con un objetivo que combina KL forward ponderada por grounding visual (MMFlash) y AngelSpec D-PACE con `rho=0.5`. El resultado son 537.427.200 parametros en BF16 (1,1 GB de repo), con un incremento medio de tokens aceptados por paso de verificacion de 1,6090 a 5,0041 en cinco dominios OCR no vistos durante el entrenamiento.

Es relevante porque demuestra una via practica para acelerar pipelines OCR de produccion de forma matematicamente sin perdida: la verificacion contra el modelo objetivo congelado garantiza que la calidad se preserva, mientras que el borrador ligero reduce los pasos de decodificacion. Se distribuye bajo una licencia derivada de la de Chandra-OCR-2 (AI Pubs Open RAIL-M Modified).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft model de decodificacion especulativa (`DFlashDraftModel`), derivado de Qwen3.5-4B-MMFlash con 5 capas y `block_size=16` |
| Parametros totales | 537.427.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de vLLM con `--max-model-len 32768`) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | open-rail-m-modified (AI Pubs Open RAIL-M Modified, heredada de datalab-to/chandra-ocr-2) |
| Formato de pesos | safetensors (BF16, `model.safetensors` de 1.074.860.616 bytes) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa basado en la familia DFlash/MMFlash. Parte de `FSCCS/Qwen3.5-4B-MMFlash` como warm-start, conservando solo 5 capas (`target_layer_ids=[1, 8, 15, 22, 29]`) y un tamano de bloque de 16 tokens. El modelo objetivo, `datalab-to/chandra-ocr-2`, permanece en BF16 y completamente congelado durante todo el proceso, con un `target drift` del 0,00 %. La decodificacion especulativa con muestreo de rechazo exacto garantiza que la distribucion de salida sea identica a la decodificacion estandar (100 % lossless).

El entrenamiento combina un objetivo de KL forward ponderada por grounding visual (MMFlash) con AngelSpec D-PACE (`rho=0.5`). Los datos son exclusivamente OCR publico: `naver-clova-ix/cord-v2`, `linxy/LaTeX_OCR` y `HuggingFaceM4/DocumentVQA`, mas plantillas de documentos sinteticas generadas programaticamente; no se usan documentos privados ni personales. La construccion y verificacion se realizo con el toolkit `rooflab`. El objetivo del entrenamiento es maximizar la longitud de aceptacion `E[tau]` del borrador frente al modelo objetivo en dominios OCR diversos.

## Capacidades

- Aceleracion de decodificacion especulativa para `datalab-to/chandra-ocr-2` con `block_size=16` y hasta 15 tokens especulativos por paso.
- Generacion de borradores de tokens verificables de forma exacta contra el modelo objetivo (sin perdida de calidad).
- Especializacion en dominios OCR: tablas HTML, formularios manuscritos, papers en ingles, documentos en aleman y matematicas LaTeX.
- Integracion con vLLM (`--speculative-config` con metodo `dflash`) y SGLang (`--speculative-algorithm DFLASH`).
- No es un modelo autonomo de generacion de texto, razonamiento, codigo ni vision: su unica funcion es servir de borrador para el modelo objetivo.
- Soporte de tool calling, agentes o modo thinking: no disponible (fuera del alcance del modelo).

## Casos de uso

- Aceleracion de pipelines OCR en produccion: desplegar `datalab-to/chandra-ocr-2` con este borrador en vLLM o SGLang para reducir los pasos de decodificacion limitados por ancho de banda de memoria, manteniendo la salida identica al modelo original.
- Extraccion de tablas HTML a gran escala: el dominio `tables_html` muestra el mayor incremento de aceptacion (`+5,9071` tokens por paso), por lo que es el escenario donde mas se amortiza el borrador.
- Digitalizacion de formularios manuscritos: el dominio `handwriting_forms` mejora de 1,9200 a 5,9200 en `E[tau]`, adecuado para lotes masivos de documentos escaneados.
- Procesamiento de papers academicos en ingles: con `en_papers` mejorando `+3,6778`, util para indexacion y minado de literatura cientifica.
- Conversion de formulas matematicas a LaTeX: el dominio `math_latex` mejora de 1,0182 a 2,3091, apropiado para digitalizacion de material STEM.
- Procesamiento de documentos en aleman: `de_docs` pasa de 1,4727 a 3,5727, util para pipelines multilingues de documentos europeos.
- Servicio OCR con latencia reducida en GPU de consumo: el ejemplo de despliegue incluye RTX 3090 y RTX 4090, lo que permite montar servicios OCR acelerados en hardware asequible.

## Benchmarks y rendimiento

Resultados de longitud de aceptacion `E[tau]` con `block_size=16` en dominios OCR no vistos durante el entrenamiento (held-out OOD):

| Dominio OCR no visto | Base MMFlash `E[tau]` | D-PACE `E[tau]` | Delta | Gate |
| :--- | ---: | ---: | ---: | :--- |
| `tables_html` | 2,1339 | 8,0410 | +5,9071 | PASS |
| `handwriting_forms` | 1,9200 | 5,9200 | +4,0000 | PASS |
| `en_papers` | 1,5000 | 5,1778 | +3,6778 | PASS |
| `de_docs` | 1,4727 | 3,5727 | +2,1000 | PASS |
| `math_latex` | 1,0182 | 2,3091 | +1,2909 | PASS |
| Media (5 dominios) | 1,6090 | 5,0041 | +3,3952 | PASS_EXPORT_APPROVED |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, lo cual es coherente con la naturaleza del modelo: al ser un borrador verificado contra un objetivo congelado, la calidad de salida es la del modelo objetivo.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 1,1 GB en BF16 (tamano del repo y de `model.safetensors`); debe sumarse la VRAM del modelo objetivo `datalab-to/chandra-ocr-2`.
- GPU recomendadas segun la model card: RTX 3090, RTX 4090, A100 y H100 para vLLM; RTX 3090 (`sm_86`) o superior para SGLang.
- Cabe en GPU de consumo: si, el borrador es ligero (537 M de parametros); el requisito real lo marca el modelo objetivo.
- Opciones de despliegue: vLLM (metodo `dflash`, `num_speculative_tokens=15`), SGLang (`--speculative-algorithm DFLASH`, `--speculative-dflash-block-size 16`, `--disable-radix-cache`, `--trust-remote-code`). No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican valores absolutos; el beneficio se expresa como tokens aceptados por paso de verificacion (media OOD de 5,0041 frente a 1,6090 del borrador base).

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Contexto | `E[tau]` medio OOD | Licencia |
|---|---|---:|---:|---:|---|
| Chandra-OCR-2 MMFlash D-PACE (este) | Borrador afinado | 537 M | 32.768 | 5,0041 | open-rail-m-modified |
| FSCCS/Qwen3.5-4B-MMFlash (base) | Borrador warm-start | no disponible | no disponible | 1,6090 | Apache 2.0 |
| datalab-to/chandra-ocr-2 | Modelo objetivo (teacher) | no disponible | no disponible | no aplica (objetivo) | AI Pubs Open RAIL-M Modified |

No se dispone de datos de otros borradores de decodificacion especulativa comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como borrador de decodificacion especulativa junto a `datalab-to/chandra-ocr-2`; no debe usarse para generacion directa.
- La aceleracion depende del dominio: el incremento de `E[tau]` varia mucho (de +1,2909 en `math_latex` a +5,9071 en `tables_html`); en dominios muy distintos del OCR el beneficio puede ser menor.
- Los benchmarks publicados son de aceptacion (`E[tau]`), no de calidad de salida; la calidad queda garantizada por la verificacion contra el objetivo congelado, no por metricas propias.
- Idiomas soportados no declarados; el entrenamiento cubre principalmente ingles y aleman en los dominios evaluados.
- Licencia `open-rail-m-modified` (AI Pubs Open RAIL-M Modified) heredada de Chandra-OCR-2: incluye restricciones de uso; es obligatorio revisar los terminos upstream antes de un despliegue comercial.
- El modelo base MMFlash es Apache 2.0, pero la licencia derivada impone condiciones adicionales.
- Riesgo de sesgos y alucinacion: no evaluado en la informacion disponible; al heredar el comportamiento del objetivo, cualquier sesgo del modelo teacher se mantiene.
- Requiere versiones de vLLM o SGLang con soporte para `dflash`/`DFLASH` y, en SGLang, `--trust-remote-code`; la compatibilidad con otros motores de inferencia no esta documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Scientist42/chandra-ocr-2-mmflash-dpace
- Modelo objetivo: https://huggingface.co/datalab-to/chandra-ocr-2
- Modelo base (warm-start): https://huggingface.co/FSCCS/Qwen3.5-4B-MMFlash
- Toolkit de construccion y verificacion (rooflab): https://github.com/scientist42-lab/rooflab
- Apoyo al proyecto: https://ko-fi.com/scientist42
