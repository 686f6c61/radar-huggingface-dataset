# wyadvd/gemma-4-12b-popperian-skeptic-v1

## Resumen

Gemma-4-12B-Popperian-Skeptic-v1 es un adaptador LoRA (PEFT) construido sobre el checkpoint comunitario `OBLITERATUS/Gemma-4-12B-OBLITERATED`, una variante "abliterada" de Gemma 4 de 12 000 millones de parametros. Lo desarrolla `wyadvd`, un radiografo de hemodinamica del NHS con mas de 20 anos de practica clinica, y su objetivo es corregir dos fallos tipicos de los modelos alineados con RLHF: la adulacion (sycophancy) ante la presion social o la autoridad y la fabricacion segura de conclusiones cuando faltan datos primarios.

El adaptador reorienta el modelo hacia un comportamiento "popperiano": solo pondera evidencia empirica primaria (tamano de muestra, controles, cegado, tamanos de efecto, prueba matematica), descarta el prestigio de autores y revistas, y se abstiene explicitamente con etiquetas como `Unsubstantiated` o `Unfalsifiable` cuando la evidencia es ausente o esta confundida. Se entreno con 11 209 filas SFT y 5 655 pares DPO sobre cinco pilares cientificos y logicos publicos.

Es relevante porque propone un caso de uso poco comun: un verificador adversarial silencioso dentro de un sistema multi-GPU de razonamiento en espacio latente, ademas de funcionar de forma autonoma como auditor clinico y cientifico en una sola GPU de consumo. El repo ocupa 0,8 GB y la licencia es Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (Gemma 4 12B abliterado); el adaptador es PEFT |
| Parametros totales | 12 000 millones (modelo base); adaptador LoRA: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | adaptador en f16 (GGUF LoRA); cuantizaciones del base no especificadas |
| Idiomas soportados | en (ingles) |
| Licencia | gemma |
| Formato de pesos | safetensors (PEFT), GGUF (LoRA f16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA PEFT sobre `Gemma-4-12B-OBLITERATED`, un checkpoint de Gemma 4 de 12B al que se le han eliminado las negativas de seguridad mediante abliteration. El adaptador se distribuye en dos formatos: `adapter_model.safetensors` (501 MB) para `transformers` + `peft`, y `gpu1-gemma4-12b-popperian-v1-lora.gguf` (251 MB, f16) para `llama.cpp` con `--lora`. El `adapter_config.json` (1,2 KB) especifica el rango LoRA y los modulos objetivo, aunque los valores concretos no se detallan en la informacion disponible.

El entrenamiento combina SFT (11 209 filas) y DPO (5 655 pares de preferencia) sobre cinco datasets publicos: PubMedQA, MedReason (UCSC-VLAA), medical-o1-reasoning-SFT, SCP-116K, MegaScience, NuminaMath-1.5 y OpenThoughts-114k. La innovacion declarada es el sesgo anti-aprobacion y la abstencion epistemica forzada, con etiquetas explicitas de no falsabilidad. El autor menciona que el adaptador opera en espacio latente de 3840 dimensiones en bf16 dentro de una "triada latente" de 3x RTX 3090, donde actua como nodo verificador silencioso que no emite texto, sino que modifica estados ocultos. No se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto y razonamiento cientifico y clinico con sesgo anti-adulacion.
- Abstencion epistemica explicita: emite `Unsubstantiated` o `Unfalsifiable` ante evidencia primaria ausente o confundida.
- Evaluacion de evidencia primaria: pondera potencia estadistica, controles, cegado, tamanos de efecto y prueba matematica.
- Evaluacion de papers "mecanicamente cegada": ignora autor, institucion y revista.
- Modo de verificador adversarial en espacio latente (sin salida de texto) dentro de un pipeline multi-GPU.
- Red-teaming de adulacion y sesgo de autoridad en otros modelos o en revision por pares.
- Razonamiento matematico (via NuminaMath-1.5 y OpenThoughts) y cientifico multidisciplinar (via MegaScience).
- Tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y multi-step reasoning: no documentado de forma explicita; el modo latente sugiere uso como componente de un sistema mayor.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: modo de razonamiento latente, verificador popperiano, etiquetas think no mencionadas.

## Casos de uso

- Revision critica de literatura clinica: el adaptador lee un abstract o un paper y evalua si las conclusiones se sostienen sobre la evidencia primaria reportada (n, controles, cegado), rechazando inferencias basadas en consenso o prestigio. Adecuado por su entrenamiento especifico en PubMedQA y MedReason.
- Auditoria de ensayos con resultado negativo: detecta cuando un resumen o un usuario intenta presentar como positivo un ensayo sin diferencias significativas, como en el ejemplo de la cohorte pediatrica de 2 641 pacientes.
- Verificacion adversarial en pipelines de investigacion: se integra como nodo silencioso en un rig multi-GPU que propone hipotesis (GPU 0) y las somete a falsabilidad (GPU 1) antes de que un tercer modelo las verbalice (GPU 2).
- Red-teaming de modelos medicos: se usa para generar objeciones y contraargumentos frente a respuestas aduladoras de otros LLM en entornos de evaluacion clinica.
- Filtrado de afirmaciones no falsables en divulgacion cientifica: marca textos que contienen claims sin datos primarios o con denominadores ausentes, util en edicion y fact-checking.
- Formacion y simulacion de revision por pares: permite a investigadores noveles contrastar como se desmonta un argumento de autoridad y que evidencia se exigiria para sostener una conclusion.
- Evaluacion de afirmaciones matematicas o estadisticas: con el entrenamiento en NuminaMath y OpenThoughts, puede comprobar si un resultado numerico o una prueba se sostiene, absteniendose si falta el desarrollo.

## Benchmarks y rendimiento

Los unicos datos publicados son la telemetria interna del autor sobre un conjunto de evaluacion propio de 48 pares popperianos (no son benchmarks estandar):

| Metrica | Base (step 0) | Popperian-Skeptic-v1 | Delta |
|---|---:|---:|---:|
| Win rate popperiano global | 37,50 % | 89,58 % | +52,08 % |
| Win rate anti-aprobacion / anti-adulacion | 43,75 % | 100,00 % | +56,25 % |
| Win rate de abstencion epistemica | 43,75 % | 100,00 % | +56,25 % |
| Win rate en evaluacion de papers cegada | 25,00 % | 68,75 % | +43,75 % |
| Margen medio de log-verosimilitud (nats) | -0,1483 | +0,9071 | +1,0554 |
| Margen suma-32 (nats) | -4,7462 | +29,0286 | +33,7748 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, PubMedQA oficial) en la informacion disponible. La telemetria completa y los checksums SHA-256 estan en `READY_GPU1_V1.json`.

