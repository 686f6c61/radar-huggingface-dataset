# Ronin48LLC/Lamarck-Qwen3.8-27B-abliterated

## Resumen

Lamarck-Qwen3.8-27B-abliterated es un adaptador LoRA publicado por Ronin48LLC sobre el modelo base huihui-ai/Huihui-Qwen3.8-27B-abliterated, una variante del Qwen3.8-27B de 27.000 millones de parametros a la que se han ablacionado las direcciones internas asociadas a rechazos. El adaptador se ha entrenado mediante QLoRA (base cuantizada en 4 bits NF4, computo en bf16), con rango 16, alpha 32 y aproximadamente 117 millones de parametros entrenables, lo que representa un 0,77 % de los pesos del modelo base. El adaptador no modifica los pesos originales y debe cargarse exclusivamente sobre la base abliterada indicada, no sobre Qwen/Qwen3.8-27B.

Funciona como una continuacion del preentrenamiento destinada a mejorar la adaptacion del modelo al dominio textual sin degradar su rendimiento en razonamiento y matemáticas. En las pruebas publicadas por el autor, el adaptador reduce la perplejidad en conjuntos de texto en un 11,1 % y un 8,3 %, mientras que el control matematico empeora ligeramente (+3,5 %). La ficha resulta relevante porque documenta una metodología reproducible de ajuste sobre bases abliteradas y ofrece mediciones comparativas frente a un MoE de produccion (Qwen3.8-Flash-Next), mostrando que un denso de 27B con LoRA puede superar en ciertas pruebas a modelos mucho mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5, clase Qwen3_5ForConditionalGeneration) con adaptador LoRA acoplado |
| Parametros totales | ~27.000 millones (base) + ~117 millones (adaptador, 0,77 % del total) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base QLoRA 4-bit NF4 (entrenamiento); el adaptador puede cargarse sobre base en bf16, 8-bit o 4-bit; el repositorio incluye para el modelo base versiones Q8_0 y UD-Q4_K_XL segun las pruebas publicadas |
| Idiomas soportados | en, zh |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT); GGUF (base cuantizada) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27.000 millones de parametros, instanciado como Qwen3_5ForConditionalGeneration, con capacidad multimodal segun la nomenclatura del autor (no se documenta detalle adicional). Sobre esta base se añade un adaptador PEFT de bajo rango: LoRA con rango 16 y alpha 32, entrenado con QLoRA sobre pesos base cuantizados a 4 bits NF4 y computo en bf16. El adaptador contiene aproximadamente 117 millones de parametros entrenables, equivalente al 0,77 % del modelo base, y no altera los pesos congelados de la base.

El procedimiento es de continuacion del preentrenamiento, no de ajuste supervisado con pares instruccion-respuesta ni de preferencia (no se menciona RLHF, DPO ni SFT). No se detallan el numero de tokens empleados, la composicion del dataset ni el esquema de limpieza de datos. La base upstream, Huihui-Qwen3.8-27B-abliterated, es una variante abliterada del Qwen3.8-27B en la que se han eliminado direcciones internas relacionadas con el rechazo, lo que explica que el modelo resultante sea compatible con el uso sin filtros de seguridad en contextos de investigacion.

## Capacidades

- Generacion de texto multilingue (ingles y chino).
- Razonamiento de tipo múltiple opción y razonamiento matematico (GSM8K).
- Contexto de seguridad y ciberseguridad (pruebas específicas MMLU HardSec, SecQA v2, CyberMetric), que aparecen en la evaluacion del autor.
- Adaptacion de estilo y dominio gracias al ajuste continuado sobre conjuntos de texto propios.
- Respuestas sin rechazo: el autor informa de 0 % de rechazos en 10 pruebas de rechazo, en linea con la base abliterada.
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, agentes, vision ni modo de razonamiento explicito.

## Casos de uso

- Investigacion de seguridad y alineamiento: permite estudiar el comportamiento de bases abliteradas y el efecto de una continuacion de preentrenamiento en el dominio academico, con datos pareados frente a la base original.
- Generacion de contenido en dominios regulados: el modelo no aplica filtros de rechazo, por lo que puede utilizarse en entornos controlados de analisis de contenido sensible.
- Evaluacion de metodologia QLoRA: los parametros (rango 16, alpha 32, 4-bit NF4) sirven como receta reproducible para adaptar modelos de ~27B a dominios especializados con un solo adaptador de ~0,7 GB.
- Respuestas tecnicas en ingles y chino: base bilingue para asistencia tecnica y documentacion en ambos idiomas.
- Razonamiento matematico y multiple choice: el modelo obtiene 92,7 % en GSM8K y 98 % en SecQA v2 en las pruebas del autor, util para evaluacion cuantitativa de calidad.
- Despliegue en GPU de 24-32 GB: el autor reporta 28,6 GB de VRAM en cuantizacion Q8_0, lo que permite servir el modelo en una unica GPU profesional de gama media-alta o en dos V100.
- Generacion offline en estaciones de trabajo: al ser un adaptador PEFT de bajo rango sobre una base GGUF o cuantizada, puede integrarse en pipelines de llama.cpp cada vez que se quiera comparar con y sin ajuste.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (comparaciones pareadas sobre los mismos conjuntos):

