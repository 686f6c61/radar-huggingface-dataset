# Scientist42/chandra-ocr-2-mmflash-dpace-v3

## Resumen

Chandra-OCR-2 MMFlash D-PACE v3 es un modelo borrador (drafter) de decodificación especulativa diseñado específicamente para acelerar la inferencia de `datalab-to/chandra-ocr-2`, un modelo OCR multimodal. Lo desarrolla el usuario Scientist42 y no es un modelo generativo autónomo: su función es proponer tokens candidatos que el modelo objetivo valida mediante muestreo de rechazo, garantizando una salida matemáticamente idéntica a la decodificación estándar (deriva objetivo del 0,00 %). Se apoya en la arquitectura MMFlash del modelo base `FSCCS/Qwen3.5-4B-MMFlash` y emplea un esquema de difusión por bloques DFlash con 58 tensores en BF16.

La relevancia del modelo reside en su enfoque de entrenamiento on-policy: se destiló a partir de salidas reales del profesor congelado sobre 1.200 imágenes OCR públicas, sin datos sintéticos de respaldo ni conjuntos de evaluación como OmniDocBench u olmOCR-bench. Frente a su versión anterior (v1), declara una aceptación media 2,40 veces superior con bloque de 16 tokens (de 2,26 a 5,43 tokens por paso) y 2,09 veces con bloque de 8, manteniendo cero VRAM adicional respecto a v1.

El modelo tiene 537.427.200 parámetros y un repositorio de 1,1 GB. Está pensado para desplegarse en SGLang (algoritmo DFLASH) y vLLM (método dflash), no como modelo independiente en transformers pese a la etiqueta de librería.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificación especulativa por difusión de bloques (DFlash) sobre MMFlash; 58 tensores canónicos `DFlashDraftModel`, `block_size=16`, `target_layer_ids=[1, 8, 15, 22, 29]` |
| Parametros totales | 537.427.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible para el borrador; el ejemplo de servicio del modelo objetivo usa `--max-model-len 32768` |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible (hereda el comportamiento del modelo objetivo OCR) |
| Licencia | open-rail-m-modified (AI Pubs Open RAIL-M Modified, heredada del profesor Datalab) |
| Formato de pesos | safetensors (BF16, `model.safetensors`, 1.074.860.792 bytes) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificación especulativa basado en difusión de bloques DFlash. Se inicializa desde la arquitectura MMFlash de `FSCCS/Qwen3.5-4B-MMFlash` (licencia Apache 2.0) y se ajusta mediante Zero-Init Residual LoRA (`r=32`, `alpha=32`, `B=0`) aplicada a las 36 proyecciones lineales, fusionada después en FP32 IEEE (`allow_tf32=False`, diferencia máxima absoluta de 2,766e-05, por debajo del umbral de 1e-4). El resultado se consolida en los 58 tensores canónicos del `DFlashDraftModel` sin VRAM adicional respecto a v1. El profesor `datalab-to/chandra-ocr-2` permanece congelado en BF16, de modo que el muestreo de rechazo exacto preserva la distribución de salida del decodificado estándar.

El entrenamiento utiliza destilación on-policy sobre 800 shards por lotes extraídos de 1.200 imágenes OCR públicas reales (fhswf/german_handwriting, naver-clova-ix/cord-v2, HuggingFaceM4/DocumentVQA, naver-clova-ix/synthdog-en, HuggingFaceM4/the_cauldron con docvqa/tabmwp/chartqa/rendered_text y lukbl/LaTeX-OCR-dataset). La función objetivo combina un 75 % de bloques B=16 y un 25 % de B=8, ponderación KL de dependencia visual MMFlash (`KL(p_vis || p_blind)`, `beta=2.0`, `cap=4.0`), D-PACE de AngelSpec (`rho=0.5`) y un ancla KL de paso 0 sobre v1 (`0.05`). Se ejecutaron 2.400 pasos de optimizador (6 épocas, seleccionando la época 5). El toolkit de entrenamiento y auditoría es rooflab (`kits/training/train_chandra2_mmflash_v3.py`).

