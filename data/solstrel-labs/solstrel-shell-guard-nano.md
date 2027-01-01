# Solstrel-Labs/solstrel-shell-guard-nano

## Resumen

Solstrel Shell Guard Nano es un modelo de clasificación de texto desarrollado por Solstrel Labs, especializado en evaluar comandos de shell y de agentes de código y asignarles una de tres decisiones: `allow`, `ask` o `deny`. Se construye sobre el modelo base jhu-clsp/mmBERT-base, un encoder multilingüe de tipo ModernBERT, y se publica en Hugging Face con licencia Apache-2.0. Su propósito es actuar como barrera de seguridad (guardrail) en pipelines de agentes de programación, hooks de herramientas como Claude Code y servidores MCP, sin depender de llamadas a modelos generativos.

El modelo destaca por su tamaño reducido y su eficiencia: los metadatos del Hub indican 10.965.891 parámetros, la model card declara 11,4 millones de parámetros y un ONNX cuantizado en QUInt8 de 11,01 MB, con una latencia declarada de 3,17 ms p50 en CPU. La ventana de contexto es de 8192 tokens, suficiente para comandos individuales y scripts cortos. Su relevancia actual radica en que permite aplicar políticas de seguridad locales y aisladas de red (air-gapped o VPC) a agentes que ejecutan comandos potencialmente destructivos, con un coste computacional mínimo comparado con modelos generativos.

La ficha se basa únicamente en la información pública disponible en Hugging Face y en la model card del autor; no se han verificado de forma independiente los resultados declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForSequenceClassification (transformer encoder), 4 capas, dimensión oculta 384 |
| Parametros totales | 10.965.891 (metadatos del Hub); 11,4 M según la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (vocabulario optimizado para shell, sin `<unk>`) |
| Tipos de cuantizacion | ONNX QUInt8 dinámico (cabeza clasificadora excluida); pesos safetensors en precisión completa |
| Idiomas soportados | Inglés y código (etiquetas: en, code) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX |

Etiquetas de salida: `num_labels=3`, con `id2label={0: "allow", 1: "ask", 2: "deny"}`.

## Arquitectura y entrenamiento

El modelo es una adaptación de clasificación de secuencias de `jhu-clsp/mmBERT-base`, un encoder de la familia ModernBERT. La configuración del clasificador tiene 4 capas, dimensión oculta 384 y un vocabulario de 8192 tokens optimizado para comandos de shell con ausencia de token `<unk>`, lo que evita la pérdida de información en secuencias de comandos. La cabecera de clasificación produce tres etiquetas: permitir, preguntar o denegar.

El entrenamiento se realizó mediante ajuste fino (fine-tuning) sobre una combinación de conjuntos de datos orientados a seguridad de shell y agentes de código: `tomngdev/shell-safety-v1.1`, `AISafety-Student/labeled-bashBench`, `westenfelder/NL2SH-ALFA`, `yannelli/cli-command-risk` y `F-A-I-L/bash-instruct-55k`. La model card indica una cadena de datos de entrenamiento con permisos comerciales del 100 %. No se detalla el número de tokens de entrenamiento, la composición exacta de cada dataset ni si se emplearon técnicas de RLHF o DPO; al tratarse de una tarea de clasificación supervisada, lo habitual sería ajuste con etiquetas, pero este dato no está confirmado en la información disponible. El autor declara una estimación de emisiones de 12 kg de CO2 equivalente, calculada a partir del tiempo de GPU de entrenamiento con la media de la red eléctrica de Estados Unidos.

## Capacidades

- Clasificación de comandos de shell en tres clases: `allow`, `ask` y `deny`.
- Evaluación de comandos de agentes de código en entornos como Claude Code, servidores MCP y runners de CI.
- Cobertura declarada de varios ecosistemas de comandos: Bash, SQL, Kubernetes, Docker, Git y PowerShell.
- Integración mediante hook `PreToolUse` de Claude Code y SDK sin PyTorch (`pip install solstrel-shell`).
- Uso directo con `transformers.pipeline("text-classification", top_k=None)`.
- Inferencia local en CPU con latencia declarada de 3,17 ms p50 en formato ONNX QUInt8.
- No dispone de modo de razonamiento (thinking mode), visión, audio ni generación de texto.
- No es un modelo generativo: no produce explicaciones ni cadenas de razonamiento, solo probabilidades de clase.

## Casos de uso

