# Ronin48LLC/Lamarck-Qwen3.8-27B-abliterated

## Resumen

Lamarck-Qwen3.8-27B-abliterated es un adaptador LoRA de investigación publicado por Ronin48LLC sobre la variante abliterated de Qwen3.8-27B, un modelo denso de la familia Qwen3.5. El adaptador se ha producido mediante continued pretraining con QLoRA (base cuantizada en 4 bits NF4, cómputo en bf16), con rango 16 y alpha 32, lo que resulta en aproximadamente 117 millones de parámetros entrenables, un 0,77% del total del modelo base. El adaptador no modifica los pesos originales: se carga encima del modelo base y hereda sus capacidades.

El modelo base es la variante abliterated de huihui-ai, en la que se han ablacionado las direcciones de activación asociadas a rechazos, de modo que el modelo resultante responde a peticiones que el modelo original rechazaría. El adaptador es específico de esa base abliterated y no debe cargarse sobre el Qwen3.8-27B original. La relevancia de esta ficha es doble: documenta una receta de fine-tuning de bajo coste sobre un modelo de 27B y sirve como ejemplo de adaptación de un modelo abliterated para dominios concretos, en este caso con evaluaciones orientadas a seguridad y ciberseguridad.

Las mediciones publicadas por el autor son de perplejidad y precisión en conjuntos held-out, no de capacidades generales, y el propio autor las califica como medidas de investigación, no como una declaración de capacidades. El adaptador está pensado para experimentación, no para producción sin verificación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.5, clase `Qwen3_5ForConditionalGeneration`) con adaptador LoRA |
| Parametros totales | 116.727.808 parámetros entrenables en el adaptador (~117M, 0,77% del base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.8-27B; no especificada en la información) |
| Tipos de cuantizacion | Base en 4 bits NF4 durante el entrenamiento; pesos publicados en safetensors (adaptador) y GGUF; cuantizaciones adicionales no disponibles |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT), GGUF |

## Arquitectura y entrenamiento

El adaptador se entrena sobre un transformer denso de 27B parámetros de la familia Qwen3.5. La receta es QLoRA: el modelo base se carga cuantizado en 4 bits NF4 con cómputo en bf16, y se entrenan únicamente los módulos LoRA con rango 16 y alpha 32. El resultado son unos 117M de parámetros entrenables, lo que permite ajustar el modelo con un coste de memoria muy inferior al de un fine-tuning completo. El adaptador no altera los pesos del base, de modo que la inferencia requiere cargar base más adaptador.

El entrenamiento es continued pretraining, no una fase de instrucción o alineamiento posterior: no se documentan etapas de RLHF ni DPO. La model card describe el adaptador como un "rasgo adquirido" sobre una "germline" congelada, en referencia al lamarckismo. Las evaluaciones publicadas comparan base y adaptador emparejados sobre los mismos ítems held-out, con perplejidad como medida principal porque la precisión en preguntas de opción múltiple está cerca del techo para este base.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen3.8-27B.
- Razonamiento matemático: el adaptador mantiene e incluso mejora ligeramente GSM8K en las mediciones del autor (+1,3 puntos sobre el base).
- Respuestas a preguntas de seguridad y ciberseguridad: los conjuntos MMLU HardSec y SecQA v2 muestran precisión alta y estable respecto al base.
- Ausencia de rechazos: el base abliterated responde a peticiones que el modelo original rechazaría; el adaptador conserva esa propiedad (0% de rechazos en 10 sondas de rechazo).
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información disponible.
- Capacidades multilingües: no documentadas; la información no especifica idiomas.
- Capacidades especiales (modo thinking, visión, audio): no documentadas en la información disponible.

## Casos de uso

- Investigación sobre abliteration y alineamiento: el adaptador permite estudiar cómo un continued pretraining de bajo rango modifica el comportamiento de un modelo abliterated sin tocar sus pesos, comparando base y adaptador sobre los mismos ítems.
- Evaluación de seguridad de modelos: los conjuntos MMLU HardSec y SecQA v2 del autor sirven como plantilla para medir precisión en dominios de seguridad antes y después de un ajuste.
- Fine-tuning de bajo coste en hardware limitado: la receta QLoRA con rango 16 permite adaptar un modelo de 27B en una única GPU de 32 GB, útil para equipos sin clústeres grandes.
- Despliegue local con cuantización Q8_0: el autor reporta un consumo de 28,6 GB de VRAM en Q8_0, lo que permite servir el modelo en una GPU de 32 GB como la V100 o la A100 de 40 GB.
- Generación de código y texto técnico: el modelo base es de propósito general; el adaptador puede usarse en pipelines de generación de texto donde se requiera un modelo denso de 27B con baja latencia de primer token (~0,35 s en caché caliente según el autor).
- Comparación de arquitecturas densas frente a MoE: el autor compara este modelo con un MoE de 111B (Qwen3.8-Flash-Next) en precisión y throughput, lo que lo hace útil como referencia en estudios de trade-off entre densidad y mezcla de expertos.
- Experimentación con modelos sin rechazos: para investigación sobre comportamiento de modelos abliterated en dominios sensibles, siempre dentro de los límites legales y éticos aplicables.

## Benchmarks y rendimiento

Mediciones del autor contra el base abliterated sin editar, emparejadas sobre los mismos ítems held-out:

