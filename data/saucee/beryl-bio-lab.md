# Saucee/beryl-bio-lab

## Resumen

Beryl Bio Lab es un repositorio de cuaderno de laboratorio (research notebook) publicado por el usuario Saucee en Hugging Face, no un modelo monolítico listo para inferencia. Documenta un programa de investigación de modelos pequeños aplicados a biología, con un recorrido conceptual DNA → expresión → efecto proteico → ficha celular, ejecutado con un único RTX 3090 alquilado de 24 GB y un portátil con CPU.

El componente con pesos entrenados es un modelo de efecto proteico (L3) basado en ESM-2-650M (`facebook/esm2_t33_650M_UR50D`) con adaptadores LoRA r16 α32 sobre todas las capas lineales más una cabeza de regresión, ajustado sobre el conjunto TAPE GFP (54.025 variantes únicas). Alcanza un Spearman de 0,6736 en test (0,7869 en validación), por debajo del umbral pre-registrado de 0,70. El repositorio incluye además un experimento negativo (SKILL-BIT MASK, Spearman 0,6663) y documentación de un generador de expresión L2 bloqueado.

Su relevancia es metodológica: expone gates pre-registrados, resultados negativos honestos, etiquetas de trazabilidad `[M]`, `[R]`, `[E]`, `[P]` y scripts reproducibles, lo que lo convierte en material útil para investigadores que quieran auditar el proceso o reutilizar el pipeline LoRA sobre ESM-2. El tamaño del repositorio es de 0,1 GB y las descargas registradas son 25.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESM-2-650M (transformer de lenguaje de proteínas) con LoRA r16 α32 en todas las capas lineales y cabeza de regresión |
| Parametros totales | 650M (modelo base ESM-2-650M); parámetros entrenables LoRA no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de secuencias de proteínas, no de lenguaje natural) |
| Licencia | beryl-research-notebook (licencia personalizada, enlazada a la propia página del repositorio) |
| Formato de pesos | no disponible; el repositorio contiene artefactos LoRA/head y scripts Python, no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo L3 parte del checkpoint `facebook/esm2_t33_650M_UR50D` de ESM-2 y aplica adaptadores LoRA con rango 16 y alpha 32 sobre las capas lineales, más una cabeza de regresión entrenada para predecir fluorescencia. El entrenamiento se realizó sobre TAPE GFP con 54.025 secuencias únicas, divididas en 21.446 de entrenamiento, 5.362 de validación y 27.217 de test. Se documentan scripts (`bio_l3_lora.py`, `bio_l3_lora2.py`) y un repositorio de modelo separado, `Saucee/beryl-gfp`.

Las referencias comparativas del propio cuaderno son una regresión ridge sobre representaciones congeladas con mean-pooling (Spearman 0,6115) y una regresión ridge con 11 características fisicoquímicas y estructurales (0,4785). El experimento SKILL-BIT MASK aprende una máscara binaria por unidad sobre neuronas FFN y cabezas de atención; se ejecutó durante 8.046 pasos (1,73 GPU-h), aceptó 35 de 156 actualizaciones de máscara y terminó con densidad 0,560, sin superar el gate de 0,7236. El generador L2 (expresión condicionada por tipo celular con tokens enmascarados y valores log1p CP10K) no llegó a construirse porque la consulta a CELLxGENE Census quedó bloqueada; solo hay un slice de metadatos. Todo el entorno se ejecutó con Python 3.11, torch 2.15.0+cpu, transformers 4.x y peft.

## Capacidades

- Predicción de efecto de variantes proteicas (fluorescencia GFP) a partir de secuencia, mediante fine-tuning LoRA de ESM-2-650M.
- Extracción de representaciones de secuencias proteicas y evaluación con métricas de ranking (Spearman).
- Experimentación con máscaras binarias de unidades (neuronas FFN y cabezas de atención) sobre modelos ESM-2.
- Análisis estructural de GFP (PDB 1EMA) con scripts de visualización del bolsillo del cromóforo.
- Generación no implementada de perfiles de expresión génica condicionados por tipo celular (solo diseño y metadatos).
- Representación esquemática de células a escala (`CELL_DEPICTION_V2`, `bio_card_demo.py`) y formato de ficha celular.
- No dispone de generación de texto, razonamiento general, código, matemáticas, visión, tool calling ni capacidades de agente.
- No se documentan capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Priorización de variantes en ingeniería de proteínas: usar el modelo L3 para ordenar mutaciones candidatas de GFP antes de sintetizarlas, con la advertencia de que el Spearman de test (0,6736) es inferior al gate de 0,70 y debe tratarse como señal orientativa, no como predictor de producción.
- Auditoría metodológica de resultados negativos: reutilizar los documentos SM01–SM24 y `SKILLMASK_ARMA_RESULT.md` como plantilla de pre-registro, control de potencia y conservación de hipótesis falsadas en proyectos de fine-tuning.
- Reproducción de pipelines LoRA sobre ESM-2: partir de `bio_l3_lora.py` y la partición de `data/tape_gfp.jsonl` para reentrenar con más datos o rangos mayores en GPU de 24 GB.
- Benchmark de baselines en regresión de secuencia: usar las cifras de ridge sobre mean-pooling (0,6115) y características fisicoquímicas (0,4785) como línea base barata frente a fine-tuning completo.
- Análisis estructural asistido: emplear `gfp_structure.py` y las vistas del bolsillo del cromóforo para contextualizar predicciones de mutantes en posiciones concretas.
- Diseño de futuros generadores de expresión: el plan `BIO_P1_AMENDED.md` y el slice de metadatos de CELLxGENE sirven como especificación de datos y formato (log1p CP10K) para quien tenga acceso a la consulta completa de HVG.
- Docencia sobre tamaño y viabilidad de modelos: el cuaderno cuantifica lo que cabe en una RTX 3090 de 24 GB y en una CPU i7-7820HQ con 16 GB de RAM, útil para dimensionar experimentos con presupuesto mínimo.