- **Atención y control de comandos en agentes de programación:** el modelo se integra como hook `PreToolUse` en Claude Code para interceptar cada comando Bash antes de ejecutarlo. Si la salida es `deny`, se bloquea; si es `ask`, se solicita confirmación al desarrollador. Es adecuado porque la latencia de 3,17 ms en CPU evita ralentizar el bucle del agente.
- **Protección de servidores MCP en producción:** los servidores MCP exponen herramientas que ejecutan comandos en sistemas internos. El modelo actúa como filtro previo en el servidor o en un sidecar proxy, clasificando las peticiones antes de que lleguen al ejecutor. Su tamaño de 11 MB permite desplegarlo en contenedores ligeros.
- **Runners de CI/CD:** en pipelines de integración continua que ejecutan scripts generados por agentes, el modelo puede clasificar los comandos antes de lanzarlos en el runner. Se beneficiaría de la ausencia de dependencias de GPU y de la licencia Apache-2.0 para entornos corporativos.
- **Pre-commit hooks locales:** en estaciones de desarrollador, un hook de Git puede invocar el modelo para detectar comandos peligrosos en scripts o en configuraciones antes de subirlos. La inferencia local en CPU permite ejecutarlo sin conexión a la nube.
- **Entornos aislados de red (air-gapped) y VPC:** al no requerir API externa ni GPU, el modelo encaja en entornos con restricciones de conectividad y permite aplicar políticas de seguridad sin enviar comandos a servicios de terceros.
- **Monitorización de comandos en bases de datos y Kubernetes:** la model card declara cobertura de SQL, Kubernetes y Docker; por ejemplo, se puede usar para clasificar comandos como `TRUNCATE TABLE` o `kubectl delete` antes de ejecutarlos en un entorno de staging o producción.
- **Detención de comandos de git potencialmente destructivos:** clasificación de operaciones como `git push --force` o `git reset --hard` para marcar como `ask` las que requieren confirmación humana.

## Benchmarks y rendimiento

Los siguientes resultados los declara el autor del modelo en el model-index y en la model card. No están verificados de forma independiente (`verified: false`).

| Benchmark | Métrica | Valor declarado |
|---|---|---|
| Shell-Safety v1.1 Held-Out Test (3 vías) | Accuracy 3 vías | 0,957 |
| Shell-Safety v1.1 Held-Out Test (3 vías) | ROC-AUC Deny vs Allow | 0,999 |
| Cross-Family Blind Vibe #2 (Mistral-24B, N=85) | ROC-AUC | 0,9261 |
| Cross-Family Blind Vibe #2 (Mistral-24B, N=85) | Accuracy | 0,882 |

La model card incluye además una tabla comparativa declarada por el autor frente a otros modelos de seguridad de shell y una lista de bloqueo por expresiones regulares. Los datos relevantes de esa tabla, según el autor:

| Modelo | Tamaño | CPU p50 | Blind Vibe #2 (AUC / Acc / FPR) | Blind Vibe #1 (AUC / FPR) | Shell-Safety 3 vías (Acc) | CLI-Command-Risk (AUC) | ShellRisk-Bench (AUC / FPR) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Solstrel Shell Guard Nano | 11,01 MB | 3,17 ms | 0,9261 / 88,2 % / 7,0 % | 0,9576 / 17,0 % | 95,7 % | 0,9462 | 0,6879 / 7,6 % |
| patronus-studio/cat-shell-risk-commander | no disponible | 5,05 ms | 0,9442 / 89,4 % / 14,0 % | 0,8542 / 28,8 % | 63,5 % | 0,6940 | 0,9498 / 0,4 % |
| BastionLab/bastion-shell-guard | no disponible | 0,40 ms | 0,7140 / 65,9 % / 38,6 % | 0,7620 / 52,5 % | 53,6 % | 0,6323 | 0,8247 / 28,1 % |
| Lista de bloqueo con expresiones regulares | 0 MB | 0,02 ms | 0,5094 / 65,9 % / 5,3 % | 0,5662 / 5,1 % | 43,0 % | 0,6836 | 0,5178 / 0,1 % |

El autor señala que el modelo obtuvo estos resultados en ShellRisk-Bench en modo zero-shot, sin entrenamiento específico en ese conjunto, y que el comparador `cat-shell-risk-commander` fue entrenado directamente sobre trazas de ShellRisk-Bench y SWE-agent con un parser AST y un motor de políticas Cedar.

## Requisitos de hardware

- **VRAM estimada:** prácticamente nula; el modelo está diseñado para inferencia en CPU. En formato ONNX QUInt8 ocupa 11,01 MB y cabe en memoria RAM convencional.
- **GPU recomendadas:** no se requiere GPU. Funciona en cualquier CPU moderna; en GPU puede ejecutarse mediante ONNX Runtime o `transformers`, pero no aporta ventaja significativa frente a la latencia de 3,17 ms p50 en CPU.
- **Cabida en GPU de consumo:** sí, con un uso de memoria despreciable, aunque el caso de uso declarado es la inferencia en CPU local.
- **Opciones de despliegue:** SDK `solstrel-shell` (sin PyTorch), ONNX Runtime, `transformers.pipeline`, hook `PreToolUse` de Claude Code, y despliegue en contenedores o en entornos aislados de red.
- **Latencia y throughput estimados:** 3,17 ms p50 en CPU local según el autor para el ONNX QUInt8. No se facilita el throughput (peticiones por segundo) ni la latencia en GPU.

