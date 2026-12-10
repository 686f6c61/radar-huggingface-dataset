# Omundu/colministral3-3b-v1

## Resumen

ColMinistral3 3B v1 es un modelo de recuperación visual de documentos (visual document retrieval) desarrollado por Omundu en colaboración con Antemeta y Hewlett Packard Enterprise. Se construye sobre Ministral-3-3B-Instruct-2512 de Mistral AI y aplica la arquitectura ColPali: en lugar de extraer texto, analizar el layout o generar descripciones, el modelo procesa cada página como una imagen y la convierte en una matriz de aproximadamente 1.156 vectores de 320 dimensiones (hasta un máximo de 1.572). Las consultas de texto se codifican como un vector por token y el ranking se resuelve mediante late interaction (MaxSim).

El modelo resuelve el problema de buscar en documentos visualmente complejos —gráficos, tablas, escaneos, diapositivas, formularios— sin necesidad de un pipeline OCR o de parsing de layout. Con 3,9 mil millones de parámetros (3,4 B del modelo de lenguaje más 0,4 B del codificador visual), ofrece el mejor resultado de la familia ColMinistral3 en ViDoRe v2 (64,40 nDCG@5) y en tipos de documento no vistos durante el entrenamiento (63,53), con un coste de codificación aproximadamente 2,3 veces menor que su hermano de 8B.

Es relevante ahora porque demuestra que un modelo compacto de ~4 B puede competir con alternativas de mayor tamaño en recuperación multimodal multilingüe (inglés, francés, alemán, español, italiano y portugués), manteniendo un índice de tamaño idéntico al del modelo de 8B gracias al mismo esquema de 320 dimensiones por vector. El repositorio es autocontenido: incluye adaptadores, modelo base, procesador, código de carga y puntuación, y resultados de evaluación por tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ColPali sobre Ministral-3-3B-Instruct-2512 (transformer multimodal con late interaction / MaxSim) |
| Parametros totales | 3,85 B (3,4 B LM + 0,4 B vision encoder) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (referencia); otras cuantizaciones no disponibles |
| Idiomas soportados | en, fr, de, es, it, pt |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería colpali, custom_code) |

## Arquitectura y entrenamiento

ColMinistral3 3B v1 adopta el paradigma ColPali: un codificador visual procesa la imagen de la página y un modelo de lenguaje genera embeddings contextualizados por parche visual, que se proyectan a 320 dimensiones. La consulta textual produce un vector por token y la relevancia se calcula con late interaction (suma de similitudes máximas, MaxSim) entre tokens de consulta y vectores de página. El resultado es una representación multi-vector de aproximadamente 1.156 vectores por página (máximo 1.572), lo que ocupa unos 0,74 MB por página en bf16.

El entrenamiento parte de Ministral-3-3B-Instruct-2512 y aplica adaptadores DoRA sobre el modelo de lenguaje, además de reentrenar la torre visual. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, pero sí indica que se usaron tareas de ViDoRe y de la colección JinaVDR, excluyendo 19 tareas reservadas como control fuera de distribución (idiomas y tipos de documento ausentes del entrenamiento). No se menciona RLHF ni DPO; el objetivo es de recuperación contrastiva mediante late interaction. La innovación principal es la combinación de un backbone Instruct moderno con adaptadores de bajo rango y una torre visual reentrenada, manteniendo un índice compacto y multilingüe.

## Capacidades

- Recuperación visual de documentos: convierte páginas (gráficos, tablas, escaneos, diapositivas, formularios, mapas) en embeddings multi-vector sin OCR ni parsing de layout.
- Búsqueda texto-a-imagen de página: la consulta textual se codifica token a token y se compara mediante MaxSim.
- Multilingüe: consultas y documentos en inglés, francés, alemán, español, italiano y portugués.
- Manejo de tipos documentales no vistos: resultados de control en periódicos históricos, recetas médicas, formularios, mapas, catálogos y capturas de tweets.
- Robustez ante idiomas y escrituras no entrenadas: árabe, hindi, japonés, chino y ruso en tareas de control.
- Representación compacta: 320 dimensiones por vector, ~0,74 MB por página en bf16.
- Tool calling / function calling: no disponible (el modelo es de recuperación, no de generación conversacional).
- Soporte de agentes y multi-step reasoning: no disponible.
- Modo thinking, visión generativa, audio: no disponible; la visión se usa exclusivamente para codificar páginas.

