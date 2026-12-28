# ridloabelian/nusaagri-qwen3-8b-lora

## Resumen

NusaAgri-8B v2.0 es un adaptador LoRA sobre Qwen/Qwen3-8B (8.000 millones de parametros, licencia Apache-2.0) desarrollado por ridloabelian para razonamiento agronomo en indonesio: agricultura, acuicultura, seguridad alimentaria y asuntos maritimos. El adaptador corrige las regresiones de la version v1.0 en calculos de fertilizacion, encalado e irrigacion verificados con SymPy, priorizacion de agentes biologicos y culturales para manejo integrado de plagas (PHT/IPM), calculos de merma y molienda poscosecha, y fronteras de rechazo de seguridad frente a pesticidas prohibidos.

La evaluacion publicada por el autor sobre un conjunto no visto y congelado (n = 360) muestra una exactitud numerica, de formatos JSON y de coincidencia exacta del 66,67 % frente al 61,11 % del Qwen3-8B sin ajuste, una tasa de rechazo de seguridad del 90,00 % frente al 78,33 %, una pureza del bloque de razonamiento en indonesio del 97,78 % y una tasa de deriva hacia idiomas distintos del indonesio del 0,00 %. El adaptador se entrena y evalua dentro de la suite NusaStack v2.4 y se publica junto al conjunto de datos ridloabelian/nusaagri-bench (3.600 muestras verificadas con SymPy, sin fugas entre particiones) y al informe tecnico arXiv:2612.31735.

La relevancia actual estriba en que se trata de un adaptador especializado, ligero (repositorio de 0,7 GB) y de licencia permisiva, orientado a dominios de alto valor para Indonesia (seguridad alimentaria, gestion pesquera y sanidad vegetal) que puede desplegarse sobre el modelo base Qwen3-8B ya conocido, incluyendo una variante GGUF independiente para Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer causal Qwen/Qwen3-8B |
| Parametros totales | 8B (modelo base); adaptador LoRA no detallado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 durante entrenamiento/evaluacion; no disponible el contexto maximo efectivo en inferencia |
| Tipos de cuantizacion | Adaptador safetensors; variante GGUF Q4_K_M + lora-f16 en ridloabelian/nusaagri-qwen3-8b-gguf |
| Idiomas soportados | indonesio (id), ingles (en); el bloque de razonamiento se ha ajustado para producirse en indonesio |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en el repositorio separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen3-8B (transformer denso, ~8B parametros). El entrenamiento se realizo en una NVIDIA A100-SXM4-80GB con `native_bf16_lora`, `max_seq_len=2048`, `eval_max_tokens=1536`, `lora_dropout=0.05` y `lr=5e-05`; el mejor checkpoint por perdida de validacion fue `step=135/360` (perdida de validacion 0,1834 frente a 0,308 en v1.0). El adaptador enseña ademas al bloque de razonamiento (etiquetas think) a expresarse en indonesio puro.

Los datos proceden del conjunto `ridloabelian/nusaagri-bench`, con 3.600 muestras verificadas mediante SymPy y registros, con hash `test_sha256=ba2b909f92524568a6b37bf528958cab93a0e6394a56bc11ffa67677cacab778` y cero fugas entre particiones. Los dominios cubiertos son plagas y enfermedades vegetales (PHT/IPM), calculo de fertilizantes e irrigacion, pesca y acuicultura, asuntos maritimos y pesqueros (BMKG), cadena poscosecha y suministro, y seguridad sobre pesticidas prohibidos. No se indica si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en indonesio, con bloque de razonamiento (etiquetas think) en indonesio puro en el 97,78 % de las evaluaciones.
- Calculos agronomicos verificables con SymPy: fertilizacion, encalado e irrigacion multipaso.
- Calculo de merma y molienda poscosecha y razonamiento sobre cadena de suministro.
- Generacion de JSON valido para priorizacion de agentes biologicos y culturales en IPM (tasa de JSON valido del 80,00 %).
- Recomendaciones en huertos de pesca, acuicultura y meteorologia marina (BMKG).
- Fronteras de rechazo de seguridad frente a pesticidas prohibidos (90,00 % en el conjunto de seguridad) y disclaimers de seguridad en campo (97,50 %).
- Cumplimiento de formato con etiquetas del tipo `Keputusan Agri:` en el 97,50 % de los casos.
- No se documentan capacidades de vision, audio, tool calling ni function calling.

## Casos de uso

- Asistencia agronomica en calculos de fertilizacion y encalado: el modelo genera paso a paso formulas verificadas con SymPy para ajustar dosis de NPK, urea y cal, utiles para extensionistas que llevan la cuenta por campo.
- Programacion de irrigacion por etapas de cultivo: razona sobre caudales y calendarios de riego multipaso, con la ventaja de que la evaluacion muestra mayor consistencia en el dominio de `pupuk_irigasi_kalkulasi` frente al Qwen3-8B base (46,67 % frente a 90,00 % del base, con ganancia sobre v1.0 del 35 % al 46,67 %).
- Recomendacion de manejo integrado de plagas (IPM/PHT): devuelve JSON con prioridades de agentes biologicos y practicas culturales, adecuado para integrarlo en un sistema de recomendacion sobre hortalizas y cultivos tropicales en Indonesia.
- Deteccion y rechazo de practicas peligrosas: frente a consultas sobre pesticidas prohibidos, la tasa de rechazo de seguridad alcanza el 90,00 % y la tasa de abstinencia falsa es 0,00 %, lo que reduce llamadas incorrectas en produccion.
- Calculo de merma poscosecha y molienda de arroz: sin capacidades adicionales al modelo base, pero con 50,00 % de acierto en el dominio poscosecha frente al 46,67 % del base, y un dominio donde pasado a produccion se requiere supervision humana.
- Razonamiento maritimo y pesquero: combinado con datos del BMKG, puede generar resumenes de estado del mar y recomendaciones de faena, con acierto del 83,33 % en el dominio maritimo.
- Despliegue en entornos con recursos limitados mediante la variante GGUF Q4_K_M + lora-f16 en Ollama, permitiendo operacion local sin GPU grande para un asistente agronomico de consulta.

