# zha-chicken/yanwai-v8-tiny

## Resumen

Yanwai v8 Tiny es un modelo compacto de clasificación de texto en chino desarrollado por zha-chicken, especializado en pragmática y detección de hostilidad. Deriva de hfl/minirbt-h256 y suma 14,03 millones de parámetros con una arquitectura de 4 capas y dimensión oculta de 256. Su propósito es la protección en tiempo real de chats infantiles y comunidades juveniles, ejecutándose íntegramente en dispositivo sin subir conversaciones a la nube.

El modelo predice de forma conjunta cuatro dimensiones pragmáticas desacopladas: emoción subyacente en 7 clases, sarcasmo o ironía, hostilidad implícita (manipulación encubierta, agresividad pasiva, chantaje moral) y hostilidad superficial (insultos directos, amenazas, blasfemias). La versión Tiny está pensada para relojes inteligentes infantiles y dispositivos IoT con recursos muy limitados: en ONNX INT8 ocupa 14,69 MB y presenta una latencia mediana de 1,23-5,59 ms en CPU de un núcleo y de 1,12-3,32 ms en CPU de cuatro núcleos.

Es relevante ahora porque demuestra que un modelo de 14M puede superar en benchmarks externos a un predecesor de 110M con un octavo del tamaño, manteniendo inferencia local y 100 % privada. La versión v8 pertenece a la línea legacy con licencia CC BY-NC 4.0; el autor recomienda las familias v11+, santa, nextgen o v16 para despliegues comerciales limpios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer compacto de 4 capas MiniRBT (h=256), con cabezas acopladas de clasificación pragmática y encoder fonético dual (feature_version=9) |
| Parametros totales | 14.034.169 (14,0M) |
| Parametros activos | No es MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Dinámica INT8 en ONNX |
| Idiomas soportados | Chino (zh) |
| Licencia | CC BY-NC 4.0 (pesos legacy, no comercial) |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo se construye sobre hfl/minirbt-h256, un transformer de 4 capas y dimensión oculta 256, destilado con doble profesor (dual-teacher KD) para reducir el tamaño de variantes mayores de la familia v8. Incluye un encoder fonético dual de mandarín (feature_version=9) que detecta homófonos y variantes ofuscadas, y cabezas separadas para desacoplar la hostilidad superficial de la hostilidad implícita, de modo que un insulto evidente no contamine la detección de agresión encubierta. No se aplican reglas regex de posprocesado para hostilidad y el autor declara ausencia de fuga de test sets.

El entrenamiento cubre cinco contextos declarados: standalone, social, dialogue, weibo-irony y event. Los datos de entrenamiento no se detallan en número de tokens ni composición exacta. El autor indica que los benchmarks externos se evalúan en modo zero-shot y que los pesos heredan restricciones no comerciales de los conjuntos de datos upstream ToxiCN, CMMA y Comment1000. Durante la inferencia basta torch y transformers, con tablas fonéticas embebidas en model.safetensors y sin dependencia de pypinyin.

## Capacidades