## Capacidades

- Aceleración de decodificación especulativa sin pérdida: propone bloques de hasta 16 tokens candidatos que el modelo objetivo valida, con deriva objetivo declarada del 0,00 %.
- Integración nativa con SGLang mediante el algoritmo DFLASH y con vLLM mediante el método `dflash`.
- Aceptación elevada en dominios OCR variados: artículos en inglés, tablas HTML, matemáticas en LaTeX, formularios manuscritos y documentos en alemán.
- Entrenamiento on-policy sobre salidas reales del profesor, lo que alinea la distribución del borrador con la del modelo objetivo.
- Soporte de ponderación de dependencia visual (MMFlash) para mantener la coherencia entre la rama visual y la textual durante la propuesta de tokens.
- No realiza generación autónoma, tool calling, razonamiento multi-paso ni capacidades de agente por sí mismo: su única función es servir de borrador del modelo objetivo.
- Capacidades multilingües y de visión delegadas en `datalab-to/chandra-ocr-2`, no especificadas de forma independiente.

## Casos de uso

- Digitalización masiva de documentos: desplegar `chandra-ocr-2` con este drafter en SGLang o vLLM para procesar lotes de facturas, formularios y PDF escaneados, reduciendo el coste por página gracias a la mayor aceptación de tokens por paso.
- Extracción de tablas a HTML: el dominio `tables_html` muestra una aceptación de 6,17 tokens por paso con B=16, lo que acelera pipelines de conversión de tablas documentales a estructuras HTML.
- Reconocimiento de fórmulas matemáticas: con 5,96 tokens por paso en `math_latex`, resulta adecuado para procesar artículos científicos y material académico con ecuaciones en LaTeX.
- Procesamiento de manuscritos y formularios: el dominio `handwriting_forms` alcanza 4,76 tokens por paso, útil en digitalización de encuestas y documentos manuscritos.
- OCR de documentos en alemán: el dominio `de_docs` logra 4,03 tokens por paso, aplicable a flujos de archivo y administración pública en ese idioma.
- Servicio de OCR de baja latencia en producción: al integrarse como configuración especulativa en vLLM o SGLang, permite atender peticiones concurrentes con la misma salida que el decodificado estándar y sin VRAM adicional.
- Auditoría de paridad de calidad: combinado con `rooflab ocr-bench` y `--max-cer-pct 0.0`, sirve para verificar que la aceleración no introduce cambios en la tasa de error de caracteres.

## Benchmarks y rendimiento

Resultados de longitud de aceptación media (`E[tau]`) sobre salidas on-policy reales del profesor congelado en 5 dominios OCR no vistos, comparando v1 frente a v3:

| Dominio OCR no visto | v1 (B=16) | v3 (B=16) | Ganancia B=16 | v1 (B=8) | v3 (B=8) | Ganancia B=8 |
|---|---:|---:|---:|---:|---:|---:|
| `en_papers` | 2,3889 | 6,2083 | +3,8194 (2,60x) | 2,3158 | 4,8618 | +2,5460 (2,10x) |
| `tables_html` | 2,7083 | 6,1667 | +3,4584 (2,28x) | 2,3750 | 5,0000 | +2,6250 (2,11x) |
| `math_latex` | 2,0972 | 5,9583 | +3,8611 (2,84x) | 2,5263 | 4,8289 | +2,3026 (1,91x) |
| `handwriting_forms` | 2,1667 | 4,7639 | +2,5972 (2,20x) | 1,8026 | 4,0132 | +2,2106 (2,23x) |
| `de_docs` | 1,9583 | 4,0278 | +2,0695 (2,06x) | 1,7368 | 3,8092 | +2,0724 (2,19x) |
| Media (5 dominios) | 2,2639 | 5,4250 | +3,1611 (2,40x) | 2,1513 | 4,5026 | +2,3513 (2,09x) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es un generador autónomo.

