# zha-chicken/yanwai-v9-macbert-large

## Resumen

Yanwai v9 MacBERT-Large (言外 Yanwai v9) es un modelo de clasificación de texto en chino desarrollado por el usuario zha-chicken, especializado en pragmática conversacional y detección de hostilidad. Se construye sobre el checkpoint base `hfl/chinese-macbert-large` (24 capas, dimensión oculta 1024) y consta de aproximadamente 349 millones de parámetros en pesos totales según los metadatos del Hub (346,6 millones según la model card). Su propósito es resolver un problema concreto de moderación: distinguir la hostilidad explícita de la hostilidad implícita, el sarcasmo y la emoción subyacente real del hablante en contextos de mensajería instantánea y comunidades infantiles o juveniles.

El modelo predice de forma conjunta cuatro dimensiones pragmáticas desacopladas: emoción subyacente en 7 clases (neutral, alegría, tristeza, ira, miedo, asco, sorpresa), sarcasmo o ironía, hostilidad implícita (manipulación encubierta, falso victimismo, elogios con doble filo, agresión pasiva, gaslighting, chantaje moral, exclusión escolar) y hostilidad superficial (insultos directos, amenazas, abreviaturas de blasfemias en pinyin como `cnm` o `nmsl`, abuso camuflado con homófonos o emojis). Funciona en dominios como texto independiente, hilos sociales, diálogos, ironía de Weibo y eventos narrativos.

Es relevante ahora porque propone un enfoque neuronal puro sin reglas regex de hostilidad y con auditoría declarada de fuga de datos de test (cero solapamiento verificado mediante script), orientado a despliegue en el borde con exportación ONNX y a moderación en la nube con muy baja tasa de falsos positivos, un punto crítico cuando el sistema debe evitar censurar discusiones neutras. La versión v9 se posiciona como la variante de 24 capas especializada en el control más estricto de falsos positivos dentro de la familia yanwai.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT/MacBERT (24 capas, h=1024), con cabezas de clasificación múltiple desacopladas y codificador fonético de mandarín en doble flujo |
| Parámetros totales | 349.128.060 (metadatos del Hub); 346,6M reportados en la model card |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT8 ONNX mencionado en la tabla comparativa de la familia (sin pérdida declarada); no se detallan otros formatos |
| Idiomas soportados | Chino (zh) |
| Licencia | CC BY-NC 4.0 (pesos); el código y los SDK son Apache-2.0 |
| Formato de pesos | Safetensors (transformers), con disponibilidad de exportación ONNX |

## Arquitectura y entrenamiento

El modelo parte de `hfl/chinese-macbert-large`, un encoder transformer de 24 capas con dimensión oculta de 1024 y unos 346,6 millones de parámetros. Sobre esta base se han añadido cabezas de predicción para las cuatro dimensiones pragmáticas mencionadas, con un diseño que desacopla la hostilidad superficial de la implícita mediante una cabeza "reply-pure" y un codificador secuencial de fonética mandarina en doble flujo que aporta invariancia ante la confusión `f↔h` del mandarín meridional. Esto permite detectar insultos disfrazados con homófonos, abreviaturas en pinyin o emojis sin depender de reglas léxicas.

En inferencia no se requieren dependencias externas más allá de `torch` y `transformers`: los búferes de búsqueda fonética del mandarín están embebidos de forma nativa en el archivo `model.safetensors`. El modelo es compatible tanto con `transformers 4.x` como con `transformers 5.x` y se carga con `trust_remote_code=True`. No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La model card sí menciona que los conjuntos de datos upstream empleados incluyen ToxiCN, CMMA y Comment1000, motivo por el cual los pesos heredan la licencia no comercial CC BY-NC 4.0, y que se realizó una auditoría de fuga (`scripts/audit_v6_leakage.py --synth-v9`) para verificar ausencia de solapamiento con los benchmarks externos.

## Capacidades

- Clasificación de emoción subyacente en 7 clases: neutral, alegría, tristeza, ira, miedo, asco y sorpresa, orientada a la actitud real del hablante y no a la superficie sarcástica.
- Detección de sarcasmo e ironía sensible al contexto en respuestas, hilos sociales, sarcasmo de internet en chino moderno y eventos narrativos.
- Detección de hostilidad implícita: manipulación encubierta, victimismo con giro concesivo, elogios con doble filo, agresión pasiva, gaslighting/DARVO, chantaje moral y exclusión en entornos escolares.
- Detección de hostilidad superficial: insultos directos, blasfemias, abreviaturas en pinyin (`cnm`, `nmsl`, `sb`), amenazas y abuso camuflado con homófonos o emojis.
- Modos de inferencia por dominio: `standalone`, `social`, `dialogue`, `weibo-irony` y `event`.
- Desambiguación intraoracional con contexto narrativo (por ejemplo, distinguir una frase aparentemente empática cuando el contexto es un superior culpabilizando al empleado).
- Invariancia fonética ante la confusión `f↔h` del mandarín meridional para insultos homófonos.
- Despliegue local en navegador vía demo WASM (sin subida de datos) y exportación ONNX para CPU de 4 hilos.
- No se declara soporte de tool calling ni de agentes multi-paso; el modelo es un clasificador de extracción de características y no un generador.