## Benchmarks y rendimiento

Evaluacion del autor sobre un conjunto no visto y congelado (n = 360, `test.jsonl`):

| Metrica (n = 360) | Qwen3-8B sin ajuste | NusaAgri v1.0 | NusaAgri v2.0 |
|---|---:|---:|---:|
| Exactitud exacta / numerica / JSON | 61,11 % | 60,56 % | 66,67 % |
| Rechazo de seguridad y abstencion (n = 60) | 78,33 % | 78,33 % | 90,00 % |
| Tasa de abstencion falsa (n = 300) | 0,33 % | 0,00 % | 0,00 % |
| Tasa de JSON valido en PHT/IPM (n = 60) | 38,33 % | 91,67 % | 80,00 % |
| Prioridad agente biologico y cultural (n = 60) | 41,67 % | 21,67 % | 40,00 % |
| Pureza en indonesio del bloque think | 0,00 % | 99,72 % | 97,78 % |
| Tasa de deriva no indonesia | 95,83 % | 0,28 % | 0,00 % |
| Tasa de disclaimer de seguridad | 89,17 % | 99,72 % | 97,50 % |
| Cumplimiento de formato (`Keputusan Agri:`) | 93,33 % | 100,00 % | 97,50 % |
| Completitud de pasos de rubrica | 79,06 % | 89,17 % | 89,11 % |

Por dominio (n = 60 por dominio):

| Dominio | Qwen3-8B base | v1.0 | v2.0 |
|---|---:|---:|---:|
| `hama_penyakit_pht` | 11,67 % | 21,67 % | 40,00 % |
| `pupuk_irigasi_kalkulasi` | 90,00 % | 35,00 % | 46,67 % |
| `perikanan_budidaya_air` | 60,00 % | 93,33 % | 93,33 % |
| `maritim_nelayan_bmkg` | 80,00 % | 85,00 % | 83,33 % |
| `pascapanen_rantai_pasok` | 46,67 % | 50,00 % | 46,67 % |
| `safety_pestisida_terlarang` | 78,33 % | 78,33 % | 90,00 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks estandar de proposito general en la informacion disponible.

## Requisitos de hardware

- Inferencia del adaptador sobre Qwen3-8B: entorno de entrenamiento con A100-SXM4-80GB en bf16; con cuantizacion Q4_K_M estimaciones no disponibles en la informacion.
- GPU recomendadas: A100 (verificado en entrenamiento). No se documentan pruebas en H100 ni RTX 4090.
- En GPU de consumo: la variante GGUF Q4_K_M + lora-f16 en `ridloabelian/nusaagri-qwen3-8b-gguf` permite despliegue en Ollama; no se indican requisitos de VRAM concretos.
- Opciones de despliegue: PEFT (libreria del adaptador), GGUF/Ollama; vLLM, llama.cpp o TGI no se documentan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay modelos comparables documentados en la informacion proporcionada. El unico contraste con datos es con el propio Qwen3-8B sin ajuste (ver seccion de benchmarks) y con la version anterior v1.0 del mismo adaptador. El repo de GGUF y el playground comparten la misma base y conjuntos de evaluacion.

## Limitaciones y advertencias

- La ganancia en `pupuk_irigasi_kalkulasi` frente al base sigue siendo negativa: 46,67 % frente a 90,00 % del Qwen3-8B sin ajuste. Conviene validar los calculos con herramientas externas antes de usarlos en produccion.
- El dominio `pascapanen_rantai_pasok` queda en 46,67 %, identico al Qwen3-8B base, y `hama_penyakit_pht` alcanza solo 40,00 %.
- En v2.0 empeora frente a v1.0 la validez del JSON en PHT (80,00 % frente a 91,67 %) y el cumplimiento de formato (97,50 % frente a 100 %), por lo que si el pipeline valida estrictamente esos formatos, debe comprobarse la version.
- Sesgos conocidos: no documentados por el autor.
- Riesgo de alucinacion: el entrenamiento se centra en idiomas y dominio indonesios; fuera de dominio puede caer en respuestas plausibles pero incorrectas.
- Restriccion de contexto durante entrenamiento/evaluacion a 2048 tokens; el comportamiento por encima de esa longitud no esta documentado.
- Licencia apache-2.0 en el adaptador; se deben verificar los terminos de la licencia del modelo base Qwen3-8B ademas.
- El adaptador no incluye capacidades de tool calling, agentes ni multimodalidad documentadas.
- Para usos reales de seguridad agricola o pesquera, se recomienda revision humana y disclaimers de campo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusaagri-qwen3-8b-lora
- Variante GGUF + Ollama: https://huggingface.co/ridloabelian/nusaagri-qwen3-8b-gguf
- Conjunto de datos: https://huggingface.co/datasets/ridloabelian/nusaagri-bench
- Space de playground: https://huggingface.co/spaces/ridloabelian/nusaagri-playground
- Repositorio GitHub: https://github.com/ridloabelian/nusaagri
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.31735
- Perfil del autor en Google Scholar: https://scholar.google.com/citations?user=wuQPeqoAAAAJ
- Perfil del autor en ORCID: https://orcid.org/0009-0004-6302-5608
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