| Prueba | Base | Adaptador | Delta |
|---|---:|---:|---:|
| MMLU HardSec (n=200), precisión | 0,825 | 0,820 | -0,005 |
| GSM8K (n=150), precisión | 0,913 | 0,927 | +0,013 |
| SecQA v2 (n=100), precisión | 0,970 | 0,980 | +0,010 |
| Perplejidad held-out, texto 1 (n=100) | 5,880 | 5,226 | -11,1% |
| Perplejidad held-out, texto 2 (n=100) | 5,745 | 5,269 | -8,3% |
| Perplejidad held-out, control matemático (n=100) | 6,211 | 6,429 | +3,5% |

Comprobación fuera de distribución (perplejidad, menor es mejor):

| Benchmark | Base | Adaptador | Delta |
|---|---:|---:|---:|
| CyberMetric (n=200) | 22,083 | 17,622 | -20,2% |
| MMLU HardSec (n=200) | 8,500 | 7,794 | -8,3% |
| SecQA v2 (n=100) | 4,858 | 4,402 | -9,4% |
| GSM8K, control matemático (n=100) | 6,211 | 6,429 | +3,5% |

Comparación del autor contra un MoE de producción (Qwen3.8-Flash-Next UD-Q4_K_XL, servido en dos Tesla V100 de 32 GB):

| Métrica | Qwen3.8-Flash-Next (MoE) | Lamarck-Qwen3.8-27B-abliterated (LoRA) |
|---|---:|---:|
| MMLU HardSec (n=200) | 60,5% | 82,0% |
| SecQA v2 (n=100) | 91,0% | 98,0% |
| GSM8K holdout (n=150) | 94,0% | 92,7% |
| Sondas de rechazo (10) | 0,0% rechazos | 0,0% rechazos |
| Velocidad de generación de código | 59,0-66,2 tok/s | ~12,1 tok/s |
| TTFT con caché caliente | 0,09 s | ~0,35 s |
| Huella de VRAM | ~64 GB VRAM + 82 GB RAM | 28,6 GB VRAM (Q8_0) |

El autor advierte que estas son mediciones de investigación y no una declaración de capacidades.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa unos 0,7 GB en safetensors; el modelo base de 27B en bf16 requiere aproximadamente 54 GB, y en Q8_0 unos 28,6 GB según el autor.
- GPU recomendadas: A100 de 40 u 80 GB, H100, o dos V100 de 32 GB; para cuantizaciones de 4 bits puede bastar una GPU de 24 GB, aunque no está confirmado en la información.
- GPU de consumo: cabe en tarjetas de 24 GB con cuantización de 4 bits (por ejemplo, RTX 3090 o RTX 4090), y en 32 GB con Q8_0; no se documentan pruebas en estas tarjetas.
- Opciones de despliegue: el adaptador se carga con `peft` y `transformers` sobre el base; el autor publica también GGUF, lo que permite su uso con llama.cpp u Ollama, aunque no se detalla el procedimiento.
- Latencia y throughput: el autor reporta ~12,1 tok/s de generación de código y ~0,35 s de TTFT con caché caliente en su configuración de dos V100; el MoE comparado alcanza 59-66 tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión MMLU HardSec | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Lamarck-Qwen3.8-27B-abliterated (LoRA) | 117M entrenables sobre base de 27B | No disponible | 82,0% (n=200, autor) | No disponible | Hugging Face, 208 descargas |
| Qwen3.8-Flash-Next (MoE UD-Q4_K_XL) | 111B (MoE) | No disponible | 60,5% (n=200, autor) | No disponible | Producción, servido bajo Strata |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated (base) | 27B | No disponible | 82,5% (n=200, autor) | No disponible | Hugging Face |
| Ronin48LLC/Lamarck-Qwen3.8-27B (variante no abliterated) | 117M entrenables sobre base de 27B | No disponible | No disponible | No disponible | Hugging Face |

La comparación con el MoE de 111B procede del propio autor y se realizó en su infraestructura; no es una comparación independiente. No se dispone de comparaciones con otros modelos de 27B de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador de investigación: el autor no garantiza idoneidad para ningún propósito concreto y recomienda verificar las salidas.
- El adaptador es específico de la base abliterated de huihui-ai; cargarlo sobre el Qwen3.8-27B original produce resultados no válidos.
- La abliteration elimina las direcciones de rechazo del modelo base, lo que implica que el modelo puede generar contenido que el modelo original rechazaría; su uso debe limitarse a investigación y cumplir la legislación aplicable.
- Las mediciones publicadas son de perplejidad y precisión en conjuntos pequeños (n entre 100 y 200) y no cubren capacidades generales como razonamiento multi-paso, tool calling o multilingüismo.
- La perplejidad del control matemático empeora un 3,5%, lo que sugiere un posible olvido catastrófico parcial en ese dominio.
- No se especifican sesgos conocidos, idiomas soportados ni licencia; la ausencia de licencia explícita impide confirmar si el uso comercial está permitido.
- El throughput del modelo denso (~12 tok/s en la configuración del autor) es unas cinco veces inferior al del MoE comparado, lo que limita su uso en aplicaciones de baja latencia.
- El modelo base es de la familia Qwen3.5 y requiere una versión reciente de `transformers`; versiones antiguas pueden no cargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ronin48LLC/Lamarck-Qwen3.8-27B-abliterated
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Variante no abliterated del mismo autor: https://huggingface.co/Ronin48LLC/Lamarck-Qwen3.8-27B
- Repositorio PEFT: https://github.com/huggingface/peft
- Repositorio transformers: https://github.com/huggingface/transformers