## Casos de uso

- Búsqueda empresarial sobre corpus documental escaneado: indexar facturas, contratos y formularios como imágenes y recuperar páginas relevantes ante consultas en lenguaje natural, sin pipeline OCR. Adecuado por su rendimiento en ViDoRe v1 (90,70) y su coste de codificación reducido.
- Recuperación en informes financieros y ESG: localizar tablas y gráficos en informes anuales multilingües (ViDoRe v2 ESGReports 77,19 en inglés; EconomicsReports 57,30). El modelo maneja tablas densas sin extracción de texto.
- Atención al cliente sobre documentación técnica: desplegar un recuperador que devuelva páginas de manuales, guías y diapositivas a partir de consultas de usuarios en español, francés o alemán, alimentando luego un LLM generador.
- Digitalización de archivos históricos: búsqueda sobre periódicos y escaneos históricos en alemán, español, francés, italiano y neerlandés (control B), útil para bibliotecas y hemerotecas.
- Verificación documental en sector sanitario: recuperar recetas médicas y formularios clínicos (control B: recetas médicas 100,00; formularios médicos 57,7) para auditoría y cumplimiento.
- Búsqueda multilingüe en repositorios de código y documentación: recuperar READMEs de GitHub en 17 idiomas (control A: 84,66), útil en portales de desarrolladores.
- Catalogación y búsqueda en catálogos de producto: menús japoneses, catálogos rusos de producto y catálogos de coches japoneses (control A), para comercio electrónico internacional.
- Indexación de literatura científica: recuperación de páginas de artículos en informática, física, energía y farmacéutica (ViDoRe v3), con un índice compacto que abarata el almacenamiento a gran escala.

## Benchmarks y rendimiento

Protocolo declarado por el autor: MTEB 2.3.2, benchmarks completos, NVIDIA H100, bf16, métrica nDCG@5 × 100 promediada sobre subconjuntos de idioma y tareas.

| Benchmark (nDCG@5) | ColMinistral3 3B v1 | ColMinistral3 8B v1 |
|---|---:|---:|
| ViDoRe v1 (10 tareas) | 90,70 | 91,40 |
| ViDoRe v2 (4 tareas, 4 idiomas) | 64,40 | 63,06 |
| ViDoRe v3 (8 tareas, 6 idiomas) | 57,38 | 59,41 |
| Control A: idiomas/escrituras ausentes (9 tareas) | 72,49 | 73,32 |
| Control B: tipos de documento ausentes (10 tareas) | 63,53 | 62,17 |

Por idioma en ViDoRe v3:

| Idioma | Inglés | Francés | Alemán | Español | Italiano | Portugués |
|---|---:|---:|---:|---:|---:|---:|
| 3B v1 | 58,34 | 57,19 | 56,63 | 57,29 | 57,42 | 57,42 |
| 8B v1 | 60,25 | 59,80 | 59,05 | 59,58 | 59,16 | 58,64 |

Por idioma en ViDoRe v2 (tareas multilingües, sin ESG Reports HL):

| Idioma | Inglés | Francés | Alemán | Español |
|---|---:|---:|---:|---:|
| 3B v1 | 61,39 | 59,18 | 60,05 | 59,94 |
| 8B v1 | 62,39 | 59,08 | 60,51 | 59,57 |

Resultados destacados por tarea en ViDoRe v1: SyntheticDocQA AI 99,63; SyntheticDocQA Healthcare 99,26; TabFQuAD (fr) 97,21; SyntheticDocQA Government 97,89; ShiftProject 90,80; ArxivQA 89,18; InfoVQA 89,69; TAT-DQA 81,69; DocVQA 65,47.

