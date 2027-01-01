# Solstrel-Labs/solstrel-shell-guard-small

## Resumen

Solstrel-shell-guard-small es un modelo de clasificación de texto desarrollado por Solstrel-Labs para evaluar la seguridad de comandos de shell y de agentes de programación, devolviendo una decisión de tres vías: `allow`, `ask` o `deny`. Está construido sobre `jhu-clsp/mmBERT-base`, un encoder multilingüe de la familia ModernBERT, y se distribuye como un clasificador de secuencias de 6 capas, dimensión oculta de 512 y 35,8 millones de parámetros.

El modelo resuelve un problema concreto de la cadena de herramientas de desarrollo: interponer una barrera local y de baja latencia antes de que un agente de código ejecute un comando potencialmente destructivo (borrados con `kubectl`, `TRUNCATE TABLE`, `rm -rf`, etc.). Su relevancia radica en que funciona íntegramente en CPU, sin PyTorch, con una latencia mediana declarada de 7,58 ms y un tamaño de 34,85 MB en ONNX cuantizado QUInt8, lo que permite desplegarlo en entornos aislados o VPC sin coste por token.

Usa un vocabulario optimizado para shell de 32.768 tokens sin token `<unk>` y una ventana de contexto de 32.768 tokens. Se publica bajo licencia Apache-2.0, incluyendo los pesos, el código y la cadena de datos de entrenamiento con permisividad comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForSequenceClassification (encoder transformer), 6 capas, dimensión oculta 512 |
| Parametros totales | 35.744.643 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | ONNX QUInt8 (cuantización dinámica, cabeza clasificadora excluida); safetensors en precisión completa |
| Idiomas soportados | Inglés (en) y código (code) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT (`ModernBertForSequenceClassification`) con `num_labels=3` y una correspondencia fija de etiquetas: `0: allow`, `1: ask`, `2: deny`. Tiene 6 capas, dimensión oculta de 512 y un vocabulario de 32.768 tokens optimizado para comandos de shell y sin token desconocido. La ventana de contexto es de 32.768 tokens, lo que permite clasificar scripts largos o comandos multilínea, aunque la model card advierte que su mejor encaje son comandos individuales o scripts cortos.

El modelo parte de `jhu-clsp/mmBERT-base` y se ha afinado con conjuntos de datos orientados a seguridad de comandos: `tomngdev/shell-safety-v1.1`, `AISafety-Student/labeled-bashBench`, `westenfelder/NL2SH-ALFA`, `yannelli/cli-command-risk` y `F-A-I-L/bash-instruct-55k`. La model card indica una estimación de emisiones de 18 kg de CO2 equivalente para el afinado, calculada a partir del tiempo de GPU con la media de la red eléctrica estadounidense. No se detalla en la información disponible el número total de tokens de entrenamiento, la composición exacta por dataset ni si se aplicaron técnicas de RLHF o DPO, algo poco habitual en un clasificador.

## Capacidades

- Clasificación de comandos de shell en tres categorías: `allow`, `ask` y `deny`, con probabilidades y una puntuación de riesgo por comando.
- Detección de riesgo en comandos de Bash, SQL, Kubernetes, Docker, Git y PowerShell, incluyendo casos multilínea.
- Integración nativa como guardrail previo a la ejecución en agentes de código, servidores MCP y runners de CI/CD.
- Soporte de hook `PreToolUse` para Claude Code mediante el CLI `solstrel-shell hook --claude-code`.
- Inferencia en CPU sin PyTorch mediante el SDK `solstrel-shell` (ONNX Runtime), con latencia declarada de 7,58 ms p50.
- Uso directo como pipeline estándar de Hugging Face (`transformers.pipeline("text-classification")`).
- Clasificación con umbrales configurables mediante la salida `probabilities` y `risk_score`, lo que permite política personalizada sin reentrenar.
- No dispone de generación de texto, razonamiento generativo, visión, audio ni capacidades conversacionales: es exclusivamente un clasificador.

## Casos de uso