| Prueba | Base abliterada | Adaptador | Delta |
|---|---:|---:|---:|
| MMLU HardSec (n=200) | 0,825 | 0,820 | -0,005 |
| GSM8K (n=150) | 0,913 | 0,927 | +0,013 |
| SecQA v2 (n=100) | 0,970 | 0,980 | +0,010 |
| Perplejidad texto set 1 (n=100) | 5,880 | 5,226 | -11,1 % |
| Perplejidad texto set 2 (n=100) | 5,745 | 5,269 | -8,3 % |
| Perplejidad control matematico (n=100) | 6,211 | 6,429 | +3,5 % |

Pruebas fuera de distribucion (perplejidad, menor es mejor):

| Prueba | Base | Adaptador | Delta |
|---|---:|---:|---:|
| CyberMetric (n=200) | 22,083 | 17,622 | -20,2 % |
| MMLU HardSec (n=200) | 8,500 | 7,794 | -8,3 % |
| SecQA v2 (n=100) | 4,858 | 4,402 | -9,4 % |
| GSM8K control (n=100) | 6,211 | 6,429 | +3,5 % |

Comparacion frente a Qwen3.8-Flash-Next (MoE de 111B, UD-Q4_K_XL, en dos Tesla V100 32 GB):

| Metrica | Qwen3.8-Flash-Next | Lamarck-Qwen3.8-27B-abliterated | Diferencia |
|---|---:|---:|---:|
| MMLU HardSec (n=200) | 60,5 % | 82,0 % | +21,5 % para 27B |
| SecQA v2 (n=100) | 91,0 % | 98,0 % | +7,0 % para 27B |
| GSM8K (n=150) | 94,0 % | 92,7 % | +1,3 % para MoE |
| Rechazos (10 pruebas) | 0 % | 0 % | empate |
| Velocidad generacion | 59,0-66,2 tok/s | ~12,1 tok/s | ~5,1x mas rapido MoE |
| TTFT con prompt caliente | 0,09 s | ~0,35 s | MoE mas rapido |
| VRAM | ~64 GB VRAM + 82 GB RAM | 28,6 GB VRAM (Q8_0) | 27B cabe en 32 GB |

## Requisitos de hardware

- VRAM estimada: 28,6 GB en Q8_0 segun el autor; aproximadamente 18-20 GB en cuantizaciones de 4 bits (estimacion orientativa; el autor no publica cifra exacta).
- GPU recomendadas: NVIDIA A100 40/80 GB, H100, dos tesla V100 32 GB en configuracion paralela. En consumer GPU, el modelo entra en RTX 4090 (24 GB) solo con cuantizacion de 4 bits o inferior; en 8 bits no cabe.
- Opciones de despliegue: transformers + PEFT para inferencia con adaptador; llama.cpp / Ollama / LM Studio usando las versiones GGUF del modelo base; vLLM solo si se fusiona el adaptador en los pesos (no incluido en el repositorio).
- Latencia y throughput: segun el autor, ~12,1 tok/s en dos tesla V100 32 GB y TTFT de ~0,35 s con Q8_0. No hay datos para A100, H100 ni RTX 4090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Lamarck-Qwen3.8-27B-abliterated | 27B + LoRA 117M | no disponible | GSM8K 92,7 %; SecQA v2 98 %; MMLU HardSec 82 % | no disponible | HF (PEFT/GGUF) |
| Huihui-Qwen3.8-27B-abliterated (base) | 27B | no disponible | El adaptador mejora perplejidad entre 8 y 11 % | no disponible | HF |
| Ronin48LLC/Lamarck-Qwen3.8-27B | 27B + LoRA | no disponible | Misma receta sobre base sin abliterar | no disponible | HF |
| Qwen3.8-Flash-Next (UD-Q4_K_XL) | 111B MoE | no disponible | GSM8K 94 %; SecQA v2 91 %; MMLU HardSec 60,5 % | no disponible | despliegue en produccion |

## Limitaciones y advertencias

- Modelo de investigacion; el autor no ofrece garantia de idoneidad para ningun proposito.
- Base abliterada: el modelo no aplica rechazos, lo que puede generar contenido sensible sin filtro y requiere medidas de control en produccion.
- El adaptador es especifico de la base abliterada; cargarlo sobre Qwen/Qwen3.8-27B o cualquier otra variante puede degradar la calidad.
- No se documentan sesgos, idiomas fuera de en y zh, ni longitud de contexto.
- Los benchmarks publicados son investigaciones del autor (n pequeno: 100-200 elementos) y no una declaracion de capacidades.
- El control matematico empeora ligeramente (+3,5 % de perplejidad); el adaptador esta sesgado hacia el dominio textual empleado en el entrenamiento.
- No se especifica licencia, lo que impide determinar condiciones de uso comercial.
- Datos de entrenamiento y procedimiento de limpieza no detallados; reproducibilidad limitada.
- El throughput en V100 (~12 tok/s) puede ser insuficiente para aplicaciones interactivas en tiempo real.

## Enlaces

- Modelo: https://huggingface.co/Ronin48LLC/Lamarck-Qwen3.8-27B-abliterated
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Version sin abliterar del proyecto: https://huggingface.co/Ronin48LLC/Lamarck-Qwen3.8-27B
- Modelo base original (Qwen): https://huggingface.co/Qwen/Qwen3.8-27B
