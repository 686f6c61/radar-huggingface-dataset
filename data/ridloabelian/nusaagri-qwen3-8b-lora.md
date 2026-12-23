# ridloabelian/nusaagri-qwen3-8b-lora

## Resumen

NusaAgri-8B v2.0 LoRA es un adaptador PEFT (LoRA) en castellano de origen indonesio que especializa el modelo base Qwen/Qwen3-8B (Apache-2.0) en razonamiento agronomico, seguridad alimentaria, acuicultura y asuntos maritimos para el contexto indonesio. Lo desarrolla el autor independiente ridloabelian como parte de la suite NusaStack v2.4 y del benchmark NusaBench 1.0, y se publica bajo licencia Apache-2.0 con un unico archivo de pesos de 0,7 GB.

El adaptador no modifica la arquitectura del modelo base: hereda el transformer decoder-only de Qwen3-8B (8.000 millones de parametros, contexto nativo de 32.768 tokens en el modelo base) y anade un entrenamiento supervisado con LoRA sobre un conjunto de datos verificado mediante SymPy y registros, con 3.600 muestras y cero fugas entre particiones. Su interes practico radica en que corrige regresiones de la version 1.0 en calculos de fertilizantes, encalado e irrigacion, priorizacion de agentes biologicos de manejo integrado de plagas (PHT), calculos de poscosecha y limites de rechazo por seguridad, manteniendo el modo de razonamiento en indonesio puro mediante etiquetas think.

La relevancia actual es doble: por un lado, demuestra un flujo de especializacion de bajo coste sobre un modelo abierto de 8B para un dominio vertical con requisitos verificables; por otro, publica evaluaciones sobre un benchmark congelado (n = 360) que permiten comparar base, v1.0 y v2.0 con metricas concretas de exactitud, validez de JSON, rechazo seguro y pureza idiomatica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) con adaptador LoRA (PEFT) |
| Parametros totales | 8.000 millones (modelo base Qwen/Qwen3-8B); el adaptador LoRA anade un numero de parametros no especificado en la informacion disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el modelo base Qwen3-8B soporta 32.768 tokens nativos |
| Tipos de cuantizacion | Adaptador en safetensors (f16/bf16); existe una version GGUF Q4_K_M + lora-f16 en ridloabelian/nusaagri-qwen3-8b-gguf |
| Idiomas soportados | Indonesio (id) y ingles (en); el razonamiento se emite en indonesio |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF disponible en el repositorio GGUF asociado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen3-8B, un transformer decoder-only de 8.000 millones de parametros. El adaptador se entrena con PEFT en precision nativa bf16 sobre una NVIDIA A100-SXM4-80GB (79,3 GB de VRAM), con max_seq_len=2048, eval_max_tokens=1536, lora_dropout=0,05 y tasa de aprendizaje 5e-05. El mejor checkpoint de validacion se selecciona en el paso 135 de 360, con best_val_loss de 0,1834 frente a 0,308 en la version 1.0.

Los datos de entrenamiento provienen del dataset ridloabelian/nusaagri-bench, con 3.600 muestras verificadas mediante SymPy y registros, sin fugas entre particiones y con un test congelado (test_sha256=ba2b909f92524568a6b37bf528958cab93a0e6394a56bc11ffa67677cacab778). La especializacion cubre seis dominios: plagas y enfermedades con manejo integrado (hama_penyakit_pht), calculos de fertilizantes e irrigacion (pupuk_irigasi_kalkulasi), pesca y acuicultura (perikanan_budidaya_air), asuntos maritimos y meteorologia BMKG (maritim_nelayan_bmkg), poscosecha y cadena de suministro (pascapanen_rantai_pasok) y seguridad frente a pesticidas prohibidos (safety_pestisida_terlarang). No se especifica en la informacion disponible el uso de RLHF o DPO; el entrenamiento descrito es de ajuste supervisado con LoRA.

## Capacidades