- Clasificación multietiqueta de pragmática: emoción subyacente en 7 clases (neutral, joy, sadness, anger, fear, disgust, surprise).
- Detección de sarcasmo e ironía dependiente de contexto en respuestas, hilos sociales y eventos narrativos.
- Detección de hostilidad implícita: complimentos con segunda intención, pasivo-agresividad, gaslighting/DARVO, chantaje moral y exclusión social escolar.
- Detección de hostilidad superficial: insultos directos, blasfemias, amenazas y escarnio público.
- Modo de inferencia para texto standalone, diálogo con turno previo, dominio social, weibo-irony y evento narrativo con contexto descriptivo.
- Tratamiento de homófonos y ofuscaciones en mandarín mediante encoder fonético dual.
- Ejecución local y privada en dispositivo, pensada para relojes infantiles y edge IoT.
- No se declaran capacidades de generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Moderación en chats infantiles de relojes inteligentes: el modelo filtra mensajes en当地人, con latencias de milisegundos y sin enviar el texto a la nube, adecuado para hardware de 1-4 núcleos CPU.
- Protección de comunidades escolares y foros juveniles: detecta acoso implícito, exclusión social y hostilidad encubierta en hilos sociales (benchmark SCCD Session 0.9595).
- Moderación de comentarios en redes sociales chinas: clasifica ironía weibo y hostilidad superficial en publicaciones y respuestas.
- Revisión de diálogos multiumero en mensajería instantánea: usa el modo dialogue con turno previo para desambiguar respuestas pasivoagresivas, con resultado 8/8 sin falsos positivos en el conjunto IM Stream.
- Detección de insultos ofuscados mediante homófonos: emplea el encoder fonético dual para mensajes evasivos (ToxiCloakCN homo_full 0.8190).
- Análisis de cohortes y eventos narrativos en seguridad juvenil: el modo event permite evaluar afirmaciones en un contexto descrito y detectar agresiones encubiertas en una sola frase.
- Sistemas de alerta embebidos en dispositivos IoT o pasarelas domésticas: empaquetado como ONNX INT8 de 14,69 MB para despliegue sin GPU.

## Benchmarks y rendimiento

| Modelo | Parametros / Arq. | Tamano INT8 ONNX (p50 en 4T CPU) | SCCD social / Session top5 | ToxiCloakCN no visto (base / homo_kw / homo_full) | IM Stream (8 escenarios) | Suite H (22 pares) |
|---|---|---|---|---|---|---|
| yanwai-v8 | 344,9M (24L RoBERTa KD) | GPU cloud | 0,8691 (Imp 0,7835) / 0,9731 | 0,9278 / 0,8744 / 0,8305 | 7/8 | 21/22 |
| yanwai-v8-macbert-large | 344,9M (24L MacBERT) | GPU cloud | 0,8515 / 0,9751 | 0,9238 / 0,8718 / 0,8178 | 8/8 (0 FP) | 22/22 (1,000, 0 FP) |
| yanwai-v8-lite | 117,6M (12L MacBERT KD) | 114,0 MB (16,0 ms) | 0,8671 / 0,9726 | 0,9330 / 0,8710 / 0,8292 | 8/8 (0 FP) | 0,959 |
| yanwai-v8-mini | 55,8M (4L RBT4 KD) | 54,7 MB (7,6 ms) | 0,8426 / 0,9686 | 0,9304 / 0,8507 / 0,8372 | 8/8 (0 FP) | 22/22 (1,000, 0 FP) |
| yanwai-v8-tiny | 14,0M (4L MiniRBT KD) | 14,7 MB (2,8 ms) | 0,8147 / 0,9595 | 0,8916 / 0,8325 / 0,8190 | 8/8 (0 FP) | 0,994 |

Resultados adicionales declarados para Tiny: Suite I 24/26 (92,3 %), insulto directo corto 14/15 (incluye nmsl), texto corto benigno 10/10 con 0 falsos positivos y superación del modelo v5 de 110M en todos los benchmarks externos con un octavo del tamaño. Latencia p50 declarada: 1,23-5,59 ms en CPU 1T y 1,12-3,32 ms en CPU 4T.

## Requisitos de hardware

- Inferencia muy ligera: modelo de 14,0M parámetros; en FP32 ronda las decenas de MB de RAM y en ONNX INT8 el fichero pesa 14,69 MB.
- CPU es suficiente: latencia p50 de 1,23-5,59 ms en 1 hilo y 1,12-3,32 ms en 4 hilos; encaja en relojes inteligentes y MCUs/NPUs de borde.
- GPU no necesaria; cualquier NVIDIA consumer (RTX 4090, RTX 3060) o Apple Silicon la ejecuta con holgura.
- Cabe holgadamente en GPU consumer, aunque no está optimizado para ellas ni para A100/H100 en producción.
- Opciones de despliegue: transformers con trust_remote_code=True, ONNX Runtime (formato INT8 dinámico), y presuntamente llama.cpp/Ollama/vLLM no están declarados en la model card.
- Throughput estimado: a partir de la latencia p50 de 2,8 ms en 4T CPU, del orden de varios centenares de inferencias por segundo y hilo, aunque no se detalla batching.

