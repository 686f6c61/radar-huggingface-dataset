# nonsodev/agreeing-to

## Resumen

"Agreeing to" es un modelo de clasificación de cláusulas contractuales de riesgo desarrollado por nonsodev (Nonso Dev Labs). Se trata de un fine-tuning de `nlpaueb/legal-bert-small-uncased` (35 millones de parámetros) especializado en etiquetar 14 tipos de cláusulas potencialmente abusivas o riesgosas en términos y condiciones de aplicaciones de préstamos, contratos de alquiler, ofertas de trabajo y otros contratos. El modelo se distribuye en formato ONNX cuantizado en int8 (aproximadamente 35 MB), lo que permite ejecutarlo directamente en el navegador mediante ONNX Runtime Web sin enviar datos a servidores externos.

El modelo está orientado a un caso de uso muy concreto: la revisión automática de contratos por parte de usuarios finales que quieren detectar cláusulas problemáticas antes de aceptar. Según la model card, sobre diez contratos públicos nigerianos no vistos durante el entrenamiento detectó aproximadamente 6 de cada 10 cláusulas de riesgo (F1 de 0,68), frente a un F1 de 0,83 obtenido por Claude Haiku en el mismo conjunto. Es un modelo pequeño, especializado y con despliegue pensado para privacidad local, no un asistente legal general.

La relevancia actual radica en su enfoque: modelos de clasificación ligeros y ejecutables en el cliente que resuelven tareas de alto valor (revisión de contratos) sin depender de APIs externas ni comprometer la privacidad del texto introducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT small (encoder transformer, basado en `nlpaueb/legal-bert-small-uncased`) |
| Parametros totales | 35 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (ONNX cuantizado, ~35 MB) y precision completa (ONNX) |
| Idiomas soportados | ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (`model_quantized.onnx`, `model.onnx`), vocabulario y tokenizador WordPiece (`vocab.txt`, `tokenizer.json`) |

## Arquitectura y entrenamiento

El modelo parte de `nlpaueb/legal-bert-small-uncased`, un encoder BERT de 35 millones de parámetros preentrenado sobre corpus legales en inglés. Sobre esa base se realizó un fine-tuning para clasificación multi-etiqueta de 14 tipos de cláusula de riesgo, con umbrales de decisión específicos por tipo almacenados en `thresholds.json`.

Los datos de entrenamiento combinan varias fuentes: CUAD (510 contratos comerciales anotados por abogados, The Atticus Project, CC BY 4.0), los conjuntos de términos de servicio abusivos y LEDGAR de LexGLUE (CC BY 4.0), 2.300 cláusulas de contratos nigerianos de préstamos, alquiler, trabajo, compra y aplicaciones escritas por el autor, y frases reales de términos de servicio etiquetadas por Claude Haiku. No se dispone de información sobre el número de tokens totales, el esquema de optimización, ni si se aplicó RLHF o DPO (en un encoder de clasificación no es esperable).

## Capacidades

- Clasificación multi-etiqueta de 14 tipos de cláusulas de riesgo en contratos y términos de servicio.
- Detección de cláusulas abusivas en contratos de préstamos, alquiler, ofertas de trabajo y compras.
- Ejecución en el navegador mediante ONNX Runtime Web, sin salida de datos del dispositivo.
- Inferencia sobre texto en inglés exclusivamente.
- No dispone de generación de texto, razonamiento multi-paso, tool calling, agentes ni capacidades multimodales.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Revisión previa de términos y condiciones de aplicaciones de préstamos: el modelo clasifica cada cláusula y marca las que superan el umbral de riesgo, permitiendo al usuario identificar condiciones abusivas antes de aceptar.
- Análisis de contratos de alquiler: se introduce el texto del contrato y el modelo etiqueta cláusulas de penalización, renovación automática o rescisión, útil para inquilinos o asesorías legales de bajo coste.
- Filtrado de ofertas de trabajo: detección de cláusulas de no competencia, cesión de derechos o cláusulas de permanencia en ofertas laborales.
- Herramientas de privacidad en el navegador: al ejecutarse con ONNX Runtime Web y ~35 MB, puede integrarse en extensiones o páginas web que procesan contratos localmente sin enviar el texto a servidores.
- Preclasificación en pipelines de revisión documental: como paso previo a una revisión humana o a un modelo mayor, el modelo reduce el volumen de cláusulas a revisar en contratos comerciales y términos de servicio.
- Análisis de contratos de compra: detección de cláusulas de devolución, garantía o responsabilidad en contratos de compraventa.
- Evaluación de términos de servicio en aplicaciones: identificación de cláusulas de cesión de datos o modificación unilateral, útil en auditorías de cumplimiento.

## Benchmarks y rendimiento

| Conjunto | Metrica | Agreeing to | Claude Haiku |
|---|---|---|---|
| 10 contratos publicos nigerianos no vistos | F1 | 0,68 | 0,83 |
| 10 contratos publicos nigerianos no vistos | Recall aproximado | ~6 de cada 10 clausulas de riesgo | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB (modelo de 35 millones de parámetros; el ONNX int8 ocupa ~35 MB).
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (RTX 3060 o superior) acelera la inferencia, aunque no es necesaria.
- Cabe en cualquier GPU consumer y en CPU de portátil o móvil.
- Opciones de despliegue: ONNX Runtime Web (navegador), ONNX Runtime (Python/C++/C#), y cualquier runtime compatible con ONNX. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un encoder de clasificación).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agreeing to (nonsodev) | 35 M | no disponible | Clasificacion de clausulas de riesgo (14 tipos) | CC BY-SA 4.0 | Hugging Face, ONNX |
| nlpaueb/legal-bert-small-uncased | 35 M | no disponible | Encoder legal general (base) | CC BY-SA 4.0 | Hugging Face |
| Claude Haiku | no disponible | no disponible | Clasificacion/generacion general | propietaria | API |
| Modelos LexGLUE (p. ej. LEDGAR) | variable | no disponible | Clasificacion de clausulas legales | variable | Hugging Face |

La comparativa más directa es con su modelo base `nlpaueb/legal-bert-small-uncased`: "Agreeing to" añade la cabeza de clasificación de 14 tipos de cláusula de riesgo y los umbrales calibrados. Frente a Claude Haiku, el modelo pequeño obtiene F1 de 0,68 frente a 0,83, pero se ejecuta localmente sin coste de API y con privacidad total.

## Limitaciones y advertencias

- El propio autor indica que el modelo "no es asesoramiento legal".
- Recall aproximado del 60 % en contratos no vistos: puede dejar pasar cláusulas de riesgo.
- Entrenado y evaluado principalmente con contratos nigerianos y corpus legales en inglés; el rendimiento en otras jurisdicciones o idiomas no está validado.
- Solo soporta inglés.
- Licencia CC BY-SA 4.0: obliga a compartir derivados bajo la misma licencia y a atribuir; revisar compatibilidad para uso comercial propietario.
- Riesgo de falsos positivos y negativos en cláusulas atípicas o con redacción poco convencional.
- No disponible información sobre sesgos específicos, longitud máxima de entrada ni comportamiento con textos muy largos.
- Al ser un clasificador, no genera explicaciones ni justifica sus etiquetas; requiere lógica adicional para presentar resultados al usuario.

## Enlaces

- Hugging Face: https://huggingface.co/nonsodev/agreeing-to
- Modelo base: https://huggingface.co/nlpaueb/legal-bert-small-uncased
- CUAD (The Atticus Project): no disponible en la información proporcionada
- LexGLUE: no disponible en la información proporcionada
