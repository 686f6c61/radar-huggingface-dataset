# Saiteja-madineni/enzyme-retrieval-v7

## Resumen

Enzyme-retrieval-v7 (identificado internamente como Run07B) es un modelo experimental de clasificación de reacciones químicas a números EC (Enzyme Commission), desarrollado por Saiteja-madineni. Su objetivo es predecir la clase EC4 de una reacción a partir de su representación química en bruto, ejecutándose íntegramente en CPU y en modo offline mediante ONNX Runtime. Está orientado a pipelines de anotación enzimática donde no se dispone de GPU ni de acceso a red.

El modelo parte de un encoder crxnfp (representación de reacciones basada en fingerprints) cuyas diez capas inferiores permanecen congeladas, mientras que las dos capas superiores se adaptan de forma supervisada. Sobre esa representación se aplica un clasificador global EC4 y un "bosque de candidatos" portátil que filtra las predicciones finales. El paquete completo ocupa aproximadamente 0,8 GB en el repositorio.

La relevancia de esta ficha es limitada y debe enmarcarse con precisión: se trata de un envío experimental, no de un modelo validado. La propia auditoría interna del autor no logró demostrar una mejora fiable frente al control Run06 (diferencia de 0,0292 puntos porcentuales, con intervalo bootstrap que cruza cero), y el modelo desplegado fue reentrenado con todos los grupos etiquetados, por lo que su puntuación oficial es desconocida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder crxnfp (representacion de reacciones) con adaptacion supervisada de las dos capas superiores; clasificador EC4 y bosque de candidatos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato ONNX para ejecucion en CPU) |
| Idiomas soportados | en |
| Licencia | other (mixed-component-licenses, con fichero de atribucion por componente) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo se construye sobre un encoder crxnfp preentrenado para representar reacciones químicas. Las diez capas inferiores del encoder permanecen congeladas y solo se adaptan de forma supervisada las dos capas superiores, junto con un clasificador global de EC4 y un bosque de candidatos que actúa como filtro portátil. El pipeline de inferencia emplea NumPy, SciPy, RDKit y ONNX Runtime, sin necesidad de librerías de entrenamiento ni acceso a red.

El proceso de validación descrito en la model card es un audit interno congelado que comparó la receta seleccionada (ajuste solo con particiones de fitting) frente a un control Run06 reajustado sobre las mismas particiones. El resultado fue 59,5912 % de EC4 top1 fraccional para Run07B frente a 59,5620 % del control, con una ganancia pareada de 0,0292 puntos porcentuales y un intervalo bootstrap del 95 % de [-0,4716, 0,5337] puntos. La auditoría concluyó que no se establecía una mejora fiable y no superó la puerta de adopción; el envío se autorizó como prueba experimental. Para esta release, el encoder, la cabeza y el banco de referencia se reajustaron usando todos los grupos etiquetados de entrenamiento durante la duración fija seleccionada previamente, lo que altera el modelo desplegado respecto al auditado. La métrica emplea crédito 1/n cuando la primera EC predicha pertenece a alguna de las n etiquetas registradas de la reacción.

## Capacidades

- Predicción reacción-a-EC4: dado un registro de reacción química en bruto, devuelve una única EC de primer nivel (EC4) por reacción exacta única.
- Ejecución offline en CPU: inferencia completa con NumPy, SciPy, RDKit y ONNX Runtime, sin GPU ni acceso a red.
- Procesamiento por lotes: acepta un fichero Parquet de entrada y genera un JSONL de salida con una predicción por reacción única y el primer ID de entrada correspondiente.
- Deduplicación de entradas: consolida reacciones idénticas y conserva el primer identificador asociado.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe: no disponible; el modelo está etiquetado únicamente para inglés y opera sobre representaciones químicas, no sobre texto libre.

## Casos de uso

