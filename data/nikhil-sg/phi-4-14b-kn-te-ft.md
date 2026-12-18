# Nikhil-SG/phi-4-14b-kn-te-ft

## Resumen

`Nikhil-SG/phi-4-14b-kn-te-ft` es una coleccion de adaptadores PEFT (LoRA, DoRA, QLoRA e IA3), junto con checkpoints de ajuste completo, entrenados sobre `microsoft/phi-4` (14.660 millones de parametros) para adaptar el modelo base a dos idiomas dravidicos: kannada (`kn`) y telugu (`te`). El autor es Nikhil-SG y el trabajo se publica bajo licencia MIT, heredando la del modelo base.

El problema que aborda es la baja competencia de los modelos generalistas en lenguas dravidicas de bajos recursos: el phi-4 original obtiene un chrF++ medio de 23,17 en tareas de generacion en kannada y telugu, y los adaptadores elevan esa cifra hasta 26,12 (SFT bilingue conjunto) o 24,79 mediante una media lineal de pesos LoRA ejecutada en CPU sin coste adicional de GPU. La relevancia practica reside en que demuestra una comparativa controlada de metodos PEFT bajo datos e hiperparametros identicos, con un pipeline reproducible y una estrategia de fusion de adaptadores que retiene el 94,0 % del rendimiento monolingue.