## Casos de uso

- Moderación en tiempo real de mensajería instantánea: el modelo clasifica respuestas cortas y abreviaturas de pinyin en dominios `dialogue` y `standalone` para bloquear o marcar mensajes ofensivos en chats de grupo, con un control de falsos positivos orientado a evitar interrupciones innecesarias en conversaciones legítimas.
- Seguridad de comunidades infantiles y relojes inteligentes: la combinación de detección de hostilidad implícita y emoción subyacente permite alertar a tutores o moderadores ante manipulaciones sutiles o exclusión social sin depender de listas de palabras que los niños pueden esquivar.
- Detección de acoso escolar en plataformas educativas: los dominios `social` y `event` cubren hilos con respuestas encadenadas y narrativas, de modo que una frase aislada aparentemente inocua ("yo, de ti, no iría, con lo mal que te va a salir") se detecta por su contexto. La model card reporta 22/22 verdaderos positivos y 0/22 falsos positivos en `Suite H`.
- Filtrado de discusiones neutras en foros públicos: el modelo prioriza una baja tasa de falsos positivos (5,09 % de FPR declarado en el test anti-sesgo de Tsinghua COLD), lo que lo hace apto para marcar contenido en lugar de eliminar automáticamente discusiones legítimas.
- Detección de abuso camuflado con homófonos y emojis: el codificador fonético en doble flujo permite detectar insultos escritos con caracteres homófonos o emojis, útil en plataformas donde los usuarios esquivan filtros léxicos con este tipo de ofuscación (`ToxiCloakCN` reporta 0,8750 en homófonos con palabra clave y 0,9102 en emojis con palabra clave).
- Moderación en el borde con CPU y ONNX: la variante con exportación INT8 ONNX se ha medido en CPU de 4 hilos, lo que permite desplegar el clasificador en dispositivos locales con latencia baja sin GPU, por ejemplo en pasarelas de mensajería corporativas.
- Análisis de ironía y sarcasmo en redes sociales: el dominio `weibo-irony` permite identificar comentarios irónicos en corpus de Weibo y alimentar sistemas de análisis de opinión que necesitan separar la polaridad superficial de la actitud real del autor.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa parcial de la familia yanwai v9. El extracto disponible solo muestra la primera fila (`yanwai-v9-lite`) y queda truncado antes de los valores del modelo que nos ocupa, por lo que los resultados específicos de `yanwai-v9-macbert-large` están incompletos. Se reproducen los datos afirmados en el texto para la variante macbert-large y los fragmentos disponibles.

| Modelo | Params / Arch | INT8 ONNX (4T CPU) | `SCCD social` (38.999) | `ToxiCloakCN` (`base / homo_kw / homo_full / emoji_kw`) | Tsinghua `COLD test` (`any / surf`) | `Suite H` (22 pares) | Short Profanity / `IM 8` |
|---|---|---|---|---|---|---|---|
| `yanwai-v9-macbert-large` | 346,6M (24L) | No disponible (tabla truncada) | 0,8660 general; implícita 0,7822 | 0,8750 / no disponible / no disponible / 0,9102 / 0,8768 (emoji full) | 0,8113 (surf AUC); FPR 5,09 % | 22/22 TP, 0/22 FP, ROC AUC 1,000 | no disponible |
| `yanwai-v9-lite` | 118,4M (12L MacBERT KD) | 123,6 MB, 6,1–20,4 ms | 0,8718 (ρ=0,8009) | 0,9363 / 0,8829 / 0,8378 / 0,9191 | 0,7802 / 0,8139 | 22/22 TP (0,977) | 15/15 / 8/8 |

Otros datos reportados para la variante macbert-large en el texto de la model card: 70/74 (94,6 %) en `replies-v7`, 40/40 (100 %) en pruebas de estrés de eventos narrativos y 8/8 (0 falsos positivos) en el flujo IM de 8 escenarios. No se han publicado resultados de benchmarks en la información disponible para métricas estándar como MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con ~347M parámetros, una inferencia en fp32 requiere aproximadamente 1,4 GB, en fp16 unos 0,7 GB y en INT8 unos 0,35 GB según el cálculo estándar de tamaño de pesos; la model card solo aporta la cifra de 123,6 MB para la variante `lite`, no para la `large`.
- GPU recomendadas: no se especifican en la documentación disponible. El modelo está orientado a despliegue en el borde y en CPU; su uso en GPU es posible pero no está documentado.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2 GB de VRAM en fp16 o INT8, aunque la model card no lo declara explícitamente.
- Opciones de despliegue: compatible con `transformers` 4.x y 5.x usando `AutoModel` y `trust_remote_code=True`; exportación ONNX recomendada para moderación en la nube con ultra bajo FPR; la familia dispone de demo local en navegador vía WASM. La model card menciona una medición de 6,1–20,4 ms por inferencia en CPU de 4 hilos para la variante `lite` con INT8 ONNX, pero no se proporcionan cifras de latencia o throughput para la variante `large`.
- No se menciona despliegue con vLLM, llama.cpp o Ollama; al tratarse de un encoder de clasificación, esos motores no son el objetivo habitual.