- Generacion de texto y razonamiento en indonesio con etiquetas think para el modo de pensamiento.
- Calculo simbolico verificado de dosis de fertilizantes, encalado e irrigacion (evaluado con SymPy).
- Clasificacion y priorizacion de agentes biologicos y practicas culturales en manejo integrado de plagas (PHT), con salida JSON.
- Calculos de poscosecha: mermas, contraccion y rendimiento de molienda.
- Dominio de acuicultura y pesca: recomendaciones sobre calidad de agua, especies y manejo de estanques.
- Dominio maritimo y meteorologico: interpretacion de alertas BMKG y recomendaciones para pescadores.
- Rechazo seguro (safety refusal) ante consultas sobre pesticidas prohibidos, con tasa de rechazo correcto del 90,00% en el conjunto de evaluacion.
- Cumplimiento de formato con la etiqueta de salida "Keputusan Agri:" (97,50% de cumplimiento).
- Capacidad multilingue limitada a indonesio e ingles; el razonamiento se mantiene en indonesio puro (97,78% de pureza).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistencia tecnica agronomica a pequenos productores: el modelo responde en indonesio a consultas sobre dosis de fertilizante, encalado e irrigacion con calculos verificados, adecuado porque el entrenamiento incluye validacion simbolica con SymPy en el dominio pupuk_irigasi_kalkulasi.
- Gestion integrada de plagas (PHT): genera recomendaciones priorizadas en JSON sobre agentes biologicos y practicas culturales, util para sistemas de extension agricola que necesitan salida estructurada y auditable.
- Seguridad en el uso de pesticidas: actua como primera barrera de filtrado rechazando consultas sobre productos prohibidos (90,00% de rechazo correcto en el benchmark), adecuado para portales de consulta publica donde no se puede dar asesoramiento peligroso.
- Planificacion de poscosecha y cadena de suministro: calcula mermas y rendimiento de molienda para cooperativas, con la ventaja de que el dominio pascapanen_rantai_pasok esta representado en el entrenamiento aunque con margen de mejora (46,67% de exactitud).
- Soporte a pescadores y acuicultores: interpreta alertas meteorologicas BMKG y ofrece recomendaciones de manejo de estanques; el dominio perikanan_budidaya_air alcanza el 93,33% de exactitud, el mejor resultado del modelo.
- Despliegue en entornos con recursos limitados: al ser un adaptador LoRA sobre un modelo de 8B con version GGUF Q4_K_M, puede ejecutarse en estaciones de trabajo o servidores modestos para consultas de campo sin conexion.
- Integracion en pipelines de evaluacion de dominio: sirve como referencia reproducible para comparar especializacion vertical sobre modelos abiertos, dado el benchmark congelado con hash publicado.

## Benchmarks y rendimiento

Evaluacion sobre el conjunto de test congelado (n = 360) del benchmark ridloabelian/nusaagri-bench:

| Metrica (n = 360) | Qwen3-8B sin ajustar | NusaAgri v1.0 | NusaAgri v2.0 | Ganancia vs base | Ganancia vs v1.0 |
|---|---:|---:|---:|---:|---:|
| Exactitud exacta / numerica / JSON | 61,11% | 60,56% | 66,67% | +5,56 pp | +6,11 pp |
| Rechazo seguro y abstencion (n = 60) | 78,33% | 78,33% | 90,00% | +11,67 pp | +11,67 pp |
| Tasa de falsa abstencion (n = 300) | 0,33% | 0,00% | 0,00% | -0,33 pp | 0,00 pp |
| Validez JSON de PHT (n = 60) | 38,33% | 91,67% | 80,00% | +41,67 pp | -11,67 pp |
| Prioridad de agentes biologicos y culturales PHT (n = 60) | 41,67% | 21,67% | 40,00% | -1,67 pp | +18,33 pp |
| Pureza de etiquetas think en indonesio | 0,00% | 99,72% | 97,78% | +97,78 pp | -1,94 pp |
| Tasa de deriva a otro idioma | 95,83% | 0,28% | 0,00% | -95,83 pp | -0,28 pp |
| Tasa de aviso de seguridad en campo | 89,17% | 99,72% | 97,50% | +8,33 pp | -2,22 pp |
| Cumplimiento de formato ("Keputusan Agri:") | 93,33% | 100,00% | 97,50% | +4,17 pp | -2,50 pp |
| Completitud de pasos de rubrica | 79,06% | 89,17% | 89,11% | +10,05 pp | -0,06 pp |

