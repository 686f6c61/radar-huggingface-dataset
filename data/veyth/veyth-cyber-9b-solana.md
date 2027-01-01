# Veyth/Veyth-Cyber-9B-Solana

## Resumen

Veyth Cyber 9B Solana es un adaptador LoRA desarrollado por Veyth sobre el modelo base Qwen3.5-9B, diseñado para auditar trazas de tests de Anchor (el framework de contratos inteligentes de Solana). El adaptador recibe lecturas de estado de cuentas, una pregunta en lenguaje natural y entre dos y tres posibles veredictos, y devuelve una decisión JSON única (por ejemplo, `{"decision": "changed"}`) que puede integrarse directamente en un informe de regresión.

El modelo resuelve un problema concreto de la seguridad de contratos: detectar cambios de estado que las comprobaciones superficiales de saldo no capturan, como la modificación de la autoridad de retirada de una vault tras un depósito. Se distribuye como adaptador PEFT (rango LoRA 16, alpha 32, 43,28 millones de parámetros entrenables sobre 248 proyecciones) con licencia Apache 2.0 y soporte únicamente para inglés.

Su relevancia actual radica en el enfoque de "structured prediction" aplicado a evidencia de tests: el modelo puntúa las opciones candidatas en un solo forward pass, con verificación previa del límite de 2.048 tokens del input formateado, y se acompaña de una herramienta opcional de búsqueda semántica en CPU (Veyth Embed, basada en all-MiniLM-L6-v2 en Q8_0) para localizar la regla que gobierna cada test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-9B; rango 16, alpha 32 |
| Parametros totales | 43.278.336 parametros entrenables del adaptador (tamano del modelo base no disponible) |
| Parametros activos | No es MoE |
| Longitud de contexto | 2.048 tokens (limite verificado sobre el input formateado) |
| Tipos de cuantizacion | No disponible (scoring en BF16; Veyth Embed usa Q8_0) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT); tokenizador y scorer incluidos |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3.5-9B mediante LoRA de rango 16 y alpha 32, con 43.278.336 parámetros entrenables repartidos en 248 proyecciones del modelo de lenguaje. El scoring se realiza en BF16 con SDPA (scaled dot-product attention), generando una única puntuación de next-token por cada opción candidata; la etiqueta con mayor puntuación se devuelve como decisión, y en caso de empate exacto se añaden los campos `tied_choices` y se selecciona la primera opción empatada en el orden de entrada. El formato de prompt y el tokenizador están adaptados del modelo Bespoke Nimble para la tarea de un único veredicto.

El entrenamiento consistió en supervised choice scoring sobre trazas de test sintéticas, que incluyen comprobaciones de cuentas de Anchor, cambios de estado intermedios y registros incompletos. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. El límite de 2.048 tokens del input formateado se verifica antes de cargar el modelo base, lo que evita ejecuciones fallidas por longitud.

## Capacidades

- Predicción estructurada por elección entre 2 y 3 etiquetas con descripción, devolviendo JSON con el campo `decision`
- Análisis de trazas de tests de Anchor sobre Solana (comprobaciones de cuentas, cambios de estado intermedios, registros incompletos)
- Detección de cambios no esperados de autoridad de retirada en operaciones de vault (depósito, retirada)
- Detección de discrepancias entre saldos esperados y registrados en cada instrucción, incluso cuando el saldo final es correcto
- Soporte de modo `--scores` con logits crudos por opción y gestión explícita de empates
- Verificación de checksums y formato de entrada con `--check` sin dependencias de GPU
- Herramienta complementaria Veyth Embed (búsqueda semántica en CPU sobre documentos Markdown y texto en inglés) para localizar reglas en especificaciones
- Sin soporte de tool calling, agentes, visión ni audio
- Capacidad multilingüe no disponible: solo inglés

## Casos de uso