El repositorio ocupa 59,9 GB e incluye FFT, LoRA, DoRA, QLoRA, IA3, fusiones TIES y lineal, SFT bilingue conjunto y una ablacion de rango LoRA (r = 4, 8, 32, 64). El contexto de entrenamiento se limito a 1.024 tokens, muy por debajo de la ventana nativa de phi-4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base `microsoft/phi-4`) con adaptadores PEFT |
| Parametros totales | 14.659 millones (base); adaptadores LoRA/DoRA/QLoRA: 21,30-21,70 M; IA3: 0,72 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens durante el entrenamiento; ventana nativa de phi-4 no indicada en la informacion disponible |
| Tipos de cuantizacion | QLoRA 4-bit NF4 (entrenamiento); el resto de adaptadores en BF16; no se documentan GGUF ni otras cuantizaciones de inferencia |
| Idiomas soportados | Kannada (`kn`), telugu (`te`) e ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptadores PEFT); checkpoints FFT en safetensors |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/phi-4`, un transformer decoder-only de 14.660 millones de parametros, y aplica adaptadores de bajo rango sobre todas las proyecciones de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). Los adaptadores IA3 se limitan a `k_proj`, `v_proj` y `down_proj`. La configuracion por defecto es r = 16, alpha = 32 y dropout 0,05, con un objetivo adicional de ablacion de rango en r = 4, 8, 32 y 64 para kannada.

Los datos provienen de `ai4bharat/indic-align` (subconjuntos Dolly y OpenAssistant), filtrados con pureza de script >= 0,70 y deduplicados, con 18.000 muestras de entrenamiento, 1.000 de validacion y 1.000 de test por idioma (40.000 en total). El entrenamiento usa BF16, 3 epocas, batch efectivo de 64, tasa de aprendizaje 2e-4 con schedule coseno y 3 % de warmup, optimizador AdamW-BnB de 8 bits y GPUs NVIDIA A100 de 80 GB. No se documenta RLHF ni DPO; el ajuste es SFT supervisado. Como innovacion destacable, el autor propone una fusion lineal de adaptadores LoRA independientes (0,5 * W_KN + 0,5 * W_TE) calculada en CPU con 0 horas de GPU, que retiene el 94,0 % del rendimiento monolingue y el 94,9 % del limite superior de SFT bilingue conjunto, frente a TIES-Merge con recorte de densidad del 50 %, que rinde peor (86,6 % de retencion).

## Capacidades

- Generacion de texto en kannada, telugu e ingles mediante adaptadores especificos o fusionados.
- Razonamiento y generacion de codigo heredados del modelo base phi-4 (no evaluados en la model card para los adaptadores).
- Soporte de conversacion multi-turno con prompts de instrucciones, segun el formato de `indic-align` (Dolly y OpenAssistant).
- Capacidad bilingue simultanea mediante `linear_merge_kn_te` o `joint_sft_kn_te`.
- Ajuste de bajo rango con varios metodos (LoRA, DoRA, QLoRA, IA3) que permiten seleccionar el compromiso entre coste de entrenamiento y calidad.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito. La model card no menciona etiquetas think.

## Casos de uso

- Generacion de respuestas en kannada y telugu para asistentes conversacionales: el adaptador monolingue o el fusionado permiten atender consultas en lengua local con un chrF++ de 26-27, frente a 22-23 del phi-4 sin ajustar, usando un unico checkpoint base y adaptadores intercambiables.
- Traduccion y parafraseo entre ingles y lenguas dravidicas: el entrenamiento sobre `indic-align` incluye pares de instruccion-respuesta que cubren reformulacion y traduccion, adecuado para pipelines de localizacion de contenidos.
- Clasificacion y etiquetado de texto en kannada y telugu: el modelo puede usarse como generador de etiquetas o resumenes en corpus de baja disponibilidad, con la ventaja de que los adaptadores ocupan solo 21 M de parametros y se pueden servir desde un mismo servidor base.
- Despliegue multi-tenant con un solo phi-4 en memoria: cargando el modelo base una vez y conmutando entre `lora_kannada`, `lora_telugu` y `linear_merge_kn_te` se reduce el coste de VRAM frente a mantener dos modelos completos.
- Investigacion en PEFT: el repositorio sirve como banco de pruebas reproducible para comparar LoRA, DoRA, QLoRA e IA3 bajo datos e hiperparametros identicos, con la ablacion de rango ya ejecutada.
- Generacion de datos sinteticos en lenguas dravidicas: el modelo ajustado puede producir corpus de instrucciones en kannada y telugu para aumentar datasets de entrenamiento de otros sistemas.
- Fine-tuning posterior sobre dominios concretos: al ser adaptadores PEFT, un equipo puede partir de `lora_kannada` o `lora_telugu` y continuar el ajuste en un dominio especifico (legal, sanitario) con requisitos de GPU reducidos.

## Benchmarks y rendimiento

Resultados sobre 1.000 muestras de test retenidas por idioma.

Comparativa monolingue de metodos PEFT:

| Idioma | Metodo | Parametros entrenables | Tiempo de entrenamiento | chrF++ | BLEU | COMET | BERTScore F1 | Perplejidad |
|---|---|---|---|---|---|---|---|---|
| Kannada | FFT | 14.659 M (100 %) | 64,97 h | 28,46 | 4,45 | 0,624 | 0,581 | 1,47 |
| Kannada | LoRA (r=16) | 21,30 M (0,15 %) | 8,84 h | 26,11 | 2,98 | 0,610 | 0,559 | 1,50 |
| Kannada | DoRA (r=16) | 21,70 M (0,15 %) | 16,00 h | 26,74 | 3,13 | 0,595 | 0,560 | 1,50 |
| Kannada | QLoRA (4-bit) | 21,30 M (0,15 %) | 11,94 h | 24,01 | 2,57 | 0,579 | 0,543 | 1,61 |
| Kannada | IA3 | 0,72 M (0,005 %) | 7,97 h | 24,58 | 2,51 | 0,584 | 0,549 | 1,60 |
| Telugu | FFT | 14.659 M (100 %) | 64,31 h | 29,08 | 5,33 | 0,648 | 0,581 | 1,50 |
| Telugu | LoRA (r=16) | 21,30 M (0,15 %) | 9,17 h | 26,66 | 4,91 | 0,608 | 0,564 | 1,53 |
| Telugu | DoRA (r=16) | 21,70 M (0,15 %) | 15,92 h | 27,46 | 4,90 | 0,626 | 0,575 | 1,53 |
| Telugu | QLoRA (4-bit) | 21,30 M (0,15 %) | 12,00 h | 24,43 | 3,56 | 0,586 | 0,549 | 1,65 |
| Telugu | IA3 | 0,72 M (0,005 %) | 7,91 h | 24,49 | 3,68 | 0,602 | 0,552 | 1,63 |

Fusion bilingue frente a SFT conjunto:

| Estrategia | KN chrF++ | TE chrF++ | chrF++ medio | Retencion | Coste GPU adicional |
|---|---|---|---|---|---|
| Base `microsoft/phi-4` (zero-shot) | 22,58 | 23,76 | 23,17 | — | 0 h |
| TIES-Merge | 22,99 | 22,69 | 22,84 | 86,6 % | 0 h (CPU) |
| Media lineal | 24,51 | 25,07 | 24,79 | 94,0 % | 0 h (CPU) |
| SFT bilingue conjunto | 26,17 | 26,06 | 26,12 | 99,0 % | 9,57 h |

Ablacion de rango LoRA en kannada (la tabla de la model card esta truncada en el momento de la consulta):

| Rango | Parametros entrenables | Tiempo | chrF++ | BLEU | COMET | BERTScore F1 |
|---|---|---|---|---|---|---|
| r=4 | 5,33 M (0,04 %) | 4,82 h | 24,36 | 2,41 | no disponible | no disponible |
| r=8 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| r=32 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| r=64 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM para inferencia: el modelo base phi-4 en BF16 requiere aproximadamente 29-30 GB, por lo que encaja en A100 80 GB, H100 80 GB o dos RTX 4090 de 24 GB con reparto de capas. Con cuantizacion 4-bit (no documentada en el repo, pero aplicable a phi-4) el requisito baja a unos 9-10 GB, compatible con una RTX 4090 o RTX 3090.
- Adaptadores: los LoRA y DoRA ocupan alrededor de 21 M de parametros (decenas de MB en BF16) y los IA3 solo 0,72 M; el coste de VRAM adicional es despreciable frente al modelo base.
- GPU de entrenamiento: los experimentos se ejecutaron en NVIDIA A100 de 80 GB; el FFT de 14.660 M en BF16 con batch efectivo 64 necesita al menos 80 GB o tecnicas de offload. Los adaptadores PEFT pueden entrenarse con menos memoria (QLoRA 4-bit en GPUs de 24-48 GB segun batch y longitud).
- Opciones de despliegue: al ser adaptadores PEFT sobre phi-4, se pueden servir con vLLM (con soporte de adaptadores LoRA), TGI, Hugging Face Transformers + PEFT o llama.cpp/Ollama si se convierte el modelo base fusionado a GGUF (no se proporcionan pesos GGUF en el repositorio).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Nikhil-SG/phi-4-14b-kn-te-ft` | 14.660 M (base) + 21 M adaptadores | 1.024 tokens de entrenamiento | PEFT para kannada y telugu sobre phi-4 | MIT | Hugging Face, 0 descargas |
| `microsoft/phi-4` | 14.660 M | no disponible en esta ficha | Modelo base de proposito general | MIT | Hugging Face |
| `ai4bharat/indic-align` (dataset) | no aplica | no aplica | Corpus de instrucciones indic | CC-BY-4.0 | Hugging Face |
| Modelos especializados en lenguas indic (p. ej. familia IndicBERT o adaptadores IndicTrans) | no disponible | no disponible | Especificos de tareas indic | no disponible | no disponible |

