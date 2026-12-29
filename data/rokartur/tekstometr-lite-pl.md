# rokartur/tekstometr-lite-pl

## Resumen

Tekstometr Lite PL es un clasificador de texto en polaco con tres etiquetas (`AI`, `Mixed`, `Original`) desarrollado por el usuario rokartur. Se basa en el checkpoint `sdadas/polish-roberta-base-v2` de la familia RoBERTa y cuenta con 95.897.091 parámetros totales. Su propósito es detectar si un documento presenta patrones estadísticos propios de texto generado por modelos de lenguaje, de texto escrito por humanos o de una combinación de ambos.

El modelo se distribuye en tres formatos (safetensors para Transformers y MLX, y ONNX cuantizado para CPU) junto con un script, `tekstometr.py`, que trocea documentos largos en ventanas de hasta 254 tokens y agrega las puntuaciones por softmax ponderado, de modo que puede evaluar ficheros completos que exceden la longitud de entrada del modelo. Es relevante porque ofrece una alternativa ejecutable en local (CPU o Apple Silicon, sin PyTorch en los modos ONNX y MLX) para un caso de uso sensible como la detección de texto sintético, con advertencias explícitas sobre sus límites.

La licencia es Apache 2.0 y el repositorio ocupa 0,3 GB. El autor subraya que el resultado no demuestra autoría y que no debe usarse como prueba única en procesos académicos, de selección de personal o disciplinarios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RoBERTa (Transformer encoder) para clasificación de secuencias (`RobertaForSequenceClassification`) |
| Parámetros totales | 95.897.091 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens por fragmento (254 de contenido más 2 tokens especiales); el script cubre documentos completos mediante ventanas |
| Tipos de cuantización | ONNX cuantizado (`onnx/model_quantized.onnx`, 89,2 MB); safetensors en precisión completa (191,8 MB) para Transformers y MLX |
| Idiomas soportados | Polaco (`pl`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder tipo RoBERTa inicializado desde `sdadas/polish-roberta-base-v2`, con una cabeza de clasificación de tres clases. No utiliza decodificación autoregresiva ni mecanismos de atención lineal: es un clasificador bidireccional estándar que asigna una distribución de probabilidad sobre `AI`, `Mixed` u `Original` a cada fragmento de hasta 256 tokens.

Los datos de entrenamiento declarados en la model card son los conjuntos `strebeyko/smigiel`, `rafalposwiata/plsc`, `PiotrSty/sejm-speeches-corpus`, `SlayerLab/polish-dynaword`, `JohnTdi/bielik-distill-polish-10k`, `shefowl/polish-sft-bielik` y `shefowl/polish-sft-synthetic`. La clase `Mixed` no aparece de forma nativa en los conjuntos de evaluación originales: en los tests A y B se añadieron, tras deduplicar, 3.131 y 5.644 ejemplos `Mixed` generados a partir de textos del propio split. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO.

La innovación práctica está en el pipeline de inferencia: el script divide el texto en ventanas disjuntas de hasta 254 tokens, calcula la media de softmax ponderada por número de tokens y aplica una regla heurística que asigna `Mixed` cuando al menos el 20 % de los tokens supera 0,70 de probabilidad para `AI` y otro 20 % lo supera para `Original`. También marca `uncertain` si se activa esa regla, si el texto tiene menos de 40 palabras o si la clase ganadora no alcanza 0,67.

## Capacidades

- Clasificación de texto en polaco en tres clases: `AI`, `Mixed` y `Original`.
- Evaluación de documentos completos de longitud arbitraria mediante ventanas deslizantes disjuntas y agregación ponderada por tokens.
- Detección de indicios contradictorios en distintas partes de un mismo documento (regla `mixed_by_windows`).
- Señal de incertidumbre (`uncertain`) para textos cortos o clasificaciones de baja confianza.
- Ejecución local sin envío de datos a servicios externos.
- Backends diferenciados: ONNX Runtime en CPU (Windows, Linux, macOS) y MLX en Apple Silicon, ambos sin dependencia de PyTorch.
- Compatibilidad con el pipeline `text-classification` de Transformers sin `trust_remote_code`.
- No soporta tool calling, agentes, visión, audio ni generación de texto.

## Casos de uso

- Filtrado previo de contenidos en plataformas de publicación: procesar artículos o entradas de blog con el backend ONNX y marcar automáticamente los que superen un umbral de probabilidad `AI`, revisando manualmente los casos con `uncertain` activado.
- Auditoría de corpus para investigación en PLN: clasificar miles de documentos polacos antes de entrenar o evaluar otros modelos, usando las puntuaciones por ventana para localizar párrafos sospechosos dentro de un mismo fichero.
- Detección de secciones mixtas en trabajos académicos: la regla de ventanas permite señalar documentos donde conviven fragmentos con fuerte indicio de generación sintética y fragmentos de estilo humano, un caso frecuente cuando se pega texto de un asistente en un borrador propio.
- Control de calidad en pipelines de datos sintéticos: verificar que los textos generados por modelos propios se clasifican como `AI` antes de incorporarlos a un dataset de entrenamiento, y detectar contaminación por textos humanos no etiquetados.
- Moderación de foros y comentarios en polaco: ejecutar la inferencia en CPU con ONNX (89,2 MB de peso) en servidores sin GPU para priorizar la revisión humana de contenidos, nunca para decidir de forma automática.
- Prototipado en portátiles con Apple Silicon: usar el backend MLX con el fichero safetensors de 191,8 MB para experimentar con umbrales y reglas de agregación sobre documentos propios sin infraestructura adicional.
- Monitorización editorial: analizar boletines o informes periódicos en busca de bloques con rasgos de texto generado y generar alertas cuando el ratio de ventanas `AI` crezca respecto a ediciones anteriores.
- Integración en herramientas CLI de revisión documental: el script acepta entrada por fichero o por entrada estándar y admite `--windows`, lo que permite encadenarlo en scripts de revisión batch sobre directorios de texto en UTF-8.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a documentos completos, evaluados con dos variantes de pesos: safetensors sobre MLX y ONNX sobre CPU. La métrica Macro F1 es la media no ponderada del F1 de cada clase.

| Prueba | Documentos | Exactitud MLX | Macro F1 MLX | Exactitud ONNX | Macro F1 ONNX |
|---|---:|---:|---:|---:|---:|
| ŚMIGIEL A con clase Mixed añadida | 13.468 | 81,8 % | 0,808 | 81,9 % | 0,809 |
| ŚMIGIEL B con clase Mixed añadida | 24.069 | 80,6 % | 0,795 | 80,7 % | 0,795 |
| Fuentes nuevas, temas separados | 886 | 90,3 % | 0,849 | 90,1 % | 0,844 |
| Prueba técnica JCSI, 15 temas | 45 | 73,3 % | 0,733 | 71,1 % | 0,709 |
| Documentos simulados de 6 párrafos | 102 | 88,2 % | 0,883 | 88,2 % | 0,883 |
| Parte polaca de SlopBench, 2 etiquetas | 123 | 85,4 % | 0,853 | 85,4 % | 0,853 |

Notas metodológicas: en las pruebas A y B los conjuntos originales tienen dos clases y los ejemplos `Mixed` se añadieron tras deduplicar, por lo que son tests propios de tres clases y no deben compararse directamente con el ranking de PolEval. En SlopBench se incluyeron los 123 textos de `multilingual_14.jsonl`, se contó `Mixed` como error y el Macro F1 se promedió sobre las dos clases de referencia.

## Requisitos de hardware

- Inferencia en CPU: viable con el fichero ONNX cuantizado de 89,2 MB (más un tokenizador de 1,8 MB) mediante ONNX Runtime 1.32 o superior y NumPy. No requiere GPU ni PyTorch.
- Apple Silicon: backend MLX con el fichero safetensors de 191,8 MB, sin PyTorch.
- GPU de inferencia estándar: el modelo es lo bastante pequeño (menos de 100 millones de parámetros) para ejecutarse en cualquier GPU consumer con VRAM de sobra; no se especifican cifras de VRAM ni GPU recomendadas en la documentación disponible.
- VRAM estimada: no disponible de forma explícita; por el tamaño de los pesos cuantizados (89,2 MB) y completos (191,8 MB) cabe holgadamente en tarjetas consumer, incluidos equipos integrados.
- Despliegue: script propio `tekstometr.py` con backend ONNX o MLX; también integración con Transformers mediante `pipeline("text-classification")` y `RobertaForSequenceClassification`. El repositorio está etiquetado con `text-embeddings-inference` y `endpoints_compatible`, lo que indica compatibilidad con el servidor de Text Embeddings Inference y con Hugging Face Endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de terceros en la información proporcionada para construir una comparativa cuantitativa. Como referencias de la misma categoría y familia se pueden citar:

| Modelo | Relación | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rokartur/tekstometr-lite-pl | Objeto de la ficha | 95.897.091 | 256 tokens por fragmento; documentos completos vía ventanas | Apache 2.0 | Hugging Face, ONNX y MLX incluidos |
| sdadas/polish-roberta-base-v2 | Modelo base | No disponible | No disponible | No disponible | Hugging Face |
| Otros detectores de texto generado en polaco | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con el modelo base no es directa, porque `polish-roberta-base-v2` es un encoder de propósito general y este modelo añade una cabeza de clasificación de tres clases entrenada sobre los datasets de detección enumerados.

## Limitaciones y advertencias

- El resultado no demuestra autoría: la etiqueta `Original` no confirma escritura humana ni ausencia de plagio, y la etiqueta `AI` no identifica al generador concreto.
- Riesgo de error alto en textos cortos (menos de 40 palabras), traducciones, citas, descripciones técnicas y contenido editado, tal como advierte el propio autor.
- No calcula el porcentaje de palabras generadas por IA.
- Las puntuaciones softmax no son evidencia de origen; la regla de `Mixed` y el umbral de 0,67 son heurísticas de interpretación susceptibles de falsos positivos.
- El autor prohíbe explícitamente usarlo como base para decisiones automáticas en asuntos académicos, de selección de personal o disciplinarios; debe servir solo como señal orientativa.
- Solo está entrenado y evaluado en polaco; no hay evidencia de comportamiento en castellano ni en otros idiomas.
- La ventana de entrada es de 256 tokens, de modo que la clasificación por fragmento pierde el contexto global; la calidad del resultado global depende de la agregación del script.
- Los tests de tres clases son propios del autor y no son comparables con rankings reconocidos como PolEval.
- Existe riesgo de sesgo de dominio: los prompts de los conjuntos de entrenamiento (por ejemplo `bielik-distill-polish-10k`) condicionan qué distribución de texto sintético se detecta mejor y peor.
- Limitación de licencia: Apache 2.0 permite uso comercial, pero las conclusiones derivadas del modelo no deben usarse para sanciones o rechazos; conviene documentar la revisión humana en cualquier flujo productivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rokartur/tekstometr-lite-pl
- Modelo base: https://huggingface.co/sdadas/polish-roberta-base-v2
- Datasets declarados: https://huggingface.co/datasets/strebeyko/smigiel, https://huggingface.co/datasets/rafalposwiata/plsc, https://huggingface.co/datasets/PiotrSty/sejm-speeches-corpus, https://huggingface.co/datasets/SlayerLab/polish-dynaword, https://huggingface.co/datasets/JohnTdi/bielik-distill-polish-10k, https://huggingface.co/datasets/shefowl/polish-sft-bielik, https://huggingface.co/datasets/shefowl/polish-sft-synthetic
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