## Requisitos de hardware

- VRAM del borrador: cero adicional respecto a v1; el checkpoint ocupa 1.025,07 MiB en BF16 (1.074.860.792 bytes en disco).
- VRAM total: la del modelo objetivo `datalab-to/chandra-ocr-2` más el borrador; el ejemplo de servicio usa `--dtype bfloat16` y `--max-model-len 32768`.
- GPU indicadas por el autor: RTX 3090, RTX 4090, A100 y H100; SGLang requiere `sm_86` (RTX 3090) o superior.
- Cabe en GPU de consumo: sí, según los ejemplos de despliegue con RTX 3090 y RTX 4090.
- Opciones de despliegue: vLLM con `--speculative-config '{"method": "dflash", "model": "Scientist42/chandra-ocr-2-mmflash-dpace-v3", "num_speculative_tokens": 15}'`; SGLang con `--speculative-algorithm DFLASH --speculative-dflash-block-size 16`, `--attention-backend flashinfer`, `--mm-attention-backend sdpa` y `--disable-radix-cache`.
- Alternativa para GGUF o `llama.cpp`: el autor remite a `Scientist42/chandra-ocr-2-mtp-dpace-v2`.
- Latencia y throughput: no se publican cifras absolutas; la mejora se expresa como mayor aceptación de tokens por paso (hasta 5,43 de media con B=16).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Bloque | Aceptacion media (B=16) | Licencia |
|---|---|---:|---:|---:|---|
| Chandra-OCR-2 MMFlash D-PACE v3 | Drafter DFlash | 537.427.200 | 16 | 5,4250 | open-rail-m-modified |
| Chandra-OCR-2 MMFlash D-PACE (v1) | Drafter DFlash | no disponible | 16 | 2,2639 | open-rail-m-modified |
| Chandra-OCR-2 MTP D-PACE v2 | Drafter MTP | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros borradores comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: solo funciona como borrador de `datalab-to/chandra-ocr-2` en SGLang o vLLM; no genera respuestas por sí mismo.
- La licencia open-rail-m-modified (AI Pubs Open RAIL-M Modified) impone restricciones de uso; es obligatorio verificar el cumplimiento de los términos upstream antes de un despliegue comercial.
- El modelo hereda los sesgos y riesgos de alucinación del profesor `chandra-ocr-2`, ya que su salida es idéntica a la del decodificado estándar.
- Los benchmarks de aceptación se limitan a 5 dominios OCR y a salidas on-policy; el rendimiento en otros dominios o distribuciones no está documentado.
- Los idiomas soportados no se especifican en la información disponible.
- SGLang requiere desactivar la caché de radix (`--disable-radix-cache`); para caching de prefijos RadixAttention o GGUF hay que recurrir a la variante MTP v2.
- Los datos de entrenamiento excluyen explícitamente OmniDocBench y olmOCR-bench, por lo que no hay evaluación sobre esos conjuntos.
- Fecha de creación del repositorio: 30 de noviembre de 2026; con 40 descargas y 0 likes, la validación comunitaria es todavía muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Scientist42/chandra-ocr-2-mmflash-dpace-v3
- Modelo objetivo: https://huggingface.co/datalab-to/chandra-ocr-2
- Checkpoint v1: https://huggingface.co/Scientist42/chandra-ocr-2-mmflash-dpace
- Variante MTP v2: https://huggingface.co/Scientist42/chandra-ocr-2-mtp-dpace-v2
- Arquitectura base MMFlash: https://huggingface.co/FSCCS/Qwen3.5-4B-MMFlash
- Toolkit de entrenamiento rooflab: https://github.com/scientist42-lab/rooflab
- Licencia: https://huggingface.co/datalab-to/chandra-ocr-2
