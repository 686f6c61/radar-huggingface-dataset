# Xylolabs/GLM-4.6V-Flash-Text-GGUF

## Resumen
GLM-4.6V-Flash-Text-GGUF es una coleccion de cuantizaciones GGUF en modo solo texto del modelo zai-org/GLM-4.6V-Flash, publicada por Xylolabs para su uso con llama.cpp. El modelo base combina la familia GLM-4 con una variante multimodal "Flash" de 9.400 millones de parametros; esta conversion descarta la torre de vision y conserva unicamente la ruta de generacion de texto, de modo que el resultado mantiene el comportamiento conversacional, pero sin capacidad de procesar imagenes.

La ficha cubre un catalogo de 18 archivos cuantizados que van desde 3,1 GB (IQ1_S) hasta 10,0 GB (Q8_0), con la cuantizacion Q4_K_M (6,15 GB) y la variante con imatrix IQ4_XS-imat (5,26 GB) como puntos de equilibrio recomendados. El autor publica ademas tablas de divergencia KL y acuerdo top-1 frente a la referencia BF16, lo que permite elegir el nivel de compresion en funcion del presupuesto de VRAM y de la perdida de calidad aceptable.

Su relevancia actual es practica: 25.335 descargas en el Hub confirman que cubre un nicho concreto —despliegue local de un modelo de ~9B con ventana de hasta 128K en GPU de 12 GB o Apple Silicon— mediante el ecosistema llama.cpp, con licencia MIT y soporte de plantillas Jinja y endpoint compatible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible explicitamente; derivada de la familia GLM-4 (modelo/base zai-org/GLM-4.6V-Flash) |
| Parametros totales | 9.400.279.040 (metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 128K (segun el autor, con Q4_K_M o IQ4_XS-imat en GPU de 12 GB o Mac Apple Silicon) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS-imat, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | ingles y coreano (segun metadatos del modelo) |
| Licencia | MIT |
| Formato de pesos | GGUF (unico archivo por cuantizacion; sidecar imatrix en el repositorio) |

## Arquitectura y entrenamiento
Esta publicacion es una cuantizacion de zai-org/GLM-4.6V-Flash, no un entrenamiento nuevo. El modelo base pertenece a la familia GLM-4 de Z.ai y en su forma original es un modelo multimodal con torre de vision; Xylolabs lo convierte a "text-only", es decir, reempaqueta unicamente los pesos de la trayectoria de texto en archivos GGUF compatibles con llama.cpp. La arquitectura interna del transformer (tipo de atencion, uso de attention lineal, MoE u otra variante) no se detalla en la informacion disponible.

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del corpus, uso de RLHF o DPO) tampoco aparecen en la informacion disponible. La contribucion tecnica especifica de esta ficha es el proceso de cuantizacion: se incluye un sidecar `GLM-4.6V-Flash-Text.imatrix` de 11,02 MB para cuantizaciones IQ con importance matrix, y el autor publica mediciones objetivas de calidad respecto a BF16 (divergencia KL y acuerdo top-1) tanto en WikiText-2 (80 chunks) como en un conjunto de validacion retenido (40 chunks), con ejecucion `-ngl 99 -c 512`. La card recomienda, por ejemplo, preferir IQ2_M (3,95 GB) sobre Q2_K (4,01 GB) porque es mas pequeno y fiel al original.

## Capacidades
- Generacion de texto conversacional (pipeline text-generation; tag `conversational`).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base GLM-4.6V-Flash, aunque sin datos cuantitativos publicados para esta version cuantizada.
- Compatibilidad con plantillas Jinja mediante `--jinja` en llama-cli, lo que habilita el formato de chat del modelo.
- Integracion con agentes: la card incluye un prompt de "Quickstart with agents" orientado a agentes de programacion que ejecutan el modelo en llama.cpp.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Soporte multilingue limitado al ingles y coreano segun los metadatos declarados.
- Sin capacidad multimodal: la conversion elimina la vision del modelo base (tag `text-only`).

