# zha-chicken/yanwai-v11-macbert-large

## Resumen

Yanwai v11 MacBERT-Large es un modelo de clasificación de texto en chino desarrollado por el usuario zha-chicken, especializado en pragmática del lenguaje, detección de sarcasmo, hostilidad implícita y hostilidad superficial. Se construye mediante fine-tuning de `hfl/chinese-macbert-large` (HFL, Apache-2.0) y cuenta con 350,47 millones de parámetros en 24 capas con dimensión oculta 1024. Su propósito es la moderación de contenido en tiempo real en comunidades de mensajería instantánea y entornos de protección de menores, como relojes inteligentes infantiles.

El modelo aborda un problema concreto: la detección de hostilidad encubierta y sarcasmo en chino, donde los sistemas basados en reglas léxicas o regex fallan ante sustituciones visuales de glifos, homófonos, abreviaturas en pinyin o emojis de camuflaje. Yanwai v11 incorpora un codificador de glifos IDS (Ideographic Description Sequences) y modulación FiLM condicionada por contexto para desambiguar expresiones benignas de ataques reales, con el objetivo declarado de mantener una tasa de falsos positivos muy baja.

Es relevante porque declara ser 100 % comercialmente limpio (sin datos de entrenamiento con licencia CC BY-NC), lo que facilita su uso en producción comercial bajo licencia Apache-2.0. Además, ofrece una variante ONNX para despliegue en CPU y en el borde, y una demostración WASM completamente local en el navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MacBERT-Large, 24 capas, h=1024) con codificador de glifos IDS y modulación FiLM condicionada por contexto |
| Parametros totales | 350.470.440 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 ONNX (mencionado en la model card para CPU de 4 hilos); no se detallan otras |
| Idiomas soportados | chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; exportación ONNX mencionada |

## Arquitectura y entrenamiento

El modelo parte de `hfl/chinese-macbert-large`, un encoder transformer de 24 capas con dimensión oculta 1024, y lo especializa mediante fine-tuning multi-tarea para predecir cuatro dimensiones pragmáticas desacopladas: emoción subyacente en 7 clases (neutral, joy, sadness, anger, fear, disgust, surprise), sarcasmo/ironía, hostilidad implícita y hostilidad superficial. La model card menciona que el modelo opera en dominios `standalone`, `social`, `dialogue`, `weibo-irony` y `event`.

La innovación técnica destacada es la inclusión de un codificador de glifos IDS (`feature_version=12`) que captura sustituciones visuales de caracteres, caracteres partidos, homófonos y camuflaje con emojis, entrenado con destilación cruzada de 4 vistas (clean-to-cloaked). También incorpora modulación FiLM condicionada por contexto para separar expresiones benignas con prior léxico hostil de ataques reales. La model card indica que no se usan reglas regex de hostilidad ni datos de entrenamiento con licencia CC BY-NC. No se especifican el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de emociones subyacentes en 7 clases, distinguiendo la actitud real del hablante frente a la superficie sarcástica.
- Detección de sarcasmo e ironía en contextos de conversación, redes sociales y eventos narrativos.
- Detección de hostilidad implícita: manipulación encubierta, victim blaming, cumplidos con segundas intenciones, agresión pasiva, gaslighting/DARVO y exclusión.
- Detección de hostilidad superficial: insultos directos, amenazas, abreviaturas en pinyin o ASCII (`cnm`, `nmsl`, `sb`), sustituciones visuales de glifos (`傻福`, `脑钱`), caracteres partidos, homófonos y camuflaje con emojis.
- Protección frente a falsos positivos en lenguaje benigno, como diminutivos afectuosos (`小笨蛋`) o contra-discurso anti-sesgo.
- Inferencia sin dependencias externas más allá de `torch` y `transformers`; los buffers fonéticos y de glifos IDS están embebidos en `model.safetensors`.
- Compatibilidad con `transformers 4.x` y `5.x`, con `trust_remote_code=True`.
- No se mencionan capacidades de generación de texto, tool calling, agentes ni visión.

## Casos de uso