## Comparativa con modelos similares

La model card incluye una comparativa con dos alternativas de seguridad de comandos de shell y con una lista de bloqueo por expresiones regulares:

| Modelo | Tamaño | Licencia | Latencia CPU p50 | Blind Vibe #2 (AUC / Acc) | Shell-Safety 3 vías (Acc) | Notas |
|---|---|---:|---:|---:|---:|---|
| Solstrel Shell Guard Nano | 11,01 MB | Apache-2.0 | 3,17 ms | 0,9261 / 88,2 % | 95,7 % | ONNX QUInt8, 3 vías, zero-shot en ShellRisk-Bench |
| patronus-studio/cat-shell-risk-commander | no disponible | no disponible | 5,05 ms | 0,9442 / 89,4 % | 63,5 % | GBDT+AST+Cedar, entrenado sobre ShellRisk-Bench |
| BastionLab/bastion-shell-guard | no disponible | no disponible | 0,40 ms | 0,7140 / 65,9 % | 53,6 % | no disponible |
| Lista de bloqueo con expresiones regulares | 0 MB | no disponible | 0,02 ms | 0,5094 / 65,9 % | 43,0 % | sin modelo neural |

En la comparativa, el modelo de Solstrel obtiene la mayor precisión en Shell-Safety 3 vías (95,7 %) y una tasa de falsos positivos declarada de 7,0 % frente a 14,0 % y 38,6 % en Blind Vibe #2. En ShellRisk-Bench, sin embargo, el autor reconoce que queda por detrás de `cat-shell-risk-commander` (0,6879 frente a 0,9498 en AUC), en cuyo entrenamiento participó ese conjunto. No se dispone de datos de otros modelos comparables fuera de los mencionados por el autor.

## Limitaciones y advertencias

- **Ámbito limitado a comandos individuales y scripts cortos:** la model card advierte que el contexto cubre un solo comando o un script breve. No está pensado para cadenas largas de comandos o sesiones completas.
- **Sesgo de dominio:** los datos de entrenamiento se centran en inglés y código; el modelo no cubre otros idiomas naturales.
- **Riesgo de falsos positivos y falsos negativos:** el autor declara una FPR del 7,0 % en Blind Vibe #2 y del 17,0 % en Blind Vibe #1, así que puede clasificar como peligrosos comandos inofensivos o permitir comandos peligrosos en casos no vistos.
- **Dependencia de la política de entrenamiento:** las decisiones `allow`/`ask`/`deny` reflejan los datos con los que se ajustó el modelo; un uso empresarial puede requerir ajuste fino adicional sobre políticas propias, como sugiere el cuaderno de fine-tuning de la model card.
- **Benchmarks no verificados:** todos los resultados del model-index tienen `verified: false`; no hay validación independiente ni publicación de código de evaluación.
- **Licencia:** Apache-2.0 permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (la model card declara una cadena permisiva al 100 %, sin detallar los términos de cada uno).
- **No generativo:** no ofrece explicaciones ni el motivo de la decisión; solo probabilities y etiqueta. Para auditoría conviene registrar la entrada y la salida del clasificador.
- **Enlaces de la model card:** la información se basa en la model card pública en el momento de redactar esta ficha; los resultados pueden variar con versiones posteriores del modelo o de los datasets.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Solstrel-Labs/solstrel-shell-guard-nano
- Cuaderno de inicio rápido en CPU (Colab): https://colab.research.google.com/github/Solstrel-Labs/solstrel-shell-guard/blob/main/notebooks/quickstart_cpu.ipynb
- Cuaderno de evaluación sobre datos propios (Colab): https://colab.research.google.com/github/Solstrel-Labs/solstrel-shell-guard/blob/main/notebooks/benchmark_my_data.ipynb
- Cuaderno de ajuste fino sobre política propia (Colab): https://colab.research.google.com/github/Solstrel-Labs/solstrel-shell-guard/blob/main/notebooks/finetune_my_policy.ipynb
- Repositorio del SDK y cuadernos (GitHub): https://github.com/Solstrel-Labs/solstrel-shell-guard
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset tomngdev/shell-safety-v1.1: https://huggingface.co/datasets/tomngdev/shell-safety-v1.1
- Dataset AISafety-Student/labeled-bashBench: https://huggingface.co/datasets/AISafety-Student/labeled-bashBench
- Dataset westenfelder/NL2SH-ALFA: https://huggingface.co/datasets/westenfelder/NL2SH-ALFA
- Dataset yannelli/cli-command-risk: https://huggingface.co/datasets/yannelli/cli-command-risk
- Dataset F-A-I-L/bash-instruct-55k: https://huggingface.co/datasets/F-A-I-L/bash-instruct-55k
