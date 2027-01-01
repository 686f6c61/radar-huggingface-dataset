# resoa/techypack-spec-vl-3b-v2

## Resumen
`resoa/techypack-spec-vl-3b-v2` es un modelo de visión y lenguaje especializado en moda, desarrollado por el usuario `resoa` como un adaptador LoRA sobre el modelo base `Qwen/Qwen2.5-VL-3B-Instruct` (3.000 millones de parámetros). Su objetivo es transformar fotografías reales de prendas en una representación estructurada denominada `GarmentSpecIR`, pensada para control de calidad de apparel y gestión de fichas técnicas (techpacks).

La versión v2 mejora a `resoa/techypack-spec-vl-3b` mediante dos épocas de entrenamiento sobre 1.800 fotos reales de Fashionpedia y un sobremuestreo (oversampling) de 3× de ejemplos difíciles de vestidos mini y sin mangas. Según la model card, alcanza un 100 % de validación estricta de esquema, un 85,00 % de precisión en el tipo de prenda (13 clases) y un 94,44 % en vestidos y sin mangas, frente al 76,67 % de v1.

Es relevante porque demuestra un caso de ajuste fino agresivo de un VLM pequeño para una tarea industrial de alto valor (extracción estructurada de especificaciones de prenda), con volumen de repo de solo 0,2 GB al distribuirse como adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM sobre Qwen2.5-VL-3B-Instruct con adaptador LoRA (transformer con codificador visual) |
| Parametros totales | 3.000 millones en el modelo base; adaptador LoRA adicional (tamaño no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA; tamaño de repo 0,2 GB) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA (low-rank adaptation) montado sobre `Qwen/Qwen2.5-VL-3B-Instruct`, un modelo de visión-lenguaje de arquitectura transformer con codificador visual integrado y 3.000 millones de parámetros. La tarea aprendida es de generación condicionada por imagen: dada una foto de prenda, se produce un objeto `GarmentSpecIR` con campos de tipo de prenda, atributos de construcción, lista de materiales (BOM), adornos y vista trasera.

El entrenamiento de v2 consistió en 2 épocas sobre 1.800 fotografías reales de Fashionpedia, con un sobremuestreo de 3× de ejemplos difíciles de vestidos mini y sin mangas/strapless. Uso de RLHF, DPO u otros datos no disponible. La model card destaca como rasgo técnico la "Honest `back_view.inferred_default`" del 100 %, que indica que el modelo marca explícitamente cuándo infiere la vista trasera en lugar de inventarla.

## Capacidades
- Generación de texto condicionada por imagen para descripción estructurada de prendas.
- Extracción de tipo de prenda en un esquema de 13 clases.
- Relleno de atributos de construcción (costuras, cierres, composición, etc.) en formato `GarmentSpecIR`.
- Generación de BOM y BOM de adornos (trims).
- Cumplimiento de validación estricta de esquema (`GarmentSpecIR`) en el 100 % de los casos evaluados.
- Manejo explícito de vista trasera cuando no es observable en la foto (`inferred_default` honesto).
- Especialización reforzada en vestidos mini y sin mangas.
- Soporte de tool calling y capacidades de agente: no disponible en la información.
- Multilingüismo: no disponible.

## Casos de uso
- **Control de calidad (QC) automatizado de prendas**: el modelo convierte una foto de producto en un `GarmentSpecIR` validado, que una cadena de reglas puede comparar con la ficha técnica esperada para detectar discrepancias de construcción.
- **Generación de techpack desde foto**: sustituye la transcripción manual de especificaciones por una primera versión estructurada que el diseñador revisa y corrige.
- **Enriquecimiento de catálogo e-commerce**: a partir de la foto principal de cada SKU se obtienen tipo de prenda, atributos y BOM que alimentan búsqueda facetada y fichas de producto.
- **Onboarding de proveedores**: el modelo sirve para verificar de forma objetiva si la muestra física recibida coincide con la especificación acordada, usando el 100 % de validación de esquema como precondición de automatización.
- **Análisis de surtido**: procesar lotes de fotos de Fashionpedia o de inventario propio y agregar métricas por tipo de prenda (85 % de precisión en 13 clases) para detectar huecos de catálogo.
- **Priorización de inspección humana**: las salidas con `back_view.inferred_default` activo o con baja confianza en BOM/trims indican cuándo un revisor humano debe inspeccionar la prenda, reduciendo el coste del cuello de botella manual.
- **Automatización de listas de materiales y adornos**: con un F1 de BOM trims de 0,6792 (0,7963 en vestidos y sin mangas), puede precargar pedidos de materiales y materiales de etiquetado y botones en ERP.