La comparativa con otros modelos ajustados para kannada y telugu no esta disponible en la informacion proporcionada; la model card solo compara el modelo ajustado contra el phi-4 zero-shot.

## Limitaciones y advertencias

- El contexto de entrenamiento se limito a 1.024 tokens, por lo que el rendimiento en prompts largos no esta garantizado aunque el modelo base soporte ventanas mayores.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion independiente de los resultados.
- La model card esta truncada en la seccion de ablacion de rango, por lo que faltan datos de r=8, r=32 y r=64.
- El ajuste es SFT sobre Dolly y OpenAssistant filtrados; no se documenta RLHF ni DPO, lo que puede limitar la alineacion y aumentar el riesgo de respuestas poco utiles o alucinaciones en dominios especializados.
- Los benchmarks se basan en metricas de generacion (chrF++, BLEU, COMET, BERTScore) sobre el mismo dominio de `indic-align`; no hay evaluacion en tareas de razonamiento, codigo o matematicas en los idiomas objetivo, por lo que el rendimiento fuera de dominio es desconocido.
- El filtrado por pureza de script >= 0,70 puede introducir sesgo hacia texto formal y excluir variedades dialectales o mezclas de codigo.
- La licencia MIT del repositorio y del modelo base permite uso comercial, pero el dataset `ai4bharat/indic-align` tiene licencia CC-BY-4.0, que exige atribucion.
- No se proporcionan pesos cuantizados para inferencia (GGUF, AWQ, GPTQ), solo adaptadores PEFT y checkpoints FFT en safetensors; el despliegue en consumer GPU requiere cuantizar el modelo base por cuenta propia.
- La fusion lineal de adaptadores reduce el rendimiento frente al SFT bilingue conjunto (24,79 frente a 26,12 chrF++ medio), por lo que en produccion con ambos idiomas conviene evaluar `joint_sft_kn_te`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nikhil-SG/phi-4-14b-kn-te-ft
- Repositorio GitHub del autor: https://github.com/Nikhil-SG/phi-4-14b-kn-te-ft
- Modelo base: https://huggingface.co/microsoft/phi-4
- Dataset de entrenamiento: https://huggingface.co/datasets/ai4bharat/indic-align