## Benchmarks y rendimiento

| Modelo / metodo | Dataset | Metrica | Resultado |
|---|---|---|---|
| ESM-2-650M + LoRA r16 (L3, v2) | TAPE GFP test | Spearman | 0,6736 |
| ESM-2-650M + LoRA r16 (L3, v1) | TAPE GFP test | Spearman | 0,6168 |
| ESM-2-650M + LoRA r16 (L3, v2) | TAPE GFP valid | Spearman | 0,7869 |
| SKILL-BIT MASK Arm A sobre ESM-2 | TAPE GFP test | Spearman | 0,6663 |
| Ridge sobre mean-pooling congelado | TAPE GFP test | Spearman | 0,6115 |
| Ridge con 11 características fisicoquimicas/estructurales | TAPE GFP test | Spearman | 0,4785 |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras tareas de lenguaje, dado que el modelo no es un LLM de propósito general.

## Requisitos de hardware

- El propio cuaderno documenta el entrenamiento en un RTX 3090 de 24 GB alquilado; no se detalla la VRAM exacta de inferencia.
- ESM-2-650M con LoRA en precisión de 16 bits requiere aproximadamente entre 1,3 y 2,6 GB de VRAM solo para pesos del modelo base, más activaciones dependientes de la longitud de secuencia; no es un dato medido en el repositorio.
- Cabe en GPU de consumo como la RTX 3090 o superiores; también se documenta ejecución parcial en CPU (torch 2.15.0+cpu) sobre un i7-7820HQ con 16 GB de RAM.
- Opciones de despliegue: el repositorio usa transformers 4.x y peft; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Como referencia de coste, el experimento SKILL-BIT MASK consumió 8.046 pasos en 1,73 GPU-h en una RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESM-2-650M + LoRA (L3, este repo) | 650M base | no disponible | Regresion de efecto proteico | beryl-research-notebook | Hugging Face, Saucee/beryl-gfp |
| ESM-2-650M (`facebook/esm2_t33_650M_UR50D`) | 650M | no disponible | Modelo base de lenguaje de proteinas | MIT (licencia publicada por Facebook, no citada en el cuaderno) | Hugging Face |
| Ridge sobre mean-pooling de ESM-2 | sin parametros entrenables | no disponible | Baseline de regresion | no aplica | Codigo en el repositorio |
| Ridge con caracteristicas fisicoquimicas | sin parametros entrenables | no disponible | Baseline interpretable | no aplica | Codigo en el repositorio |

No se dispone de comparativas frente a otros modelos de efecto proteico fuera del propio cuaderno; `COMPARISON_other_esm2_models.md` existe pero su contenido no está detallado en la información disponible.

## Limitaciones y advertencias

- El resultado principal no supera el gate pre-registrado (0,70): el Spearman de test es 0,6736, por lo que el autor lo clasifica como modelo no aprobado.
- El experimento SKILL-BIT MASK resultó nulo (0,6663 frente a 0,6736 del LoRA simple) y no debe interpretarse como mejora.
- El generador L2 de expresión no existe: la consulta de genes altamente variables a CELLxGENE Census falló y solo hay metadatos.
- La licencia es personalizada (`beryl-research-notebook`) con enlace a la propia página del repositorio; no se aclaran los términos de uso comercial, por lo que no debe asumirse permiso de producción.
- El repositorio es un cuaderno de trabajo con scripts y notas, no un paquete de inferencia empaquetado; los pesos utilizables están en el repositorio separado `Saucee/beryl-gfp`.
- El modelo trabaja sobre secuencias de proteínas, no sobre lenguaje natural: no tiene soporte multilingüe, contexto de conversación ni capacidades de agente.
- El entrenamiento se realizó en un único dominio (GFP) y con un dataset acotado (54.025 variantes); la generalización a otras proteínas o a otros rasgos funcionales no está medida.
- Riesgo de sobreestimación si se confunden las métricas de validación (0,7869) con las de test (0,6736).
- No se documentan sesgos, pero la ausencia de análisis de sesgo en datos biológicos implica precaución en aplicaciones clínicas o de bioseguridad.
- Procedencia de datos: TAPE GFP proviene del benchmark FLIP; quien reutilice el pipeline debe verificar los términos de esa fuente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Saucee/beryl-bio-lab
- Modelo L3 de efecto proteico: https://huggingface.co/Saucee/beryl-gfp
- Modelo base ESM-2-650M: https://huggingface.co/facebook/esm2_t33_650M_UR50D
- Repositorio LoopDNA/kernel: `Saucee/loopdna-kernel-lab` (referenciado en la model card, sin URL completa)
- Repositorio de notas de investigación: `Saucee/research-archive` (referenciado en la model card, sin URL completa)
- Licencia: https://huggingface.co/Saucee/beryl-bio-lab (licencia personalizada `beryl-research-notebook`)