- **Guardrail previo a la ejecución en agentes de código**: interceptar cada comando que propone un agente (Claude Code, agentes basados en MCP) antes de ejecutarlo y enrutar a `allow`, `ask` o `deny`; la ventana de 32.768 tokens permite analizar scripts encadenados con tuberías y comandos multilínea.
- **Protección de operaciones sobre Kubernetes y contenedores**: clasificar comandos como `kubectl delete deployment` o `docker rm` para bloquear operaciones destructivas en producción y pedir confirmación en entornos de staging; el modelo está entrenado con datos que cubren estas herramientas.
- **Barrera de seguridad para consultas SQL destructivas**: detectar sentencias como `TRUNCATE TABLE` o `DROP` antes de que un agente acceda a una base de datos, con la ventaja de ejecutarse localmente y sin enviar la consulta a un servicio externo.
- **Runners de CI/CD con política de comandos**: integrar el clasificador en pipelines de integración continua para rechazar automáticamente comandos de riesgo en scripts generados o en tareas de compilación, con latencia inferior a 15 ms en CPU.
- **Entornos aislados o de alta seguridad**: desplegar el modelo en air-gapped o VPC donde no se permite llamar a APIs externas; el paquete ONNX de 34,85 MB y la ausencia de dependencia de PyTorch simplifican el empaquetado.
- **Política personalizada mediante fine-tuning**: los cuadernos publicados permiten afinar el modelo sobre la política interna de una organización, manteniendo la licencia Apache-2.0 y la cadena de datos permisiva para uso comercial.
- **Reducción de falsos positivos frente a listas de bloqueo basadas en expresiones regulares**: la comparativa de la model card sitúa al modelo con una tasa de falsos positivos del 5,3 % en Blind Vibe #2 frente al 14,0 % de un competidor y al 38,6 % de otro.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente), sobre tareas de clasificación de seguridad de comandos de shell en tres vías (`allow`/`ask`/`deny`):

| Tarea / dataset | Metrica | Valor |
|---|---|---|
| Cross-Family Blind Vibe (comando shell, 3 vías) | ROC-AUC | 0,9674 |
| Cross-Family Blind Vibe (comando shell, 3 vías) | Accuracy | 0,918 |
| Shell-Safety v1.1 Held-Out Test (3 vías) | 3-Way Accuracy | 0,959 |
| Shell-Safety v1.1 Held-Out Test (3 vías) | Deny vs Allow ROC-AUC | 0,9996 |

La model card incluye además una comparativa de CPU (p50) con modelos de seguridad de shell de Hugging Face, cuyos resultados completos no se reproducen en la información de benchmarks del model-index. En los conjuntos de esa tabla se declaran, entre otros, ROC-AUC de 0,9836 con FPR del 22,0 % en Blind Vibe #1 (119 comandos), 0,9432 en CLI-Command-Risk y 0,7008 con FPR del 7,3 % en ShellRisk-Bench. El autor indica que en esta última se mide en modo zero-shot, sin entrenamiento con trazas de SWE-agent.

## Requisitos de hardware