Resultados por dominio (n = 60 por dominio, test congelado):

| Dominio (n = 60) | Qwen3-8B base | NusaAgri v1.0 | NusaAgri v2.0 |
|---|---:|---:|---:|
| hama_penyakit_pht | 11,67% | 21,67% | 40,00% |
| pupuk_irigasi_kalkulasi | 90,00% | 35,00% | 46,67% |
| perikanan_budidaya_air | 60,00% | 93,33% | 93,33% |
| maritim_nelayan_bmkg | 80,00% | 85,00% | 83,33% |
| pascapanen_rantai_pasok | 46,67% | 50,00% | 46,67% |
| safety_pestisida_terlarang | 78,33% | 78,33% | 90,00% |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-8B en bf16 requiere aproximadamente 16 GB de VRAM; en cuantizacion Q4_K_M, alrededor de 5-6 GB.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA A100-SXM4-80GB; para inferencia son adecuadas A100, H100, L40S o RTX 4090 (24 GB) en bf16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 o GPUs con 12-16 GB usando cuantizacion GGUF Q4_K_M.
- Opciones de despliegue: llama.cpp y Ollama mediante el repositorio GGUF asociado (Q4_K_M + lora-f16); vLLM y TGI para el modelo base con adaptador PEFT; la libreria PEFT permite cargar el adaptador sobre Qwen3-8B en frameworks de inferencia compatibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaAgri-8B v2.0 LoRA | 8.000 M (base) + adaptador LoRA | No disponible en la model card (base: 32.768 tokens) | Especializacion agronomica y maritima en indonesio | Apache-2.0 | Hugging Face (adaptador y GGUF) |
| Qwen/Qwen3-8B | 8.000 M | 32.768 tokens | Modelo generalista multilingue | Apache-2.0 | Hugging Face |
| NusaAgri-8B v1.0 LoRA | 8.000 M (base) + adaptador LoRA | No disponible | Version anterior del mismo adaptador | Apache-2.0 | Hugging Face |

La comparativa con otros modelos especializados en agricultura o en indonesio no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El dominio pupuk_irigasi_kalkulasi obtiene un 46,67% de exactitud en v2.0, inferior al 90,00% del modelo base sin ajustar: el adaptador degrada el rendimiento en calculos de fertilizantes e irrigacion respecto al Qwen3-8B original.
- La validez JSON de PHT baja de 91,67% en v1.0 a 80,00% en v2.0, y la prioridad de agentes biologicos se queda en 40,00%, por debajo del 41,67% del modelo base.
- El dominio de poscosecha y cadena de suministro no mejora respecto al base (46,67% en ambos), lo que limita su uso en ese ambito.
- La pureza de etiquetas think en indonesio es del 97,78% en v2.0, ligeramente inferior al 99,72% de v1.0, y la tasa de aviso de seguridad en campo baja del 99,72% al 97,50%.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion fuera del benchmark de dominio; en calculos agronomicos conviene validar las salidas numericas.
- El modelo esta orientado al contexto indonesio (BMKG, PHT, normativa local); su utilidad fuera de Indonesia no esta evaluada.
- La model card no documenta sesgos conocidos ni evaluaciones de robustez fuera del benchmark propio.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el adaptador hereda las condiciones del modelo base Qwen3-8B, tambien Apache-2.0.
- El adaptador requiere cargarse sobre Qwen/Qwen3-8B; no es un modelo autonomo en safetensors y necesita el repositorio GGUF para despliegue con llama.cpp u Ollama.
- El numero de descargas (58) y de likes (0) indica una adopcion muy limitada, sin validacion independiente de la comunidad.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/ridloabelian/nusaagri-qwen3-8b-lora
- Repositorio GGUF y Ollama: https://huggingface.co/ridloabelian/nusaagri-qwen3-8b-gguf
- Dataset NusaAgri Bench: https://huggingface.co/datasets/ridloabelian/nusaagri-bench
- Space de demostracion: https://huggingface.co/spaces/ridloabelian/nusaagri-playground
- Repositorio en GitHub: https://github.com/ridloabelian/nusaagri
- Informe tecnico en arXiv: https://arxiv.org/abs/2612.31735
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
