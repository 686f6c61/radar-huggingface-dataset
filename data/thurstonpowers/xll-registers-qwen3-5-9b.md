# thurstonpowers/xll-registers-qwen3.5-9b

## Resumen

XLL Registers Qwen3.5-9B es un ajuste fino completo (full fine-tune) de Qwen/Qwen3.5-9B, desarrollado por thurstonpowers y publicado en Hugging Face bajo licencia Apache 2.0. El modelo está entrenado para predecir árboles de estructura indexados por desplazamientos Unicode (formato `{"tree":[tag,start,end,attributes,children]}`) a partir de documentos del Federal Register de EE. UU. y de registros administrativos estatales, sustituyendo la salida XML heredada por una representación estructurada con offsets exactos.

El modelo cuenta con 9.409.813.744 parámetros (9,4 B), está especializado en inglés y se distribuye en formato safetensors con soporte para transformers. Su propuesta es relevante porque demuestra que un ajuste fino de 20.000 unidades de entrenamiento y 5.000 pasos de optimizador puede superar a una versión previa entrenada con 96.600 unidades (mejora de exactitud de árbol completo del 10,0 % al 17,2 % en el conjunto completo y hasta el 61,5 % en documentos federales dentro de presupuesto), lo que resulta útil para pipelines de extracción de estructura legal donde importan las invariantes de span y la trazabilidad exacta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con pesos de visión congelados (base Qwen/Qwen3.5-9B) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en evaluación (límite documentado del modelo base: no disponible) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 56,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B (revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a`) y se ha ajustado con un full fine-tune bajo el perfil `xll-indexed-structure-v1`. El entrenamiento emplea Adafactor factorizado en FP32 sobre los másteres de lenguaje en FP32 con cómputo en BF16, mientras que los pesos de visión permanecen congelados. Se ejecutó 1 época sobre 20.000 unidades distribuidas en 18.369 familias (`federal:whole=4.444`, `federal:chunk=2.223`, `state:whole=8.889`, `state:chunk=4.444`), con 5.000 actualizaciones de optimizador, acumulación de gradiente de 4 y tasa de aprendizaje de 5e-6.

El objetivo de entrenamiento es generar árboles de estructura indexados con offsets Unicode base cero, con una guarda contra repeticiones segura con corchetes durante la decodificación voraz. La evaluación se realizó con contexto de 32.768 tokens y límite de finalización de 8.192 tokens en BF16. No se especifica en la información proporcionada el número total de tokens de entrenamiento ni el uso de RLHF o DPO. El modelo sigue una verificación de nivel `source_verified_projection`, con procedencia verificada (`proof.json`, `verified.json`) y verificación exacta de recuento y digest del tokenizador.

## Capacidades

- Predicción de árboles de estructura indexados por offsets Unicode (`{"tree":[tag,start,end,attributes,children]}`) para documentos del Federal Register y de registros administrativos estatales.
- Generación de texto y modo conversacional según la etiqueta de pipeline `text-generation`.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) con pesos de visión congelados durante el ajuste.
- Manejo de documentos largos dentro de la ventana de 32.768 tokens; los documentos omnibus de 220.000 a 776.000 tokens requieren inferencia fragmentada.
- Guarda de repetición segura con corchetes para evitar bucles de decodificación (0 bucles de repetición en los 96 documentos en contexto de la evaluación).
- Soporte de salida estructurada JSON compatible con validación de invariantes de span.
- Capacidad multilingüe: limitada a inglés.

## Casos de uso

- Extracción de estructura de registros legales federales: el modelo convierte documentos del Federal Register en árboles indexados por offsets, con un 61,5 % de exactitud de árbol en documentos dentro de presupuesto; adecuado para pipelines que validan invariantes de span.
- Procesamiento de registros administrativos estatales: con Node F1 de 0,955 en IN, 0,936 en IA, 0,880 en TX, 0,845 en NM, 0,823 en PA y 0,803 en KS, sirve para construir índices estructurados de normas estatales en aplicaciones de cumplimiento normativo.
- Alimentación de motores de búsqueda y recuperación legal: la salida con offsets exactos permite indexar secciones y párrafos por posición, facilitando citas verificables en sistemas de búsqueda o de respuesta aumentada por recuperación.
- Automatización de procesos de revisión regulatoria: la salida JSON validable se integra en pipelines que detectan cambios estructurales entre versiones de un reglamento.
- Fragmentación y análisis de documentos omnibus: para los 96 documentos de la evaluación que superan los 32.768 tokens (220.000–776.000 tokens), el modelo actúa sobre fragmentos en flujos de chunking supervisados.
- Extracción multimodal con soporte de imágenes: la etiqueta `image-text-to-text` permite procesar capturas o páginas escaneadas junto con texto, con la cautela de que los pesos de visión no se ajustaron en este release.
- Generación conversacional asistida sobre textos regulatorios: la etiqueta `conversational` y el límite de 8.192 tokens de finalización permiten usar el modelo en diálogos de consulta sobre un documento cargado en contexto.

## Benchmarks y rendimiento

Evaluación con 192 casos retenidos (`eval192.jsonl`), decodificación voraz, contexto de 32.768 tokens, finalización máxima de 8.192 tokens, BF16 y guarda de repetición segura con corchetes. Las tasas de exactitud de árbol completo se calculan sobre el denominador original de cada parte.

| Slice | Denom | Parsed OK | Exact Tree | Root Acc | Node F1 | Edge F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| overall_192 (denominador completo) | 192 | 89 | 17,2 % (33/192) | 46,4 % | 0,1737 | 0,1615 |
| in_context_96 | 96 | 92,7 % (89) | 34,4 % (33/96) | 92,7 % | 0,8315 | 0,7742 |
| fit_93 | 93 | 94,6 % (88) | 35,5 % (33/93) | 94,6 % | 0,8512 | 0,8006 |
| fit_corpus:federal | 39 | 94,9 % (37) | 61,5 % (24/39) | 94,9 % | 0,9260 | 0,8796 |
| fit_corpus:state | 54 | 94,4 % (51) | 16,7 % (9/54) | 94,4 % | 0,7980 | 0,7463 |

Comparación con la versión previa `legacy-xml-20261213`: 10,0 % (20/200) de estructuras completas en su benchmark XML de 200 casos, con 96.600 unidades de entrenamiento. El release actual alcanza el 17,2 % global, el 35,5 % en presupuesto y el 61,5 % federal con 4,8 veces menos unidades de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, 9,4 B parámetros en safetensors BF16 ocupan aproximadamente 18,8 GB de pesos, y el repo ocupa 56,5 GB.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo? No disponible; la información no indica si el modelo cabe en GPU de consumo ni en cuáles.
- Opciones de despliegue: `transformers` con `safetensors`; la etiqueta `endpoints_compatible` sugiere despliegue gestionado, pero no se detallan opciones de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible. Se cita un caso de `timeout` en el slice `in_context_96`/`fit_93` y un límite de finalización de 8.192 tokens, pero no se dan cifras de latencia.
- Repositorio de inferencia de referencia: `inference.py` y `PROMPT_TRAINED.txt` del propio repo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xll-registers-qwen3.5-9b (actual) | 9,4 B | 32.768 tokens (evaluación) | Exact Tree 17,2 % global, 35,5 % in-budget, 61,5 % federal | Apache 2.0 | HF Hub |
| legacy-xml-20261213 (release previo del mismo autor) | no disponible | no disponible | Exact Tree 10,0 % (20/200) *sobre su benchmark XML de 200 casos* | Apache 2.0 | Tag legacy en el mismo HF Hub |
| Qwen/Qwen3.5-9B (base) | no disponible en la información | no disponible | no disponible | no disponible en la información | HF Hub |

No se han identificado otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Techo de contexto: 96 de los 192 documentos retenidos superan los 32.768 tokens (220.000–776.000 tokens) y requieren inferencia fragmentada en lugar de decodificación en una sola pasada.
- Sesgos de dataset: sobrecarga heredada de envoltorios HTML (187.996 nodos `g:content`, 160.205 nodos `g:span`, más de 75.000 nodos vacíos de ancho cero) y etiquetas tipográficas invisibles en texto plano (g:b, g:i, g:sup, g:del) en la porción de 10 estados; además, desequilibrio estatal (WA con 5.124 frente a KS con 32). Estos factores explican la brecha entre Node F1 alto (0,80–0,96) y exactitud de árbol estatal (16,7 %).
- Exactitud de árbol completo baja en el conjunto global: 17,2 % sobre el denominador completo de 192 casos, con 96 casos excluidos por `context_hold`.
- Riesgo de alucinación y de errores de span: en `fit_93` se registran 2 `invalid_json` y 2 `span_invariant_violation`, y en `in_context_96` un `timeout` y 2 casos que alcanzan el límite de finalización; no se garantiza la validez del JSON en todos los casos.
- Idiomas: solo inglés; no se indica soporte de otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero no `` con `` ninguna restricción específica adicional en la información proporcionada.
- Producción: el modelo es un ajuste fino de producción experimental; el aviso del propio autor sobre el ajuste de dataset pendiente y la baja exactitud estatal sugieren no usarlo como único validador de cumplimiento normativo.
- No se dispone de datos de cuantización, latencia ni pruebas de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thurstonpowers/xll-registers-qwen3.5-9b
- Dataset de entrenamiento: https://huggingface.co/datasets/thurstonpowers/xll-registers-dataset
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de documentos asociados en Hugging Face (TRAINING_REPORT.json, training-manifest.json, REGISTERS_EVAL192_REPORT.md, scores.json, inference.py, PROMPT_TRAINED.txt): carpeta raíz del modelo en https://huggingface.co/thurstonpowers/xll-registers-qwen3.5-9b/tree/main