- Auditoría de vaults en Solana: dar al modelo las lecturas de la cuenta antes y después de cada instrucción (saldo, autoridad de retirada) y la pregunta sobre si la autoridad cambió; el modelo devuelve `changed`, `unchanged` o `unknown` para integrar en el pipeline de CI de Anchor.
- Regresión de contratos tras refactor: comparar trazas de test antes y después de un cambio de código con la pregunta "¿el saldo intermedio coincide con el esperado en cada instrucción?", capturando errores de ±1 que el saldo final oculta; el modelo devuelve `mismatch` sin necesidad de lógica ad hoc por test.
- Detección de fallos en registros incompletos: cuando una lectura no se registra (por ejemplo, la autoridad después del depósito), el modelo devuelve `unknown` en lugar de asumir un valor, lo que permite distinguir "no comprobado" de "correcto" en el informe de test.
- Análisis de trazas de seguridad en pipelines de integración continua: ejecutar `cyber.py case.json` sobre las trazas generadas por el runner de Anchor y publicar la decisión JSON en el informe, con verificación previa del límite de 2.048 tokens antes de cargar el modelo base.
- Localización de reglas contractuales con Veyth Embed: antes de lanzar comprobaciones, buscar en la especificación (por ejemplo, `vault.txt`) la norma que gobierna las retiradas y compararla con las lecturas antes y después del test, todo en CPU y sin conexión.
- Clasificación de trazas en herramientas de revisión de código: usar el scoring con `--scores` para ordenar o priorizar trazas que presentan puntuaciones cercanas entre opciones y revisar manualmente solo las ambiguas o con `tied_choices`.
- Validación offline en entornos de auditoría: con `HF_HUB_OFFLINE=1` y el modelo base cacheado, ejecutar las comprobaciones sin conexión externa, lo que encaja con entornos de seguridad que no permiten salida a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye ejemplos cualitativos de veredictos (cambios de autoridad, discrepancias de saldo, registros incompletos) pero no métricas comparativas (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- Runtime mínimo: Linux x86-64, Python 3.11 y GPU CUDA con soporte BF16
- GPU probada por el autor: NVIDIA L40S con 48 GB de VRAM
- VRAM estimada: la model card indica aproximadamente 19 GB de caché local para Qwen3.5-9B en BF16 (pesos del modelo base), más 173 MB del adaptador LoRA; los requisitos de VRAM en inferencia no se detallan de forma explícita
- Supervisor de memoria: la verificación del límite de 2.048 tokens se realiza antes de cargar el modelo base, lo que reduce el riesgo de OOM por inputs largos
- Despliegue: el flujo documentado usa `cyber.py` (Python 3.11, PyTorch, PEFT) con descarga vía `huggingface_hub` y soporte de modo offline (`HF_HUB_OFFLINE=1`); no se documentan soporte para vLLM, llama.cpp, Ollama ni TGI en el adaptador principal
- Veyth Embed: CPU con Linux x86-64, Python 3.12 y llama.cpp b13874; el ZIP pesa 25,31 MB e incluye el conversor Q8_0 de all-MiniLM-L6-v2
- Latencia y throughput: no disponibles para el adaptador; la model card solo indica que el scoring se hace en un único forward pass por petición

## Comparativa con modelos similares

No disponible. La model card no enumera modelos comparables para análisis de trazas, seguridad de contratos o structured prediction en este ámbito; el único modelo relacionado citado es el base Qwen3.5-9B sobre el que se aplica el adaptador.

## Limitaciones y advertencias

- Solo soporta inglés; no se autodeclara capacidad multilingüe
- La ventana de 2.048 tokens limita el tamaño de la traza, la pregunta y las descripciones de opciones que se pueden pasar al scorer; trazadas muy largas deben resumirse o dividirse
- El modelo realizará una clasificación entre las opciones propuestas, aunque la evidencia sea insuficiente para alguna opción distinta de `unknown`; la selección de opciones y de descripciones condiciona directamente el resultado
- En caso de empate exacto entre opciones, el modelo selecciona la primera en orden de entrada, lo que puede introducir sesgo de orden si las etiquetas están mal ordenadas
- Entrenado sobre trazas sintéticas: no hay garantía de generalización a trazas reales con formatos o estados de Anchor no representados en el dataset
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones cuantitativas ni análisis de errores más allá de los ejemplos de la model card
- Licencia Apache 2.0 en el adaptador; el uso comercial del modelo base Qwen3.5-9B depende de los términos de dicho modelo, no detallados en la información disponible
- Tamaño del repositorio muy reducido (0,2 GB) y sin descargas ni likes en el momento de la consulta: no hay señales de adopción ni validación independiente por parte de la comunidad
- El adaptador se distribuye bajo la etiqueta `text-classification`, aunque su uso efectivo es la puntuación de opciones cerradas; no debe tratarse como un modelo generativo generalista ni como un detector de vulnerabilidades autónomo
- Las capacidades de visualización, audio y tool calling no están soportadas

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Veyth/Veyth-Cyber-9B-Solana
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Revisión del modelo base citada: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Veyth Embed (compañero, ZIP): https://huggingface.co/Veyth/Veyth-Cyber-9B-Solana/resolve/main/companions/embed/Veyth-Embed.zip
- all-MiniLM-L6-v2 (base de Veyth Embed): https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Modelo de referencia del formato de prompt y tokenizador (Bespoke Nimble-9B): https://huggingface.co/bespokelabs/Bespoke-Nimble-9B/tree/e93fabce8fcee46e7e8b45e2d955b8a4f0035917
- Ficheros de ejemplo incluidos en el repositorio: `authority.json` y `example.json` (rutas relativas dentro del propio repositorio de Hugging Face)