- Anotación masiva de bases de datos de reacciones: procesar lotes de reacciones en Parquet y obtener una EC4 por reacción para enriquecer catálogos internos, aprovechando la ejecución offline en CPU.
- Triaje previo a revisión experta: usar la predicción EC4 como primera capa de clasificación y reservar la validación manual para los casos de baja confianza o ambigüedad.
- Despliegue en entornos air-gapped: laboratorios o instalaciones sin acceso a red pueden ejecutar el modelo con el comando documentado y las dependencias empaquetadas.
- Integración en pipelines de quimioinformática: encadenar la salida JSONL con herramientas posteriores de RDKit para análisis de rutas metabólicas o agrupación funcional.
- Prototipado de motores de búsqueda de enzimas: usar la EC4 predicha como clave de recuperación en un índice de enzimas candidatas antes de aplicar filtros más finos.
- Evaluación comparativa de encoders de reacciones: servir como línea base reproducible (Run06 como fallback) en experimentos internos de adaptación de capas superiores.
- Filtrado de candidatos en cribado virtual: descartar reacciones cuya EC4 predicha no encaje con la familia enzimática de interés antes de simulaciones costosas.

## Benchmarks y rendimiento

| Metrica | Run07B | Control Run06 | Diferencia |
|---|---|---|---|
| EC4 top1 fraccional (audit interno) | 59,5912 % | 59,5620 % | +0,0292 pp |
| Intervalo bootstrap 95 % de la ganancia | — | — | [-0,4716, 0,5337] pp |

Los datos provienen de una validación interna reutilizada, no de un test externo intacto ni de un leaderboard oficial. La model card indica explícitamente que no son comparables con precisión EC3 publicada. El modelo desplegado en esta release fue reajustado con todos los grupos etiquetados, por lo que su puntuación oficial es desconocida.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es exclusivamente en CPU.
- GPU recomendadas: ninguna; no se requiere acelerador.
- Cabe en GPU consumer: no aplica, el modelo no usa GPU.
- Almacenamiento: aproximadamente 0,8 GB para el repositorio completo.
- Despliegue: script `predict.py` con entrada Parquet y salida JSONL; dependencias NumPy, SciPy, RDKit y ONNX Runtime. No requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento EC4 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| enzyme-retrieval-v7 (Run07B) | Encoder crxnfp adaptado + ONNX | no disponible | 59,5912 % (audit interno) | other (mixta) | Hugging Face |
| Run06 (control del mismo autor) | Encoder crxnfp adaptado | no disponible | 59,5620 % (audit interno) | no disponible | Referenciado como fallback |
| Run07A (experimento previo) | Ranking-only | no disponible | No superó su puerta | no disponible | Referenciado en la model card |

No se dispone de comparación con modelos externos de clasificación reacción-a-EC en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental: la auditoría interna no demostró mejora fiable y no superó la puerta de adopción; el envío se autorizó solo como prueba.
- Puntuación oficial desconocida: el modelo desplegado se reajustó con todos los grupos etiquetados, alterando el artefacto respecto al auditado.
- Métrica no comparable: los resultados usan crédito 1/n sobre etiquetas múltiples y no equivalen a precisión EC3 publicada.
- Validación interna reutilizada: no hay test externo intacto ni leaderboard oficial.
- Licencia mixta por componente: requiere revisar `ATTRIBUTION_RUN07.md` antes de uso comercial; la licencia global es "other".
- Cobertura limitada: solo predice EC4 (primer nivel), no la jerarquía EC completa.
- Idioma: etiquetado únicamente para inglés; no se documenta soporte multilingüe.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un clasificador, el riesgo se traduce en asignaciones EC4 incorrectas sin señal de confianza documentada.
- Sesgos: no documentados.
- Producción: la model card recomienda mantener Run06 como fallback y verificar la compatibilidad del evaluador con los scripts de sandbox y verificación de salida antes de cualquier envío.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Saiteja-madineni/enzyme-retrieval-v7
- Fichero de atribución de licencias: https://huggingface.co/Saiteja-madineni/enzyme-retrieval-v7/blob/main/ATTRIBUTION_RUN07.md
- Paper: no disponible
- Blog: no disponible
- Repositorio de código: no disponible
- Demo: no disponible