- Moderación en tiempo real de chats de mensajería instantánea: el modelo clasifica cada mensaje en las cuatro dimensiones pragmáticas y permite filtrar hostilidad implícita y superficial con tasas de falsos positivos declaradas muy bajas (por ejemplo, 2,2 % de FPR balanceado en `SCCD social`), adecuado para pipelines de moderación en producción.
- Protección de menores en comunidades infantiles y relojes inteligentes: la orientación declarada del modelo hacia la seguridad juvenil y su despliegue ONNX en CPU lo hacen apto para dispositivos con recursos limitados que deben detectar acoso y manipulación en chino.
- Detección de acoso escolar en plataformas educativas: el modelo distingue agresión pasiva, exclusión y victim blaming de bromas o diminutivos afectuosos, reduciendo falsos positivos en entornos sensibles donde bloquear mensajes benignos es costoso.
- Análisis de sarcasmo e ironía en redes sociales: útil para estudios de opinión o moderación en plataformas tipo Weibo, donde la ironía y el sarcasmo en chino moderno son frecuentes y difíciles de detectar con modelos léxicos.
- Filtrado de contra-discurso anti-sesgo: el modelo está entrenado para no marcar como hostil el discurso que combate prejuicios (por ejemplo, mensajes contra el regionalismo), lo que permite moderar sin penalizar a quienes denuncian el acoso.
- Análisis de eventos narrativos y diálogos: el dominio `event` y la modulación FiLM permiten evaluar si una respuesta es hostil dado un contexto previo, útil en sistemas de análisis de conversaciones multi-turno o en auditoría de contenido.
- Despliegue en el borde con ONNX: la variante INT8 ONNX para CPU de 4 hilos y la demo WASM local de 16,09 MB permiten ejecutar la clasificación sin subir datos a la nube, relevante para aplicaciones con requisitos de privacidad.

## Benchmarks y rendimiento

La model card incluye resultados parciales en su tabla comparativa. Los datos disponibles son:

| Benchmark | Resultado |
|---|---|
| Suite H (falsos positivos) | 0/22 (0,0 %) FP; 22/22 victorias por pares; ROC AUC = 1,000; Ironic AUC = 1,000 |
| IM | 8/8 (0 FP) |
| SCCD social (38.999) | Bal FPR 2,2 %; Imp 0,7652; Precision 78,8 %; modo conservador 1,4 % |
| COLD test (Tsinghua, 5.323) | Bal FPR 5,3 %; anti_bias 17,2 %; modo conservador 2,5 %; other_safe 0,8 % |
| ToxiCloakCN 0-shot | clean 0,8181; emoji_kw 0,8214 (+0,0033); F1 60,1 %; FPR 7,4 % |
| CCAC | 0,7758 |
| CIRON | 0,8706 |
| SWSR | 0,8778 |
| Puntuación compuesta de validación | 0,8499 |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo de clasificación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 350,47 millones de parámetros en FP32 se estiman aproximadamente 1,4 GB de pesos; en INT8 ONNX, alrededor de 350 MB.
- GPU recomendadas: no se especifican. Por tamaño, el modelo cabe en GPUs de consumo como RTX 4090, RTX 3090 o RTX 4080 en FP16/BF16, y en GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM en cuantización INT8 o FP16.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; exportación ONNX (mencionada para CPU de 4 hilos); demo WASM en el navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card menciona INT8 ONNX en CPU de 4 hilos como referencia de despliegue, pero sin cifras de latencia.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos alternativos en la información proporcionada. La model card menciona una familia de 5 niveles (`yanwai-v11`) y compara internamente sus variantes, pero no ofrece métricas de modelos externos de la misma categoría. Por tanto, la comparativa con alternativas externas se considera no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; el modelo declara protección frente a falsos positivos en contra-discurso anti-sesgo, pero no se detallan evaluaciones de sesgo por subgrupos.
- Riesgo de alucinación: al ser un modelo de clasificación, no genera texto, por lo que el riesgo de alucinación se limita a errores de clasificación (falsos positivos y falsos negativos), no a contenido inventado.
- Limitaciones de contexto o idioma: solo soporta chino (zh); la longitud máxima de contexto no está especificada. No se indica comportamiento en otros idiomas.
- Restricciones de licencia: Apache-2.0, lo que permite uso comercial. La model card declara explícitamente ausencia de datos de entrenamiento con licencia CC BY-NC, aunque esta afirmación procede del autor y no se ha auditado de forma independiente en la información disponible.
- Caveats para producción: el modelo requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; conviene revisar dicho código antes de desplegarlo. Las métricas declaradas (por ejemplo, ROC AUC = 1,000 en Suite H) proceden del autor y no se han verificado de forma independiente. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción aún nula y ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/zha-chicken/yanwai-v11-macbert-large
- Modelo base: https://huggingface.co/hfl/chinese-macbert-large
- Demo WASM local: https://huggingface.co/spaces/zha-chicken/yanwai
- Colección yanwai-v11: https://huggingface.co/collections/zha-chicken/yanwai-v11-chinese-pragmatics-and-hostility-family-6b1cd39be518af92e6453b80
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