## Casos de uso
- Asistente local en estacion de desarrollo: ejecutar `llama-cli -hf Xylolabs/GLM-4.6V-Flash-Text-GGUF:Q4_K_M --jinja -ngl 99` para tener un modelo de ~9B con formato de chat en una unica GPU de 12 GB, util cuando no se puede depender de un servicio en la nube por confidencialidad del codigo.
- Generacion de codigo y revisio de parches en entornos aislados: el modelo base GLM-4 tiene uso extendido en tareas de programacion; cuantizado en Q5_K_M o Q6_K (7,0-8,2 GB) se despliega en maquinas de investigacion sin acceso a internet, con la perdida de calidad documentada en la tabla KL (0,0052 y 0,0020 en WikiText-2 respectivamente).
- Agente de programacion sobre llama.cpp: el flujo "Quickstart with agents" de la card esta pensado para que un agente de codigo invoque el modelo via llama-cli y utilice su formato de chat, sirviendo como backend local de razonamiento en un pipeline de desarrollo asistido.
- Atendimiento multilingue ingles-coreano: para productos con usuarios en Corea e idioma ingles, la pareja de idiomas declarada evita depender de un modelo mayor; con Q4_K_M en una GPU de consumo se obtiene un servicio de chat interactivo sin coste por token.
- Despliegue en Apple Silicon: la card indica que las variantes Q4_K_M e IQ4_XS-imat admiten hasta 128K de contexto en Macs con memoria unificada, situando el modelo en un portatil para analisis de documentos largos o conversaciones extendidas sin enviar datos a terceros.
- Prototipado de conversaciones con contexto largo: el soporte documentado de hasta 128K permite pruebas de recuperacion dentro del contexto (por ejemplo, preguntas sobre un manual cargado en el prompt) con cuantizaciones de 5-6 GB, y sin el coste de servidores dedicados.
- Evaluacion comparativa de cuantizaciones: los scripts y graficas de divergencia KL y top-1 permiten a un equipo de investigacion medir cuanto baja la calidad de un modelo de 9B al comprimirlo hasta IQ2/IQ1, y fijar un umbral de calidad por debajo del cual no desplegar.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se ofrecen metricas de fidelidad de la cuantizacion frente a BF16 (WikiText-2: 80 chunks de evaluacion, 40 retenidos, `-ngl 99 -c 512`):

| Cuantizacion | Tamano | Wiki KL | Wiki top-1 | Held KL | Held top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 9,996 GB | 0,0007 | 98,59% | 0,0023 | 98,47% |
| Q6_K | 8,246 GB | 0,0020 | 97,68% | 0,0125 | 97,11% |
| Q5_K_M | 6,988 GB | 0,0052 | 96,36% | 0,0195 | 95,44% |
| Q4_K_M | 6,146 GB | 0,0154 | 94,22% | 0,0394 | 93,38% |
| Q4_K_S | 5,751 GB | 0,0171 | 93,95% | 0,0407 | 92,65% |
| IQ4_NL | 5,465 GB | 0,0231 | 93,04% | 0,0698 | 90,92% |
| IQ4_XS-imat | 5,262 GB | 0,0197 | 93,53% | 0,0731 | 92,08% |
| Q3_K_M | 4,967 GB | 0,0538 | 89,25% | 0,0872 | 87,80% |
| IQ3_M | 4,721 GB | 0,0532 | 89,38% | 0,0854 | 87,77% |
| IQ3_S | 4,598 GB | 0,0583 | 89,03% | 0,0941 | 87,03% |
| IQ3_XXS | 4,226 GB | 0,0994 | 85,34% | 0,1503 | 83,53% |
| Q2_K | 4,006 GB | 0,1824 | 80,50% | 0,2639 | 77,96% |
| IQ2_M | 3,946 GB | 0,1583 | 81,93% | 0,2030 | 79,61% |
| IQ2_S | 3,783 GB | 0,2159 | 79,48% | 0,2787 | 76,87% |
| IQ2_XS | 3,626 GB | 0,2534 | 77,79% | 0,3471 | 74,14% |
| IQ2_XXS | 3,443 GB | 0,3427 | 73,97% | 0,5107 | 68,97% |
| IQ1_M | 3,240 GB | 0,5949 | 65,25% | 0,8739 | 60,01% |
| IQ1_S | 3,118 GB | 0,7186 | 62,56% | 1,0391 | 55,22% |

