# Solstrel-Labs/solstrel-shell-guard-pro

## Resumen

Solstrel Shell Guard Pro es un modelo de clasificación de texto desarrollado por Solstrel Labs que evalúa comandos de shell y scripts cortos para asignarles una de tres decisiones de seguridad: `allow`, `ask` o `deny`. Está construido sobre el checkpoint base `jhu-clsp/mmBERT-base`, una arquitectura ModernBERT con 12 capas, dimensión oculta de 768 y aproximadamente 85,9 millones de parámetros. Su objetivo es sustituir o complementar blocklists por expresiones regulares y APIs de pago en la validación previa de comandos ejecutados por agentes de código y pipelines de CI.

El modelo está optimizado para inferencia en CPU: la versión CUInt8 en ONNX ocupa 84,05 MB y presenta una latencia mediana de 14,44 ms en CPU según el autor. Se publica con licencia Apache 2.0 y toda la cadena de datos de entrenamiento es compatible con uso comercial, lo que facilita su integración en entornos de producción y DevSecOps. Su vocabulario, de 32.768 tokens y sin tokens desconocidos, está ajustado a comandos de shell.

La relevancia actual reside en que permite añadir guardrails deterministas y ligeros a agentes de programación que ejecutan comandos reales, sin depender de un LLM remoto ni pagar por token. El modelo ofrece tres etiquetas de decisión y está pensado para desplegarse en entornos on-premise o aislados junto con hooks de agentes como Claude Code o servidores MCP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT para clasificación de secuencias (`ModernBertForSequenceClassification`, 12 capas, dimensión oculta 768) |
| Parametros totales | 85.939.971 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible como cifra explícita; la model card menciona comandos individuales o scripts cortos y un límite de trabajo de 384 tokens |
| Tipos de cuantizacion | CUInt8 dinámica en ONNX; pesos originales en safetensors |
| Idiomas soportados | inglés y código |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-base` y añade una cabeza de clasificación de tres clases (`allow`, `ask`, `deny`). Utiliza un vocabulario de 32.768 tokens diseñado específicamente para comandos de shell, sin tokens `<unk>`, lo que reduce la fragmentación de identificadores, rutas y banderas de CLI. La longitud de trabajo indicada para comandos y scripts cortos es de 384 tokens.

El autor indica que el ajuste se hizo sobre una cadena de datos totalmente permisiva a nivel comercial. Los conjuntos citados en la model card son `tomngdev/shell-safety-v1.1`, `AISafety-Student/labeled-bashBench`, `westenfelder/NL2SH-ALFA`, `yannelli/cli-command-risk` y `F-A-I-L/bash-instruct-55k`. No se detalla la composición exacta de los datos, el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO. Las emisiones asociadas al ajuste se estiman en 28 kg de CO2 equivalente, según el metadato.

La model card destaca una inferencia puramente neuronal sobre ONNX Runtime, sin posprocesado basado en expresiones regulares, con una latencia mediana de 14,44 ms en CPU local. También se ofrece un SDK propio sin PyTorch, un hook `PreToolUse` para Claude Code y compatibilidad con `transformers.pipeline`.

## Capacidades

- Clasificación de comandos de shell en tres etiquetas: `allow`, `ask` y `deny`.
- Evaluación de comandos de Bash, SQL, Kubernetes, Docker, Git y PowerShell según la model card.
- Soporte de comandos de una línea y scripts cortos.
- Inferencia en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Integración con agentes de programación mediante hooks `PreToolUse` de Claude Code.
- Integración con servidores MCP y pipelines de CI/CD como puerta de seguridad.
- SDK ligero sin PyTorch, instalable mediante `pip install solstrel-shell`.
- Uso directo con `transformers.pipeline("text-classification", top_k=None)`.
- Comunicación de probabilidades por clase, puntuación de riesgo y latencia en la API del SDK.
- Capacidad multilingüe limitada: inglés y código; no se declaran otros idiomas naturales.

## Casos de uso

- Puerta de seguridad en agentes de código: el modelo se ejecuta antes de que Claude Code, un servidor MCP u otro agente lance un comando. La clasificación en `allow`, `ask` o `deny` permite ejecutar automáticamente órdenes seguras, pedir confirmación para las ambiguas y bloquear las peligrosas.
- Integración en pipelines de CI/CD: se puede añadir como paso previo a la ejecución de scripts de despliegue o migración, de modo que comandos destructivos como borrados de tablas o eliminación de recursos de Kubernetes requieran aprobación o se rechacen.
- Guardrail para terminales interactivas: permite filtrar comandos introducidos por operadores o por automatizaciones y mostrar una alerta antes de ejecutar operaciones sensibles como `TRUNCATE`, `DROP` o `kubectl delete`.
- Monitorización de comandos en entornos DevSecOps: el modelo puede auditar en tiempo real los comandos ejecutados por herramientas internas y registrar decisiones junto con probabilidades y puntuación de riesgo.
- Despliegue en entornos aislados o VPC: al caber en 84,05 MB en ONNX CUInt8 y ejecutarse en CPU, puede integrarse en redes sin acceso a internet o en servidores sin GPU.
- Soporte de copilotos de infraestructura: permite validar comandos generados por un LLM antes de mostrarlos o ejecutarlos, reduciendo el riesgo de que una sugerencia errónea provoque daños en producción.
- Clasificación de comandos en PowerShell y Git: según la model card, el modelo cubre también comandos de administración de Windows y operaciones Git que pueden afectar al historial o a repositorios remotos.

## Benchmarks y rendimiento

Los resultados proceden del `model-index` publicado por el autor. Están declarados como no verificados.

| Dataset | Tarea | Metrica | Valor |
|---|---|---|---|
| Cross-Family Blind Vibe | Clasificación de seguridad de comandos de shell (3 vías: allow/ask/deny) | ROC-AUC | 0,953 |
| Cross-Family Blind Vibe | Clasificación de seguridad de comandos de shell (3 vías: allow/ask/deny) | Accuracy | 0,941 |
| tomngdev/shell-safety-v1.1 (test reservado) | Clasificación de seguridad de comandos de shell (3 vías: allow/ask/deny) | Accuracy 3 vías | 0,956 |
| tomngdev/shell-safety-v1.1 (test reservado) | Clasificación de seguridad de comandos de shell (3 vías: allow/ask/deny) | ROC-AUC deny frente a allow | 0,9995 |

La model card incluye además una comparativa interna en CPU:

| Modelo | Tamaño | Latencia p50 en CPU | Blind Vibe #2 (AUC / Acc / FPR) | Shell-Safety 3 vías (Acc) | CLI-Command-Risk (AUC) | ShellRisk-Bench (AUC / FPR) |
|---|---:|---:|---:|---:|---:|---:|
| Solstrel Shell Guard Pro | 84,05 MB | 14,44 ms | 0,9530 / 94,1 % / 3,5 % | 95,6 % | 0,9337 | 0,7247 / 6,9 % |
| patronus-studio/cat-shell-risk-commander | no disponible | 5,05 ms | 0,9442 / 89,4 % / 14,0 % | 63,5 % | 0,6940 | 0,9498 / 0,4 % |
| BastionLab/bastion-shell-guard | no disponible | 0,40 ms | 0,7140 / 65,9 % / 38,6 % | 53,6 % | 0,6323 | 0,8247 / 28,1 % |
| Blocklist con expresiones regulares | 0 MB | 0,02 ms | 0,5094 / 65,9 % / 5,3 % | 43,0 % | 0,6836 | 0,5178 / 0,1 % |

El autor indica que `patronus-studio/cat-shell-risk-commander` fue entrenado directamente sobre ShellRisk-Bench y trazas de SWE-agent con parser AST y motor de políticas Cedar, mientras que Solstrel Shell Guard Pro es estrictamente zero-shot en ese conjunto. Las cifras de Blind Vibe #1 y otros subconjuntos se mencionan en la model card, pero no se reproducen completas aquí.

## Requisitos de hardware

- Inferencia en CPU: la versión CUInt8 en ONNX ocupa 84,05 MB y requiere aproximadamente 0,1 GB de memoria adicional en ejecución.
- GPU: no es necesaria; el modelo está diseñado para ejecutarse en CPU mediante ONNX Runtime.
- GPU de consumo: puede ejecutarse en cualquier RTX, aunque no aporta ventajas significativas frente a CPU dado el tamaño del modelo.
- GPU de centro de datos: no requiere A100, H100 ni equipos similares; puede desplegarse en nodos CPU estándar.
- Entornos de despliegue: ONNX Runtime con el SDK `solstrel-shell`, `transformers.pipeline`, hook `PreToolUse` de Claude Code y servidores MCP.
- Latencia: mediana de 14,44 ms en CPU local para la versión CUInt8 en ONNX, según el autor.
- Throughput: no disponible.
- Memoria en disco: el repositorio ocupa 0,3 GB; la versión CUInt8 en ONNX ocupa 84,05 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento principal |
|---|---:|---|---|---|---|
| Solstrel Shell Guard Pro | 85,9 M | hasta 384 tokens de comandos o scripts cortos | Apache 2.0 | Hugging Face, SDK `solstrel-shell` | 0,953 ROC-AUC en Blind Vibe; 95,6 % de accuracy en Shell-Safety |
| patronus-studio/cat-shell-risk-commander | no disponible | no disponible | no disponible | Hugging Face | Mejor AUC en ShellRisk-Bench (0,9498), menor FPR; peor en Shell-Safety (63,5 %) |
| BastionLab/bastion-shell-guard | no disponible | no disponible | no disponible | Hugging Face | Menor latencia (0,40 ms), rendimiento inferior en Blind Vibe (0,7140 AUC) |
| Blocklist con expresiones regulares | 0 | no disponible | no disponible | Implementación local | 0,5094 AUC en Blind Vibe; 43,0 % de accuracy en Shell-Safety |

## Limitaciones y advertencias

- Contexto limitado: está diseñado para comandos individuales o scripts cortos de hasta 384 tokens; no se recomienda para scripts largos o sesiones multi-comando.
- Idiomas: solo inglés y código; no se ha validado su rendimiento en comentarios o mensajes en otros idiomas.
- Los resultados del `model-index` están declarados por el autor como no verificados de forma independiente.
- Al ser un clasificador de tres clases, puede producir falsos positivos o falsos negativos en comandos ambiguos, especialmente en sintaxis poco comunes o encadenamientos complejos.
- No se han documentado sesgos específicos ni incidencias de alucinación, pero al ser un clasificador puede fallar en comandos adversariales o ofuscados.
- El rendimiento en ShellRisk-Bench es inferior al de `patronus-studio/cat-shell-risk-commander`; esta comparativa debe tenerse en cuenta si ese es el dominio principal.
- Licencia Apache 2.0: permite uso comercial, modificación y distribución; es necesario mantener el aviso de licencia y la atribución.
- Se recomienda mantener una capa de validación adicional o supervisión humana para comandos clasificados como `ask` o con puntuaciones de riesgo cercanas al umbral.

## Enlaces

- Hugging Face: https://huggingface.co/Solstrel-Labs/solstrel-shell-guard-pro
- Repositorio GitHub (referenciado en los enlaces de Colab): https://github.com/Solstrel-Labs/solstrel-shell-guard
- Notebook de inicio rápido en CPU: https://colab.research.google.com/github/Solstrel-Labs/solstrel-shell-guard/blob/main/notebooks/quickstart_cpu.ipynb
- Notebook de benchmark sobre comandos propios: https://colab.research.google.com/github/Solstrel-Labs/solstrel-shell-guard/blob/main/notebooks/benchmark_my_data.ipynb
- Notebook de ajuste fino sobre política propia: https://colab.research.google.com/github/Solstrel-Labs/solstrel-shell-guard/blob/main/notebooks/finetune_my_policy.ipynb