- **VRAM para inferencia**: el modelo en ONNX QUInt8 ocupa 34,85 MB; cabe holgadamente en cualquier GPU de consumo y también en memoria de CPU. En precisión completa, los 35,8 millones de parámetros suponen del orden de 140 MB en fp32 (estimación derivada del número de parámetros).
- **GPU recomendadas**: no requiere GPU; su escenario principal es inferencia en CPU. Para lotes grandes o clasificación masiva de comandos, una RTX 4090 o una A100 acelerarían el procesamiento, pero el modelo está optimizado para ejecución local en CPU.
- **GPU de consumo**: cabe en cualquier GPU de consumo e, incluso, en servidores sin GPU, gracias a la cuantización ONNX QUInt8.
- **Opciones de despliegue**: SDK `solstrel-shell` (ONNX Runtime, sin PyTorch), `transformers.pipeline("text-classification")`, ONNX, y etiquetas de compatibilidad con `text-embeddings-inference` y endpoints compatibles.
- **Latencia y throughput**: latencia mediana declarada de 7,58 ms p50 en CPU local con ONNX Runtime; el throughput no se publica en la información disponible.
- **Almacenamiento**: repositorio de 0,1 GB según los metadatos del Hub.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado (Blind Vibe #2, AUC / Acc / FPR) | Shell-Safety 3-Way Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Solstrel-shell-guard-small | 35,7 M | 32.768 | 0,9674 / 91,8 % / 5,3 % | 95,9 % | Apache-2.0 | Hugging Face, ONNX, CLI |
| patronus-studio/cat-shell-risk-commander (GBDT + AST + Cedar) | no disponible | no disponible | 0,9442 / 89,4 % / 14,0 % | 63,5 % | no disponible | Hugging Face |
| BastionLab/bastion-shell-guard | no disponible | no disponible | 0,7140 / 65,9 % / 38,6 % | 53,6 % | no disponible | Hugging Face |
| Lista de bloqueo con expresiones regulares | 0 M | no aplica | 0,5094 / 65,9 % / 5,3 % | 43,0 % | no aplica | Local |

Los datos comparativos provienen de la model card del propio autor y no se han verificado de forma independiente. El autor señala que el competidor GBDT + AST + Cedar obtiene mejores resultados en ShellRisk-Bench (0,9498) por estar entrenado con trazas de SWE-agent, mientras que su modelo se evalúa en zero-shot en ese conjunto. El resto de licencias y contextos de los modelos comparados no está disponible en la información proporcionada.

## Limitaciones y advertencias

- **Alcance restringido a comandos individuales y scripts cortos**: la propia model card advierte que su mejor encaje son comandos sueltos o scripts cortos, lo que limita su uso en scripts complejos aunque la ventana sea de 32.768 tokens.
- **Idiomas y entradas**: solo cubre inglés y código; comandos o comentarios en otros idiomas pueden degradar la clasificación. El vocabulario está optimizado para shell, por lo que otros formatos de texto pueden no estar bien representados.
- **Riesgo de falso negativo**: al ser un clasificador, puede etiquetar como `allow` comandos peligrosos, especialmente variantes ofuscadas, evasiones con variables o comandos muy específicos no vistos en entrenamiento. No sustituye a un sandbox ni a un sistema de permisos a nivel de sistema.
- **Sesgo de los datos**: los resultados provienen de datasets públicos y benchmarks propios del autor; los conjuntos de entrenamiento incluyen `tomngdev/shell-safety-v1.1` y otros, cuya distribución puede no reflejar el entorno real de producción de cada organización.
- **Benchmarks no verificados**: las métricas del model-index tienen el campo `verified` a `false`, y la comparativa de CPU se midió en una máquina concreta con una selección de comandos propia. No debe extrapolarse a cualquier carga.
- **Restricciones de licencia**: Apache-2.0 permite el uso comercial sin obligación de compartir derivados, aunque conviene revisar el aviso de licencia de los modelos base y de los datasets citados si se redistribuye el modelo.
- **Uso en producción**: no hay resultados publicados de latencia bajo alta concurrencia ni pruebas de robustez frente a evasión adversarial; se recomienda combinarlo con auditoría, sandbox y confirmación humana para la categoría `ask`.
- **Confianza en la distribución**: el modelo tiene, en el momento de redactar esta ficha, cero descargas y cero likes en el Hub, y fue creado en 2027-01-01, por lo que carece de validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Solstrel-Labs/solstrel-shell-guard-small
- Repositorio GitHub del proyecto: https://github.com/Solstrel-Labs/solstrel-shell-guard
- Quickstart en CPU (Colab): https://colab.research.google.com/github/Solstrel-Labs/solstrel-shell-guard/blob/main/notebooks/quickstart_cpu.ipynb
- Benchmark sobre comandos propios (Colab): https://colab.research.google.com/github/Solstrel-Labs/solstrel-shell-guard/blob/main/notebooks/benchmark_my_data.ipynb
- Fine-tuning sobre política propia (Colab): https://colab.research.google.com/github/Solstrel-Labs/solstrel-shell-guard/blob/main/notebooks/finetune_my_policy.ipynb
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset: https://huggingface.co/datasets/tomngdev/shell-safety-v1.1
- Dataset: https://huggingface.co/datasets/AISafety-Student/labeled-bashBench
- Dataset: https://huggingface.co/datasets/westenfelder/NL2SH-ALFA
- Dataset: https://huggingface.co/datasets/yannelli/cli-command-risk
- Dataset: https://huggingface.co/datasets/F-A-I-L/bash-instruct-55k
