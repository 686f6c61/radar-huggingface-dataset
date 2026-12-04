# ramitha2002/cloudheal-cicd-repair-adapter

## Resumen

CloudHeal CI/CD Repair Adapter es un adaptador PEFT de tipo LoRA desarrollado por el usuario ramitha2002 que especializa el modelo base Qwen2.5-Coder-7B-Instruct en la diagnosis de fallos de integración continua y la generación de parches de reparación en formato unified diff. El adaptador está orientado a workflows de GitHub Actions y a problemas de configuración o build, y no es un modelo autónomo: requiere cargarse junto al modelo base original.

El adaptador tiene un tamaño de repositorio de 0,3 GB y un fichero de pesos de aproximadamente 323 MB, lo que refleja su naturaleza LoRA (rank 32) sobre un modelo de 7 mil millones de parámetros. Se entrenó durante 2 épocas sobre 18.607 filas de entrenamiento, con 300 filas de validación y 200 de test, mezclando datos de LCA CI Builds Repair (fuente principal) y SWE-bench (fuente secundaria) en una proporción 5:1.

Su relevancia actual reside en la creciente demanda de agentes automáticos que asistan en la reparación de pipelines CI/CD, un área donde los modelos generalistas suelen producir parches plausibles pero no aplicables. La licencia Apache-2.0 heredada del modelo base facilita su uso experimental, aunque el autor advierte explícitamente de que las salidas requieren revisión humana y validación mediante aplicación del parche y reejecución del workflow.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PEFT LoRA sobre transformer causal (Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7B en el modelo base; adaptador LoRA de ~323 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (longitud máxima de secuencia en entrenamiento); contexto nativo del base no especificado en la información disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | Inglés; texto de código y configuración |
| Licencia | Apache-2.0 (siguiendo la licencia del modelo base) |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |
| Rank LoRA | 32 |
| Alpha LoRA | 64 |
| Dropout LoRA | 0,05 |
| Módulos objetivo LoRA | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Versión PEFT | 0.19.1 |
| Librería | peft |
| Pipeline | text-generation |
| Descargas | 34 |
| Likes | 0 |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-Coder-7B-Instruct, un transformer causal decoder-only, mediante PEFT LoRA con rank 32, alpha 64 y dropout 0,05, aplicado a los módulos de atención (q_proj, k_proj, v_proj, o_proj) y a los módulos MLP (gate_proj, up_proj, down_proj). El entrenamiento se realizó en BF16 durante 2 épocas, con un batch size de 8, una longitud máxima de secuencia de 2.048 tokens, learning rate de 1e-4, scheduler coseno, warmup de 140 pasos, weight decay de 0,01, norma máxima de gradiente de 1,0 y semilla 42, totalizando 4.652 pasos globales.

Los datos de entrenamiento provienen de dos fuentes mezcladas en proporción 5:1: LCA CI Builds Repair como fuente principal y SWE-bench como fuente secundaria. El pipeline de preprocesado convirtió los registros a JSONL con campos `instruction`, `input` y `output`, normalizó el esquema y el texto, eliminó duplicados y combinó ambas fuentes con mezcla ponderada. El campo `output` es el objetivo supervisado (parche en formato unified diff) y no debe incluirse en los prompts de inferencia. No se especificó una dataset card pública ni un repositorio del dataset. No se reportaron datos sobre duración del entrenamiento ni throughput.

## Capacidades

- Generación de parches de reparación en formato unified diff a partir de descripciones de fallos CI/CD.
- Diagnosis de fallos en workflows de GitHub Actions y en problemas de configuración o build.
- Generación de texto conversacional siguiendo la plantilla de chat del modelo base (roles system/user/assistant).
- Razonamiento sobre contexto estructurado en JSON (workflow, error_log) para producir una propuesta de reparación.
- Soporte de código en el ámbito del modelo base Qwen2.5-Coder-7B-Instruct (el adaptador no añade capacidades nuevas fuera del dominio CI/CD).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking específicas del adaptador.
- Capacidades multilingües limitadas al inglés según la model card, aunque el modelo base soporta más idiomas.

## Casos de uso

- Reparación asistida de workflows de GitHub Actions: el adaptador recibe el YAML del workflow y el log de error y genera un parche unified diff que un revisor humano puede aplicar en una rama de prueba antes de fusionar.
- Diagnosis de fallos de build en pipelines CI: se introduce el contexto del job fallido y el adaptador propone cambios en ficheros de configuración o scripts de build, adecuado por su entrenamiento específico en LCA CI Builds Repair.
- Prototipos de agentes de auto-reparación: integrado en un bucle que aplica el parche en un entorno desechable, ejecuta los tests y reejecuta el workflow, el adaptador actúa como generador de candidatos de reparación.
- Asistencia a desarrolladores en revisión de PRs: el adaptador sugiere parches ante fallos de CI reportados en la pull request, que el autor revisa antes de commitear.
- Generación de parches para issues de software en el estilo SWE-bench: gracias a la mezcla 5:1 con datos SWE-bench, puede proponer diffs ante descripciones de issues y contexto de repositorio, siempre con validación posterior.
- Automatización de triaje de fallos de configuración: clasificación y propuesta de corrección de errores recurrentes en ficheros de configuración de CI, útil en equipos con muchos repositorios y workflows similares.
- Investigación en reparación automática de software: base para experimentos académicos sobre generación de parches, con la ventaja de ser un adaptador ligero (323 MB) que se puede cargar sobre el modelo base sin reentrenar.

## Benchmarks y rendimiento

La información disponible menciona una comparación CodeBLEU sobre 50 muestras de Python descrita en el informe de investigación suministrado, pero no se proporcionan los valores numéricos de dicha comparación ni resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). El autor también reporta una comprobación de formato sobre 8 ejemplos, de tamaño reducido y sin resultados numéricos publicados en la información disponible.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa ~323 MB en safetensors; el requisito real lo marca el modelo base Qwen2.5-Coder-7B-Instruct.
- VRAM estimada para el modelo base en BF16: aproximadamente 14-16 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomiendan 24 GB o más para inferencia cómoda con contexto de 2.048 tokens.
- VRAM estimada en cuantización de 8 bits: ~8-9 GB; en 4 bits: ~5-6 GB (la cuantización se aplica al modelo base, no al adaptador).
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en producción; RTX 4090 (24 GB) para inferencia en BF16 con contexto moderado; RTX 3090/4080 (16-24 GB) viables con cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090 en BF16 y en GPUs de 16 GB con cuantización 8 bits; en 4 bits podría caber en GPUs de 8 GB, aunque no se han reportado pruebas.
- Opciones de despliegue: transformers + peft (según el snippet de la model card con `AutoPeftModelForCausalLM`), vLLM con soporte LoRA, TGI con adaptadores, llama.cpp/Ollama fusionando el adaptador con el modelo base en GGUF (requiere conversión previa).
- Latencia y throughput: no reportados en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CloudHeal CI/CD Repair Adapter (este) | 7B (base) + LoRA 323 MB | 2.048 en entrenamiento | Reparación CI/CD y GitHub Actions | Apache-2.0 | Hugging Face, 34 descargas |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | no disponible en la información | Código generalista | Apache-2.0 | Hugging Face, ampliamente usado |
| Adaptadores LoRA para SWE-bench | variable | variable | Reparación de issues | variable | múltiples en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada, por lo que la comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- El adaptador puede reproducir errores de sus datos de entrenamiento, omitir contexto relevante o generar parches plausibles pero incorrectos o inseguros.
- La evaluación reportada se basa en similitud de código y comprobación de formato; no demuestra que los parches se apliquen limpiamente ni que pasen los tests.
- La comprobación de formato se realizó sobre solo 8 ejemplos, muestra demasiado pequeña para extraer conclusiones robustas.
- No debe usarse para aplicar cambios automáticos en producción sin revisión humana y validación mediante aplicación del parche y reejecución de CI.
- No está diseñado para diagnosticar todo tipo de fallos de infraestructura o aplicación, ni sustituye la revisión de seguridad, la respuesta a incidentes o las pruebas de CI.
- No se deben introducir secretos ni logs sensibles como entrada del modelo.
- Las salidas sobre permisos, versiones de dependencias y configuración de despliegue deben tratarse como sugerencias.
- Idiomas: la model card indica inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Licencia Apache-2.0 heredada del base, pero deben revisarse las licencias y términos de los datos de entrenamiento antes de reutilizar.
- El adaptador no es un modelo autónomo: requiere el modelo base Qwen2.5-Coder-7B-Instruct y la librería PEFT (versión 0.19.1 en la configuración del adaptador).
- No se especificó dataset card ni repositorio público del dataset de entrenamiento, lo que dificulta la reproducibilidad y la auditoría de sesgos.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ramitha2002/cloudheal-cicd-repair-adapter
- Modelo base Qwen2.5-Coder-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Librería PEFT: https://github.com/huggingface/peft
- SWE-bench (fuente secundaria de entrenamiento): https://www.swebench.com/
- GitHub Actions (dominio de aplicación): https://docs.github.com/en/actions
