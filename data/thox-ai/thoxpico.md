# Thox-ai/ThoxPICO

## Resumen

ThoxPICO es un prototipo de investigación de THOX.ai LLC (Run 4) para la extracción estructurada de registros PICO (población, intervención, comparador y desenlace primario) a partir de extractos de estudios clínicos, orientado al perfil ThoxMD. Se presenta como un adaptador LoRA sobre el modelo base `google/medgemma-2-E4B-it` y se distribuye en formato LiteRT-LM cuantizado, aunque tanto el adaptador como el bundle permanecen privados: la página pública solo comparte resultados agregados y una demostración no puntuada.

Su relevancia radica en la transparencia del proceso de evaluación: un conjunto de test congelado y etiquetado de forma independiente (160 registros sintéticos) se evaluó una sola vez con seis puertas de calidad predeclaradas. El modelo superó cinco de las seis (conversión, comparación con la referencia, falsos rellenos, omisiones y mejora frente al build anterior), pero falló la puerta C1 de validez con 154/160 (96,25%) frente al mínimo exigido del 98%, lo que bloquea cualquier uso clínico o distribución del modelo.

Es relevante ahora, en diciembre de 2026, como caso de estudio sobre evaluación rigurosa de adaptadores de extracción de información en dominio sanitario y como recordatorio de que un modelo con un 77,5% de exactitud en los cuatro campos (124/160) no es suficiente para automatizar sinsupervisión humana en revisiones sistemáticas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre `google/medgemma-2-E4B-it` (transformer multimodal base) |
| Parámetros totales | No disponible (corresponde a los del modelo base MedGemma 2 E4B; no se detalla el número exacto en la ficha) |
| Parámetros activos | No disponible (no se especifica si el base es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Bundle LiteRT-LM de precisión mixta; adaptador en BF16; build previo en 8 bits (Run 3) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Health AI Developer Foundations (HAI-DEF), uso bajo términos de Google |
| Formato de pesos | Adaptador LoRA + bundle LiteRT-LM (pesos privados; el repositorio público pesa 0 GB) |

## Arquitectura y entrenamiento

ThoxPICO es un adaptador LoRA (se cita el paper arXiv:2106.09685) ajustado sobre `google/medgemma-2-E4B-it`, un modelo base de la familia MedGemma orientado a dominio médico. El artefacto desplegable es un bundle LiteRT-LM de precisión mixta pensado para inferencia en CPU x86, mientras que el adaptador se conserva por separado en BF16 como referencia de conversión. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; el conjunto de evaluación citado es sintético, doblemente etiquetado y congelado (160 registros).

La innovación no es arquitectónica sino metodológica: la evaluación se define por puertas (gates) predeclaradas. C1 exige validez ≥ 98%; C2 limita a tres puntos porcentuales la caída respecto a BF16 en exactitud; C3 exige superar a una referencia pública estricta; C4 limita a ≤ 5% los falsos rellenos; C5 limita a ≤ 3% las omisiones; C6 exige igualar o mejorar el build Run 3. C2–C6 pasaron, pero el fallo en C1 (154/160, 96,25%) detiene toda puntuación adicional del conjunto congelado.

## Capacidades

- Extracción de información estructurada en formato PICO: población, intervención, comparador y desenlace primario.
- Generación de texto en inglés (`text-generation`), orientada a resúmenes breves y campos de registro.
- Formato de salida JSON con campos definidos (`id`, `population`, `intervention`, `comparator`, `outcome`).
- Manejo de valores nulos: capacidad medida de evitar rellenos falsos (3,97% sobre 126 nulos esperados).
- Operación en CPU x86 mediante LiteRT-LM, sin requisito de GPU documentado.
- No se documentan capacidades de tool calling, uso de agentes, razonamiento multietapa, visión, audio ni modo de pensamiento; tampoco se mencionan etiquetas think.

## Casos de uso

- Borrador de registros PICO en revisiones sistemáticas: el modelo propone los cuatro campos a partir de un extracto y un revisor humano coteja cada campo con la fuente. Es adecuado como asistente de primer borrador, no como automatización final.
- Sistemas de gestión documental clinica (ThoxMD/ThoxOS): integración del JSON exportado en un diálogo de revisión estructurado que resalta la coincidencia textual con el artículo original.
- Evaluación de pipelines de extracción de información: los resultados agregados por puertas (validez, exactitud, falsos rellenos, omisiones) sirven como plantilla de benchmarking para otros modelos o adaptadores en el mismo dominio.
- Investigación académica sobre adaptadores LoRA en medgemma-2-E4B: el repositorio documenta el procedimiento de conversión a LiteRT-LM de precisión mixta y la validación frente al adaptador BF16.
- Análisis de tolerancia a la cuantización: la comparación Run 4 Affinity BF16 (125/160) frente a LiteRT-LM CPU (124/160) permite medir la pérdida de precisión en el despliegue cuantizado.
- Filtrado y triaje previo de extractos: señalar qué campos están presentes o ausentes en un fragmento de estudio para priorizar la lectura humana.

## Benchmarks y rendimiento

Resultados agregados de la evaluación independiente Run 4 (conjunto congelado de 160 registros sintéticos):

| Build | Registros válidos | Exactos (4 campos) | Campos poblados exactos | Campos totales exactos |
|---|---:|---:|---:|---:|
| Run 4 LiteRT-LM CPU | 154/160 | 124/160 | 461/514 | 580/640 |
| Run 4 BF16 adapter | 154/160 | 125/160 | 462/514 | 580/640 |
| Referencia pública, estricta | 0/160 | 0/160 | 0/514 | 0/640 |
| Run 3 bundle 8 bits | 153/160 | 72/160 | 402/514 | 513/640 |

Puertas de calidad:

| Puerta | Requisito | Resultado |
|---|---|---|
| C1 Validez | ≥ 98% válidos | **FALLO** · 154/160 (96,25%) |
| C2 Conversión | ≤ 3 puntos porcentuales por debajo de BF16 | PASÓ · 124/160 vs 125/160 y 461/514 vs 462/514 |
| C3 Referencia | Superar la referencia tras quitar un bloque Markdown | PASÓ · 124/160 vs 27/160 y 461/514 vs 369/514 |
| C4 Falsos rellenos | ≤ 5% de nulos esperados | PASÓ · 5/126 (3,97%) |
| C5 Omisiones | ≤ 3% de campos poblados | PASÓ · 6/514 (1,17%) |
| C6 Build previo | Igualar o superar Run 3 en ambas medidas | PASÓ · 124/160 vs 72/160 y 461/514 vs 402/514 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el build candidato está diseñado para CPU x86 mediante LiteRT-LM.
- GPU recomendadas: no disponibles; solo se documenta ejecución en CPU.
- ¿Cabe en GPU de consumo?: no documentado (no se publica el tamaño efectivo del bundle, el repositorio ocupa 0 GB).
- Opciones de despliegue: LiteRT-LM (CPU x86) para el bundle; adaptador LoRA en BF16 sobre `google/medgemma-2-E4B-it`; el import en Ollama está preparado (OLLAMA-PREVIEW.md) pero no verificado.
- Latencia y throughput: no disponibles; la ejecución del build Run 4 en CPU se describe como una sola pasada, sin cifras.

## Comparativa con modelos similares

| Modelo | Base | Tamaño | Contexto | Licencia | Estado de pesos | Observación |
|---|---|---|---|---|---|---|
| ThoxPICO (Run 4) | medgemma-2-E4B-it | No disponible | No disponible | HAI-DEF | Privados | 124/160 exactos en PICO sintético |
| ThoxPICO (Run 3, 8 bits) | medgemma-2-E4B-it | No disponible | No disponible | HAI-DEF | Privados | 72/160 exactos; superado por Run 4 |
| `google/medgemma-2-E4B-it` | Google | No disponible en la ficha | No disponible | Términos Google | Públicos | Modelo base sobre el que se inserta el adaptador |

No se dispone de datos para construir una comparativa con modelos externos de extracción PICO o modelos médicos similares; el resto de la tabla de comparación queda como "no disponible".

## Limitaciones y advertencias

- **Fallo de la puerta C1**: el 96,25% de validez queda por debajo del mínimo exigido del 98%; por ello no se autoriza ninguna evaluación adicional del conjunto congelado ni la distribución del modelo.
- **No apto para uso clínico**: la ficha declara explícitamente que no se aprueba uso clínico ni distribución.
- **Pesos privados**: el repositorio público pesa 0 GB; no hay adaptador LoRA ni bundle descargables, solo resultados agregados y una demostración no puntuada.
- **Exactitud limitada**: solo 124 de 160 registros aciertan los cuatro campos (77,5%); un 22,5% de registros contienen al menos un campo incorrecto.
- **Riesgo de pérdida de contexto**: la demostración muestra que un desenlace puede omitir matices como el intervalo de tiempo (15,9 meses medianos) aunque la coincidencia textual sea correcta.
- **Falsos rellenos y omisiones**: aunque dentro de umbral (3,97% y 1,17%), existen 5 rellenos falsos y 6 omisiones en el conjunto de evaluación.
- **Evaluación sintética**: el conjunto de test es sintético y doblemente etiquetado, no validado en estudios clínicos reales a gran escala.
- **Idioma**: solo inglés.
- **Licencia**: HAI-DEF impone los términos de uso de Google; consultar restricciones antes de cualquier aplicación.
- **Ollama y hardware objetivo**: import en Ollama y rendimiento en hardware objetivo no verificado.
- **Sin datos de sesgo**: no se documentan análisis de sesgos en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxPICO
- Anuncio de la versión (RELEASE.md): https://huggingface.co/Thox-ai/ThoxPICO/blob/main/RELEASE.md
- Resultados agregados (CSV): https://huggingface.co/Thox-ai/ThoxPICO/blob/main/assets/aggregate-results.csv
- Notas de importación en Ollama: https://huggingface.co/Thox-ai/ThoxPICO/blob/main/OLLAMA-PREVIEW.md
- Reproducción de escritorio (27 s): https://huggingface.co/Thox-ai/ThoxPICO/resolve/main/assets/ThoxOS-Desktop.mp4
- Reproducción móvil (33 s): https://huggingface.co/Thox-ai/ThoxPICO/resolve/main/assets/ThoxOS-Mobile.mp4
- Paquete de fuentes ThoxMD: https://www.thox.ai/images/thoxmd/ThoxMD-source-pack.json
- Ejercicio de navegador (estudio sintético): https://www.thox.ai/thoxmd#evidence-review
- Referencia citada (Husain et al., 2019, PIONEER 6): https://pubmed.ncbi.nlm.nih.gov/31185157/
- Términos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Paper de LoRA (arXiv:2106.09685): https://arxiv.org/abs/2106.09685