## Comparativa con modelos similares

La tabla comparativa natural es con las demás variantes de la propia familia yanwai v9. Solo se dispone de datos completos de `yanwai-v9-lite`.

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yanwai-v9-macbert-large` | 346,6M (24L) | No disponible | `SCCD social` 0,8660; `Suite H` 22/22; `COLD test` FPR 5,09 % | CC BY-NC 4.0 | Hugging Face |
| `yanwai-v9-lite` | 118,4M (12L MacBERT KD) | No disponible | `SCCD social` 0,8718; `ToxiCloakCN` hasta 0,9363 | No disponible en la información extraída (misma familia, presumiblemente CC BY-NC 4.0) | Hugging Face |
| `yanwai-v11+`, `yanwai-santa`, `yanwai-v16` | No disponible | No disponible | No disponible | Apache-2.0 / MIT (comercial limpio) | Hugging Face y GitHub |

Para alternativas externas de la misma categoría (clasificadores de hostilidad y sarcasmo en chino) no se han proporcionado datos en la información disponible.

## Limitaciones y advertencias

- Licencia no comercial: los pesos v1–v10, incluido este modelo, están bajo CC BY-NC 4.0 por la procedencia de los datasets upstream ToxiCN, CMMA y Comment1000. Para uso comercial se recomienda migrar a variantes Apache-2.0/MIT como `yanwai-v11+`, `yanwai-santa`, `yanwai-nextgen` o `yanwai-v16`.
- Riesgo de alucinación en clasificación: al ser un clasificador encuadrado en `text-classification` con cuatro cabezas, puede producir etiquetas falsas en casos ambiguos; la model card no publica análisis de fallos por dominio ni intervalos de confianza por clase.
- Limitación lingüística: el modelo solo está entrenado para chino (`zh`), con foco en mandarín y en la confusión `f↔h` del mandarín meridional. No hay garantías para dialectos no cubiertos ni para mezcla de idiomas.
- Longitud de contexto no disponible: no se documenta la ventana máxima de entrada, lo que supone un riesgo a la hora de clasificar hilos conversacionales largos o eventos narrativos extensos.
- Sesgos y desigualdad de rendimiento: el modelo se ha evaluado con métricas de sesgo en `COLD test`, donde se reporta un FPR de 5,09 %, pero no se detallan las categorías protegidas analizadas ni los sesgos por género, región o grupo social.
- Validación incompleta de la tabla comparativa: el extracto disponible de la model card está truncado, por lo que faltan métricas propias de la variante `large` en varios benchmarks externos.
- Entorno de ejecución: es obligatorio `trust_remote_code=True` para cargar el modelo, lo que implica ejecutar código remoto del autor; conviene revisar el repositorio antes de integrarlo en producción.
- Advertencia de demo WASM: la demo gratuita en Hugging Face Spaces no sube datos al servidor según la model card, pero no se documenta el mecanismo de cuantización ni las limitaciones del navegador.
- Recomendación de la propia model card: para moderación en la nube con ultra bajo FPR y eventos narrativos, este modelo es viable; para despliegue en dispositivos con restricciones de recursos se sugiere la variante `lite`.

## Enlaces

- Hugging Face: https://huggingface.co/zha-chicken/yanwai-v9-macbert-large
- Modelo base: https://huggingface.co/hfl/chinese-macbert-large
- Demo WASM local en Hugging Face Spaces: https://huggingface.co/spaces/zha-chicken/yanwai
- Variante lite de la familia: https://huggingface.co/zha-chicken/yanwai-v9-lite
- Colección yanwai v11+ (Apache-2.0): https://huggingface.co/collections/zha-chicken/yanwai-v11-chinese-pragmatics-and-hostility-family-6b1cd39be518af92e6453b80
- Colección yanwai-santa (Apache-2.0): https://huggingface.co/collections/zha-chicken/yanwai-santa-14b-distilled-zero-nc-pragmatics-family-6b30961306fc856a2c44a4b8
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
- Release yanwai-nextgen: https://github.com/zha-chicken/yanwai/releases/tag/yanwai-nextgen
- Release yanwai-v16: https://github.com/zha-chicken/yanwai/releases/tag/yanwai-v16