El autor añade comparativas con cuantizaciones rivales en BENCHMARKS.md y accuracy-by-size.csv, no incluidas en detalle en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el rango de archivos va de 3,1 GB (IQ1_S) a 10,0 GB (Q8_0); con Q4_K_M (6,15 GB) e IQ4_XS-imat (5,26 GB) el autor declara compatibilidad con GPU de 12 GB o mas y con Apple Silicon a hasta 128K de contexto.
- GPU recomendadas: cualquier GPU con 12 GB o mas de VRAM (la card lo indica de forma generica; no se enumeran modelos concretos como A100, H100 o RTX 4090).
- GPU de consumo: si cabe en tarjetas de gama media-alta de 12 GB y superiores segun la declaracion del autor; no se confirma compatibilidad con tarjetas de 8 GB.
- Opciones de despliegue: llama.cpp, con invocacion `llama-cli -hf Xylolabs/GLM-4.6V-Flash-Text-GGUF:Q4_K_M --jinja -ngl 99`; el modelo tambien esta marcado como `endpoints_compatible`. No se mencionan otros runners como vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no se han publicado medidas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Datos de rendimiento |
|---|---|---|---|---|---|
| Xylolabs/GLM-4.6V-Flash-Text-GGUF | 9.400.279.040 | Hasta 128K (declarado con cuantizaciones concretas) | MIT | Hugging Face, GGUF, llama.cpp | Tabla de fidelidad KL/top-1 respecto a BF16 |
| zai-org/GLM-4.6V-Flash (modelo base) | No disponible | No disponible | No disponible en la informacion | Hugging Face | No disponible |
| Qwen3-8B | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |
| Llama 3.1 8B Instruct | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |

La unica comparativa directa documentada en la informacion disponible es frente al propio modelo base y frente a otras cuantizaciones del mismo autor (BENCHMARKS.md, accuracy-by-size.csv); para el resto no se dispone de datos verificados.

## Limitaciones y advertencias
- Elimina la vision del modelo base: la variante es solo texto, por lo que cualquier tarea multimodal (OCR, descripcion de imagenes, QA visual) no funciona.
- Idiomas limitados a ingles y coreano segun los metadatos; no se garantiza calidad en castellano aunque el modelo pueda producir texto espanol.
- La cuantizacion introduce perdida medible: en Q4_K_M el acuerdo top-1 cae a 94,22% en WikiText-2; en configuraciones Q2/IQ1 el degradado es severo (IQ1_S: 62,56% / 55,22%).
- En tareas de codigo y matematicas el autor no publica metricas especificas, de modo que la fidelidad medica en corpus generico (KL sobre WikiText-2) no garantiza el mismo comportamiento en codigo o razonamiento.
- No se indica si el modelo base fue sometido a RLHF, filtrase de seguridad o mitigaciones de alucinacion; apliquese control de calidad en produccion.
- Licencia MIT aplicada por Xylolabs a la cuantizacion; el autor no detalla terminos adicionales del modelo base mas alla de citarlo.
- La card documenta `<think>` como etiqueta de razonamiento del modelo base; la informacion disponible no confirma si la version solo-texto mantiene esa etiqueta ni su comportamiento.
- El repositorio ocupa 91,5 GB en total por contener las 18 cuantizaciones; descargar solo el archivo necesario en lugar de clonar el repo completo.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Text-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/glm-4.6v-flash-text-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Tensix BFP GPTQ (autor): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Text-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Text-GGUF/blob/main/accuracy-by-size.csv
- Sidcar imatrix: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Text-GGUF/blob/main/GLM-4.6V-Flash-Text.imatrix