En ViDoRe v3 por tarea: ComputerScience 72,16; Energy 63,44; Pharmaceuticals 62,19; FinanceEn 60,90; Hr 59,30; Industrial 51,49; FinanceFr 45,42; Physics 44,15.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, el modelo de 3,85 B ocupa aproximadamente 7,7 GB de pesos; con activaciones y codificación de página conviene reservar entre 10 y 12 GB. En cuantización de 8 bits, alrededor de 4-5 GB; en 4 bits, alrededor de 2,5-3 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: NVIDIA H100 o A100 para evaluación e indexación a gran escala (el autor usó H100 en bf16); L40S, A10G o RTX 4090 para despliegue en producción.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB), RTX 4080 (16 GB) e incluso RTX 3090/4090 con cuantización; en GPUs de 8 GB requeriría cuantización agresiva.
- Opciones de despliegue: la librería `colpali` es la vía oficial (carga de adaptadores, procesador y código de scoring incluidos en el repo). No hay soporte confirmado para vLLM, TGI, llama.cpp u Ollama, dado que el modelo es un recuperador multi-vector y no un generador causal estándar.
- Latencia y throughput: no disponibles de forma explícita; el autor indica que el coste de codificar páginas es aproximadamente 2,3 veces menor que el modelo de 8B, y que el índice tiene el mismo tamaño en ambos casos (~0,74 MB por página en bf16).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ViDoRe v1 | ViDoRe v2 | ViDoRe v3 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| ColMinistral3 3B v1 | 3,85 B | no disponible | 90,70 | 64,40 | 57,38 | no disponible | Hugging Face |
| ColMinistral3 8B v1 | 8,9 B | no disponible | 91,40 | 63,06 | 59,41 | no disponible | Hugging Face |
| ColPali (referencia) | ~3 B | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| ColQwen2 / ColQwen2.5 | ~2-7 B | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparación con ColPali y ColQwen2 se ofrece solo como referencia de categoría (recuperadores visuales con late interaction); los datos numéricos de esos modelos no se incluyen en la información proporcionada y deben consultarse en el leaderboard MTEB. El autor recomienda usar el leaderboard MTEB (ViDoRe v1, v2 y v3) para comparaciones formales, advirtiendo que entornos de evaluación distintos pueden variar hasta ~1 punto por benchmark.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial; es imprescindible contactar con el autor antes de desplegar en producción.
- El modelo es un recuperador, no un generador: no responde preguntas ni produce texto; debe combinarse con un LLM generador para tareas de QA.
- Riesgo de alucinación no aplica directamente (no genera texto), pero sí puede recuperar páginas irrelevantes; la calidad depende del índice y del ranking MaxSim.
- Rendimiento desigual por tarea: Physics (44,15) y FinanceFr (45,42) en ViDoRe v3 son claramente inferiores a ComputerScience (72,16); conviene validar por dominio antes de desplegar.
- Idiomas no entrenados: aunque hay robustez en control A (72,49), tareas como hindi government documents (21,61) muestran degradación severa; no se debe asumir cobertura universal.
- Contexto máximo no documentado: se desconoce el límite de tokens por página o consulta; páginas muy densas podrían truncarse (el máximo observado es 1.572 vectores por página).
- Sin soporte confirmado en motores de inferencia estándar (vLLM, TGI, llama.cpp, Ollama): el despliegue requiere la librería `colpali` y código propio.
- Repositorio de 9,6 GB con `custom_code`: revisar la confianza en el código remoto antes de cargarlo en entornos productivos.
- Adopción muy baja (55 descargas, 0 likes): poca validación comunitaria independiente de los resultados declarados.
- Los benchmarks fueron medidos por el propio autor; no hay verificación externa publicada.

## Enlaces

- Hugging Face: https://huggingface.co/Omundu/colministral3-3b-v1
- Modelo hermano 8B: https://huggingface.co/Omundu/colministral3-8b-v1
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- Leaderboard MTEB (ViDoRe v1, v2, v3): https://huggingface.co/spaces/mteb/leaderboard
- Librería colpali: no disponible en la información proporcionada
- Paper de ColPali: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