## Comparativa con modelos similares

| Aspecto | yanwai-v8-tiny | yanwai-v8-mini | yanwai-v8-lite | yanwai-v8 (flagship) |
|---|---|---|---|---|
| Parametros | 14,0M (4L MiniRBT) | 55,8M (4L RBT4) | 117,6M (12L MacBERT) | 344,9M (24L RoBERTa) |
| INT8 ONNX | 14,7 MB / 2,8 ms | 54,7 MB / 7,6 ms | 114,0 MB / 16,0 ms | No disponible (GPU cloud) |
| SCCD Session top5 | 0,9595 | 0,9686 | 0,9726 | 0,9731 |
| ToxiCloakCN homo_full | 0,8190 | 0,8372 | 0,8292 | 0,8305 |
| IM Stream | 8/8 (0 FP) | 8/8 (0 FP) | 8/8 (0 FP) | 7/8 |
| Suite H | 0,994 | 22/22 (1,000) | 0,959 | 21/22 |
| Licencia | CC BY-NC 4.0 | CC BY-NC 4.0 | CC BY-NC 4.0 | CC BY-NC 4.0 |

Alternativa comercial limpia: la familia yanwai-v11+ y yanwai-santa (Apache-2.0), recomendadas por el autor para uso comercial sin restricciones CC BY-NC. No hay datos comparativos frente a modelos externos en la información disponible.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0 en los pesos v1-v10 (incluido este v8-tiny): prohibido el uso comercial. El código y los SDK de Yanwai son Apache-2.0, pero los pesos no.
- Solo admite chino; no está validado para otros idiomas.
- No se especifica la longitud máxima de contexto; el modo event depende de un context descriptivo aportado por el desarrollador.
- Como clasificador, puede alucinar etiquetas o confundir ironía con hostilidad en textos muy cortos o ambiguos; las métricas externas no alcanzan el 1,0 salvo en conjuntos controlados.
- Riesgo de falsos positivos y sesgos según dominio social, jerga juvenil o variantes dialectales no cubiertas.
- La model card menciona etiquetas think en el contexto de la línea; el código de inferencia debe ejecutarse con trust_remote_code=True, lo que implica auditar el código remoto antes de producción.
- El modelo se declara legacy; para producción comercial el autor recomienda migrar a v11+, santa, nextgen o v16 con licencias permisivas.
- El repo pesa 0,1 GB y las descargas son muy bajas (54), lo que limita la validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/zha-chicken/yanwai-v8-tiny
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
- Colección yanwai-v11+ (Apache-2.0): https://huggingface.co/collections/zha-chicken/yanwai-v11-chinese-pragmatics-and-hostility-family-6b1cd39be518af92e6453b80
- Colección yanwai-santa (Apache-2.0): https://huggingface.co/collections/zha-chicken/yanwai-santa-14b-distilled-zero-nc-pragmatics-family-6b30961306fc856a2c44a4b8
- Release yanwai-nextgen: https://github.com/zha-chicken/yanwai/releases/tag/yanwai-nextgen
- Release yanwai-v16: https://github.com/zha-chicken/yanwai/releases/tag/yanwai-v16
- Modelo base: https://huggingface.co/hfl/minirbt-h256
- Variantes comparadas: https://huggingface.co/zha-chicken/yanwai-v8, https://huggingface.co/zha-chicken/yanwai-v8-macbert-large, https://huggingface.co/zha-chicken/yanwai-v8-lite, https://huggingface.co/zha-chicken/yanwai-v8-mini