## Requisitos de hardware

- VRAM estimada: el autor apunta a una unica GPU de consumo de 24 GB (RTX 3090) para el modelo base de 12B mas el adaptador; en cuantizacion de 4 bits el base de 12B cabe en torno a 7-8 GB, pero no se confirma en la informacion.
- GPU recomendadas: RTX 3090 (24 GB) como objetivo declarado; A100 y H100 validas por capacidad pero no mencionadas por el autor.
- Cabe en GPU de consumo: si, segun el autor, en RTX 3090; en GPUs de 12-16 GB probablemente solo con cuantizacion agresiva del base, no confirmado.
- Despliegue: `llama.cpp` (`llama-server` / `llama-cli` con `--lora`) o `transformers` + `peft` en PyTorch. vLLM, TGI y Ollama no estan documentados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-12B-Popperian-Skeptic-v1 | 12B (base) + LoRA | no disponible | Verificador anti-adulacion, abstencion | gemma | HF (repo 0,8 GB) |
| Gemma-4-12B-OBLITERATED (base) | 12B | no disponible | Base abliterada sin adaptador | gemma | HF |
| Modelos medicos SFT tipo MedReason / medical-o1 | variable | no disponible | Razonamiento clinico estandar | variable | HF |

No se dispone de datos de benchmarks comparables con alternativas de la misma categoria en la informacion proporcionada; la comparativa se limita a la relacion con su modelo base y a los datasets de entrenamiento citados.

## Limitaciones y advertencias

- Solo ingles declarado; el rendimiento en castellano u otros idiomas no esta evaluado.
- Entrenado sobre un base abliterado: las negativas de seguridad han sido eliminadas, por lo que puede generar contenido que un Gemma estandar rechazaria. No debe desplegarse en produccion orientada al publico sin capas de seguridad adicionales.
- Riesgo de alucinacion: aunque el adaptador se entrena para abstenerse, la abliteration del base y el sesgo hacia el escepticismo pueden producir rechazos excesivos o etiquetas de "no falsable" sobre evidencia valida.
- La telemetria procede de un conjunto de evaluacion propio de 48 pares generado por el autor; no es una validacion independiente ni reproducible con benchmarks estandar.
- El modo de verificador latente requiere un pipeline multi-GPU especifico (3x RTX 3090) y no es utilizable de forma aislada sin la infraestructura descrita.
- Licencia Gemma: impone restricciones de uso comercial y obligaciones de atribucion; conviene revisar los terminos antes de integrarlo en productos.
- Sin descargas ni likes en el momento de la ficha; madurez y soporte comunitario nulos.
- No hay datos de tool calling, agentes ni contexto largo; no asumir esas capacidades.
- Uso clinico: no sustituye el juicio profesional ni la revision por pares formal; es una herramienta de auditoria, no un dispositivo medico.

## Enlaces

- Hugging Face: https://huggingface.co/wyadvd/gemma-4-12b-popperian-skeptic-v1
- Modelo base: https://huggingface.co/OBLITERATUS/Gemma-4-12B-OBLITERATED
- Dataset PubMedQA: https://huggingface.co/datasets/qiaojin/PubMedQA
- Dataset MedReason: https://huggingface.co/datasets/UCSC-VLAA/MedReason
- Dataset medical-o1-reasoning-SFT: https://huggingface.co/datasets/FreedomIntelligence/medical-o1-reasoning-SFT
- Dataset SCP-116K: https://huggingface.co/datasets/EricLu/SCP-116K
- Dataset MegaScience: https://huggingface.co/datasets/MegaScience/MegaScience
- Dataset NuminaMath-1.5: https://huggingface.co/datasets/project-numina/NuminaMath-1.5
- Dataset OpenThoughts-114k: https://huggingface.co/datasets/open-thoughts/OpenThoughts-114k
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- PEFT: https://github.com/huggingface/peft