## Benchmarks y rendimiento

Evaluación sobre 80 prendas no vistas de `val2020`, según la model card:

| Metrica | v1 (1 ep, 1k) | v2 Overall | v2 Dress & Sleeveless (n=36) |
|---|---:|---:|---:|
| Validación estricta de esquema `GarmentSpecIR` | 100,0 % | 100,00 % | 100,00 % |
| Precisión de tipo de prenda (13 clases) | 76,67 % | 85,00 % | 94,44 % |
| `back_view.inferred_default` honesto | 100,0 % | 100,00 % | 100,00 % |
| F1 de atributos de construcción | 0,5520 | 0,5855 | 0,5420 |
| F1 de BOM trims | 0,6295 | 0,6792 | 0,7963 |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. Como referencia, un modelo base de 3B en precisión bfloat16 requiere del orden de 6-7 GB de VRAM para pesos más el coste del codificador visual y el KV cache; este cálculo no está confirmado en la información proporcionada.
- GPU recomendadas: no disponibles. Por tamaño del base (3B), debería ejecutarse en GPUs consumer de gama alta (por ejemplo RTX 4090) y en A10/A100/H100, aunque no hay datos verificados.
- Cabe en consumer GPU: previsiblemente sí en RTX 3090/4090 y en GPUs con más de 8 GB en cuantización; no confirmado.
- Opciones de despliegue: el adaptador LoRA puede cargarse sobre `Qwen/Qwen2.5-VL-3B-Instruct` en servidores compatibles con transformers, vLLM o TGI; en el repo no se indica integración con llama.cpp u Ollama para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `resoa/techypack-spec-vl-3b-v2` | 3B (base) + LoRA | No disponible | Tipo de prenda 85 %, F1 atributos 0,5855 | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| `resoa/techypack-spec-vl-3b` (v1) | 3B (base) + LoRA | No disponible | Tipo de prenda 76,67 %, F1 atributos 0,5520 | Apache 2.0 | Hugging Face |
| `Qwen/Qwen2.5-VL-3B-Instruct` | 3B | No disponible | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias
- Especializado en moda y en el esquema `GarmentSpecIR`; fuera de ese dominio y formato su utilidad es limitada.
- Ámbito de evaluación reducido: 80 prendas no vistas de `val2020`, con subconjunto de 36 para vestidos y sin mangas, lo que introduce incertidumbre estadística.
- El F1 de atributos de construcción en vestidos y sin mangas (0,5420) es inferior al del conjunto global (0,5855), por lo que el sobremuestreo mejora la clasificación de tipo y trims pero no todos los atributos.
- Riesgo de alucinación en atributos no observables en la foto; el modelo usa `inferred_default` para la vista trasera, pero otros campos pueden rellenarse incorrectamente.
- Idiomas soportados no declarados; la salida estructurada presupone claves y valores en el esquema definido.
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende de `Qwen/Qwen2.5-VL-3B-Instruct`, cuyas condiciones deben respetarse también.
- Repo con 0 descargas y 0 likes y creado el 2027-01-01; madurez y soporte de la comunidad no acreditados.
- No se han publicado benchmarks generalistas ni datos de latencia/throughput.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/resoa/techypack-spec-vl-3b-v2
- Versión anterior v1: https://huggingface.co/resoa/techypack-spec-vl-3b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Dataset Fashionpedia (referenciado en la model card): no se ha proporcionado enlace directo en la información disponible.
